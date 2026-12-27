"""Local English document preparation and an explainable BM25 baseline."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from math import isfinite, log1p
from pathlib import Path
import re
import unicodedata

import duckdb


def tokenize(text, stop=()):
    """Case-fold and split punctuation, retaining Unicode letters and numbers."""
    normalized = unicodedata.normalize("NFKC", text).casefold()
    return [word for word in re.findall(r"[^\W_]+", normalized) if word not in stop]


@dataclass(frozen=True)
class Document:
    publication_id: str
    title: str
    abstract: str
    review: tuple[str, ...] = ()

    @property
    def text(self):
        return self.title + "\n" + self.abstract


DEMO = (
    Document("DEMO-1", "Customer inquiries", "Detect trending topics in customer inquiries."),
    Document("DEMO-2", "Support tickets", "Group emerging issues in customer support conversations."),
    Document("DEMO-3", "Optical device", "A sensor measures reflected light."),
    Document("DEMO-4", "Topic clustering", "Identify topics by clustering customer feedback."),
)


def load_documents(snapshot: Path):
    with duckdb.connect() as db:
        ids = db.read_parquet(str(snapshot / "publications.parquet")).project("publication_id").fetchall()
        if not ids or len(set(ids)) != len(ids) or any(not p for p, in ids):
            raise ValueError("Expected unique, nonempty publication IDs")
        options = defaultdict(set)
        warnings = defaultdict(set)
        for field in ("title", "abstract"):
            rows = db.read_parquet(str(snapshot / f"{field}_localized.parquet"))
            for pub, text, truncated in rows.filter("language = 'en'").project(
                "publication_id, raw_text, truncated"
            ).fetchall():
                clean = " ".join((text or "").split())
                if not tokenize(clean) or truncated is not False:
                    warnings[pub].add(f"excluded {field}")
                    continue
                options[pub, field].add(clean)
        docs = []
        for pub, in sorted(ids):
            fields = []
            for field in ("title", "abstract"):
                values = options[pub, field]
                if not values:
                    raise ValueError(f"{pub}: no usable English {field}")
                if len(values) > 1:
                    warnings[pub].add(f"multiple {field} variants")
                fields.append(min(values, key=lambda s: (-len(s), s)))
            docs.append(Document(pub, *fields, tuple(sorted(warnings[pub]))))
        return docs


@dataclass(frozen=True)
class Hit:
    publication_id: str
    title: str
    score: float
    rank: int
    method: str = "bm25"


class BM25:
    """Positive IDF, one contribution per distinct query term, no zero-score hits."""

    def __init__(self, documents, k1=1.5, b=0.75, stop=()):
        if not isfinite(k1) or k1 < 0 or not 0 <= b <= 1:
            raise ValueError("Expected finite k1 >= 0 and 0 <= b <= 1")
        self.k1, self.b, self.stop = k1, b, frozenset(stop)
        self.docs, self.lengths, self.postings = {}, {}, defaultdict(dict)
        for doc in documents:
            key = doc.publication_id
            if key in self.docs:
                raise ValueError(f"Duplicate publication: {key}")
            counts = Counter(tokenize(doc.text, self.stop))
            self.docs[key] = doc
            self.lengths[key] = counts.total()
            for term, frequency in counts.items():
                self.postings[term][key] = frequency
        if not sum(self.lengths.values()):
            raise ValueError("No searchable tokens")
        self.avg_length = sum(self.lengths.values()) / len(self.docs)

    def idf(self, term):
        df = len(self.postings.get(term, {}))
        return log1p((len(self.docs) - df + 0.5) / (df + 0.5))

    def contributions(self, query, key):
        norm = self.k1 * (1 - self.b + self.b * self.lengths[key] / self.avg_length)
        scores = {}
        for term in dict.fromkeys(tokenize(query, self.stop)):
            tf = self.postings.get(term, {}).get(key, 0)
            if tf:
                scores[term] = self.idf(term) * tf * (self.k1 + 1) / (tf + norm)
        return scores

    def search(self, query, top_k=5, exclude=()):
        if top_k < 1:
            raise ValueError("top_k must be positive")
        candidates = set()
        for term in tokenize(query, self.stop):
            candidates.update(self.postings.get(term, {}))
        scored = [(key, sum(self.contributions(query, key).values()))
                  for key in candidates.difference(exclude)]
        ranked = sorted(scored, key=lambda pair: (-pair[1], pair[0]))
        return [Hit(key, self.docs[key].title, score, rank)
                for rank, (key, score) in enumerate(ranked[:top_k], 1)]

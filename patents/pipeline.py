"""Search one corpus and reproduce completed pilot rankings for the dashboard."""

from functools import cached_property
import json
from pathlib import Path

from patents.evaluation import aggregate, evaluate
from patents.hybrid import HybridIndex
from patents.judgments import corpus_hash, grades
from patents.retrieval import BM25, Hit, load_documents
from patents.semantic import DenseIndex, MiniLM


class SearchPipeline:
    methods = ("bm25", "dense", "hybrid")

    def __init__(self, documents, cache_dir: Path, *, encoder=None, depth=20, k=60):
        self.lexical = BM25(documents)
        self.documents = list(self.lexical.docs.values())
        self.cache_dir = cache_dir
        self.encoder = encoder
        self.depth, self.k = depth, k
        self.corpus_hash = corpus_hash(self.documents)

    @classmethod
    def from_snapshot(cls, snapshot: Path, cache_dir: Path):
        return cls(load_documents(snapshot), cache_dir)

    @cached_property
    def dense(self):
        return DenseIndex(self.documents, self.encoder or MiniLM(), self.cache_dir)

    def search(self, query: str, method="bm25", top_k=5, exclude=()) -> list[Hit]:
        if method not in self.methods:
            raise ValueError(f"Choose one of {self.methods}")
        if type(top_k) is not int or top_k < 1:
            raise ValueError("top_k must be a positive integer")
        if method == "hybrid" and top_k > self.depth:
            raise ValueError("Hybrid top_k exceeds candidate depth")
        if not query.strip():
            return []
        if method == "bm25":
            engine = self.lexical
        elif method == "dense":
            engine = self.dense
        else:
            engine = HybridIndex(self.lexical, self.dense, depth=self.depth, k=self.k)
        return engine.search(query, top_k, exclude)

    def pilot(self, session: Path, cutoff=5):
        """Reject mismatches before attaching saved judgments to current rankings."""
        plan = json.loads((session / "plan.json").read_text())
        if (plan["corpus_sha256"], plan["depth"], plan["k"]) != (
                self.corpus_hash, self.depth, self.k):
            raise ValueError("Review corpus or fusion parameters differ")
        if not (session / "review.sqlite").is_file():
            raise FileNotFoundError(session / "review.sqlite")
        saved = {key: value for key, value in grades(session).items()
                 if key[0] in ("Q01", "Q02", "Q03")}
        rows = evaluate(plan, saved, cutoff)
        if not rows:
            raise ValueError("No complete pilot queries")
        if plan["model"] != self.dense.encoder.identity:
            raise ValueError("Review model differs")
        per_query = {}
        for (qid, method), scores in rows.items():
            actual = self.search(plan["queries"][qid][0], method, cutoff)
            if [h.publication_id for h in actual] != plan["runs"][qid][method][:cutoff]:
                raise ValueError(f"Ranking changed for {qid} / {method}")
            per_query.setdefault(qid, {})[method] = scores
        return dict(session=session.name, corpus_sha256=self.corpus_hash,
                    model=plan["model"], cutoff=cutoff, threshold=2,
                    depth=self.depth, k=self.k, k1=self.lexical.k1, b=self.lexical.b,
                    judgments=sum(len(plan["pool"][q]) for q in per_query),
                    per_query=per_query, summary=aggregate(rows))

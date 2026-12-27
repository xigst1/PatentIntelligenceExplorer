import json
import math

import pytest

from patents.retrieval import BM25, DEMO, Document, load_documents, tokenize
from patents.snapshot import FIXTURE, build


def test_tokenization():
    assert tokenize("Ｔopic-based_Café 42!", {"based"}) == ["topic", "café", "42"]


def test_manual_score():
    index = BM25([Document("B", "a a", "b"), Document("A", "b", "")])
    expected = math.log(2) * 2 * 2.5 / (2 + 1.5 * (0.25 + 0.75 * 3 / 2))
    assert index.search("A a")[0].score == pytest.approx(expected)
    assert index.search("a", exclude={"B"}) == []
    assert index.search("missing") == index.search("") == []


def test_ties_and_parameters():
    docs = [Document(key, "same", "") for key in "BA"]
    assert BM25(docs).search("same", 1)[0].publication_id == "A"
    for args in [dict(k1=-1), dict(b=1.1)]:
        with pytest.raises(ValueError):
            BM25(DEMO, **args)
    with pytest.raises(ValueError):
        BM25(docs * 2)


def test_local_english_fields(tmp_path):
    raw = json.loads(FIXTURE.read_text())
    for row in raw:
        def entry(text):
            return {"language": "en", "text": text, "truncated": False}
        row["title_localized"] = [entry("Title")]
        row["abstract_localized"] = [entry("short"), entry("longer text"), entry("longer  text")]
    path = tmp_path / "sample.json"
    path.write_text(json.dumps(raw))
    docs = load_documents(build(tmp_path, path, bigquery=True))
    assert len(docs) == 2 and docs[0].abstract == "longer text"
    assert docs[0].review == ("multiple abstract variants",)
    raw[0]["abstract_localized"] = [dict(entry("partial"), truncated=True)]
    path.write_text(json.dumps(raw))
    with pytest.raises(ValueError, match="abstract"):
        load_documents(build(tmp_path, path, bigquery=True))

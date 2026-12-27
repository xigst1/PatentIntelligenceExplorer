import numpy as np
import pytest

from patents.judgments import make_pool, open_review, save_grade
from patents.pipeline import SearchPipeline
from patents.retrieval import DEMO


class Encoder:
    dimensions = 2
    identity = "fixture"

    def encode(self, texts):
        return np.ones((len(texts), 2)), np.ones(len(texts))


def test_search_contract(tmp_path):
    pipeline = SearchPipeline(DEMO, tmp_path, encoder=Encoder())
    assert pipeline.search("customer")
    assert pipeline.search(" ", "dense") == []
    assert not list(tmp_path.iterdir())
    for method in pipeline.methods:
        hits = pipeline.search("customer", method, 2, {"DEMO-1"})
        assert hits and all(h.method == method and h.publication_id != "DEMO-1" for h in hits)
    with pytest.raises(ValueError):
        pipeline.search("test", "unknown")


def test_pilot_guardrails(tmp_path):
    pipeline = SearchPipeline(DEMO, tmp_path, encoder=Encoder())
    plan = make_pool(pipeline.lexical, pipeline.dense, {"Q01": ("customer", "demo")})
    path = open_review(tmp_path, plan, DEMO, Encoder.identity)
    with pytest.raises(ValueError, match="No complete"):
        pipeline.pilot(path)
    for pub in plan["pool"]["Q01"]:
        save_grade(path, "Q01", pub, 2)
    report = pipeline.pilot(path)
    assert report["judgments"] == 4
    assert report["summary"]["dense"]["pooled_recall"] == 1
    with pytest.raises(ValueError, match="corpus"):
        SearchPipeline(DEMO[:-1], tmp_path).pilot(path)
    with pytest.raises(ValueError, match="fusion"):
        SearchPipeline(DEMO, tmp_path, k=10).pilot(path)

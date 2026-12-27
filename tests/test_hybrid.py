import pytest

from patents.hybrid import HybridIndex, fuse
from patents.retrieval import BM25, DEMO, Hit


def ranking(ids):
    return [Hit(key, key, 1000 / rank, rank) for rank, key in enumerate(ids, 1)]


def test_fusion_by_position():
    hits = fuse([ranking("AB"), ranking("CB")])
    assert [h.publication_id for h in hits] == ["B", "A", "C"]
    assert hits[0].score == pytest.approx(2 / 62)
    assert hits[1].score == pytest.approx(1 / 61)
    assert [h.rank for h in hits] == [1, 2, 3]
    assert all(h.method == "hybrid" for h in hits)
    assert fuse([[], []]) == []
    assert fuse([[], ranking("BA")], top_k=1, k=0)[0].score == 1


def test_invalid_rankings():
    with pytest.raises(ValueError):
        fuse([ranking("AA")])
    with pytest.raises(ValueError):
        fuse([], k=-1)


def test_exclusions_before_cutoff():
    index = BM25(DEMO)
    combined = HybridIndex(index, index, depth=1)
    excluded = index.search("customer")[0].publication_id
    hits = combined.search("customer", top_k=1, exclude=iter([excluded]))
    assert hits[0].publication_id != excluded
    assert hits[0].score == pytest.approx(2 / 61)
    with pytest.raises(ValueError):
        combined.search("customer", top_k=2)

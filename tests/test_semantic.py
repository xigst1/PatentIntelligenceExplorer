import numpy as np
import pytest

from patents.retrieval import Document
from patents.semantic import DenseIndex, normalize


class FakeEncoder:
    identity = "test-v1"
    dimensions = 2

    def encode(self, texts):
        vectors = [[3, 0] if "sensor" in t else [0, 2] for t in texts]
        return np.array(vectors), np.array([len(t) for t in texts])


def test_dense_ranking(tmp_path):
    docs = [Document("Z", "sensor", ""), Document("B", "topic", ""), Document("A", "topic", "")]
    index = DenseIndex(docs, FakeEncoder(), tmp_path)
    assert [(h.publication_id, h.score) for h in index.search("sensor")] == [
        ("Z", 1), ("A", 0), ("B", 0)]
    assert index.search("sensor", exclude={"Z"}, top_k=1)[0].publication_id == "A"
    assert index.search(" ") == []
    with pytest.raises(ValueError):
        index.search("test", top_k=0)


def test_cache_invalidation(tmp_path):
    docs = [Document("A", "topic", "")]
    model = FakeEncoder()
    assert not DenseIndex(docs, model, tmp_path).cached
    assert DenseIndex(docs, model, tmp_path).cached
    assert not DenseIndex([Document("A", "topic", "edited")], model, tmp_path).cached
    model.identity = "test-v2"
    assert not DenseIndex(docs, model, tmp_path).cached


def test_normalization():
    assert np.allclose(normalize(np.array([[3, 4]])), [[0.6, 0.8]])
    with pytest.raises(ValueError):
        normalize(np.zeros((1, 2)))

"""Combine ranked publication lists using reciprocal rank fusion."""

from math import isfinite

from patents.retrieval import Hit


def fuse(rankings, top_k=5, k=60):
    """Use one-based list positions. A missing document contributes zero."""
    if not isfinite(k) or k < 0 or top_k < 1:
        raise ValueError("Expected finite k >= 0 and top_k >= 1")
    scores, titles = {}, {}
    for hits in rankings:
        seen = set()
        for rank, hit in enumerate(hits, 1):
            key = hit.publication_id
            if key in seen:
                raise ValueError(f"Duplicate within a ranking: {key}")
            seen.add(key)
            titles[key] = hit.title
            scores[key] = scores.get(key, 0.0) + 1 / (k + rank)
    ordered = sorted(scores, key=lambda key: (-scores[key], key))
    return [Hit(key, titles[key], scores[key], rank, "hybrid")
            for rank, key in enumerate(ordered[:top_k], 1)]


class HybridIndex:
    def __init__(self, lexical, dense, *, k=60, depth=20):
        if not isinstance(depth, int) or depth < 1 or not isfinite(k) or k < 0:
            raise ValueError("Expected positive integer depth and finite k >= 0")
        self.lexical, self.dense = lexical, dense
        self.k, self.depth = k, depth

    def search(self, query, top_k=5, exclude=()):
        if not 1 <= top_k <= self.depth:
            raise ValueError("Choose top_k between 1 and candidate depth")
        excluded = set(exclude)
        rankings = [engine.search(query, top_k=self.depth, exclude=excluded)
                    for engine in (self.lexical, self.dense)]
        return fuse(rankings, top_k, self.k)

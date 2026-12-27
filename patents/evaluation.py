"""Evaluate fixed runs on completely judged query pools."""

from math import log2
from statistics import mean


def dcg(values):
    return sum((2**grade - 1) / log2(rank + 1)
               for rank, grade in enumerate(values, 1))


def metrics(ranking, labels, k=5, threshold=2):
    if k < 1 or threshold not in (1, 2, 3):
        raise ValueError("Expected positive cutoff and a threshold from 1 to 3")
    top = ranking[:k]
    if len(set(top)) != len(top) or not set(top) <= labels.keys():
        raise ValueError("Expected unique, judged results")
    if any(type(g) is not int or not 0 <= g <= 3 for g in labels.values()):
        raise ValueError("Expected integer grades 0–3")
    values = [labels[key] for key in top]
    hits = [i for i, grade in enumerate(values, 1) if grade >= threshold]
    relevant = sum(g >= threshold for g in labels.values())
    ideal = dcg(sorted(labels.values(), reverse=True)[:k])
    gain = dcg(values)
    return dict(precision=len(hits)/k, pooled_recall=len(hits)/relevant if relevant else None,
                hit=int(bool(hits)), rr=1/hits[0] if hits else 0, dcg=gain,
                ndcg=gain/ideal if ideal else None)


def evaluate(plan, saved, k=5, threshold=2):
    if not 1 <= k <= plan["cutoff"]:
        raise ValueError("Cutoff outside the judged pool depth")
    rows = {}
    for qid, pool in plan["pool"].items():
        if not pool or any((qid, pub) not in saved for pub in pool):
            continue
        labels = {pub: saved[qid, pub][0] for pub in pool}
        for method, ranking in plan["runs"][qid].items():
            rows[qid, method] = metrics(ranking, labels, k, threshold)
    return rows


def aggregate(rows):
    """Equal weight per query, skipping only undefined metric values."""
    result = {}
    for method in sorted({m for _, m in rows}):
        group = [row for (_, m), row in rows.items() if m == method]
        result[method] = {}
        for key in group[0]:
            values = [row[key] for row in group if row[key] is not None]
            result[method][key] = mean(values) if values else None
    return result

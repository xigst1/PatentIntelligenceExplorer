from math import log2

import pytest

from patents.evaluation import aggregate, evaluate, metrics


def test_metrics():
    result = metrics("AB", dict(A=1, B=2, C=3), k=3)
    assert result["precision"] == 1/3
    assert result["pooled_recall"] == result["rr"] == 0.5
    assert result["hit"] == 1
    assert result["ndcg"] == pytest.approx((1+3/log2(3))/(7+3/log2(3)+0.5))


def test_zero_and_invalid():
    zero = metrics(["A"], {"A": 0})
    assert zero["pooled_recall"] is zero["ndcg"] is None
    assert zero["rr"] == zero["hit"] == 0
    for ranking in ["AA", "AB"]:
        with pytest.raises(ValueError):
            metrics(ranking, {"A": 2})


def test_only_complete_pools():
    plan = dict(cutoff=1, pool={"q":["A"], "r":["A","B"]},
                runs={"q":{"m":["A"]}, "r":{"m":["B"]}})
    saved = {("q","A"):(3,""), ("r","B"):(0,"")}
    assert list(evaluate(plan, saved, 1)) == [("q","m")]
    saved["r","A"] = (0,"")
    summary = aggregate(evaluate(plan, saved, 1))["m"]
    assert summary["rr"] == 0.5 and summary["ndcg"] == 1
    with pytest.raises(ValueError):
        evaluate(plan, saved, 2)

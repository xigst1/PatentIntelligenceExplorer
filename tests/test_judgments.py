import pytest

from patents.judgments import grades, make_pool, open_review, save_grade
from patents.retrieval import BM25, DEMO


def test_pool_and_resume(tmp_path):
    engine = BM25(DEMO)
    queries = {"Q": ("customer", "Find customer topics")}
    plan = make_pool(engine, engine, queries, cutoff=2)
    assert plan == make_pool(engine, engine, queries, cutoff=2)
    a, b = plan["pool"]["Q"]
    assert a != b
    path = open_review(tmp_path, plan, DEMO, "fake")
    assert not grades(path)
    save_grade(path, "Q", a, 0)
    assert grades(open_review(tmp_path, plan, DEMO, "fake")) == {("Q", a): (0, "")}
    save_grade(path, "Q", a, 3, " revised ")
    assert grades(path) == {("Q", a): (3, "revised")}
    assert not grades(open_review(tmp_path, plan, DEMO, "new-model"))
    with pytest.raises(ValueError):
        save_grade(path, "Q", "unknown", 2)


@pytest.mark.parametrize("grade", [None, -1, 4, True, 1.5])
def test_invalid_grade(grade, tmp_path):
    with pytest.raises(ValueError):
        save_grade(tmp_path, "Q", "A", grade)

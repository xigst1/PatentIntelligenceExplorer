import duckdb
import pytest

from patents.dependencies import analyze, references


@pytest.mark.parametrize("phrase", ["claims 1 through 3", "claims 1–3", "claims 1 to 3",
                                    "claims 1, 2, or 3", "claim 1 and claims 2 and 3"])
def test_multiple(phrase):
    refs = references(4, phrase, dict.fromkeys(range(1, 5), False))
    assert [r.target for r in refs] == [1, 2, 3]
    assert all(r.warning is None for r in refs)


def test_review():
    status = {1: True, 3: False, 4: False}
    assert not references(1, "claim 2", status)
    refs = references(3, "claims 1-4; claim 8; preceding claims; claims 4-1", status)
    assert [r.warning for r in refs] == [
        "Canceled target", "Missing target", "Self or forward reference",
        "Self or forward reference", "Missing target", "Unresolved wording", "Review range",
    ]


def test_local_graph():
    with duckdb.connect() as db:
        db.sql("""CREATE TABLE claims AS SELECT * FROM (VALUES
            ('A', 1, false, 'A sensor'), ('A', 2, false, 'claim 1 or claim 1'),
            ('B', 2, false, 'claim 1')) t(publication_id,claim_number,canceled,body)""")
        for _ in range(2):
            analyze(db)
            assert db.sql("FROM claim_dependencies").fetchall() == [('A', 2, 1)]
            assert db.sql("SELECT count(*) FROM claim_references").fetchone() == (3,)

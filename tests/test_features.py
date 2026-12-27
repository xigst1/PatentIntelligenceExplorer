import duckdb

from patents.features import build_features, measures


def test_counts():
    text = "A computer-implemented device;\nuser’s input; 42."
    assert measures(text) == (6, len(text), 2)
    assert measures("") == (0, 0, 0)


def test_depth_and_uncertainty():
    with duckdb.connect() as db:
        db.sql("""CREATE TABLE claims AS SELECT * FROM (VALUES
            ('A', 1, false, 'A device'), ('A', 2, false, 'claim 1'),
            ('A', 3, false, 'claims 1 or 2'), ('A', 4, true, '(canceled)'),
            ('A', 5, false, 'claims 3 and 4'), ('A', 6, false, 'claim 5'),
            ('B', 1, false, 'Another device'), ('B', 2, false, 'claim 2')
        ) t(publication_id, claim_number, canceled, body)""")
        for _ in range(2):
            build_features(db)
            assert db.sql("""
                SELECT claim_type, direct_references, dependency_depth
                FROM claim_features ORDER BY publication_id, claim_number
            """).fetchall() == [
                ("likely independent", 0, 0), ("likely dependent", 1, 1),
                ("likely dependent", 2, 2), ("unknown", 1, None),
                ("likely dependent", 1, None), ("likely independent", 0, 0),
                ("unknown", 0, None),
            ]

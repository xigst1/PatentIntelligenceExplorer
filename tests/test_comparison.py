import duckdb

from patents.comparison import compare, highlight


def test_highlight():
    left, right = highlight("A <tag> & red.", "A <tag> & blue.")
    assert "&lt;tag&gt; &amp;" in left and "red</del>" in left
    assert "blue</ins>" in right
    assert highlight("A.", "A.")[0] == "A."
    assert "new</ins>" in highlight("", "new")[1]


def test_pairing_and_missing_positions():
    with duckdb.connect() as db:
        db.sql("""CREATE TABLE publications AS SELECT * FROM (VALUES
            ('X','US-1-A1',1), ('X','US-2-B2',2), ('Y','US-3-B2',3),
            ('Z','US-4-A1',1), ('Z','US-5-B2',2)
        ) t(application_id,publication_id,publication_date)""")
        db.sql("""CREATE TABLE claims AS SELECT * FROM (VALUES
            ('US-1-A1',1,false,'a  b'), ('US-2-B2',1,false,'a b'),
            ('US-1-A1',2,false,'a'), ('US-2-B2',2,false,'a b'),
            ('US-1-A1',3,true,'(canceled)'), ('US-2-B2',3,false,'c'),
            ('US-1-A1',4,false,'d'), ('US-2-B2',5,false,'e'),
            ('US-4-A1',1,false,'only one section')
        ) t(publication_id,claim_number,canceled,body)""")
        compare(db)
        assert db.sql("""SELECT status, char_delta, word_delta FROM claim_differences
                         ORDER BY claim_number""").fetchall() == [
            ("unchanged",0,0), ("changed",2,1), ("canceled position",None,None),
            ("application only",None,None), ("grant only",None,None)]

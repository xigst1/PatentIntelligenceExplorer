import json
from datetime import date

import duckdb
import pytest

from patents.snapshot import FIXTURE, build


def test_normalization(tmp_path):
    path = build(tmp_path)
    manifest = json.loads((path / "manifest.json").read_text())
    assert manifest["synthetic"] is True
    assert manifest["rows"] == {
        "publications": 2, "publication_cpc": 2, "claims_localized": 1,
        "citations": 2, "literature": 1, "date_anomalies": 0,
    }
    with duckdb.connect() as db:
        def rows(name):
            return db.read_parquet(str(path / f"{name}.parquet")).fetchall()

        assert rows("publications") == [
            ("DEMO-A1", "DEMO-APP", date(2025, 2, 20), None),
            ("DEMO-B2", "DEMO-APP", date(2026, 3, 24), date(2026, 3, 24)),
        ]
        assert rows("claims_localized")[0][-1] is False
        assert rows("literature") == [("DEMO-B2", "Fictional reference", "APP")]
        assert rows("citations") == [
            ("DEMO-A1", "DEMO-EXTERNAL", "SEA"),
            ("DEMO-B2", "DEMO-EXTERNAL", "SEA"),
        ]


@pytest.mark.parametrize("bad_id", ["DEMO-A1", "", None])
def test_invalid_ids_leave_no_snapshot(tmp_path, bad_id):
    data = json.loads(FIXTURE.read_text())
    data[1]["publication_number"] = bad_id
    source = tmp_path / "invalid.json"
    source.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="publication IDs"):
        build(tmp_path / "out", source)
    assert not list((tmp_path / "out").iterdir())


def test_bad_dates_are_reported_without_dropping_publications(tmp_path):
    data = json.loads(FIXTURE.read_text())
    data[0].update(publication_date="20260230", grant_date="202631")
    data[1].update(publication_date="20240229", grant_date=None)
    source = tmp_path / "dates.json"
    source.write_text(json.dumps(data))
    path = build(tmp_path / "out", source)
    assert json.loads((path / "manifest.json").read_text())["rows"]["date_anomalies"] == 2
    with duckdb.connect() as db:
        assert db.read_parquet(str(path / "publications.parquet")).fetchall() == [
            ("DEMO-A1", "DEMO-APP", None, None),
            ("DEMO-B2", "DEMO-APP", date(2024, 2, 29), None),
        ]
        assert db.read_parquet(str(path / "date_anomalies.parquet")).fetchall() == [
            ("DEMO-A1", "grant_date", "202631"),
            ("DEMO-A1", "publication_date", "20260230"),
        ]


def test_export_with_localized_text(tmp_path):
    data = json.loads(FIXTURE.read_text())
    data[0]["title_localized"] = [{"language": "en", "text": "Synthetic title"}]
    data[1]["abstract_localized"] = [{"language": "en", "text": "Synthetic abstract"}]
    source = tmp_path / "mock-export.json"
    source.write_text(json.dumps(data))
    path = build(tmp_path / "out", source, bigquery=True)
    manifest = json.loads((path / "manifest.json").read_text())
    assert manifest["synthetic"] is False
    assert manifest["rows"]["publications"] == 2
    with duckdb.connect() as db:
        for field in ("title", "abstract"):
            table = db.read_parquet(str(path / f"{field}_localized.parquet"))
            assert table.project("raw_text").fetchall() == [(f"Synthetic {field}",)]

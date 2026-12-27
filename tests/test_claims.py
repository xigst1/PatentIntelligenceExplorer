import json

import duckdb
import pytest

from patents.claims import build, segment
from patents.snapshot import build as make_snapshot


def test_multiline_claims_and_offsets():
    text = "Claims:\n  1 . A device with\n  1.5 units.\n 2. The device of claim 1."
    first, second = segment(text)
    assert first.body == "A device with\n  1.5 units."
    assert text[second.start:second.end] == "2. The device of claim 1."
    assert not second.canceled


def test_canceled_ranges_and_singletons():
    claims = segment("1 - 2 . (canceled)\n3. Example\n4 .- 6 . (cancelled)\n7. (canceled)")
    assert [c.number for c in claims if c.canceled] == [1, 2, 4, 5, 6, 7]
    assert claims[0].start == claims[1].start
    assert claims[2].body == "Example"


@pytest.mark.parametrize("text", [
    "No numbers", "1. A\n3. Gap", "1. A\n1. Duplicate", "1-3. Unclear", "1. ",
])
def test_ambiguous_sections(text):
    with pytest.raises(ValueError):
        segment(text)


def test_local_pipeline(tmp_path):
    snapshot = make_snapshot(tmp_path / "snapshots")
    output = build(snapshot, tmp_path / "analysis")
    assert json.loads((output / "manifest.json").read_text())["parsed"] == 1
    with duckdb.connect() as db:
        assert db.read_parquet(str(output / "warnings.parquet")).fetchall() == [
            ("DEMO-B2", "Missing English text")
        ]
    with pytest.raises(FileExistsError):
        build(snapshot, output)

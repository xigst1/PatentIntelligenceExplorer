import json

import duckdb
import pytest

from patents import analytics, snapshot
from patents.citations import build_graph, distances, shared_references


def test_traversal():
    graph = build_graph("ABCD", [("A", "B", "SEA"), ("B", "C", "APP"), ("D", "B", "APP")])
    assert distances(graph, "A") == {"A": 0, "B": 1, "C": 2}
    assert distances(graph, "C", forward=True, hops=1) == {"C": 0, "B": 1}
    assert shared_references(graph, "A", "D") == (1, 1)
    assert shared_references(graph, "C", "C") == (0, None)


def test_snapshot_to_analytics(tmp_path):
    source = snapshot.build(tmp_path / "input")
    out = analytics.build(source, tmp_path / "output")
    counts = json.loads((out / "manifest.json").read_text())["rows"]
    assert counts == dict(claims=1, warnings=1, claim_references=0, claim_dependencies=0,
                          claim_features=1, claim_differences=0, citation_edges=2, citation_metrics=2)
    with duckdb.connect() as db:
        for name, count in counts.items():
            assert db.read_parquet(str(out / f"{name}.parquet")).count("*").fetchone()[0] == count
    with pytest.raises(FileExistsError):
        analytics.build(source, out)

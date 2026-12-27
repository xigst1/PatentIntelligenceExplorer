import pytest

from patents.citations import build_graph, load_graph, local_graph
from patents.snapshot import build


def test_direction_and_provenance():
    graph = build_graph(["A", "B", "C"], [
        ("A", "B", "SEA"), ("A", "B", "APP"), ("A", "B", "SEA"),
        ("B", "D", "PRS,SEA"), ("A", "", "APP"), ("B", "E", None),
    ])
    assert set(graph.predecessors("B")) == {"A"}
    assert set(graph.successors("B")) == {"D", "E"}
    assert graph["A"]["B"]["categories"] == ("APP", "SEA")
    assert graph["B"]["D"]["categories"] == ("PRS", "SEA")
    assert graph["B"]["E"]["categories"] == ("unknown",)
    local = local_graph(graph)
    assert set(local) == {"A", "B", "C"}
    assert set(local.edges) == {("A", "B")}


def test_external_source_rejected():
    with pytest.raises(ValueError):
        build_graph(["A"], [("B", "A", "SEA")])


def test_fixture_graph(tmp_path):
    graph = load_graph(build(tmp_path))
    assert graph.number_of_nodes() == 3
    assert graph.in_degree("DEMO-EXTERNAL") == 2
    assert local_graph(graph).number_of_edges() == 0

"""Small synthetic publication graph for M4.5."""

from dashboard.citations import neighborhood, diagram
from patents.citations import build_graph


def test_forward_preserves_arrow_direction_and_filters_before_traversal():
    g = build_graph(["A", "B", "C"], [("B", "A", "SEA"), ("C", "B", "APP")])
    view, depth = neighborhood(g, "A", True, 2, [], False)
    assert depth == {"A": 0, "B": 1, "C": 2}
    assert set(view.edges) == {("B", "A"), ("C", "B")}
    filtered, depths = neighborhood(g, "A", True, 2, ["APP"], False)
    assert not filtered.size() and depths == {"A": 0}


def test_large_view_includes_inspected_path_and_keeps_external_table():
    g = build_graph(["A", "Z"], [("A", "Z", "APP,SEA"), ("Z", "outside", "APP")]
                    + [("A", str(i), "SEA") for i in range(30)])
    view, depth = neighborhood(g, "A", False, 2, [], False)
    fig = diagram(view, depth, {}, False, "outside")
    assert len(fig.data[0].text) == 17
    assert {"A", "Z", "outside"} <= set(fig.data[0].text)
    assert view.size() == 32
    local, _ = neighborhood(g, "A", False, 2, ["SEA"], True)
    assert list(local.edges) == [("A", "Z")]


def test_both_preserves_arrows_and_external_metadata():
    from dashboard.citations import both_directions, force_payload

    graph = build_graph(["A", "B", "C"], [("B", "A", "SEA"), ("A", "X", "APP"),
                                            ("C", "B", "SEA"), ("B", "Y", "APP")])
    view, depth = both_directions(graph, "A", 2, [], False)
    assert depth == {"A": 0, "X": 1, "B": 1, "C": 2}
    payload = force_payload(view, {"A": "A", "B": "B", "C": "C"}, "A", "X")
    assert {(e["source"], e["target"]) for e in payload["links"]} == {
        ("B", "A"), ("C", "B"), ("A", "X")}
    assert next(n for n in payload["nodes"] if n["id"] == "X")["local"] is False

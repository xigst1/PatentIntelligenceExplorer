"""Synthetic claim graphs for review classification."""

from patents.impact import claim_impact


def version(links, unknown=(), canceled=()):
    rows = [dict(claim_number=n, canceled=n in canceled,
                 dependency_depth=None if n in unknown or n in canceled else 0)
            for n in range(1, 6)]
    edges = [dict(source_number=a, target_number=b) for a, b in links]
    return rows, edges


def test_review_categories_and_transitive_paths():
    statuses = {1: "changed", 2: "unchanged", 3: "unchanged", 4: "unchanged",
                5: "canceled position"}
    graph = version([(2, 1), (3, 2)], canceled=[5])
    rows = claim_impact(statuses, [graph, graph])
    assert [r["Review"] for r in rows] == [
        "Text changed", "Changed upstream", "Changed upstream", "No change detected", "Unresolved"]
    assert rows[2]["Grant path"] == "3 → 2 → 1"


def test_separate_versions_and_unknown_ancestor():
    statuses = {1: "changed", 2: "unchanged", 3: "unchanged", 4: "unchanged", 5: "unchanged"}
    rows = claim_impact(statuses, [version([(3, 2), (5, 4)], unknown=[4]), version([(2, 1)])])
    assert rows[1]["Grant path"] == "2 → 1"
    assert not rows[1]["Application path"]
    assert rows[2]["Review"] == "No change detected"
    assert rows[4]["Review"] == "Unresolved"

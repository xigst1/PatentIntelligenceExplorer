"""Trace explicit M2 claim dependencies separately in each publication."""

import networkx as nx

CATEGORIES = ("Text changed", "Changed upstream", "No change detected", "Unresolved")


def claim_impact(statuses, versions):
    """Return one review row per original position and shortest paths to changed claims."""
    graphs = []
    for rows, edges in versions:
        graph = nx.DiGraph()
        graph.add_nodes_from(r["claim_number"] for r in rows if not r["canceled"])
        graph.add_edges_from((e["source_number"], e["target_number"]) for e in edges)
        unknown = {r["claim_number"] for r in rows if r["dependency_depth"] is None}
        graphs.append((graph, unknown))

    result = []
    for n, status in sorted(statuses.items()):
        reasons = set()
        paths = []
        for graph, unknown in graphs:
            reachable = nx.single_source_shortest_path(graph, n) if n in graph else {}
            if not reachable:
                reasons.add("Missing or canceled position")
            evidence = []
            for target, path in sorted(reachable.items()):
                if target in unknown:
                    reasons.add(f"Unknown depth at {target}")
                if statuses.get(target) not in ("changed", "unchanged"):
                    reasons.add(f"Unpaired or canceled claim {target}")
                if target != n and statuses.get(target) == "changed":
                    evidence.append(" → ".join(map(str, path)))
            paths.append(" · ".join(evidence))
        if status == "changed":
            category = CATEGORIES[0]
        elif reasons:
            category = CATEGORIES[3]
        elif any(paths):
            category = CATEGORIES[1]
        else:
            category = CATEGORIES[2]
        result.append({"Claim": n, "Review": category, "Text": status,
                       "Application path": paths[0], "Grant path": paths[1],
                       "Notes": " · ".join(sorted(reasons))})
    return result

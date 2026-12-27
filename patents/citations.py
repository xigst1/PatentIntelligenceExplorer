"""Publication-level citation networks from normalized M1 tables."""

from collections import defaultdict
from pathlib import Path

import duckdb
import networkx as nx


def build_graph(publications, citations):
    """Keep isolates and annotate external targets without inventing metadata."""
    graph = nx.DiGraph()
    graph.add_nodes_from(publications, local=True)
    categories = defaultdict(set)
    for source, target, raw in citations:
        if not graph.has_node(source) or not graph.nodes[source]["local"]:
            raise ValueError(f"Unknown citing publication: {source}")
        if not target or not target.strip():
            continue
        codes = {s.strip() for s in (raw or "").split(",") if s.strip()}
        categories[source, target].update(codes or {"unknown"})
    for (source, target), codes in sorted(categories.items()):
        if target not in graph:
            graph.add_node(target, local=False)
        graph.add_edge(source, target, categories=tuple(sorted(codes)))
    return graph


def load_graph(snapshot: Path):
    with duckdb.connect() as db:
        pubs = db.read_parquet(str(snapshot / "publications.parquet"))
        refs = db.read_parquet(str(snapshot / "citations.parquet"))
        return build_graph(
            [p for p, in pubs.project("publication_id").order("publication_id").fetchall()],
            refs.project("citing_id, cited_id, category").fetchall(),
        )


def local_graph(graph):
    """Induced subgraph including local publications without internal edges."""
    return graph.subgraph([n for n, data in graph.nodes(data=True) if data["local"]])


def distances(graph, seed, *, forward=False, hops=2):
    """Shortest distances to cited documents, or to citing documents in reverse."""
    if hops < 0:
        raise ValueError("hops must be nonnegative")
    view = graph.reverse(copy=False) if forward else graph
    return dict(nx.single_source_shortest_path_length(view, seed, cutoff=hops))


def shared_references(graph, first, second):
    """Return intersection size and Jaccard overlap. Empty union is undefined."""
    a, b = set(graph.successors(first)), set(graph.successors(second))
    shared = len(a & b)
    return shared, shared / len(a | b) if a or b else None

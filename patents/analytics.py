"""Build immutable M2 tables from one M1 snapshot without network access."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import duckdb

from patents import citations, claims, comparison, features

SEED_LINKS = {
    "US-2025061465-A1": "https://patents.google.com/patent/US20250061465A1/en#claims",
    "US-12586080-B2": "https://patents.google.com/patent/US12586080B2/en#claims",
}


def build(snapshot: Path, target: Path):
    if target.exists():
        raise FileExistsError(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    graph = citations.load_graph(snapshot)
    local = citations.local_graph(graph)
    counts = {}
    with TemporaryDirectory(dir=target.parent) as work, duckdb.connect() as db:
        parsed = claims.build(snapshot, Path(work) / "parsed")
        stage = Path(work) / "tables"
        stage.mkdir()
        for name, path in [("claims", parsed), ("warnings", parsed), ("publications", snapshot)]:
            db.read_parquet(str(path / f"{name}.parquet")).create(name)
        db.sql("CREATE TABLE links(publication_id VARCHAR, source_url VARCHAR)")
        db.executemany("INSERT INTO links VALUES (?, ?)", list(SEED_LINKS.items()))
        db.sql("""CREATE VIEW linked_claims AS SELECT claims.*, source_url
                  FROM claims LEFT JOIN links USING(publication_id)""")
        features.build_features(db)
        comparison.compare(db)
        db.sql("""CREATE TABLE citation_edges(citing_id VARCHAR, cited_id VARCHAR,
                  categories VARCHAR[], target_local BOOLEAN)""")
        db.sql("""CREATE TABLE citation_metrics(publication_id VARCHAR,
                  incoming INTEGER, outgoing INTEGER, local_outgoing INTEGER)""")
        if graph.size():
            db.executemany("INSERT INTO citation_edges VALUES (?,?,?,?)", [
                (u, v, list(attrs["categories"]), v in local)
                for u, v, attrs in graph.edges(data=True)
            ])
        if len(local):
            db.executemany("INSERT INTO citation_metrics VALUES (?,?,?,?)", [
                (pub, graph.in_degree(pub), graph.out_degree(pub), local.out_degree(pub))
                for pub in local
            ])
        for name in ("linked_claims", "warnings", "claim_references", "claim_dependencies",
                     "claim_features", "claim_differences", "citation_edges", "citation_metrics"):
            table = db.table(name)
            filename = "claims" if name == "linked_claims" else name
            counts[filename] = table.count("*").fetchone()[0]
            table.order("ALL").write_parquet(str(stage / f"{filename}.parquet"))
        manifest = dict(snapshot=snapshot.name, rows=counts,
                        source_sha256=json.loads((snapshot / "manifest.json").read_text())["source_sha256"])
        (stage / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        stage.rename(target)
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    source = parser.parse_args().snapshot
    result = build(source, Path("data/analytics") / source.name / "m2-v1")
    print((result / "manifest.json").read_text())

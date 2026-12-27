"""Structural descriptions of uncanceled claim bodies. No legal interpretation."""

import re
from collections import defaultdict

from patents.dependencies import analyze

WORD = re.compile(r"[^\W_]+(?:[-'’][^\W_]+)*")


def measures(body: str) -> tuple[int, int, int]:
    """Count word tokens, Unicode characters and literal semicolons."""
    return len(WORD.findall(body)), len(body), body.count(";")


def build_features(db):
    """Compute longest paths in ascending claim order, separately per publication."""
    analyze(db)
    flagged = set(db.sql("""
        SELECT publication_id, source_number FROM claim_references
        WHERE warning IS NOT NULL
    """).fetchall())
    parents = defaultdict(list)
    for pub, number, target in db.sql("FROM claim_dependencies").fetchall():
        parents[pub, number].append(target)

    depths = {}
    rows = []
    for pub, number, body in db.sql("""
        SELECT publication_id, claim_number, body FROM claims
        WHERE NOT canceled ORDER BY publication_id, claim_number
    """).fetchall():
        key = pub, number
        targets = parents[key]
        upstream = [depths[pub, target] for target in targets]
        if key in flagged:
            kind, depth = "unknown", None
        elif not targets:
            kind, depth = "likely independent", 0
        else:
            kind = "likely dependent"
            depth = None if None in upstream else 1 + max(upstream)
        depths[key] = depth
        rows.append((pub, number, *measures(body), kind, len(targets), depth))

    db.execute("""CREATE OR REPLACE TEMP TABLE claim_features (
        publication_id VARCHAR, claim_number INTEGER, word_count INTEGER,
        character_count INTEGER, semicolon_count INTEGER, claim_type VARCHAR,
        direct_references INTEGER, dependency_depth INTEGER,
        PRIMARY KEY (publication_id, claim_number))""")
    if rows:
        db.executemany("INSERT INTO claim_features VALUES (?, ?, ?, ?, ?, ?, ?, ?)", rows)

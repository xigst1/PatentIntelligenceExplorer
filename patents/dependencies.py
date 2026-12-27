"""Heuristic, publication-local references from numbered English claims."""

import re
from dataclasses import dataclass

NUMBER = r"\d{1,5}\b(?!\.\d)"
ITEM = rf"{NUMBER}(?:\s*(?:[-–—]|through|to)\s*{NUMBER})?"
SEP = r"(?:\s*,\s*(?:(?:and|or)\s+)?|\s+(?:and|or)\s+)"
MENTION = re.compile(rf"\bclaims?\b(?:\s+({ITEM}(?:{SEP}{ITEM})*))?", re.I)
ITEMS = re.compile(ITEM, re.I)


@dataclass(frozen=True)
class Reference:
    source: int
    target: int | None
    evidence: str
    warning: str | None


def references(number: int, body: str, status: dict[int, bool]) -> list[Reference]:
    """Map claim numbers to cancellation flags in status. Keep evidence per mention."""
    if status[number]:
        return []
    result = []
    for mention in MENTION.finditer(body):
        evidence = mention.group()
        if not mention[1]:
            result.append(Reference(number, None, evidence, "Unresolved wording"))
            continue
        for item in ITEMS.findall(mention[1]):
            bounds = list(map(int, re.findall(r"\d+", item)))
            first, last = bounds[0], bounds[-1]
            if last < first or last - first > 999:
                result.append(Reference(number, None, evidence, "Review range"))
                continue
            for target in range(first, last + 1):
                warning = None
                if target not in status:
                    warning = "Missing target"
                elif target >= number:
                    warning = "Self or forward reference"
                elif status[target]:
                    warning = "Canceled target"
                result.append(Reference(number, target, evidence, warning))
    return result


def analyze(db):
    """Refresh evidence and unique edges in a DuckDB session containing claims."""
    db.execute("""CREATE OR REPLACE TEMP TABLE claim_references (
        publication_id VARCHAR, source_number INTEGER, target_number INTEGER,
        evidence VARCHAR, warning VARCHAR)""")
    groups = {}
    for pub, n, canceled, text in db.sql("""
        SELECT publication_id, claim_number, canceled, body FROM claims
        ORDER BY publication_id, claim_number
    """).fetchall():
        groups.setdefault(pub, {})[n] = (canceled, text)
    rows = []
    for pub, claims in groups.items():
        status = {n: canceled for n, (canceled, _) in claims.items()}
        for n, (_, text) in claims.items():
            for ref in references(n, text, status):
                rows.append((pub, n, ref.target, ref.evidence, ref.warning))
    if rows:
        db.executemany("INSERT INTO claim_references VALUES (?, ?, ?, ?, ?)", rows)
    db.execute("""CREATE OR REPLACE TEMP VIEW claim_dependencies AS
        SELECT DISTINCT publication_id, source_number, target_number
        FROM claim_references WHERE warning IS NULL""")

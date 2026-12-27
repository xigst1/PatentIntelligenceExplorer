"""Segment English claim sections locally. Offsets are Python string indices."""

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

import duckdb

HEADING = re.compile(
    r"(?m)^[ \t]*(\d{1,5})[ \t]*(?:\.?[ \t]*[-–—][ \t]*(\d{1,5})[ \t]*)?"
    r"[.)](?=\s|$)"
)
CANCELED = re.compile(r"\(\s*cancell?ed\s*\)\.?", re.I)


@dataclass(frozen=True)
class Claim:
    number: int
    canceled: bool
    start: int
    end: int
    body: str


def segment(text: str) -> list[Claim]:
    """Reject ambiguous sections as a unit to avoid publishing partial results."""
    matches = list(HEADING.finditer(text))
    if not matches:
        raise ValueError("No numbered headings")
    claims = []
    for i, match in enumerate(matches):
        start = match.start(1)
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = text[match.end():end].strip()
        first = int(match[1])
        last = int(match[2] or match[1])
        canceled = bool(CANCELED.fullmatch(body))
        if first != len(claims) + 1 or last < first:
            raise ValueError(f"Expected {len(claims)+1}, found {first} through {last}")
        if not body or (match[2] and not canceled):
            raise ValueError(f"Empty claim or unsupported range at {first}")
        for number in range(first, last + 1):
            claims.append(Claim(number, canceled, start, end, body))
    return claims


def build(snapshot: Path, output: Path) -> Path:
    if output.exists():
        raise FileExistsError(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as tmp, duckdb.connect() as db:
        stage = Path(tmp)
        for name in ("publications", "claims_localized"):
            db.read_parquet(str(snapshot / f"{name}.parquet")).create_view(name)
        sections = db.sql("""
            SELECT publication_id, count(c.language), first(c.raw_text), first(c.truncated)
            FROM publications LEFT JOIN (SELECT * FROM claims_localized WHERE language = 'en') c
              USING (publication_id)
            GROUP BY publication_id ORDER BY publication_id
        """).fetchall()
        db.execute("""CREATE TABLE claims(publication_id VARCHAR, claim_number INTEGER,
            canceled BOOLEAN, start_offset INTEGER, end_offset INTEGER, body VARCHAR,
            PRIMARY KEY(publication_id, claim_number))""")
        db.execute("CREATE TABLE warnings(publication_id VARCHAR, reason VARCHAR)")
        rows, warnings = [], []
        for pub, count, text, truncated in sections:
            if count != 1 or not text or not text.strip():
                warnings.append((pub, "Multiple English sections" if count > 1 else "Missing English text"))
                continue
            if truncated is not False:
                warnings.append((pub, "Truncated or unknown completeness"))
                continue
            try:
                claims = segment(text)
            except ValueError as error:
                warnings.append((pub, str(error)))
                continue
            rows.extend((pub, c.number, c.canceled, c.start, c.end, c.body) for c in claims)
        if rows:
            db.executemany("INSERT INTO claims VALUES (?, ?, ?, ?, ?, ?)", rows)
        if warnings:
            db.executemany("INSERT INTO warnings VALUES (?, ?)", warnings)
        for table in ("claims", "warnings"):
            db.table(table).write_parquet(str(stage / f"{table}.parquet"))
        summary = dict(snapshot=snapshot.name, parser_version=1, publications=len(sections),
                       parsed=len(sections)-len(warnings), warnings=len(warnings),
                       numbered=len(rows), canceled=sum(row[2] for row in rows))
        (stage / "manifest.json").write_text(json.dumps(summary, indent=2) + "\n")
        stage.rename(output)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    args = parser.parse_args()
    result = build(args.snapshot, Path("data/analytics") / args.snapshot.name / "claims-v1")
    print(result)
    print((result / "manifest.json").read_text())

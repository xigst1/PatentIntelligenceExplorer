"""Build a local Parquet snapshot from synthetic or exported BigQuery records."""

import argparse
import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path
from tempfile import TemporaryDirectory

import duckdb

FIXTURE = Path(__file__).resolve().parents[1] / "data/fixtures/synthetic.json"
OUTPUT = FIXTURE.parents[1] / "snapshots"

TABLES = {
    "publications": """
        SELECT publication_number AS publication_id, application_number AS application_id,
               parse_date(publication_date) AS publication_date,
               parse_date(grant_date) AS grant_date
        FROM raw
    """,
    "date_anomalies": """
        SELECT publication_number AS publication_id, field_name, raw_value
        FROM raw
        UNPIVOT (raw_value FOR field_name IN (publication_date, grant_date))
        WHERE raw_value <> '0' AND parse_date(raw_value) IS NULL
    """,
    "publication_cpc": """
        SELECT DISTINCT publication_number AS publication_id, trim(c.code) AS code
        FROM raw CROSS JOIN unnest(cpc) AS u(c)
        WHERE nullif(trim(c.code), '') IS NOT NULL
    """,
    "claims_localized": """
        SELECT publication_number AS publication_id, c.language, c.text AS raw_text,
               c.truncated::BOOLEAN AS truncated
        FROM raw CROSS JOIN unnest(claims_localized) AS u(c)
    """,
    "citations": """
        SELECT DISTINCT publication_number AS citing_id, trim(c.publication_number) AS cited_id,
               c.category
        FROM raw CROSS JOIN unnest(citation) AS u(c)
        WHERE nullif(trim(c.publication_number), '') IS NOT NULL
    """,
    "literature": """
        SELECT DISTINCT publication_number AS publication_id,
               trim(c.npl_text, E' \\t\\r\\n') AS reference_text, c.category
        FROM raw CROSS JOIN unnest(citation) AS u(c)
        WHERE nullif(trim(c.npl_text, E' \\t\\r\\n'), '') IS NOT NULL
    """,
}


def build(output: Path = OUTPUT, source: Path = FIXTURE, *, bigquery=False) -> Path:
    """Create a fresh local snapshot, publishing it only after all tables succeed."""
    output.mkdir(parents=True, exist_ok=True)
    now = datetime.now(UTC)
    kind = "bigquery" if bigquery else "synthetic"
    target = output / now.strftime(f"{kind}-%Y%m%dT%H%M%S%fZ")
    counts = {}
    with TemporaryDirectory(dir=output) as tmp, duckdb.connect() as db:
        stage = Path(tmp)
        db.execute("""
            CREATE TEMP TABLE raw AS SELECT * FROM read_json(?, columns={
                publication_number: 'VARCHAR', application_number: 'VARCHAR',
                publication_date: 'VARCHAR', grant_date: 'VARCHAR',
                cpc: 'STRUCT(code VARCHAR)[]',
                title_localized: 'STRUCT(language VARCHAR, text VARCHAR, truncated BOOLEAN)[]',
                abstract_localized: 'STRUCT(language VARCHAR, text VARCHAR, truncated BOOLEAN)[]',
                claims_localized: 'STRUCT(language VARCHAR, text VARCHAR, truncated VARCHAR)[]',
                citation: 'STRUCT(publication_number VARCHAR, npl_text VARCHAR, category VARCHAR)[]'
            })
        """, [str(source)])
        if db.execute("""
            SELECT count(*) = 0 OR count(*) <> count(DISTINCT trim(publication_number))
                   OR countif(trim(publication_number) = '') > 0 FROM raw
        """).fetchone()[0]:
            raise ValueError("Expected nonempty, unique publication IDs")
        db.execute("""
            CREATE TEMP MACRO parse_date(value) AS
                CASE WHEN regexp_full_match(value, '[0-9]{8}')
                     THEN try_strptime(value, '%Y%m%d')::DATE END
        """)
        tables = TABLES.copy()
        if bigquery:
            for field in ("title_localized", "abstract_localized"):
                tables[field] = TABLES["claims_localized"].replace("claims_localized", field)
        for name, query in tables.items():
            path = stage / f"{name}.parquet"
            db.sql(query + " ORDER BY ALL").write_parquet(str(path))
            counts[name] = db.read_parquet(str(path)).count("*").fetchone()[0]
        manifest = {
            "source": source.name, "synthetic": not bigquery, "schema_version": 3 if bigquery else 2,
            "created_at": now.isoformat(), "rows": counts,
            "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        }
        if bigquery:
            manifest["provider"] = "patents-public-data.patents.publications"
            manifest["export_mtime_utc"] = datetime.fromtimestamp(source.stat().st_mtime, UTC).isoformat()
        (stage / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        stage.rename(target)
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bigquery-export", type=Path)
    export = parser.parse_args().bigquery_export
    result = build(source=export, bigquery=True) if export else build()
    print(result)
    print((result / "manifest.json").read_text())

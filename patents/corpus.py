"""Select a stable sample around the M0 graph. Default to a dry run."""

import argparse
import json
from pathlib import Path

from google.cloud import bigquery

SEEDS = ("US-2025061465-A1", "US-12586080-B2")
BACKWARD = (
    "US-10496637-B2", "US-11650986-B1", "US-2010274744-A1", "US-2012278365-A1",
    "US-2016239847-A1", "US-2018357302-A1", "US-2020242623-A1", "US-2020380074-A1",
    "US-2021241313-A1", "US-2022230089-A1", "US-2023095935-A1", "US-2024273289-A1",
    "WO-2021107982-A1",
)
FORWARD = ("CN-121277967-A", "CN-121787410-A", "US-2025292262-A1", "US-2026093716-A1")
CORE = SEEDS + BACKWARD + FORWARD
SIZE = 100
SALT = "pie-m1-v1"
CPC = "G06Q30/015"
SQL = """
WITH candidates AS (
    SELECT DISTINCT publication_number
    FROM `patents-public-data.patents.publications`
    WHERE country_code = 'US'
      AND publication_date BETWEEN 20200101 AND 20261231
      AND publication_number NOT IN UNNEST(@core)
      AND EXISTS (SELECT 1 FROM UNNEST(cpc) WHERE code = @code)
      AND EXISTS (SELECT 1 FROM UNNEST(title_localized) WHERE language = 'en')
      AND EXISTS (SELECT 1 FROM UNNEST(abstract_localized) WHERE language = 'en')
)
SELECT publication_number FROM candidates
ORDER BY FARM_FINGERPRINT(CONCAT(@salt, publication_number)), publication_number
LIMIT @n
"""


def plan(client, sql, params, cap_gib, execute=False):
    cfg = bigquery.QueryJobConfig(query_parameters=params, dry_run=True, use_query_cache=False)
    size = client.query(sql, job_config=cfg, location="US").total_bytes_processed
    if size is None:
        raise ValueError("Missing scan estimate")
    print(f"Estimate {size / 2**30:.2f} GiB, cap {cap_gib} GiB")
    if not execute:
        return None
    if size > cap_gib * 2**30:
        raise ValueError("Estimate exceeds cap")
    cfg = bigquery.QueryJobConfig(query_parameters=params, maximum_bytes_billed=cap_gib * 2**30)
    job = client.query(sql, job_config=cfg, location="US")
    rows = job.result()
    print(f"Completed {job.ended}, billed bytes: {job.total_bytes_billed}, cache hit: {job.cache_hit}")
    return rows


def validate(ids):
    if len(ids) != SIZE or len(set(ids)) != SIZE or not all(ids) or not set(CORE) <= set(ids):
        raise ValueError("Expected 100 distinct publications including all M0 neighbors")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True)
    parser.add_argument("--save", type=Path, help="Execute and save IDs to a new JSON file")
    args = parser.parse_args()
    params = [
        bigquery.ArrayQueryParameter("core", "STRING", list(CORE)),
        bigquery.ScalarQueryParameter("code", "STRING", CPC),
        bigquery.ScalarQueryParameter("salt", "STRING", SALT),
        bigquery.ScalarQueryParameter("n", "INT64", SIZE - len(CORE)),
    ]
    with bigquery.Client(project=args.project) as client:
        rows = plan(client, SQL, params, 50, args.save is not None)
        if rows is not None:
            ids = list(CORE) + [row.publication_number for row in rows]
            validate(ids)
            args.save.parent.mkdir(parents=True, exist_ok=True)
            with args.save.open("x") as f:
                json.dump(ids, f, indent=2)
            print(f"Saved {len(ids)} IDs")


if __name__ == "__main__":
    main()

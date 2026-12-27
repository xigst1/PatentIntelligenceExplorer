"""Estimate the seed lookup using Application Default Credentials."""

import argparse

from google.cloud import bigquery

SQL = """
SELECT publication_number, application_number
FROM `patents-public-data.patents.publications`
WHERE application_number = @application
"""


def estimate(client: bigquery.Client, application: str) -> int:
    config = bigquery.QueryJobConfig(
        dry_run=True,
        use_query_cache=False,
        query_parameters=[
            bigquery.ScalarQueryParameter("application", "STRING", application)
        ],
    )
    job = client.query(SQL, job_config=config, location="US")
    size = job.total_bytes_processed
    if size is None:
        raise RuntimeError("BigQuery did not return a scan estimate")
    return size


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, help="Google Cloud project ID")
    parser.add_argument("--application", default="US-202318449106-A")
    args = parser.parse_args()
    with bigquery.Client(project=args.project) as client:
        size = estimate(client, args.application)
    print(f"Dry run only. Estimated scan: {size:,} bytes ({size / 2**30:.2f} GiB)")


if __name__ == "__main__":
    main()

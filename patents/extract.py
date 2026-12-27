"""Estimate or fetch the selected publications into a local JSON file."""

import argparse
import json
from tempfile import NamedTemporaryFile
from pathlib import Path

from google.cloud import bigquery

from patents.corpus import plan, validate

SQL = """
SELECT publication_number, application_number, publication_date, grant_date,
       {text_fields}claims_localized,
       ARRAY(SELECT AS STRUCT code FROM UNNEST(cpc)) AS cpc,
       ARRAY(SELECT AS STRUCT c.publication_number, c.category, c.npl_text
             FROM UNNEST(p.citation) AS c) AS citation
FROM `patents-public-data.patents.publications` AS p
WHERE publication_number IN UNNEST(@ids)
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True)
    parser.add_argument("--ids", type=Path, default=Path("data/raw/m1-ids.json"))
    parser.add_argument("--save", type=Path)
    parser.add_argument("--core-fields", action="store_true", help="Omit titles and abstracts")
    args = parser.parse_args()
    if args.save and args.save.exists():
        parser.error("Output already exists. Reuse the existing export.")
    ids = json.loads(args.ids.read_text())
    validate(ids)
    params = [bigquery.ArrayQueryParameter("ids", "STRING", ids)]
    with bigquery.Client(project=args.project) as client:
        fields = "" if args.core_fields else "title_localized, abstract_localized, "
        rows = plan(client, SQL.format(text_fields=fields), params, 200 if args.core_fields else 390, args.save is not None)
        if rows is None:
            return
        records = sorted((dict(row) for row in rows), key=lambda r: r["publication_number"])
        if [r["publication_number"] for r in records] != sorted(ids):
            raise ValueError("Returned IDs differ from selection")
        payload = json.dumps(records, ensure_ascii=False)
        with NamedTemporaryFile(dir=args.save.parent, mode="w", encoding="utf-8") as tmp:
            tmp.write(payload)
            tmp.flush()
            args.save.hardlink_to(tmp.name)
        print(f"Saved {len(records)} publications to {args.save}")


if __name__ == "__main__":
    main()

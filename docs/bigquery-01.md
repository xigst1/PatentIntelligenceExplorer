# Lab 1 — One application, two publications

Goal: learn how to count documents without double-counting applications.

## Set up a sandbox

Open [BigQuery Studio](https://console.cloud.google.com/bigquery) and sign in with a personal Google account. Use the project selector to create a project named `Patent Intelligence Explorer`. Choose **No organization** if applicable. Check for the sandbox notice. Skip billing and trial upgrades. See [Google's sandbox guide](https://docs.cloud.google.com/bigquery/docs/sandbox) if the screen differs.

Your project runs the query. A different project can own the data. In a table path like `patents-public-data.patents.publications`, the three parts are the project, dataset and table.

## Run a query

Open a new SQL query. The rows below are typed examples from the [case study](m0.md). This query creates no permanent table and reads no public data.

```sql
WITH publications AS (
  SELECT 'US18/449,106' AS application_id, 'US20250061465A1' AS publication_id
  UNION ALL
  SELECT 'US18/449,106', 'US12586080B2'
)
SELECT
  COUNT(*) AS rows_seen,
  COUNT(DISTINCT publication_id) AS publications_seen,
  COUNT(DISTINCT application_id) AS applications_seen
FROM publications;
```

Before clicking **Run**, predict each count. Check the estimated bytes processed in the editor. Expect zero bytes of table data.

The WITH clause names a temporary result for this query. UNION ALL keeps every row, even duplicates. COUNT(*) counts rows and COUNT(DISTINCT ...) counts unique non-null values. Expect 2, 2 and 1.

**Experiment.** Add another UNION ALL and repeat the grant row inside the parentheses. Predict which count changes. You should get 3, 2 and 1. This is why the dashboard needs distinct publication IDs when a join produces multiple rows per publication.

## Inspect a real table

Open the [candidate publications table](https://console.cloud.google.com/bigquery?p=patents-public-data&d=patents&t=publications&page=table). In **Schema**, look for publication_number, application_number and claims_localized. Record their types and modes if present. In **Details**, check the last modified date. That timestamp alone cannot establish that a particular grant is included.

Stop here before running a public table query. Save the field observations or the access error for the next lab. Never share passwords, tokens or billing information.

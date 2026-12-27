# Project decisions

## 2026-12-25 — Initial handoff

The owner wants a small patent research project suitable for a public GitHub portfolio. The project is in planning.

The proposed demo starts with a publication, shows claim dependencies and citation links, then compares keyword and semantic search. The proposed seed is US20250061465A1. Verify the publication and related grant separately before using them as examples.

## M0 — Scope and source verification

- Confirm the seed and whether search evaluation belongs in the first demo.
- Check provider access, coverage, cost and redistribution terms before choosing a source.
- Decide which data can be shared and select a code license.

BigQuery is the candidate provider. Corpus size and Python dependencies remain open.

## 2026-12-25 — Showcase and workflow

Streamlit is the showcase deliverable. Work proceeds one milestone at a time. The owner handles commits and pushes. Public hosting remains undecided.

The [M0 research notes](m0.md) verify the candidate publication pair and outline a proposed acquisition plan. The owner confirmed both seed records through BigQuery. Both publications have an English claims entry marked untruncated. Text validation remains for ingestion. The proposed 100-publication sample and zero-dollar budget await approval.

## 2026-12-26 — M1 local prototype

The first exercise uses an installed Python 3.13 interpreter, uv for dependency locking, DuckDB for SQL and Parquet for storage. These are working defaults. The synthetic fixture supports offline tests while acquisition scope and budget remain open. No Google credentials are required for this step.

## 2026-12-26 — Date quality

Keep publications with malformed dates. Record each invalid field in a snapshot report and use null for the analytical date. Missing or duplicate publication IDs still stop the build.

## 2026-12-26 — First corpus

The owner approved 100 publications for the initial demo. Freeze the 19 M0 graph IDs and add 81 distinct US publications from 2020–2026 with CPC G06Q30/015 and English title and abstract entries. Rank eligible IDs by a stable fingerprint with salt pie-m1-v1 and break ties by ID. Source updates can change eligibility, so retain the local selection. Verify nonempty text during ingestion.

## 2026-12-26 — Full extraction

The owner selected the full projection including titles and abstracts. Billing was disabled. The first full run used a 390 GiB cap and returned all 100 IDs. Reuse the local export for transformations. Review quota before any further extraction.

## 2026-12-27 — M2 analytics

Preserve original claim numbering, including canceled ranges. Keep flagged references for inspection and exclude them from traversal. Claim types are heuristic. Compare same-numbered positions and check alternatives manually. Preserve external citation targets while reporting local coverage separately. Keep the eight derived tables outside Git.

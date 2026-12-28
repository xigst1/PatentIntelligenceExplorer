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

## 2026-12-27 — M3 lexical baseline

Index one document per publication. Use the longest nonempty English title and abstract among entries explicitly marked untruncated, breaking length ties alphabetically after whitespace normalization. Flag alternative versions for review. Six publications in the original snapshot have multiple distinct English abstracts. Preserve the original snapshot.

The first BM25 implementation uses Python to expose individual term scores. It uses positive log IDF, k1 = 1.5, b = 0.75 and one contribution per distinct query token. Split punctuation and retain stop words by default. Only return matches, breaking score ties by publication ID. These choices are provisional until evaluation.

## 2026-12-27 — M3.3 semantic baseline

Use the [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) ONNX export on CPU. The tokenizer and weights share a pinned revision. Average non-padding token embeddings and normalize to unit length. Search by exact cosine similarity. Store vectors, ordered IDs, encoder identity and token lengths in ignored local NumPy archives. This avoids installing PyTorch. Two documents in the initial sample exceed the 256-token limit. Revisit truncation during error analysis.

## 2026-12-27 — M3.4 hybrid baseline

Use equal-weight Reciprocal Rank Fusion over the top 20 candidates from each method, with one-based ranks and k = 60. Missing documents contribute zero. Apply exclusions before ranking and break ties by publication ID. Candidate depth and k are experimental defaults pending human evaluation.

## 2026-12-27 — M3.5 review protocol

Pool the top five publications from each baseline per question, deduplicate within each question and shuffle with a fixed seed. The 10 exploratory questions produce 83 review cards on the original snapshot. Hide methods and ranks, preserve 0–3 human grades, and leave skipped pairs unjudged. Use grades 2 and 3 as binary positives. Limit initial comparisons to K ≤ 5 and label recall as pooled. The local session stores the review plan and SQLite judgments under ignored data/evaluation. Changing the plan creates a separate session.

## 2026-12-27 — M3.7 pilot

Use only complete Q01–Q03 pools for the exploratory benchmark. The reviewer reported time pressure. Keep all original labels, avoid claims of general superiority, and show per-query and leave-one-query-out results. Use the saved rankings for quality and verify local rankings before timing. No additional grading is required for this pilot.

## 2026-12-27 — M3.8 integration

Use SearchPipeline per snapshot with lazy dense loading. Keep the three methods selectable. Check corpus fingerprint, model, fusion parameters and live top-K IDs before reproducing pilot scores. Store versioned derived reports beside the local review, outside Git. A separate review is required for any new benchmark claims.

## 2026-12-27 — M4 local dashboard

Retain the directed Plotly network alongside the locally bundled D3 layout. Keep graph traversal in NetworkX and analyze claim paths separately for each version. Reuse the M3 search pipeline with a per-resource lock. Read the saved pilot only when its artifacts match the corpus. Keep preliminary grades local. The normal launch hides diagnostics and `?lab=1` restores them for notebook exercises. See [M4](m4.md) for setup and release boundaries. Deployment and project licensing remain open.

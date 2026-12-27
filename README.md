# Patent Intelligence Explorer

How do patent claims change between application and grant? Which publications cite the invention, and what earlier work does it reference?

This Python project explores those questions with a reproducible data pipeline, DuckDB queries and NetworkX graphs. **M0–M3 are implemented.** The notebooks and command-line tools run locally. The Streamlit dashboard (M4) is planned.

## Case study · One application, two publications

The [published application](https://patents.google.com/patent/US20250061465A1/en) and [grant](https://patents.google.com/patent/US12586080B2/en) describe a system for identifying trending topics in customer inquiries. Both have 20 numbered claims. After normalizing whitespace, **five claim positions changed** between versions.

| Observation | Application (A1) | Grant (B2) |
|---|---:|---:|
| Publication date | 2025-02-20 | 2026-03-24 |
| Words in claim 1 | 175 | 249 |
| Semicolons in claim 1 | 6 | 7 |
| Distinct patent publications cited | 9 | 13 |

[Compare the wording side by side](notebooks/02_claims.ipynb) in exercise 24. Claims 1, 4, 9, 15 and 16 changed. Claim 1 now explicitly mentions depth-first search. Matching by number is a starting point for review. Text length and similarity alone cannot establish legal scope or explain why a claim changed.

## Citation network for a published application

The [application for identifying trending topics in customer inquiries](https://patents.google.com/patent/US20250061465A1/en) appears in the center under its BigQuery ID, `US-2025061465-A1`. Each arrow points from the document making the citation to the document it cites.

![Four publications on the left cite the application in the center, which cites nine publications on the right.](docs/assets/citation-network-a1.svg)

The four incoming citations reflect the 100-publication sample. Other publications outside the sample may also cite the application. In [the citation notebook](notebooks/03_citations.ipynb), set `version = "B2"` in Exercise 3 and rerun Exercises 3 and 4 to see how the grant’s reference list grew from nine publications to thirteen.

*Source: [Google Patents Public Data](https://github.com/google/patents-public-data/blob/master/tables/dataset_Google%20Patents%20Public%20Datasets.md) by IFI CLAIMS Patent Services and Google, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Diagram drawn from the December 27, 2026 UTC snapshot.*

## From public records to local analysis

| Milestone | What it does |
|---|---|
| [M0 · Source verification](docs/m0.md) | Reconciles publication IDs across Google Patents and BigQuery, checks coverage and investigates duplicate classifications and references. |
| [M1 · Data foundation](docs/m1.md) | Estimates and caps BigQuery scans, then uses DuckDB to turn nested JSON into timestamped Parquet snapshots with checksums, row counts and date warnings. |
| [M2 · Claim and citation analytics](docs/m2.md) | Segments claims, preserves canceled positions, extracts explicit dependencies, compares versions and builds directed citation graphs with source categories. |
| [M3 · Retrieval and evaluation](docs/m3.md) | Compares BM25, MiniLM and hybrid search using rank-blind relevance judgments and a reproducible pilot benchmark. |

### What the sample covers

The [sampling code](patents/corpus.py) combines two seed publications, 13 cited neighbors and four citing neighbors with 81 additional US publications from 2020–2026 sharing CPC code `G06Q30/015`. A fixed fingerprint ordering makes the selection repeatable for an unchanged candidate pool. This targeted sample cannot support industry-wide estimates.

| December 2026 snapshot | Observed result |
|---|---|
| Documents | 100 publications across 97 application IDs, including three application–grant pairs |
| English text | 100 titles, 100 abstracts and 97 publications with claims |
| Claim structure | 1,993 numbered positions, including 73 cancellations and 1,920 retained positions |
| Dependency graph | 1,666 distinct accepted edges and four references flagged for review |
| Citation graph | 1,798 directed edges, of which 26 connect two local publications |

External targets remain visible by ID. The graph has no outgoing records for those targets. Claim type and dependency depth are inferred from explicit references and may miss indirect wording.

## Run locally

### Try the synthetic example

With [uv](https://docs.astral.sh/uv/) installed, run these commands from the repository root. The project uses Python 3.13. No Google account is required for this path.

```sh
uv sync --locked --group notebook
uv run --locked --group notebook python -m pytest -q
uv run --locked --group notebook python -m patents.snapshot
```

Each snapshot goes into a new directory under `data/snapshots/`. To build the eight M2 analytics tables, replace `SNAPSHOT` below with the directory name printed by the previous command.

```sh
uv run --locked --group notebook python -m patents.analytics data/snapshots/SNAPSHOT
```

The tables and manifest appear under `data/analytics/SNAPSHOT/m2-v1/`. The builder refuses to overwrite an existing result.

### Explore the notebooks

Choose the project's `.venv` kernel in a notebook editor and select **Run All**. The last two notebooks fall back to synthetic examples when the real snapshot is absent.

1. [Corpus audit](notebooks/01_exploration.ipynb) requires the real snapshot and saved ID list. Check coverage and missing records.
2. [Claim analysis](notebooks/02_claims.ipynb) traces dependencies and highlights application–grant differences.
3. [Citation networks](notebooks/03_citations.ipynb) visualizes neighbors, compares shared references and explores graph traversal.

### Reproduce the real corpus

Follow [M1 exercises 4–7](docs/m1.md#exercise-4-estimate-a-bigquery-scan-from-python) for authentication, dry runs, extraction and local rebuilding. The first full-text extraction scanned about **380 GiB** for 100 documents. Check current estimates and remaining quota before executing. Raw exports and generated tables stay local. See the [decision log](docs/decisions.md) for the project history.

## Search and evaluation

[SearchPipeline](patents/pipeline.py) accepts a query, method, result limit and optional publication IDs to exclude. The following example runs locally with synthetic documents.

```python
from pathlib import Path
from patents.pipeline import SearchPipeline
from patents.retrieval import DEMO

search = SearchPipeline(DEMO, Path("data/embeddings"))
for hit in search.search("customer inquiries", method="bm25", top_k=3):
    print(hit.rank, hit.publication_id, hit.title)
```

Choose `dense` for cosine search with [MiniLM](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) or `hybrid` for Reciprocal Rank Fusion. First use downloads model files. Inference runs locally. Fusion uses 20 candidates per method and k = 60. Scores have different meanings across methods.

### Exploratory pilot

One reviewer graded 22 query–publication pairs under time pressure across three questions. Grades 2–3 counted as relevant. Recall is relative to the judged pool. The table averages each metric equally across questions.

| Method | Precision@5 | Pooled recall@5 | MRR@5 | NDCG@5 |
|---|---:|---:|---:|---:|
| BM25 | 0.400 | 0.694 | 0.833 | 0.652 |
| MiniLM | 0.533 | 0.917 | 0.833 | 0.809 |
| Hybrid | 0.400 | 0.694 | 0.833 | 0.663 |

Removing the first question changes the NDCG leader from MiniLM to hybrid. The sample is too small to recommend one method across tasks. Raw grades and patent exports stay local. Reproducing these exact scores requires the original review session.

### M3 notebooks

1. [Retrieval](notebooks/04_retrieval.ipynb) covers tokenization, BM25, embeddings and rank fusion.
2. [Review](notebooks/05_evaluation.ipynb) collects judgments with ranks hidden.
3. [Metrics](notebooks/05b_metrics.ipynb) explains the calculations.
4. [Benchmark](notebooks/05c_benchmark.ipynb) examines errors, sensitivity and warm latency.
5. [Integration](notebooks/06_retrieval_pipeline.ipynb) checks search results, cache reuse and pilot reproducibility. It works without grades and skips report generation when no matching session is available.

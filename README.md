# Patent Intelligence Explorer

A planned Streamlit dashboard for exploring how patent claims and citations connect, and how keyword and semantic search rank related publications.

[M0 research](docs/m0.md) informed the [M1 local data exercise](docs/m1.md). The default exercise uses synthetic data. The optional BigQuery workflow builds a local research snapshot. The dashboard is pending. See the [decision log](docs/decisions.md).

## Run locally

With uv installed, run these commands from the repository root.

```sh
uv sync --locked
uv run --locked python -m pytest -q
uv run --locked python -m patents.snapshot
```

Each run writes a separate directory under `data/snapshots/`. The exercise requires no Google account.

With a local BigQuery snapshot, follow [the corpus audit](docs/m1.md#exercise-7-audit-the-local-corpus) to reproduce coverage and citation counts and compare the two seed claim texts.

"""Read immutable M1 snapshots using the M3 English text selection rules."""

from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path

import duckdb
import streamlit as st

from patents.retrieval import load_documents

ROOT = Path(__file__).resolve().parents[1] / "data" / "snapshots"


@dataclass(frozen=True)
class Publication:
    title: str
    abstract: str
    application: str | None
    published: date | None
    granted: date | None
    codes: tuple[str, ...] = ()
    review: tuple[str, ...] = ()

    def kind(self, pub):
        if pub.endswith(("-B1", "-B2")) or self.granted:
            return "Grant"
        return "Published application" if pub.endswith(("-A", "-A1")) else "Publication"


def snapshots():
    return {p.name: p for p in sorted(ROOT.glob("bigquery-*"), reverse=True)
            if p.is_dir() and (p / "manifest.json").is_file()}


@st.cache_data(max_entries=3, show_spinner="Reading local Parquet files…")
def read_snapshot(path: Path):
    # Each export has its own immutable directory, so the path identifies the data.
    docs = load_documents(path)
    with duckdb.connect() as db:
        rows = db.read_parquet(str(path / "publications.parquet")).project(
            "publication_id, application_id, publication_date, grant_date"
        ).fetchall()
        codes = {}
        cpc = path / "publication_cpc.parquet"
        if cpc.exists():
            for pub, code in db.read_parquet(str(cpc)).project("publication_id, code").fetchall():
                if code:
                    codes.setdefault(pub, set()).add(code)
    metadata = {pub: (app, published, grant) for pub, app, published, grant in rows}
    records = {
        d.publication_id: Publication(d.title, d.abstract, *metadata[d.publication_id],
                                      tuple(sorted(codes.get(d.publication_id, ()))), d.review)
        for d in docs
    }
    return records, datetime.now(timezone.utc).isoformat(timespec="microseconds")

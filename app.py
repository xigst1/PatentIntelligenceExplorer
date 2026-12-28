"""Local patent research dashboard. Add ?lab=1 for notebook diagnostics."""

from datetime import date

import duckdb
import streamlit as st

from dashboard.data import Publication, read_snapshot, snapshots
from dashboard.explorer import explorer, overview
from dashboard.claims import claims_page
from dashboard.search import search_page
from dashboard.evaluation import evaluation_page
from dashboard.citations import citations_page

st.set_page_config(page_title="Patent Intelligence Explorer", page_icon=":material/hub:", layout="wide")
st.html("""
<style>
[data-testid="stMainBlockContainer"] {padding-top: 3.8rem; max-width: 88rem;}
[data-testid="stSidebarUserContent"] {padding-top: 2.5rem;}
[data-testid="stMetric"] {border: 1px solid #d5e5e5; border-top: 3px solid #08776e;
  border-radius: 10px; padding: .65rem 1rem; background: #f7fbfa;}
h1, h2, h3 {letter-spacing: -.025em;}
</style>
""")
lab = st.query_params.get("lab") == "1"

DEMO = {
    "DEMO-A1": Publication("Grouping customer feedback by topic", "Feedback is grouped by topic.",
                           "DEMO-APP", date(2025, 2, 20), None, ("DEMO-1",)),
    "DEMO-B2": Publication("Grouping customer feedback using topic similarity",
                           "Similar comments are clustered for review.", "DEMO-APP",
                           date(2026, 3, 24), date(2026, 3, 24), ("DEMO-1", "DEMO-2")),
}

if lab:
    # Compare a variable initialized on every run with a value kept in this session.
    local_runs = 0
    local_runs += 1
    st.session_state.setdefault("runs", 0)
    st.session_state.runs += 1

with st.sidebar:
    st.markdown("**:primary[:material/hub:  PATENT INTELLIGENCE]**")
    st.header("Explorer")
    page = st.radio("Workspace", ["Overview", "Patent Explorer", "Claims", "Citations", "Search", "Evaluation"],
                    key="workspace")
    st.divider()
    available = snapshots()
    source = st.radio("Data source", ["Fictional demo", *available])
    if st.session_state.get("active_source") != source:
        st.session_state.active_source = source
        st.session_state.years = []
        st.session_state.codes = []
    records = DEMO
    loaded = None
    if source in available:
        try:
            records, loaded = read_snapshot(available[source])
        except (duckdb.Error, ValueError, OSError):
            st.error("Cannot read this snapshot. Check the M1 publication and English text files or choose the demo.")
            st.stop()
    elif not available:
        st.caption("No local BigQuery snapshot found. Using the fictional demo.")
    years = st.multiselect("Publication year", sorted({r.published.year for r in records.values()
                                                       if r.published}), key="years")
    codes = st.multiselect("CPC · any selected code",
                           sorted({c for r in records.values() for c in r.codes}), key="codes")
    visible = {p: r for p, r in records.items()
               if (not years or (r.published and r.published.year in years))
               and (not codes or set(codes).intersection(r.codes))}
    if page != "Evaluation":
        st.caption(f"{len(visible)} of {len(records)} publications")
    if page == "Evaluation":
        st.caption("Evaluation always uses the full snapshot.")
        visible = records
    if not visible:
        st.warning("No matches. Clear a year or CPC filter to continue.")
        st.stop()
    ids = list(visible)
    key = f"publication-{source}"
    seed = "US-12586080-B2"
    if st.session_state.get(key) not in visible:
        st.session_state[key] = seed if seed in visible else ids[0]
    selected = st.selectbox("Publication", ids, key=key)

context = "Fictional demo" if not loaded else "Google Patents · " + source.removeprefix("bigquery-")[:8] + " UTC"
if page in ("Claims", "Citations", "Patent Explorer"):
    context += f"  /  {records[selected].application or 'Unknown application'}"
st.caption(context)
st.title(page)
if page == "Overview":
    overview(visible, selected)
elif page == "Patent Explorer":
    explorer(records, selected, key, loaded is not None)
elif page == "Claims":
    claims_page(available.get(source), selected)
elif page == "Citations":
    citations_page(available.get(source), selected, records, key)
elif page == "Search":
    search_page(records, visible, key, loaded is not None)
elif page == "Evaluation":
    evaluation_page(records, loaded is not None)

if lab:
    st.divider()
    with st.expander("M4.1 lab · What survives a rerun?", expanded=False):
        a, b = st.columns(2)
        a.metric("Local variable", local_runs)
        b.metric("Session counter", st.session_state.runs)
        st.button("Run again", key="rerun_lab")
        st.caption("Try changing a widget, switching pages or opening a fresh browser tab.")

    if loaded:
        with st.expander("M4.2 lab · Cached data", expanded=False):
            st.text(f"Loaded at UTC · {loaded}")
            st.caption("Change the publication and compare this timestamp with the session counter.")

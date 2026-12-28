"""Dashboard search over titles and abstracts from the active snapshot."""

from pathlib import Path
from threading import Lock
from textwrap import shorten

import streamlit as st

from dashboard.explorer import source_url
from patents.pipeline import SearchPipeline
from patents.retrieval import Document, tokenize

METHODS = {"BM25": "bm25", "Semantic": "dense", "Hybrid": "hybrid"}
SCORES = {"BM25": "BM25", "Semantic": "Cosine", "Hybrid": "RRF"}
CACHE = Path(__file__).resolve().parents[1] / "data" / "embeddings"


@st.cache_resource(max_entries=3, show_spinner=False)
def search_resource(documents):
    # The lazy encoder and index are shared across sessions. Serialize ranking, including first use.
    return SearchPipeline(documents, CACHE), Lock()


def navigate(page, key, pub):
    st.session_state.workspace = page
    st.session_state[key] = pub


def ranking_table(runs, k):
    return [{"Rank": i + 1, **{name: hits[i].publication_id if i < len(hits) else "—"
                              for name, hits in runs.items()}}
            for i in range(min(k, max(map(len, runs.values()), default=0)))]


def search_page(records, visible, key, real):
    st.caption(f"Searching English titles and abstracts · {len(visible)} of {len(records)} publications "
               "· Year and CPC filters apply before ranking.")
    previous = st.session_state.get("last_search", ("", "BM25", 5))
    query = st.text_input("Research question or keywords", previous[0],
                          placeholder="How can recurring issues in customer feedback be detected?",
                          key="search_query", max_chars=500).strip()
    choices = [*METHODS, "Compare"]
    method = st.radio("Retrieval", choices, index=choices.index(previous[1]), horizontal=True,
                      key="search_method")
    k = st.slider("Top K", 1, 20, previous[2], key="search_k")
    st.session_state.last_search = query, method, k
    st.caption("BM25 matches words. Semantic uses MiniLM. Hybrid combines ranks. "
               "First semantic use may download model files. Queries run locally.")
    if not tokenize(query):
        st.info("Enter words or numbers and press Enter to search.")
        return

    documents = tuple(Document(p, r.title, r.abstract, r.review) for p, r in sorted(records.items()))
    pipeline, lock = search_resource(documents)
    excluded = set(records) - set(visible)
    runs = {}
    with st.spinner("Ranking publications…"), lock:
        for label in (list(METHODS) if method == "Compare" else [method]):
            try:
                runs[label] = pipeline.search(query, METHODS[label], k, excluded)
            except Exception as exc:
                if label == "BM25":
                    raise
                st.warning(f"Semantic retrieval unavailable ({type(exc).__name__}). "
                           "Check the MiniLM model cache or connection. BM25 remains available.")
                break
    if not runs:
        return
    if method == "Compare":
        st.subheader("Rankings by method")
        st.caption("Compare rank positions. BM25, cosine similarity and reciprocal rank fusion "
                   "use different score scales. A dash means no result at this rank.")
        table = ranking_table(runs, k)
        if table:
            st.dataframe(table, hide_index=True)
        label = st.radio("Inspect results", list(runs), horizontal=True)
    else:
        label = method
    hits = runs[label]
    if not hits:
        st.info("No matches. Try fewer keywords, another method or broader sidebar filters.")
        return

    for hit in hits:
        pub = hit.publication_id
        with st.container(border=True):
            st.caption(f"#{hit.rank}  ·  {pub}  ·  {SCORES[label]} {hit.score:.5f}")
            st.write(hit.title)
            st.caption(shorten(records[pub].abstract, width=280, placeholder="…"))
            with st.container(horizontal=True):
                for page in (["Patent Explorer", "Claims", "Citations"] if real else ["Patent Explorer"]):
                    st.button(page, key=f"open-{page}-{pub}", on_click=navigate, args=(page, key, pub))
                if real:
                    st.link_button("Google Patents ↗", source_url(pub))

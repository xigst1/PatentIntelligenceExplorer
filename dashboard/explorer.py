"""Views shared by the overview and publication detail pages."""

from collections import Counter

import streamlit as st


def source_url(pub):
    country, number, kind = pub.split("-")
    if country == "US" and kind == "A1":
        number = number[:4] + number[4:].zfill(7)
    return f"https://patents.google.com/patent/{country}{number}{kind}/en"


def overview(records, selected):
    years = Counter(r.published.year for r in records.values() if r.published)
    a, b, c = st.columns(3)
    a.metric("Publications", len(records))
    b.metric("Applications", len({r.application for r in records.values() if r.application}))
    c.metric("Grant dates recorded", sum(bool(r.granted) for r in records.values()))
    st.subheader("Publications by year")
    if years:
        axis = range(min(years), max(years) + 1)
        st.bar_chart({"Year": [str(y) for y in axis], "Publications": [years[y] for y in axis]},
                     x="Year", y="Publications", color="#08776E", height=245)
    else:
        st.info("Publication dates unavailable.")
    st.caption("Counts reflect the filtered sample. Undated records are excluded from the chart. "
               "The targeted sample cannot establish industry trends.")
    row = records[selected]
    with st.container(border=True):
        st.caption(f"SELECTED PUBLICATION   /   {selected}   ·   {row.kind(selected)}")
        st.subheader(row.title)
        st.button("Open Patent Explorer", on_click=st.session_state.update,
                  args=({"workspace": "Patent Explorer"},), type="primary")


def open_related(pub, key):
    st.session_state.years = []
    st.session_state.codes = []
    st.session_state[key] = pub


def explorer(records, selected, key, real):
    row = records[selected]
    st.subheader(row.title)
    st.write(f"**{selected}** · {row.kind(selected)}")
    a, b, c = st.columns(3)
    for col, label, value in [(a, "Application", row.application),
                              (b, "Published", row.published), (c, "Granted", row.granted)]:
        col.caption(label)
        col.write(str(value or "—"))
    st.write("**CPC**", " · ".join(row.codes) or "Unavailable")
    if real:
        st.link_button("View on Google Patents ↗", source_url(selected))
    st.subheader("English abstract")
    st.write(row.abstract)
    if row.review:
        st.caption("Text selection · " + ", ".join(row.review))
    relatives = [p for p, r in records.items() if p != selected and row.application
                 and r.application == row.application]
    if relatives:
        st.subheader("Same application")
        st.caption("Opening a related publication clears both filters.")
        for pub in relatives:
            st.button(f"{pub} · {records[pub].kind(pub)}", on_click=open_related, args=(pub, key))
    else:
        st.caption("No other publication linked to this application in the sample.")

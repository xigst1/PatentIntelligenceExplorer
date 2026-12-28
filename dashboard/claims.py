"""Explore M2 outputs for one publication at a time."""

import json
import duckdb
import streamlit as st

from dashboard.explorer import source_url
from patents.comparison import highlight
from patents.impact import CATEGORIES, claim_impact


@st.cache_data(max_entries=32, show_spinner=False)
def load_claims(snapshot, pub):
    root = snapshot.parent.parent / "analytics" / snapshot.name / "m2-v1"
    manifest = json.loads((root / "manifest.json").read_text())
    digest = json.loads((snapshot / "manifest.json").read_text()).get("source_sha256")
    if not digest or manifest.get("snapshot") != snapshot.name or manifest.get("source_sha256") != digest:
        raise ValueError("M2 snapshot mismatch")
    with duckdb.connect() as db:
        for name in ("claims", "claim_features", "claim_dependencies", "claim_references",
                     "claim_differences", "warnings"):
            db.read_parquet(str(root / f"{name}.parquet")).create_view(name)

        def query(sql):
            result = db.execute(sql, [pub])
            columns = [c[0] for c in result.description]
            return [dict(zip(columns, row)) for row in result.fetchall()]

        rows = query("""
            SELECT claim_number, canceled, body, word_count, semicolon_count, claim_type,
                   dependency_depth, source_url
            FROM claims LEFT JOIN claim_features USING (publication_id, claim_number)
            WHERE publication_id = ? ORDER BY claim_number""")
        edges = query("FROM claim_dependencies WHERE publication_id = ? ORDER BY 1,2,3")
        warnings = query("""SELECT reason FROM warnings WHERE publication_id = $1
            UNION ALL SELECT concat('Claim ', source_number, ' · ', warning, ' · ', evidence)
            FROM claim_references WHERE publication_id = $1 AND warning IS NOT NULL""")
        diffs = query("""FROM claim_differences WHERE $1 IN (application_pub, grant_pub)
                         ORDER BY application_pub, grant_pub, claim_number""")
    return rows, edges, warnings, diffs


def comparison(diffs):
    if not diffs:
        st.info("No paired US application and grant with parsed claims in this snapshot.")
        return
    pairs = sorted({(d["application_pub"], d["grant_pub"]) for d in diffs})
    pair = pairs[0] if len(pairs) == 1 else st.selectbox("Versions", pairs)
    changes = {d["claim_number"]: d for d in diffs if (d["application_pub"], d["grant_pub"]) == pair}
    st.caption("Aligned by original number. Renumbering can put unrelated claims side by side. "
               "Whitespace is normalized. This comparison uses the full snapshot.")
    st.dataframe([{"Claim": n, "Status": d["status"], "Word change": d["word_delta"],
                   "Character change": d["char_delta"]} for n, d in changes.items()], hide_index=True)
    n = st.selectbox("Compare claim number", list(changes), key=str(pair))
    d = changes[n]
    st.write(f"**Claim {n}** · {d['status']}")
    before, after = d["before_text"], d["after_text"]
    panes = highlight(before, after) if before and after else (None, None)
    for col, label, pub, pane, body in zip(st.columns(2), ("Application · deletions", "Grant · insertions"),
                                           pair, panes, (before, after)):
        with col:
            st.markdown(f"**{label}**  \n[{pub}]({source_url(pub)}#claims)")
            if pane:
                st.html(pane)
            elif body:
                st.text(body)
            else:
                st.caption("Canceled or absent at this position.")
    return pair, changes


def impact_view(snapshot, pub, rows, edges, selection):
    if not selection:
        st.info("Impact analysis requires a paired application and grant.")
        return
    pair, changes = selection
    st.subheader("Claim change impact")
    st.caption(f"{pair[0]} → {pair[1]} · Matching by number can miss renumbering. "
               "These flags prioritize reading and do not determine legal scope.")
    try:
        versions = [(rows, edges) if p == pub else load_claims(snapshot, p)[:2] for p in pair]
    except (OSError, ValueError, duckdb.Error):
        st.error("Could not load both versions of the claims.")
        return
    report = claim_impact({n: d["status"] for n, d in changes.items()}, versions)
    for col, label in zip(st.columns(4), CATEGORIES):
        col.metric(label, sum(r["Review"] == label for r in report))
    st.write("Follow each arrow from a dependent claim toward a claim it references. "
             "Each path ends at a claim whose own wording changed.")
    labels = st.multiselect("Review categories", CATEGORIES, placeholder="All categories")
    filtered = [r for r in report if not labels or r["Review"] in labels]
    if filtered:
        st.dataframe(filtered, hide_index=True)
    else:
        st.info("No claims in these categories. Clear the filter to see all positions.")
    st.caption("Paths show one shortest route per changed upstream claim in each version. "
               "Unresolved includes missing, canceled or uncertain links. Known text changes "
               "take priority. No change detected covers only the parsed references.")
    st.caption("Use Application vs grant to inspect the wording at the end of a path.")


def claims_page(snapshot, pub):
    if snapshot is None:
        st.info("Choose a BigQuery snapshot in the sidebar to explore parsed claims.")
        return
    try:
        rows, edges, warnings, diffs = load_claims(snapshot, pub)
    except (OSError, ValueError, duckdb.Error):
        st.error("Cannot load matching M2 tables. Check the m2-v1 files and snapshot manifests.")
        return
    st.subheader(pub)
    for item in warnings:
        st.warning(item["reason"])
    if not rows:
        st.info("No parsed claims available for this publication.")
        return
    if rows[0]["source_url"]:
        st.link_button("Original claims ↗", rows[0]["source_url"])
    else:
        st.link_button("Original claims ↗", source_url(pub) + "#claims")
    active = [r for r in rows if not r["canceled"]]
    a, b, c = st.columns(3)
    a.metric("Non-canceled claims", len(active))
    b.metric("Canceled positions", len(rows) - len(active))
    c.metric("Direct dependency links", len(edges))
    structure, versions, impact = st.tabs(["Structure and dependencies", "Application vs grant",
                                           "Change impact"])
    with structure:
        st.caption("Types and depths estimate structure from explicit references. Depth counts "
                   "the longest chain of links. A blank depth means unknown or canceled.")
        parents = {r["claim_number"]: [] for r in rows}
        for e in edges:
            parents[e["source_number"]].append(e["target_number"])
        st.dataframe([{"Claim": r["claim_number"],
                       "Type": "Canceled" if r["canceled"] else r["claim_type"],
                       "Depends on": ", ".join(map(str, parents[r["claim_number"]])),
                       "Depth": r["dependency_depth"], "Words": r["word_count"],
                       "Semicolons": r["semicolon_count"]} for r in rows], hide_index=True)
        by_number = {r["claim_number"]: r for r in rows}
        key = f"claim-{snapshot.name}-{pub}"
        n = st.selectbox("Read claim number", list(by_number), key=key)
        row = by_number[n]
        st.text("Canceled" if row["canceled"] else row["body"])
        for label, numbers in [("Depends on", parents[n]),
                               ("Referenced by", [k for k in parents if n in parents[k]])]:
            if numbers:
                st.caption(label)
                with st.container(horizontal=True):
                    for number in numbers:
                        st.button(f"Claim {number}", key=f"{key}-{label}-{number}",
                                  on_click=st.session_state.update, args=({key: number},))
    with versions:
        selection = comparison(diffs)
    with impact:
        impact_view(snapshot, pub, rows, edges, selection)

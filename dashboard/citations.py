"""Interactive publication-level citation paths from the local M1 snapshot."""

from html import escape
from pathlib import Path

import duckdb
import networkx as nx
import plotly.graph_objects as go
import streamlit as st

from dashboard.explorer import open_related, source_url
from patents.citations import distances, load_graph


@st.cache_data(max_entries=3, show_spinner=False)
def network(snapshot):
    return load_graph(snapshot)


def neighborhood(graph, seed, forward, hops, codes, local_only):
    filtered = nx.subgraph_view(
        graph, filter_node=lambda p: not local_only or graph.nodes[p]["local"],
        filter_edge=lambda a, b: not codes or bool(set(codes).intersection(graph[a][b]["categories"])))
    depth = distances(filtered, seed, forward=forward, hops=hops)
    # Include every step traversable within the budget, even when paths converge.
    edges = [(a, b) for a, b in filtered.subgraph(depth).edges
             if depth[b if forward else a] < hops]
    view = filtered.edge_subgraph(edges).copy()
    view.add_node(seed, **graph.nodes[seed])
    return view, depth


def diagram(view, depth, records, forward, focus):
    # Keep a complete path to the inspected publication even in a large network.
    seed = next(p for p in depth if depth[p] == 0)
    walk = view.reverse(copy=False) if forward else view
    shown = set(nx.shortest_path(walk, seed, focus))
    for p in sorted(depth, key=lambda p: (depth[p], not view.nodes[p]["local"], p)):
        if len(shown) >= 17:
            break
        shown.add(p)
    positions = {}
    for level in sorted(set(depth.values())):
        layer = sorted(p for p in shown if depth[p] == level)
        for i, p in enumerate(layer):
            positions[p] = (-level if forward else level, i - (len(layer)-1)/2)
    fig = go.Figure()
    for a, b in view.subgraph(shown).edges:
        x, y = positions[b]
        ax, ay = positions[a]
        fig.add_annotation(x=x, y=y, ax=ax, ay=ay, xref="x", yref="y", axref="x",
                           ayref="y", text="", showarrow=True, arrowhead=2, arrowsize=1.4,
                           arrowwidth=1.4, arrowcolor="#8296aa", standoff=13, startstandoff=10)
    ids = list(positions)
    colors = ["#16344c" if p == seed else "#08776e" if p in records else "#b66b21" for p in ids]
    fig.add_scatter(x=[positions[p][0] for p in ids], y=[positions[p][1] for p in ids],
                    mode="markers+text", text=ids, customdata=ids,
                    textposition=["middle left" if positions[p][0] == min(x for x,y in positions.values())
                                  else "middle right" for p in ids],
                    textfont=dict(size=11, color="#16344c"),
                    hovertext=[escape(records[p].title) if p in records else "Outside snapshot" for p in ids],
                    hovertemplate="%{text}<br>%{hovertext}<extra></extra>",
                    marker=dict(color=colors, size=[23 if p == seed else 17 for p in ids],
                                line=dict(width=[3 if p == focus else 0 for p in ids], color="#ebac37")))
    xs, ys = zip(*positions.values())
    fig.update_xaxes(visible=False, range=[min(xs)-0.08, max(xs)+0.08])
    fig.update_yaxes(visible=False, range=[min(ys)-0.6, max(ys)+0.6])
    fig.update_layout(height=max(300, int(34*(max(ys)-min(ys)+2))), plot_bgcolor="white",
                      paper_bgcolor="white", margin=dict(l=148, r=148, t=8, b=8), clickmode="event+select")
    return fig


def pick_node(chart_key, options):
    points = st.session_state[chart_key]["selection"]["points"]
    if points and points[-1].get("customdata") in options:
        st.session_state.citation_focus = points[-1]["customdata"]


def both_directions(graph, seed, hops, codes, local):
    back, depth = neighborhood(graph, seed, False, hops, codes, local)
    ahead, incoming = neighborhood(graph, seed, True, hops, codes, local)
    for pub, distance in incoming.items():
        depth[pub] = min(distance, depth.get(pub, distance))
    return nx.compose(back, ahead), depth


def force_payload(view, records, seed, focus):
    return dict(seed=seed, focus=focus, nodes=[
        dict(id=p, degree=view.degree(p), local=p in records,
             title=records[p].title if p in records else "") for p in sorted(view)
    ], links=[dict(source=a, target=b, categories=list(view[a][b]["categories"]))
              for a, b in sorted(view.edges)])


def force_chart(view, records, seed, focus, key):
    component = st.components.v2.component(
        "citation_force", html='<div class="network"></div>',
        js=Path(__file__).with_name("force").joinpath("network.bundle.js").read_text(),
        css="""
        .network {border:1px solid #dce6e9;border-radius:12px;background:white;color:#16344c}
        .tools {display:flex;flex-wrap:wrap;gap:6px;padding:12px}
        button {border:1px solid #b3cacc;background:#eff7f6;color:#145953;border-radius:7px;
                padding:7px 12px;cursor:pointer;font:inherit;font-size:14px}
        button:hover {background:#d8efeb}
        .info {padding:0 14px;font-size:14px;min-height:42px}
        """)
    def navigate():
        target = st.session_state["force_widget"]["open"]
        if target in view and target in records:
            open_related(target, key)
            st.session_state.citation_focus = target

    st.caption("Drag to pin, scroll to zoom, click to highlight neighbors. Double-click a local "
               "node to use it as seed and clear year/CPC filters. Larger circles have more visible "
               "links. The seed is always largest. Distance does not measure similarity.")
    component(data=force_payload(view, records, seed, focus), key="force_widget", on_open_change=navigate)


def citations_page(snapshot, seed, records, key):
    if snapshot is None:
        st.info("Choose a BigQuery snapshot to explore publication citations.")
        return
    try:
        graph = network(snapshot)
    except (duckdb.Error, OSError, ValueError):
        st.error("Cannot read the snapshot’s publication and citation tables.")
        return
    st.subheader(seed)
    left, right = st.columns(2)
    left.metric("Backward · references", graph.out_degree(seed))
    right.metric("Forward · cited by", graph.in_degree(seed))
    st.caption("Direct counts before filters. Only publications in this snapshot can supply incoming "
               "links. Zero means none observed here. Non-patent literature is excluded.")
    layout = st.radio("Layout", ["Directed", "Force-directed"], horizontal=True)
    directions = ["Backward", "Forward"]
    if layout == "Force-directed":
        directions.append("Both")
    direction = st.radio("Direction", directions, horizontal=True)
    forward = direction == "Forward"
    a, b = st.columns([1, 2])
    hops = a.selectbox("Hops", [1, 2])
    codes = b.multiselect("Citation category · any selected",
                          sorted({c for _, _, d in graph.edges(data=True) for c in d["categories"]}))
    local = st.checkbox("Only publications in the snapshot")
    if direction == "Both":
        view, depth = both_directions(graph, seed, hops, codes, local)
    else:
        view, depth = neighborhood(graph, seed, forward, hops, codes, local)
    if not view.size():
        st.info("No links in this direction with these filters.")
        return
    st.caption(f"{len(depth)-1} neighbors · {view.size()} links · Arrows point from citing to cited. "
               "Navy marks the seed, teal a local publication and amber an external reference.")
    options = sorted(depth, key=lambda p: (depth[p], p))
    if st.session_state.get("citation_focus") not in options:
        st.session_state.citation_focus = seed
    focus = st.selectbox("Inspect publication", options, key="citation_focus")
    if layout == "Force-directed":
        force_chart(view, records, seed, focus, key)
    else:
        if len(depth) > 17:
            st.caption("Showing 17 nodes including the inspected path. The selector and table cover all matches.")
        chart_key = f"network-{snapshot.name}-{seed}-{direction}-{hops}-{codes}-{local}"
        st.plotly_chart(diagram(view, depth, records, forward, focus), key=chart_key,
                        on_select=lambda: pick_node(chart_key, options), selection_mode="points", theme=None)
    with st.container(border=True):
        st.caption(f"{focus} · {depth[focus]} hops from seed")
        if focus in records:
            st.write(records[focus].title)
            if focus != seed:
                st.button("Use as seed and clear year/CPC filters", on_click=open_related, args=(focus, key))
        else:
            st.write("External reference · no local metadata or outgoing links available.")
        if len(focus.split("-")) == 3:
            st.link_button("Open Google Patents ↗", source_url(focus))
    st.subheader("Citation links")
    st.dataframe([{"Citing": a, "Cited": b, "Categories": ", ".join(d["categories"]),
                   "Cited in snapshot": view.nodes[b]["local"]}
                  for a, b, d in sorted(view.edges(data=True))], hide_index=True)

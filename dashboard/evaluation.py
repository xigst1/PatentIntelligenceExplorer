"""Explore a saved, verified M3 pilot without running inference or editing grades."""

import hashlib
import json
from pathlib import Path
import sqlite3

import plotly.graph_objects as go
import streamlit as st

from patents.evaluation import aggregate, evaluate
from patents.judgments import corpus_hash
from patents.retrieval import Document
from patents.semantic import MiniLM

ROOT = Path(__file__).resolve().parents[1] / "data/evaluation/m3"
METHODS = {"bm25": "BM25", "dense": "Semantic", "hybrid": "Hybrid"}
METRICS = {"NDCG": "ndcg", "Precision": "precision", "Pooled recall": "pooled_recall", "MRR": "rr"}
QUESTIONS = ("Q01", "Q02", "Q03")


def load_pilot(file, fingerprint):
    payload = file.read_bytes()
    if file.stem != "pilot-" + hashlib.sha256(payload).hexdigest()[:12]:
        raise ValueError("Report changed")
    report = json.loads(payload)
    if report["corpus_sha256"] != fingerprint:
        return None
    session = file.parent
    raw = (session / "plan.json").read_bytes()
    plan = json.loads(raw)
    if (hashlib.sha256(raw).hexdigest() != session.name or report["session"] != session.name
            or any(plan[k] != report[k] for k in ("corpus_sha256", "depth", "k", "model", "cutoff"))
            or report["model"] != MiniLM.identity or report["cutoff"] != 5 or report["threshold"] != 2):
        raise ValueError("Incompatible review")
    uri = (session / "review.sqlite").as_uri() + "?mode=ro"
    with sqlite3.connect(uri, uri=True) as db:
        saved = {(q, pub): (grade,) for q, pub, grade in db.execute(
            "SELECT query_id, publication_id, grade FROM judgments") if q in QUESTIONS}
    rows = evaluate(plan, saved)
    expected = {(q, m): report["per_query"][q][m] for q in QUESTIONS for m in METHODS}
    if (rows != expected or aggregate(rows) != report["summary"]
            or sum(len(plan["pool"][q]) for q in QUESTIONS) != report["judgments"]):
        raise ValueError("Saved grades and report differ")
    return plan, saved, report["judgments"]


def sensitivity(rows, metric):
    results = []
    for omitted in (None, *QUESTIONS):
        scores = aggregate({key: values for key, values in rows.items() if key[0] != omitted})
        results.append({"Omitted": omitted or "None", **{
            label: scores[m][metric] for m, label in METHODS.items()}})
    return results


def evaluation_page(records, real):
    if not real:
        st.info("Select a BigQuery snapshot with an M3 pilot report to explore evaluation.")
        return
    fingerprint = corpus_hash(Document(p, r.title, r.abstract) for p, r in records.items())
    pilots = {}
    for file in sorted(ROOT.glob("*/pilot-*.json")):
        try:
            pilot = load_pilot(file, fingerprint)
            if pilot:
                pilots[file.stem] = pilot
        except (OSError, sqlite3.Error, KeyError, ValueError, TypeError, IndexError):
            continue
    if not pilots:
        st.warning("No verified M3 pilot for this corpus. Check the local review files and "
                   "reproduce the pilot in notebook 06. No scores are shown.")
        return
    name = st.selectbox("Report", list(pilots)) if len(pilots) > 1 else next(iter(pilots))
    plan, saved, count = pilots[name]
    st.subheader("Retrieval pilot")
    st.caption(f"{name} · {len(records)} publications · 3 questions · {count} judgments · "
               "Saved rankings for the full snapshot. Sidebar filters do not affect scores.")
    st.warning("One reviewer graded these questions under time pressure. The sample is too small "
               "to recommend a method for other queries. Recall covers the judged pool only.")
    left, right = st.columns(2)
    metric = left.selectbox("Metric", list(METRICS))
    k = right.slider("Evaluation cutoff K", 1, 5, 5)
    rows = evaluate(plan, saved, k)
    means = aggregate(rows)
    field = METRICS[metric]
    st.write({"NDCG": "Rewards higher grades near the top relative to the best judged order.",
              "Precision": "Fraction of the first K positions graded relevant.",
              "Pooled recall": "Fraction of relevant documents in the judged pool found in the first K.",
              "MRR": "Mean reciprocal rank of the first relevant hit. A miss scores zero."}[metric])
    st.caption("Grades 2–3 count as relevant. NDCG uses all grades from 0 to 3. "
               "Each question has equal weight. Undefined values are excluded from means.")
    fig = go.Figure()
    for (method, label), color in zip(METHODS.items(), ["#36577D", "#08776E", "#B45425"]):
        values = [means[method][field]] + [rows[q, method][field] for q in QUESTIONS]
        fig.add_bar(name=label, x=["Mean", *QUESTIONS], y=values, marker_color=color,
                    hovertemplate="%{x} · %{y:.3f}<extra>" + label + "</extra>")
    fig.update_layout(title=f"{metric}@{k}", barmode="group", yaxis_range=[0, 1.03],
                      legend_orientation="h", height=360, margin=dict(t=55, b=15))
    st.plotly_chart(fig)
    st.dataframe([{"Method": label, **{f"{title}@{k}": means[m][key]
                   for title, key in METRICS.items()}} for m, label in METHODS.items()], hide_index=True)
    st.subheader("Inspect a question")
    q = st.selectbox("Question", QUESTIONS)
    st.write(plan["queries"][q][0])
    st.caption(plan["queries"][q][1])
    st.dataframe([{"Rank": i+1, **{label: f"{hits[i]} · grade {saved[q, hits[i]][0]}"
                  if i < len(hits) else "—" for m, label in METHODS.items()
                  for hits in [plan["runs"][q][m]]}} for i in range(k)], hide_index=True)
    st.subheader("How much does one question matter?")
    st.caption(f"Each row recomputes mean {metric}@{k} after omitting the named question. "
               "Compare the first row with the remaining rows to see whether the leader changes.")
    st.dataframe(sensitivity(rows, field), hide_index=True)

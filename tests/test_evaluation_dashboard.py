"""Fictional review sessions for the evaluation dashboard."""

import hashlib
import json
import sqlite3

import pytest

from dashboard.evaluation import METHODS, QUESTIONS, load_pilot, sensitivity
from patents.evaluation import aggregate, evaluate
from patents.semantic import MiniLM


def test_omitting_query_changes_leader():
    rows = {(q, m): {"ndcg": value} for q, scores in zip(QUESTIONS, [
        (0, 1, 0), (0, .5, .8), (0, .5, .8)])
            for m, value in zip(METHODS, scores)}
    full, first, *_ = sensitivity(rows, "ndcg")
    assert full["Semantic"] > full["Hybrid"]
    assert first["Hybrid"] > first["Semantic"]


def test_report_matches_grades_and_corpus(tmp_path):
    config = dict(model=MiniLM.identity, depth=20, k=60, cutoff=5, corpus_sha256="fictional")
    plan = dict(config, pool={q: ["demo"] for q in QUESTIONS},
                runs={q: {m: ["demo"] for m in METHODS} for q in QUESTIONS})
    payload = json.dumps(plan).encode()
    session = tmp_path / hashlib.sha256(payload).hexdigest()
    session.mkdir()
    (session / "plan.json").write_bytes(payload)
    with sqlite3.connect(session / "review.sqlite") as db:
        db.execute("CREATE TABLE judgments (query_id, publication_id, grade)")
        db.executemany("INSERT INTO judgments VALUES (?, 'demo', 2)", [(q,) for q in QUESTIONS])
    rows = evaluate(plan, {(q, "demo"): (2,) for q in QUESTIONS})
    report = dict(config, session=session.name, threshold=2, judgments=3, summary=aggregate(rows),
                  per_query={q: {m: rows[q, m] for m in METHODS} for q in QUESTIONS})
    raw = json.dumps(report).encode()
    file = session / f"pilot-{hashlib.sha256(raw).hexdigest()[:12]}.json"
    file.write_bytes(raw)
    assert load_pilot(file, "other") is None
    assert load_pilot(file, "fictional")[2] == 3
    with sqlite3.connect(session / "review.sqlite") as db:
        db.execute("UPDATE judgments SET grade=0")
    with pytest.raises(ValueError, match="grades"):
        load_pilot(file, "fictional")
    file.write_bytes(raw + b" ")
    with pytest.raises(ValueError, match="Report changed"):
        load_pilot(file, "fictional")

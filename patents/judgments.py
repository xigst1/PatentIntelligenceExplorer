"""Rank-blind pooled review with local, resumable SQLite judgments."""

import hashlib
import json
from random import Random
import sqlite3

from patents.hybrid import fuse

QUERIES = {
    "Q01": ("Detect emerging issues in customer support conversations",
            "Look for new or unusually frequent issues across customer interactions over time."),
    "Q02": ("Short text topic modeling",
            "Identify latent topics in short messages, even when individual texts are sparse."),
    "Q03": ("Group similar cloud service requests",
            "Cluster related cloud support tickets by the problems they describe."),
    "Q04": ("How can a contact center suggest replies to agents during a conversation?",
            "Generate or recommend a response based on an ongoing customer interaction."),
    "Q05": ("Contact center agent burnout prediction",
            "Detect or predict fatigue or burnout among support agents using work signals."),
    "Q06": ("How can a system tell that a customer is frustrated?",
            "Infer the customer's emotional state from an interaction."),
    "Q07": ("Video call queue management",
            "Manage waiting, prioritization or assignment for video calls."),
    "Q08": ("Expand a search query using related technical terms",
            "Add related terms to improve retrieval of technical documents."),
    "Q09": ("How can a company predict which customers will leave?",
            "Predict attrition of customers or subscribers, as distinct from employee turnover."),
    "Q10": ("Domain specific embeddings for text classification",
            "Use representations trained or adapted for a domain to classify text."),
}
RUBRIC = {
    0: "Unrelated to the information need.",
    1: "Shares a topic or setting but does not address the task.",
    2: "Addresses a useful part of the task or a closely related mechanism.",
    3: "Directly addresses the task with a specific mechanism.",
}


def make_pool(lexical, dense, queries=QUERIES, cutoff=5, depth=20, k=60, seed=42):
    if not 1 <= cutoff <= depth:
        raise ValueError("Require 1 <= cutoff <= candidate depth")
    pool, runs = {}, {}
    for qid, (text, _) in queries.items():
        a, b = [index.search(text, depth) for index in (lexical, dense)]
        lists = {"bm25": a, "dense": b, "hybrid": fuse([a, b], depth, k)}
        runs[qid] = {name: [h.publication_id for h in hits] for name, hits in lists.items()}
        ids = sorted({ids_i for ranking in runs[qid].values() for ids_i in ranking[:cutoff]})
        Random(f"{seed}:{qid}").shuffle(ids)
        pool[qid] = ids
    return dict(queries=queries, rubric=RUBRIC, cutoff=cutoff, depth=depth, k=k,
                seed=seed, pool=pool, runs=runs)


def corpus_hash(documents):
    texts = sorted((doc.publication_id, doc.title, doc.abstract) for doc in documents)
    return hashlib.sha256(json.dumps(texts).encode()).hexdigest()


def open_review(folder, plan, documents, model):
    """Bind grades to the exact text, model, rubric, pool and saved rankings."""
    fingerprint = corpus_hash(documents)
    metadata = dict(plan, model=model, corpus_sha256=fingerprint)
    payload = json.dumps(metadata, sort_keys=True, indent=2)
    path = folder / hashlib.sha256(payload.encode()).hexdigest()
    path.mkdir(parents=True, exist_ok=True)
    manifest = path / "plan.json"
    if not manifest.exists():
        manifest.write_text(payload)
    elif manifest.read_text() != payload:
        raise ValueError("Review plan differs from the saved plan")
    with sqlite3.connect(path / "review.sqlite") as db:
        db.execute("""CREATE TABLE IF NOT EXISTS judgments(
            query_id TEXT, publication_id TEXT, grade INTEGER CHECK(grade BETWEEN 0 AND 3),
            note TEXT, reviewer TEXT, updated_utc TEXT, PRIMARY KEY(query_id, publication_id))""")
    return path


def save_grade(path, qid, pub, grade, note="", reviewer="owner"):
    if type(grade) is not int or grade not in RUBRIC:
        raise ValueError("Grade must be an integer from 0 through 3")
    if pub not in json.loads((path / "plan.json").read_text())["pool"].get(qid, []):
        raise ValueError("Document outside the review pool")
    with sqlite3.connect(path / "review.sqlite") as db:
        db.execute("INSERT OR REPLACE INTO judgments VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP)",
                   (qid, pub, grade, note.strip(), reviewer))


def grades(path):
    with sqlite3.connect(path / "review.sqlite") as db:
        rows = db.execute("SELECT query_id, publication_id, grade, note FROM judgments")
        return {(q, pub): (grade, note) for q, pub, grade, note in rows}

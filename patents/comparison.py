"""Compare same-numbered A1 and B2 claim bodies within each US application."""

from difflib import SequenceMatcher
from html import escape
import re

from patents.features import measures

TOKEN = re.compile(r"\w+|[^\w\s]")


def normalize(body):
    return " ".join(body.split())


def matcher(before, after):
    return SequenceMatcher(None, TOKEN.findall(before), TOKEN.findall(after), autojunk=False)


def highlight(before, after):
    """Render escaped source text with separate deletion and insertion markers."""
    comparison = matcher(before, after)
    panes = []
    for side, (text, tag, color) in enumerate([
        (before, "del", "#ffd5d5"), (after, "ins", "#c6f6d5")
    ]):
        spans = list(TOKEN.finditer(text))
        cursor = 0
        chunks = []
        for op, i, j, k, l in comparison.get_opcodes():
            first, stop = (k, l) if side else (i, j)
            if op == "equal" or first == stop:
                continue
            start, end = spans[first].start(), spans[stop-1].end()
            chunks.append(escape(text[cursor:start]))
            chunks.append(f'<{tag} style="background:{color};color:#17212b">'
                          f'{escape(text[start:end])}</{tag}>')
            cursor = end
        panes.append("".join(chunks) + escape(text[cursor:]))
    return panes


def compare(db):
    """Only pair publications with parsed claim sections on both sides."""
    pairs = db.sql("""
        SELECT a.application_id, a.publication_id, b.publication_id
        FROM publications a JOIN publications b USING (application_id)
        WHERE a.publication_id LIKE 'US-%-A1' AND b.publication_id LIKE 'US-%-B2'
          AND a.application_id <> '' AND a.publication_date <= b.publication_date
        ORDER BY 1, 2, 3
    """).fetchall()
    db.execute("""CREATE OR REPLACE TEMP TABLE claim_differences(
        application_id VARCHAR, application_pub VARCHAR, grant_pub VARCHAR,
        claim_number INTEGER, status VARCHAR, before_text VARCHAR, after_text VARCHAR,
        char_delta INTEGER, word_delta INTEGER, similarity DOUBLE)""")
    rows = []
    for app, a, b in pairs:
        versions = [{n: None if canceled else normalize(body) for n, canceled, body in
                     db.execute("SELECT claim_number, canceled, body FROM claims WHERE publication_id = ?",
                                [pub]).fetchall()} for pub in (a, b)]
        left, right = versions
        if not left or not right:
            continue
        for n in sorted(left.keys() | right.keys()):
            old, new = left.get(n), right.get(n)
            metrics = (None, None, None)
            if n not in left:
                status = "grant only"
            elif n not in right:
                status = "application only"
            elif old is None or new is None:
                status = "canceled position"
            else:
                status = "unchanged" if old == new else "changed"
                metrics = (len(new)-len(old), measures(new)[0]-measures(old)[0],
                           matcher(old, new).ratio())
            rows.append((app, a, b, n, status, old, new, *metrics))
    if rows:
        db.executemany("INSERT INTO claim_differences VALUES (?,?,?,?,?,?,?,?,?,?)", rows)

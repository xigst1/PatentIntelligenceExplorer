"""Notebook grading card. No writes until the reviewer clicks Save."""

from html import escape, unescape

import ipywidgets as w

from patents.judgments import RUBRIC, grades, save_grade


def review_panel(path, plan, documents):
    docs = {doc.publication_id: doc for doc in documents}
    cards = [(qid, pub) for qid, ids in plan["pool"].items() for pub in ids]
    if not cards:
        return w.HTML("No candidates to review.")
    saved = grades(path)
    start = next((i for i, key in enumerate(cards) if key not in saved), 0)
    select = w.Dropdown(options=[(f"{q} · Card {i+1}", i) for i, (q, _) in enumerate(cards)],
                        value=start, description="Jump to")
    card = w.HTML()
    choice = w.ToggleButtons(options=[(str(n), n) for n in RUBRIC], value=None)
    note = w.Textarea(placeholder="Optional evidence or reason for your grade",
                      layout=w.Layout(width="95%"))
    save = w.Button(description="Save & next", button_style="success")
    skip = w.Button(description="Skip")
    previous = w.Button(description="Previous")
    message = w.HTML()

    def render(*_):
        i = select.value
        qid, pub = cards[i]
        question, intent = plan["queries"][qid]
        doc = docs[pub]
        grade, reason = saved.get((qid, pub), (None, ""))
        choice.value, note.value = grade, reason
        save.disabled = grade is None
        card.value = (
            f"<b>{len(saved)} / {len(cards)} graded</b> · "
            f"{'Unjudged' if grade is None else 'Saved grade '+str(grade)}"
            f"<h3>{escape(question)}</h3><p>{escape(intent)}</p><hr>"
            f"<h4>{escape(unescape(doc.title))}</h4><p>{escape(unescape(doc.abstract))}</p>"
            f"<small>{escape(pub)}</small>")
        message.value = ""

    def advance():
        for step in range(1, len(cards)+1):
            i = (select.value + step) % len(cards)
            if cards[i] not in saved:
                select.value = i
                return

    def submit(_):
        current = cards[select.value]
        save_grade(path, *current, choice.value, note.value)
        saved[current] = (choice.value, note.value)
        render()
        advance()
        message.value = "All cards graded." if len(saved) == len(cards) else "Saved locally."

    select.observe(render, names="value")
    choice.observe(lambda event: setattr(save, "disabled", event["new"] is None), names="value")
    save.on_click(submit)
    skip.on_click(lambda _: advance())
    previous.on_click(lambda _: setattr(select, "value", max(0, select.value - 1)))
    render()
    rubric = w.HTML("<br>".join(f"<b>{n}</b> · {text}" for n, text in RUBRIC.items()))
    return w.VBox([select, card, rubric, choice, note, w.HBox([previous, skip, save]), message])

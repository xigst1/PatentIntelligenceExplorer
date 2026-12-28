"""Exercise the dashboard with fictional publications and no model downloads."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

from dashboard.search import search_resource
from patents.retrieval import DEMO
from patents.semantic import MiniLM


def search_app():
    app = AppTest.from_file(str(Path(__file__).parents[1] / "app.py")).run()
    app.radio(key="workspace").set_value("Search").run()
    return app


def test_search_filters_and_navigation():
    app = search_app()
    app.text_input[0].set_value("feedback").run()
    app.multiselect(key="years").set_value([2026]).run()
    assert not app.exception
    assert [b.key for b in app.button if b.label == "Patent Explorer"] == [
        "open-Patent Explorer-DEMO-B2"]
    app.button(key="open-Patent Explorer-DEMO-B2").click().run()
    assert app.title[0].value == "Patent Explorer"
    assert app.selectbox[0].value == "DEMO-B2"
    app.radio(key="workspace").set_value("Search").run()
    assert app.text_input[0].value == "feedback"
    app.text_input[0].set_value("zzzznonexistent").run()
    assert any("No matches" in msg.value for msg in app.info)


def test_compare_without_encoder(monkeypatch):
    def offline(self):
        raise OSError("offline")

    monkeypatch.setattr(MiniLM, "__init__", offline)
    app = search_app()
    app.text_input[0].set_value("feedback").run()
    app.slider[0].set_value(1).run()
    app.radio(key="search_method").set_value("Compare").run()
    assert not app.exception and app.warning
    assert list(app.dataframe[0].value.columns) == ["Rank", "BM25"]
    assert len(app.dataframe[0].value) == 1


def test_shared_resource_is_lazy_and_corpus_specific():
    engine, _ = search_resource(DEMO)
    assert search_resource(DEMO)[0] is engine
    assert search_resource(DEMO[:2])[0] is not engine
    assert "dense" not in vars(engine)

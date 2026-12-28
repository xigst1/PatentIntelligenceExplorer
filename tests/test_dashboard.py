from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_dashboard_reruns_and_publication_selection():
    app = AppTest.from_file(str(Path(__file__).parents[1] / "app.py"))
    app.query_params["lab"] = "1"
    app.run()
    assert not app.exception
    assert [m.value for m in app.metric[-2:]] == ["1", "1"]
    app.button(key="rerun_lab").click().run()
    assert [m.value for m in app.metric[-2:]] == ["1", "2"]
    app.selectbox[0].select("DEMO-B2").run()
    for page in app.radio(key="workspace").options:
        app.radio(key="workspace").set_value(page).run()
        assert not app.exception
        assert app.title[0].value == page
        assert app.selectbox[0].value == "DEMO-B2"
        if page == "Patent Explorer":
            assert "topic similarity" in app.subheader[0].value


def test_snapshot_cache_and_switch(monkeypatch, tmp_path):
    import duckdb
    from dashboard import data

    monkeypatch.setattr(data, "ROOT", tmp_path)
    path = tmp_path / "bigquery-synthetic"
    path.mkdir()
    (path / "manifest.json").write_text("{}")
    with duckdb.connect() as db:
        db.sql("""SELECT 'TEST-A1' publication_id, 'TEST' application_id,
                  NULL::DATE publication_date, NULL::DATE grant_date""").write_parquet(str(path / "publications.parquet"))
        for field in ("title", "abstract"):
            db.sql("""SELECT 'TEST-A1' publication_id, 'en' AS language,
                      'Synthetic text' raw_text, false AS truncated""").write_parquet(
                str(path / f"{field}_localized.parquet"))
    app = AppTest.from_file(str(Path(__file__).parents[1] / "app.py"))
    app.query_params["lab"] = "1"
    app.run()
    app.radio[1].set_value(path.name).run()
    assert app.selectbox[0].value == "TEST-A1"
    loaded = app.text[0].value
    app.button(key="rerun_lab").click().run()
    assert app.text[0].value == loaded
    app.radio[1].set_value("Fictional demo").run()
    assert app.selectbox[0].value == "DEMO-A1"


def test_filtered_versions_and_empty_state():
    app = AppTest.from_file(str(Path(__file__).parents[1] / "app.py")).run()
    app.multiselect[0].set_value([2025]).run()
    assert app.metric[0].value == "1"
    app.multiselect[1].set_value(["DEMO-2"]).run()
    assert app.warning
    app.multiselect[1].set_value([]).run()
    app.radio(key="workspace").set_value("Patent Explorer").run()
    app.button[0].click().run()
    assert not app.exception
    assert app.selectbox[0].value == "DEMO-B2"
    assert not app.multiselect[0].value


def test_seed_links():
    from dashboard.explorer import source_url
    from patents.analytics import SEED_LINKS

    for pub, url in SEED_LINKS.items():
        assert source_url(pub) == url.split("#")[0]


def test_claim_navigation_and_canceled_position(monkeypatch):
    from dashboard import data, claims

    path = Path("bigquery-synthetic")
    pub = "US-12345678-B2"
    record = data.Publication("Synthetic", "Example", "TEST", None, None)
    monkeypatch.setattr(data, "snapshots", lambda: {path.name: path})
    monkeypatch.setattr(data, "read_snapshot", lambda _: ({pub: record}, "test"))
    rows = [dict(claim_number=n, canceled=n == 2, source_url=None, body=f"Body {n}",
                 word_count=2, semicolon_count=0, claim_type="unknown", dependency_depth=None)
            for n in (1, 2, 3)]
    edges = [dict(source_number=3, target_number=1)]
    monkeypatch.setattr(claims, "load_claims", lambda *_: (rows, edges, [], []))
    app = AppTest.from_file(str(Path(__file__).parents[1] / "app.py")).run()
    app.radio[1].set_value(path.name).run()
    app.radio(key="workspace").set_value("Claims").run()
    assert app.dataframe[0].value["Type"].tolist()[1] == "Canceled"
    app.button[0].click().run()
    assert next(w for w in app.selectbox if w.label == "Read claim number").value == 3
    app.button[0].click().run()
    assert next(w for w in app.selectbox if w.label == "Read claim number").value == 1
    assert not app.exception


def test_claim_manifest_mismatch(tmp_path):
    import pytest
    from dashboard.claims import load_claims

    snapshot = tmp_path / "snapshots" / "synthetic"
    target = tmp_path / "analytics" / snapshot.name / "m2-v1"
    snapshot.mkdir(parents=True)
    target.mkdir(parents=True)
    (snapshot / "manifest.json").write_text('{"source_sha256":"a"}')
    (target / "manifest.json").write_text('{"snapshot":"synthetic","source_sha256":"b"}')
    with pytest.raises(ValueError, match="mismatch"):
        load_claims(snapshot, "TEST")


def test_public_demo_without_snapshots(monkeypatch, tmp_path):
    from dashboard import data

    monkeypatch.setattr(data, "ROOT", tmp_path)
    app = AppTest.from_file(str(Path(__file__).parents[1] / "app.py")).run()
    assert not app.exception
    assert "rerun_lab" not in [b.key for b in app.button]
    assert len(app.metric) == 3
    app.button[0].click().run()
    assert app.title[0].value == "Patent Explorer"
    for page in ("Claims", "Citations", "Evaluation"):
        app.radio(key="workspace").set_value(page).run()
        assert app.info and not app.exception

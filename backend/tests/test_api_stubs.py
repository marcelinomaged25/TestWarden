"""The API exposes its routes; unimplemented ones fail loudly for now."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, raise_server_exceptions=False)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_languages_lists_python():
    r = client.get("/languages")
    assert r.status_code == 200
    ids = [a["id"] for a in r.json()]
    assert ids == ["python"]


def test_levels_lists_unit():
    r = client.get("/levels")
    assert r.status_code == 200
    levels = r.json()
    assert [lvl["id"] for lvl in levels] == ["unit"]
    assert levels[0]["active_test_types"] == ["behavior"]
    assert levels[0]["supports_mutation_gate"] is True


def test_projects_stub_not_implemented():
    r = client.post("/projects", json={"name": "x", "repo_url": "https://example.com/x", "language": "python"})
    assert r.status_code == 500  # NotImplementedError until stream 7 lands


def test_run_events_and_review_stubs_not_implemented():
    assert client.get("/runs/r1/events").status_code == 500
    r = client.post("/runs/r1/tests/t1/review", json={"review_status": "approved"})
    assert r.status_code == 500

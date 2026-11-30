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


def test_projects_stub_not_implemented():
    r = client.post("/projects", json={"name": "x", "repo_url": "https://example.com/x", "language": "python"})
    assert r.status_code == 500  # NotImplementedError until stream 7 lands

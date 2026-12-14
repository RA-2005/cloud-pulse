from fastapi.testclient import TestClient

from app import db
from app.main import app

client = TestClient(app)


def test_health_reports_ok_when_database_is_up(monkeypatch):
    # Replace the real DB check so this unit test needs no running Postgres.
    monkeypatch.setattr(db, "check_database", lambda: True)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_health_reports_database_unavailable(monkeypatch):
    monkeypatch.setattr(db, "check_database", lambda: False)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["database"] == "unavailable"

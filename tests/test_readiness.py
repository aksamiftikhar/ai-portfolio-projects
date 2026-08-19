"""Tests for the API readiness endpoint."""

from fastapi.testclient import TestClient

from apps.api.main import app
from apps.api.routes import readiness


client = TestClient(app)


def test_readiness_returns_ready_when_database_is_reachable(
    monkeypatch,
) -> None:
    monkeypatch.setattr(
        readiness,
        "check_database_connection",
        lambda engine: True,
    )

    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ready",
        "database": "reachable",
    }


def test_readiness_returns_503_when_database_check_returns_false(
    monkeypatch,
) -> None:
    monkeypatch.setattr(
        readiness,
        "check_database_connection",
        lambda engine: False,
    )

    response = client.get("/ready")

    assert response.status_code == 503
    assert response.json() == {
        "detail": "Database readiness check failed.",
    }


def test_readiness_returns_503_when_database_raises_exception(
    monkeypatch,
) -> None:
    def raise_database_error(engine):
        raise RuntimeError("database unavailable")

    monkeypatch.setattr(
        readiness,
        "check_database_connection",
        raise_database_error,
    )

    response = client.get("/ready")

    assert response.status_code == 503
    assert response.json() == {
        "detail": "Database is unavailable.",
    }

"""Tests for system-level API endpoints."""

from fastapi.testclient import TestClient

from apps.api.dependencies import get_platform_status_service
from apps.api.main import app


client = TestClient(app)


def test_health_check_returns_healthy_status() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_application_info_returns_public_metadata() -> None:
    response = client.get("/info")
    body = response.json()

    assert response.status_code == 200
    assert body["name"] == "AI Portfolio Platform"
    assert body["environment"] == "development"
    assert isinstance(body["debug"], bool)
    assert body["version"] == "0.1.0"


def test_unknown_route_returns_not_found() -> None:
    response = client.get("/does-not-exist")

    assert response.status_code == 404
    assert response.json() == {"detail": "Not Found"}


class FakePlatformStatusService:
    """Controlled service implementation used by API tests."""

    def get_health_status(self) -> dict[str, str]:
        """Return a distinctive test response."""
        return {"status": "dependency-overridden"}

    def get_application_info(
        self,
        version: str,
    ) -> dict[str, object]:
        """Return controlled application information."""
        return {
            "name": "Injected Test Platform",
            "environment": "test",
            "debug": False,
            "version": version,
        }


def test_health_check_uses_overridden_dependency() -> None:
    fake_service = FakePlatformStatusService()

    app.dependency_overrides[
        get_platform_status_service
    ] = lambda: fake_service

    try:
        response = client.get("/health")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json() == {
        "status": "dependency-overridden"
    }

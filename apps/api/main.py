"""FastAPI entry point for the AI Portfolio Platform."""

from typing import Any

from fastapi import FastAPI

from packages.core.config import get_settings


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Backend API for the Applied AI Engineering portfolio.",
)


@app.get(
    "/health",
    tags=["system"],
    summary="Check application health",
)
def health_check() -> dict[str, str]:
    """Return the basic health status of the API."""
    return {"status": "healthy"}


@app.get(
    "/info",
    tags=["system"],
    summary="Get application information",
)
def application_info() -> dict[str, Any]:
    """Return non-sensitive application metadata."""
    return {
        "name": settings.app_name,
        "environment": settings.environment,
        "debug": settings.debug,
        "version": app.version,
    }
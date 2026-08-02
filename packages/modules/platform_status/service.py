"""Application logic for reporting the platform status."""

from packages.core.config import get_settings


def get_platform_status() -> dict[str, object]:
    """
    Return safe, non-secret information about the running platform.

    This function represents application-layer logic. It uses the shared
    configuration facilities provided by the core layer.
    """
    settings = get_settings()

    return {
        "status": "ok",
        "application": settings.app_name,
        "environment": settings.environment,
        "debug": settings.debug,
    }

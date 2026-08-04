"""Application logic for reporting platform information."""

from packages.core.config import AppSettings


class PlatformStatusService:
    """Provide public information about the running platform."""

    def __init__(self, settings: AppSettings) -> None:
        """
        Initialize the service with validated application settings.

        The service receives its dependency rather than creating or
        retrieving the dependency itself.
        """
        self._settings = settings

    def get_health_status(self) -> dict[str, str]:
        """Return the basic health status of the platform."""
        return {"status": "healthy"}

    def get_application_info(
        self,
        version: str,
    ) -> dict[str, object]:
        """Return non-sensitive application metadata."""
        return {
            "name": self._settings.app_name,
            "environment": self._settings.environment,
            "debug": self._settings.debug,
            "version": version,
        }

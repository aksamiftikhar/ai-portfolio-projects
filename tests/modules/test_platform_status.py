from packages.core.config import AppSettings
from packages.modules.platform_status import PlatformStatusService


def test_health_status_reports_healthy() -> None:
    settings = AppSettings()
    service = PlatformStatusService(settings=settings)

    result = service.get_health_status()

    assert result == {"status": "healthy"}


def test_application_info_uses_injected_settings() -> None:
    settings = AppSettings(
        app_name="Test Portfolio Platform",
        environment="test",
        debug=True,
    )
    service = PlatformStatusService(settings=settings)

    result = service.get_application_info(version="9.8.7")

    assert result == {
        "name": "Test Portfolio Platform",
        "environment": "test",
        "debug": True,
        "version": "9.8.7",
    }

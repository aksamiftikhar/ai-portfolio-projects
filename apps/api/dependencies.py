"""Dependency providers used by FastAPI route handlers."""

from typing import Annotated

from fastapi import Depends

from packages.core.config import AppSettings, get_settings
from packages.modules.platform_status import PlatformStatusService


SettingsDependency = Annotated[
    AppSettings,
    Depends(get_settings),
]


def get_platform_status_service(
    settings: SettingsDependency,
) -> PlatformStatusService:
    """Create a platform-status service with validated settings."""
    return PlatformStatusService(settings=settings)


PlatformStatusServiceDependency = Annotated[
    PlatformStatusService,
    Depends(get_platform_status_service),
]

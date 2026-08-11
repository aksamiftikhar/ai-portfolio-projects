"""Dependency providers used by FastAPI route handlers."""

from typing import Annotated

from fastapi import Depends

from packages.core.config import AppSettings, get_settings
from packages.modules.platform_status import PlatformStatusService
from packages.modules.file_inspection.service import FileInspectionService
from packages.modules.text_inspection.service import TextInspectionService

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

def get_file_inspection_service() -> FileInspectionService:
    return FileInspectionService()


FileInspectionServiceDependency = Annotated[
    FileInspectionService,
    Depends(get_file_inspection_service),
]

def get_text_inspection_service() -> TextInspectionService:
    return TextInspectionService()

TextInspectionServiceDependency = Annotated[
    TextInspectionService,
    Depends(get_text_inspection_service),    
]
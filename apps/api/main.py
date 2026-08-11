"""FastAPI entry point for the AI Portfolio Platform."""

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from apps.api.routes.files import router as files_router
from apps.api.routes.text import router as text_router

from apps.api.dependencies import PlatformStatusServiceDependency

from apps.api.error_handlers import request_validation_error_handler, file_too_large_handler, unsupported_file_type_handler
from packages.modules.file_inspection.exceptions import FileTooLargeError, UnsupportedFileTypeError
from apps.api.schemas.errors import ValidationErrorResponse

from apps.api.schemas.text import (
    TextInspectionRequest,
    TextInspectionResponse,
)
from packages.core.config import get_settings




settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Backend API for the Applied AI Engineering portfolio.",
)
app.include_router(files_router)
app.include_router(text_router)

app.add_exception_handler(
    RequestValidationError,
    request_validation_error_handler,
)

app.add_exception_handler(
    FileTooLargeError,
    file_too_large_handler,
)

app.add_exception_handler(
    UnsupportedFileTypeError,
    unsupported_file_type_handler,
)

app.add_exception_handler(
    TextInsepectionValidationError,
    text_inspection_validation_error_handler,
)

app.add_exception_handler(
    TextInspectionSummarizationError,
    text_inspection_summarization_error_handler,
)

@app.get(
    "/health",
    tags=["system"],
    summary="Check application health",
)
def health_check(
    service: PlatformStatusServiceDependency,
) -> dict[str, str]:
    """Return the basic health status of the API."""
    return service.get_health_status()


@app.get(
    "/info",
    tags=["system"],
    summary="Get application information",
)
def application_info(
    service: PlatformStatusServiceDependency,
) -> dict[str, object]:
    """Return non-sensitive application metadata."""
    return service.get_application_info(version=app.version)


@app.post(
    "/text/inspect",
    response_model=TextInspectionResponse,
    responses={
        422: {
            "model": ValidationErrorResponse,
            "description": "Request validation failed",
        }
    },
    tags=["text"],
    summary="Inspect text",
)

def inspect_text(
    request: TextInspectionRequest,
) -> TextInspectionResponse:
    """Calculate basic statistics for submitted text."""
    word_count = len(request.text.split())

    return TextInspectionResponse(
        text=request.text,
        character_count=len(request.text),
        word_count=word_count,
        within_word_limit=word_count <= request.max_words,
    )

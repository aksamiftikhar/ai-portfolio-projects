"""Global exception handlers for the public API."""

from typing import Any

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from apps.api.schemas.errors import (
    ValidationErrorDetails,
    ValidationErrorResponse,
    ValidationIssue,
)

from packages.modules.file_inspection.exceptions import (
    FileTooLargeError,
    UnsupportedFileTypeError,
)

def _format_field_location(location: tuple[Any, ...]) -> str:
    """Convert a Pydantic error location into a readable field path."""
    parts = [str(part) for part in location if part != "body"]
    return ".".join(parts) or "body"


async def request_validation_error_handler(
    _request: Request,
    exception: RequestValidationError,
) -> JSONResponse:
    """Return a stable public response for request-validation errors."""
    issues = [
        ValidationIssue(
            field=_format_field_location(error["loc"]),
            message=error["msg"],
            error_type=error["type"],
        )
        for error in exception.errors()
    ]

    response = ValidationErrorResponse(
        error=ValidationErrorDetails(
            code="request_validation_error",
            message="The request contains invalid data.",
            details=issues,
        )
    )

    return JSONResponse(
        status_code=422,
        content=response.model_dump(),
    )

async def file_too_large_handler(
    request: Request,
    exc: FileTooLargeError,
) -> JSONResponse:
    return JSONResponse(
        status_code=413,
        content={
            "code": "file_too_large",
            "message": str(exc),
            "details": None,
        },
    )


async def unsupported_file_type_handler(
    request: Request,
    exc: UnsupportedFileTypeError,
) -> JSONResponse:
    return JSONResponse(
        status_code=415,
        content={
            "code": "unsupported_file_type",
            "message": str(exc),
            "details": None,
        },
    )
    
async def text_inspection_validation_error_handler(
    request: Request,
    exc: TextInsepectionValidationError,
) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={
            "code": "text_inspection_validation_error",
            "message": str(exc),
            "details": None,
        },
    )

async def text_inspection_summarization_error_handler(
    request: Request,
    exc: TextInspectionSummarizationError,
) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={
            "code": "text_inspection_summarization_error",
            "message": str(exc),
            "details": None,
        },
    )
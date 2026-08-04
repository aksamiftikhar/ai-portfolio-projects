"""Schemas for public API error responses."""

from pydantic import BaseModel


class ValidationIssue(BaseModel):
    """One invalid field reported to the API client."""

    field: str
    message: str
    error_type: str


class ValidationErrorDetails(BaseModel):
    """Information describing a request-validation failure."""

    code: str
    message: str
    details: list[ValidationIssue]


class ValidationErrorResponse(BaseModel):
    """Public response returned for invalid requests."""

    error: ValidationErrorDetails

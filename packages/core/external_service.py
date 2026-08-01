from typing import Any

from packages.core.exceptions import ExternalServiceError


def normalize_status_code(raw_status: Any) -> int:
    """
    Convert an external status value into a valid HTTP status code.

    Low-level conversion failures are translated into an
    application-specific exception.
    """
    try:
        status_code = int(raw_status)
    except (TypeError, ValueError) as exc:
        raise ExternalServiceError(
            "External service returned an invalid status code."
        ) from exc

    if not 100 <= status_code <= 599:
        raise ExternalServiceError(
            "External service returned an out-of-range status code."
        )

    return status_code

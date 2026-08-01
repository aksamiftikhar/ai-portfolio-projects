import logging

from packages.core.config import get_settings
from packages.core.exceptions import ExternalServiceError
from packages.core.external_service import normalize_status_code
from packages.core.logging_config import setup_logging


def main() -> None:
    settings = get_settings()
    setup_logging(settings)

    logger = logging.getLogger("portfolio.exception_demo")

    raw_status = "not-a-number"

    try:
        normalize_status_code(raw_status)
    except ExternalServiceError as exc:
        logger.exception(
            "External response processing failed",
            extra={
                "event": "external_response_processing_failed",
                "error_code": exc.error_code,
                "public_message": exc.public_message,
            },
        )


if __name__ == "__main__":
    main()

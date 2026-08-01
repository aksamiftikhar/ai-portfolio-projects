import logging

from packages.core.config import get_settings
from packages.core.logging_config import setup_logging


def main() -> None:
    settings = get_settings()
    setup_logging(settings)

    logger = logging.getLogger("portfolio.logging_demo")

    logger.debug(
        "Detailed diagnostic information",
        extra={
            "event": "diagnostic_check",
        },
    )

    logger.info(
        "Application started",
        extra={
            "event": "application_started",
            "debug_enabled": settings.debug,
            "timeout_seconds": (
                settings.request_timeout_seconds
            ),
        },
    )

    logger.warning(
        "External service response was slow",
        extra={
            "event": "slow_external_response",
            "service": "jsonplaceholder",
            "duration_ms": 1250,
            "threshold_ms": 1000,
        },
    )


if __name__ == "__main__":
    main()

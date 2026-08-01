import json
import logging
import sys
from datetime import datetime, timezone
from typing import Any

from packages.core.config import AppSettings


STANDARD_LOG_RECORD_FIELDS = {
    "args",
    "asctime",
    "created",
    "exc_info",
    "exc_text",
    "filename",
    "funcName",
    "levelname",
    "levelno",
    "lineno",
    "module",
    "msecs",
    "message",
    "msg",
    "name",
    "pathname",
    "process",
    "processName",
    "relativeCreated",
    "stack_info",
    "thread",
    "threadName",
    "taskName",
}


def _make_json_safe(value: Any) -> Any:
    """
    Return the value unchanged when JSON can serialize it.

    Otherwise, convert it to a string so that logging itself
    does not fail because of a non-serializable object.
    """
    try:
        json.dumps(value)
        return value
    except (TypeError, ValueError):
        return str(value)


class JsonFormatter(logging.Formatter):
    """Convert each Python log record into one JSON object."""

    def __init__(
        self,
        *,
        application_name: str,
        environment: str,
    ) -> None:
        super().__init__()

        self.application_name = application_name
        self.environment = environment

    def format(self, record: logging.LogRecord) -> str:
        log_data: dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc)
            .isoformat(timespec="milliseconds")
            .replace("+00:00", "Z"),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "application": self.application_name,
            "environment": self.environment,
        }

        # Add custom fields supplied through logging's `extra`.
        for key, value in record.__dict__.items():
            if (
                key not in STANDARD_LOG_RECORD_FIELDS
                and not key.startswith("_")
                and key not in log_data
            ):
                log_data[key] = _make_json_safe(value)

        if record.exc_info:
            log_data["exception"] = self.formatException(
                record.exc_info
            )

        if record.stack_info:
            log_data["stack"] = self.formatStack(
                record.stack_info
            )

        return json.dumps(
            log_data,
            ensure_ascii=False,
            separators=(",", ":"),
        )


def setup_logging(settings: AppSettings) -> None:
    """
    Configure the application's root logger.

    `force=True` removes any previously installed handlers,
    preventing duplicate log lines during development.
    """
    handler = logging.StreamHandler(sys.stdout)

    handler.setFormatter(
        JsonFormatter(
            application_name=settings.app_name,
            environment=settings.environment,
        )
    )

    logging.basicConfig(
        level=settings.log_level,
        handlers=[handler],
        force=True,
    )

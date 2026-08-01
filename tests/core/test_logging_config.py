import json
import logging

from packages.core.logging_config import JsonFormatter


def test_json_formatter_produces_structured_log() -> None:
    formatter = JsonFormatter(
        application_name="Test Application",
        environment="test",
    )

    record = logging.LogRecord(
        name="test.logger",
        level=logging.INFO,
        pathname=__file__,
        lineno=10,
        msg="Request completed",
        args=(),
        exc_info=None,
    )

    record.event = "request_completed"
    record.status_code = 200

    output = formatter.format(record)
    log_data = json.loads(output)

    assert log_data["level"] == "INFO"
    assert log_data["logger"] == "test.logger"
    assert log_data["message"] == "Request completed"
    assert log_data["application"] == "Test Application"
    assert log_data["environment"] == "test"
    assert log_data["event"] == "request_completed"
    assert log_data["status_code"] == 200

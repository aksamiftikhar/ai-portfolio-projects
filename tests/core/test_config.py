import pytest
from pydantic import ValidationError

from packages.core.config import AppSettings


def test_environment_values_are_converted_to_types(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("APP_DEBUG", "true")
    monkeypatch.setenv(
        "APP_REQUEST_TIMEOUT_SECONDS",
        "3.5",
    )

    settings = AppSettings(_env_file=None)

    assert settings.debug is True
    assert settings.request_timeout_seconds == 3.5
    assert isinstance(settings.debug, bool)
    assert isinstance(
        settings.request_timeout_seconds,
        float,
    )


def test_invalid_timeout_fails_validation() -> None:
    with pytest.raises(ValidationError):
        AppSettings(
            _env_file=None,
            request_timeout_seconds=0,
        )


def test_safe_summary_does_not_expose_secret() -> None:
    secret = "demo-secret-token"

    settings = AppSettings(
        _env_file=None,
        external_api_token=secret,
    )

    summary = settings.safe_summary()

    assert secret not in str(summary)
    assert summary["external_api_token_configured"] is True

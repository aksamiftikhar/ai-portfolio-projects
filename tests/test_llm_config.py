import pytest
from pydantic import ValidationError

from packages.core.config import AppSettings


def test_llm_settings_have_safe_defaults() -> None:
    settings = AppSettings(_env_file=None)

    assert settings.llm_provider == "gemini"
    assert settings.llm_model == "gemini-3.6-flash"
    assert settings.llm_max_output_tokens == 1024
    assert settings.gemini_api_key is None
    assert settings.openai_api_key is None


def test_llm_settings_load_from_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("APP_LLM_PROVIDER", "openai")
    monkeypatch.setenv("APP_LLM_MODEL", "test-model")
    monkeypatch.setenv(
        "APP_LLM_MAX_OUTPUT_TOKENS",
        "1024",
    )
    monkeypatch.setenv(
        "APP_GEMINI_API_KEY",
        "secret-gemini-key",
    )
    monkeypatch.setenv(
        "APP_OPENAI_API_KEY",
        "secret-openai-key",
    )

    settings = AppSettings(_env_file=None)

    assert settings.llm_provider == "openai"
    assert settings.llm_model == "test-model"
    assert settings.llm_max_output_tokens == 1024

    assert settings.gemini_api_key is not None
    assert (
        settings.gemini_api_key.get_secret_value()
        == "secret-gemini-key"
    )

    assert settings.openai_api_key is not None
    assert (
        settings.openai_api_key.get_secret_value()
        == "secret-openai-key"
    )


def test_llm_provider_is_validated() -> None:
    with pytest.raises(ValidationError):
        AppSettings(
            _env_file=None,
            llm_provider="unsupported",  # type: ignore[arg-type]
        )


def test_llm_output_token_limit_is_validated() -> None:
    with pytest.raises(ValidationError):
        AppSettings(
            _env_file=None,
            llm_max_output_tokens=0,
        )


def test_safe_summary_never_exposes_api_keys() -> None:
    settings = AppSettings(
        _env_file=None,
        gemini_api_key="secret-gemini-key",
        openai_api_key="secret-openai-key",
    )

    summary = settings.safe_summary()

    assert summary["gemini_api_key_configured"] is True
    assert summary["openai_api_key_configured"] is True

    assert "gemini_api_key" not in summary
    assert "openai_api_key" not in summary
    assert "secret-gemini-key" not in str(summary)
    assert "secret-openai-key" not in str(summary)
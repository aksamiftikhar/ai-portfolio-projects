import pytest
from pydantic import ValidationError

from packages.core.config import AppSettings


def test_llm_settings_have_safe_defaults() -> None:
    settings = AppSettings(_env_file=None)

    assert settings.llm_provider == "openai"
    assert settings.llm_model == "gpt-5.6-luna"
    assert settings.llm_max_output_tokens == 300
    assert settings.openai_api_key is None


def test_llm_settings_load_from_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("APP_LLM_MODEL", "test-model")
    monkeypatch.setenv("APP_LLM_MAX_OUTPUT_TOKENS", "512")
    monkeypatch.setenv("APP_OPENAI_API_KEY", "secret-test-key")

    settings = AppSettings(_env_file=None)

    assert settings.llm_model == "test-model"
    assert settings.llm_max_output_tokens == 512
    assert settings.openai_api_key is not None
    assert (
        settings.openai_api_key.get_secret_value()
        == "secret-test-key"
    )


def test_llm_output_token_limit_is_validated() -> None:
    with pytest.raises(ValidationError):
        AppSettings(
            _env_file=None,
            llm_max_output_tokens=0,
        )


def test_safe_summary_never_exposes_api_key() -> None:
    settings = AppSettings(
        _env_file=None,
        openai_api_key="secret-test-key",
    )

    summary = settings.safe_summary()

    assert summary["openai_api_key_configured"] is True
    assert "openai_api_key" not in summary
    assert "secret-test-key" not in str(summary)
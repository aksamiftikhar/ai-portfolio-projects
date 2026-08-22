from unittest.mock import MagicMock

import pytest

import packages.core.llm.factory as factory_module
from packages.core.config import AppSettings
from packages.core.llm.factory import create_llm_provider


def test_factory_constructs_gemini_provider(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    fake_provider = object()

    gemini_constructor = MagicMock(
        return_value=fake_provider,
    )
    openai_constructor = MagicMock()

    monkeypatch.setattr(
        factory_module,
        "GeminiProvider",
        gemini_constructor,
    )
    monkeypatch.setattr(
        factory_module,
        "OpenAIProvider",
        openai_constructor,
    )

    settings = AppSettings(
        _env_file=None,
        llm_provider="gemini",
        llm_model="gemini-3.6-flash",
    )

    result = create_llm_provider(settings)

    assert result is fake_provider
    gemini_constructor.assert_called_once_with(settings)
    openai_constructor.assert_not_called()


def test_factory_constructs_openai_provider(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    fake_provider = object()

    gemini_constructor = MagicMock()
    openai_constructor = MagicMock(
        return_value=fake_provider,
    )

    monkeypatch.setattr(
        factory_module,
        "GeminiProvider",
        gemini_constructor,
    )
    monkeypatch.setattr(
        factory_module,
        "OpenAIProvider",
        openai_constructor,
    )

    settings = AppSettings(
        _env_file=None,
        llm_provider="openai",
        llm_model="gpt-5.6-luna",
    )

    result = create_llm_provider(settings)

    assert result is fake_provider
    openai_constructor.assert_called_once_with(settings)
    gemini_constructor.assert_not_called()
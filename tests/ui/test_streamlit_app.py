from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from apps.ui.api_client import (
    APIClientError,
    PortfolioAPIClient,
    TextInspectionResult,
)


APP_PATH = (
    Path(__file__).resolve().parents[2]
    / "apps"
    / "ui"
    / "streamlit_app.py"
)


def create_app_test() -> AppTest:
    return AppTest.from_file(
        APP_PATH,
        default_timeout=5,
    ).run()


def test_app_renders_initial_state() -> None:
    app = create_app_test()

    assert app.title[0].value == "AI Portfolio Platform"
    assert app.subheader[0].value == "Text Inspection"
    assert app.session_state["successful_inspections"] == 0


def test_empty_text_is_rejected_without_calling_api(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def unexpected_call(
        self: PortfolioAPIClient,
        *,
        text: str,
        max_words: int,
    ) -> TextInspectionResult:
        raise AssertionError("API client should not be called.")

    monkeypatch.setattr(
        PortfolioAPIClient,
        "inspect_text",
        unexpected_call,
    )

    app = create_app_test()

    app.button[0].click().run()

    assert app.error[0].value == "Text is required."
    assert app.session_state["successful_inspections"] == 0


def test_valid_submission_uses_api_client_and_displays_result(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    captured: dict[str, object] = {}

    def fake_inspect_text(
        self: PortfolioAPIClient,
        *,
        text: str,
        max_words: int,
    ) -> TextInspectionResult:
        captured["text"] = text
        captured["max_words"] = max_words

        return TextInspectionResult(
            text=text,
            character_count=22,
            word_count=3,
            within_word_limit=True,
        )

    monkeypatch.setattr(
        PortfolioAPIClient,
        "inspect_text",
        fake_inspect_text,
    )

    app = create_app_test()

    app.text_area[0].set_value(
        "Hello machine learning"
    )
    app.number_input[0].set_value(100)
    app.button[0].click().run()

    assert captured == {
        "text": "Hello machine learning",
        "max_words": 100,
    }

    assert (
        app.success[0].value
        == "Text inspected successfully."
    )

    assert any(
        element.value == "Characters: 22"
        for element in app.markdown
    )

    assert any(
        element.value == "Words: 3"
        for element in app.markdown
    )

    assert app.session_state["successful_inspections"] == 1


def test_word_limit_warning_comes_from_api_result(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_inspect_text(
        self: PortfolioAPIClient,
        *,
        text: str,
        max_words: int,
    ) -> TextInspectionResult:
        return TextInspectionResult(
            text=text,
            character_count=len(text),
            word_count=6,
            within_word_limit=False,
        )

    monkeypatch.setattr(
        PortfolioAPIClient,
        "inspect_text",
        fake_inspect_text,
    )

    app = create_app_test()

    app.text_area[0].set_value(
        "Machine learning systems require careful validation."
    )
    app.number_input[0].set_value(4)
    app.button[0].click().run()

    assert (
        app.warning[0].value
        == "The text exceeds the requested word limit."
    )


def test_api_failure_is_shown_without_incrementing_count(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_inspect_text(
        self: PortfolioAPIClient,
        *,
        text: str,
        max_words: int,
    ) -> TextInspectionResult:
        raise APIClientError(
            "Unable to communicate with the API."
        )

    monkeypatch.setattr(
        PortfolioAPIClient,
        "inspect_text",
        fake_inspect_text,
    )

    app = create_app_test()

    app.text_area[0].set_value("Hello")
    app.button[0].click().run()

    assert (
        app.error[0].value
        == "Unable to communicate with the API."
    )
    assert app.session_state["successful_inspections"] == 0


def test_successful_inspection_count_persists_across_reruns(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_inspect_text(
        self: PortfolioAPIClient,
        *,
        text: str,
        max_words: int,
    ) -> TextInspectionResult:
        return TextInspectionResult(
            text=text,
            character_count=len(text),
            word_count=len(text.split()),
            within_word_limit=True,
        )

    monkeypatch.setattr(
        PortfolioAPIClient,
        "inspect_text",
        fake_inspect_text,
    )

    app = create_app_test()

    app.text_area[0].set_value("First valid inspection")
    app.button[0].click().run()

    app.text_area[0].set_value("Second valid inspection")
    app.button[0].click().run()

    assert app.session_state["successful_inspections"] == 2

from pathlib import Path

from streamlit.testing.v1 import AppTest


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


def test_empty_text_is_rejected() -> None:
    app = create_app_test()

    app.button[0].click().run()

    assert app.error[0].value == "Text is required."
    assert app.session_state["successful_inspections"] == 0


def test_valid_text_increments_successful_inspections() -> None:
    app = create_app_test()

    app.text_area[0].set_value("Hello machine learning")
    app.button[0].click().run()

    assert app.success[0].value == "Text inspected successfully."
    assert app.session_state["successful_inspections"] == 1
    assert any(
        element.value == "Words: 3"
        for element in app.markdown
    )


def test_successful_inspection_count_persists_across_reruns() -> None:
    app = create_app_test()

    app.text_area[0].set_value("First valid inspection")
    app.button[0].click().run()

    app.text_area[0].set_value("Second valid inspection")
    app.button[0].click().run()

    assert app.session_state["successful_inspections"] == 2

import streamlit as st

from apps.ui.api_client import (
    APIClientError,
    APIRequestError,
    PortfolioAPIClient,
)
from packages.core.config import get_settings


@st.cache_resource
def get_api_client() -> PortfolioAPIClient:
    """Create and reuse the backend API client."""
    settings = get_settings()

    return PortfolioAPIClient(
        base_url=str(settings.portfolio_api_base_url),
        timeout_seconds=settings.request_timeout_seconds,
    )

st.set_page_config(
    page_title="AI Portfolio Platform",
    page_icon="🤖",
)

api_client = get_api_client()

if "successful_inspections" not in st.session_state:
    st.session_state.successful_inspections = 0


st.title("AI Portfolio Platform")
st.write("Streamlit interface for the AI Portfolio Platform.")

st.subheader("Text Inspection")

with st.form("text_inspection_form"):
    text = st.text_area(
        "Text",
        placeholder="Enter text to inspect...",
        height=180,
    )

    max_words = st.number_input(
        "Maximum words",
        min_value=1,
        max_value=1000,
        value=100,
        step=1,
    )

    submitted = st.form_submit_button("Inspect")


if submitted:
    cleaned_text = text.strip()

    if not cleaned_text:
        st.error("Text is required.")

    elif len(cleaned_text) > 5000:
        st.error("Text must contain at most 5000 characters.")

    else:
        try:
            result = api_client.inspect_text(
                text=cleaned_text,
                max_words=int(max_words),
            )

        except APIRequestError as exc:
            st.error(str(exc))

        except APIClientError as exc:
            st.error(str(exc))

        else:
            st.session_state.successful_inspections += 1

            st.success("Text inspected successfully.")

            st.write(
                f"Characters: {result.character_count}"
            )
            st.write(
                f"Words: {result.word_count}"
            )

            if result.within_word_limit:
                st.success("The text is within the requested word limit.")
            else:
                st.warning(
                    "The text exceeds the requested word limit."
                )

st.metric(
    "Successful inspections",
    st.session_state.successful_inspections,
)
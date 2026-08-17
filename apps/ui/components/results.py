import streamlit as st


def render_result(
    content: str,
    *,
    title: str = "Result",
    empty_message: str = "No result available.",
) -> None:
    """Render a titled text result with a consistent empty state."""

    st.subheader(title)

    if not content.strip():
        st.info(empty_message)
        return

    st.write(content)

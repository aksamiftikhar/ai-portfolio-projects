import streamlit as st


def render_download_button(
    data: str | bytes,
    *,
    file_name: str,
    label: str = "Download",
    mime: str = "text/plain",
    key: str | None = None,
) -> None:
    """Render a reusable download button."""

    st.download_button(
        label=label,
        data=data,
        file_name=file_name,
        mime=mime,
        key=key,
    )

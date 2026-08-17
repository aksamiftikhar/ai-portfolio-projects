from collections.abc import Sequence

import streamlit as st
from streamlit.runtime.uploaded_file_manager import UploadedFile


def render_file_uploader(
    label: str,
    *,
    accepted_types: Sequence[str] | None = None,
    help_text: str | None = None,
    key: str | None = None,
) -> UploadedFile | None:
    """Render a reusable single-file uploader."""

    return st.file_uploader(
        label,
        type=list(accepted_types) if accepted_types is not None else None,
        help=help_text,
        key=key,
        accept_multiple_files=False,
    )
from collections.abc import Sequence
from dataclasses import dataclass

import streamlit as st


@dataclass(frozen=True)
class CitationItem:
    source: str
    page: int | None = None
    score: float | None = None


def render_citations(
    citations: Sequence[CitationItem],
    *,
    title: str = "Sources",
) -> None:
    """Render source citations consistently."""

    if not citations:
        return

    st.subheader(title)

    for citation in citations:
        details: list[str] = [citation.source]

        if citation.page is not None:
            details.append(f"page {citation.page}")

        if citation.score is not None:
            details.append(f"score {citation.score:.2f}")

        st.markdown(f"- {' · '.join(details)}")

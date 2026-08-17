from collections.abc import Sequence
from dataclasses import dataclass

import streamlit as st


@dataclass(frozen=True)
class MetricItem:
    label: str
    value: str | int | float
    delta: str | int | float | None = None


def render_metrics(metrics: Sequence[MetricItem]) -> None:
    """Render metrics in evenly spaced Streamlit columns."""

    if not metrics:
        return

    columns = st.columns(len(metrics))

    for column, metric in zip(columns, metrics, strict=True):
        column.metric(
            label=metric.label,
            value=metric.value,
            delta=metric.delta,
        )
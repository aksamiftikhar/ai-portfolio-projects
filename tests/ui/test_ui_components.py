from unittest.mock import MagicMock, call, patch

from apps.ui.components import (
    CitationItem,
    MetricItem,
    render_citations,
    render_download_button,
    render_file_uploader,
    render_metrics,
    render_result,
)


@patch("apps.ui.components.upload.st.file_uploader")
def test_render_file_uploader_forwards_configuration(mock_file_uploader):
    mock_file_uploader.return_value = None

    result = render_file_uploader(
        "Upload document",
        accepted_types=("pdf", "txt"),
        help_text="Choose a document.",
        key="document-upload",
    )

    assert result is None
    mock_file_uploader.assert_called_once_with(
        "Upload document",
        type=["pdf", "txt"],
        help="Choose a document.",
        key="document-upload",
        accept_multiple_files=False,
    )


@patch("apps.ui.components.results.st")
def test_render_result_displays_content(mock_st):
    render_result("Generated answer", title="Answer")

    mock_st.subheader.assert_called_once_with("Answer")
    mock_st.write.assert_called_once_with("Generated answer")
    mock_st.info.assert_not_called()


@patch("apps.ui.components.results.st")
def test_render_result_displays_empty_state(mock_st):
    render_result("   ", empty_message="Nothing to display.")

    mock_st.subheader.assert_called_once_with("Result")
    mock_st.info.assert_called_once_with("Nothing to display.")
    mock_st.write.assert_not_called()


@patch("apps.ui.components.citations.st")
def test_render_citations_formats_optional_metadata(mock_st):
    render_citations(
        [
            CitationItem(
                source="annual_report.pdf",
                page=17,
                score=0.914,
            ),
            CitationItem(source="policy.txt"),
        ]
    )

    mock_st.subheader.assert_called_once_with("Sources")

    assert mock_st.markdown.call_args_list == [
        call("- annual_report.pdf · page 17 · score 0.91"),
        call("- policy.txt"),
    ]


@patch("apps.ui.components.metrics.st")
def test_render_metrics_uses_one_column_per_metric(mock_st):
    first_column = MagicMock()
    second_column = MagicMock()
    mock_st.columns.return_value = [first_column, second_column]

    render_metrics(
        [
            MetricItem(label="Words", value=137),
            MetricItem(label="Latency", value="284 ms", delta="-16 ms"),
        ]
    )

    mock_st.columns.assert_called_once_with(2)

    first_column.metric.assert_called_once_with(
        label="Words",
        value=137,
        delta=None,
    )
    second_column.metric.assert_called_once_with(
        label="Latency",
        value="284 ms",
        delta="-16 ms",
    )


@patch("apps.ui.components.metrics.st")
def test_render_metrics_skips_empty_collection(mock_st):
    render_metrics([])

    mock_st.columns.assert_not_called()


@patch("apps.ui.components.downloads.st.download_button")
def test_render_download_button_forwards_configuration(mock_download_button):
    render_download_button(
        '{"status": "ok"}',
        file_name="result.json",
        label="Download JSON",
        mime="application/json",
        key="result-download",
    )

    mock_download_button.assert_called_once_with(
        label="Download JSON",
        data='{"status": "ok"}',
        file_name="result.json",
        mime="application/json",
        key="result-download",
    )

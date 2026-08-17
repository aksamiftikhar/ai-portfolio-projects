from fastapi.testclient import TestClient

from apps.api.main import app
from apps.ui.api_client import PortfolioAPIClient


def test_portfolio_api_client_talks_to_fastapi() -> None:
    with TestClient(app) as test_http_client:
        client = PortfolioAPIClient(
            base_url="http://testserver",
            client=test_http_client,
        )

        result = client.inspect_text(
            text="Machine learning systems require careful validation.",
            max_words=4,
        )

    assert result.word_count == 6
    assert result.character_count == 52
    assert result.within_word_limit is False

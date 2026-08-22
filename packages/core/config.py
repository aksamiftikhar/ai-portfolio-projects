from functools import lru_cache
from typing import Literal

from pydantic import Field, HttpUrl, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    """Configuration loaded from environment variables or a local .env file."""

    app_name: str = "AI Portfolio Platform"

    environment: Literal[
        "development",
        "test",
        "production",
    ] = "development"

    debug: bool = False

    log_level: Literal[
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL",
    ] = "INFO"

    request_timeout_seconds: float = Field(
        default=10.0,
        gt=0,
        le=60,
    )

    portfolio_api_base_url: HttpUrl = "http://127.0.0.1:8000"

    external_api_base_url: HttpUrl = (
        "https://jsonplaceholder.typicode.com"
    )

    external_api_token: SecretStr | None = None

    database_url: str = (
        "postgresql+psycopg://"
        "portfolio_user:portfolio_password@localhost:5432/portfolio"
    )

    llm_provider: Literal["openai", "gemini"] = "gemini"

    llm_model: str = Field(
        default="gemini-3.6-flash",
        min_length=1,
    )

    llm_max_output_tokens: int = Field(
        default=1024,
        ge=1,
        le=4096,
    )

    gemini_api_key: SecretStr | None = None
    openai_api_key: SecretStr | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="APP_",
        case_sensitive=False,
        env_ignore_empty=True,
        extra="ignore",
    )

    def safe_summary(self) -> dict[str, object]:
        """
        Return only information that is safe to display or log.

        The actual API token is deliberately excluded.
        """
        return {
            "app_name": self.app_name,
            "environment": self.environment,
            "debug": self.debug,
            "log_level": self.log_level,
            "request_timeout_seconds": self.request_timeout_seconds,
            "portfolio_api_base_url": str(
                self.portfolio_api_base_url
            ),
            "external_api_base_url": str(
                self.external_api_base_url
            ),
            "external_api_token_configured": (
                self.external_api_token is not None
            ),
            "llm_provider": self.llm_provider,
            "llm_model": self.llm_model,
            "llm_max_output_tokens": (
                self.llm_max_output_tokens
            ),
            "openai_api_key_configured": (
                self.openai_api_key is not None
            ),
            "gemini_api_key_configured": (
                self.gemini_api_key is not None
            ),
        }


@lru_cache
def get_settings() -> AppSettings:
    """
    Create the settings object once and reuse it.

    A long-running application should not repeatedly read and
    validate its configuration.
    """
    return AppSettings()

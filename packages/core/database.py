"""Shared database connectivity for the portfolio platform."""

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from packages.core.config import get_settings


def create_database_engine() -> Engine:
    """Create a SQLAlchemy engine using application configuration."""
    settings = get_settings()

    return create_engine(
        settings.database_url,
        pool_pre_ping=True,
    )


def check_database_connection(engine: Engine) -> bool:
    """Return True when the database accepts a simple SQL query."""
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))

        return result.scalar_one() == 1
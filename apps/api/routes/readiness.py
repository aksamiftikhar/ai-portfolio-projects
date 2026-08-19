"""Readiness checks for infrastructure dependencies."""

from fastapi import APIRouter, HTTPException, status

from packages.core.database import (
    check_database_connection,
    create_database_engine,
)

router = APIRouter(tags=["system"])

engine = create_database_engine()


@router.get(
    "/ready",
    summary="Check application readiness",
)
def readiness_check() -> dict[str, str]:
    """Verify that the API can reach its required database."""
    try:
        database_ready = check_database_connection(engine)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database is unavailable.",
        ) from exc

    if not database_ready:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database readiness check failed.",
        )

    return {
        "status": "ready",
        "database": "reachable",
    }

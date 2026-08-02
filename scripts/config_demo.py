"""Demonstrate loading and validating application configuration."""

import json

from packages.core.config import get_settings


def main() -> None:
    """Load validated settings and display only safe values."""
    settings = get_settings()

    print(
        json.dumps(
            settings.safe_summary(),
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

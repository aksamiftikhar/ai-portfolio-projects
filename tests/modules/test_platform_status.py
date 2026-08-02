from packages.modules.platform_status import get_platform_status


def test_platform_status_returns_safe_application_information() -> None:
    result = get_platform_status()

    assert result["status"] == "ok"
    assert isinstance(result["application"], str)
    assert result["application"]

    assert result["environment"] in {
        "development",
        "test",
        "production",
    }

    assert isinstance(result["debug"], bool)

    # Secrets must never be returned by this capability.
    assert "external_api_token" not in result

import pytest

from packages.core.exceptions import ExternalServiceError
from packages.core.external_service import normalize_status_code


def test_numeric_string_is_converted_to_integer() -> None:
    assert normalize_status_code("200") == 200


def test_invalid_text_raises_external_service_error() -> None:
    with pytest.raises(ExternalServiceError) as error_info:
        normalize_status_code("not-a-number")

    error = error_info.value

    assert error.error_code == "external_service_error"
    assert "invalid status code" in error.public_message
    assert isinstance(error.__cause__, ValueError)


def test_out_of_range_status_raises_error() -> None:
    with pytest.raises(
        ExternalServiceError,
        match="out-of-range",
    ):
        normalize_status_code(900)

import pytest

from app.core.exceptions.http_exceptions import HttpRequestError

def test_http_request_error_contains_url():
    error = HttpRequestError(
        message="Connection Failed", 
        url="https://example.com"
    )

    assert str(error) == f"Connection Failed | URL: {error.url}"

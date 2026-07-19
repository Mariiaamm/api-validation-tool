def test_headers_validator_passes(headers_validator, expected_response, response):
    result = headers_validator.validate(
        expected_response, response
    )

    assert result.passed is True

def test_headers_validator_missing_headers(headers_validator, expected_response, response):
    response.headers = {}

    result = headers_validator.validate(
        expected_response, response
    )

    assert result.passed is False

def test_headers_validator_wring_headers(headers_validator, expected_response, response):
    response.headers["Content-Type"] = "text/html"
    result = headers_validator.validate(
        expected_response, response
    )
def test_response_time_validator_passes(response_time_validator, expected_response, response):
    result = response_time_validator.validate(expected_response, response)

    assert result.passed is True

def test_response_time_validator_fails(response_time_validator, expected_response, response):
    response.response_time_ms = 2500

    result = response_time_validator.validate(expected_response, response)

    assert result.passed is False

def test_response_time_validator_without_limit(response_time_validator, expected_response, response):
    expected_response.max_response_time_ms = None
    result = response_time_validator.validate(expected_response, response)

    assert result.passed is True
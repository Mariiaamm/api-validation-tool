def test_status_validator_passes(
        status_validator,
        expected_response,
        response
):
    result = status_validator.validate(expected_response, response)
    assert result.passed is True

def test_status_validator_fails(
        status_validator,
        expected_response,
        response
):
    result = status_validator.validate(expected_response, response)
    assert result.passed is False

def test_status_validator_message(
        status_validator,
        expected_response,
        response
):
    result = status_validator.validate(expected_response, response)
    assert result.message == "Expected 200, received 404"
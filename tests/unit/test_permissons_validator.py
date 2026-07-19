def test_permissions_validator_passes(permissions_validator, expected_response, response):
    result = permissions_validator.validate(expected_response, response)

    assert result.passed is True


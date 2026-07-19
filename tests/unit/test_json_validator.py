def test_json_validator_passes(json_validator, expected_response, response):
    result = json_validator.validate(expected_response, response)
    assert result.passed is True

def test_json_validator_fails(json_validator, expected_response, response):
    
    response.body = {
        "id": "wrong_type",
        "title": "Hello",
    }
    result = json_validator.validate(expected_response, response)
    assert result.passed is False

def test_json_validator_without_schema(json_validator, expected_response, response):
    expected_response.json_schema == None
    result = json_validator.validate(expected_response, response)
    assert result.passed is True
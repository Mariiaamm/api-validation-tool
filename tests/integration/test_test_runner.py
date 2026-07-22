from app.application.services.test_runner import TestRunner

def test_test_runner_executes_api_test(json_placeholder_test_case):
    runner = TestRunner()
    result = runner.execute(json_placeholder_test_case)
    assert result.passed is True
    assert len(result.validations) > 0
    for validation in result.validations:
        assert validation.passed is True
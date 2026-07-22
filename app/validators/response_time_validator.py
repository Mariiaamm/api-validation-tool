from app.validators.base_validator import BaseValidator
from app.models.test_result import ResponseModel, ValidationResult
from app.models.test_case import ExpectedResponse

class ResponseTimeValidator(BaseValidator):
    def validate(self, expected_response: ExpectedResponse, response: ResponseModel) -> ValidationResult:
        if expected_response.max_response_time_ms is None:
            return ValidationResult(validator="Response Time", passed=True, message = "No response time limit configured")
        passed = (response.response_time_ms <= expected_response.max_response_time_ms)

        return ValidationResult(validator="Response Time", passed=passed, message= (
    f"Response time: {response.response_time_ms} ms "
    f"(maximum allowed: {expected_response.max_response_time_ms} ms)"
))
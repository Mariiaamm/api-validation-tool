from app.validators.base_validator import BaseValidator
from app.models.test_result import ResponseModel, ValidationResult
from app.models.test_case import ExpectedResponse

class StatusCodeValidator(BaseValidator):
    def validate(self, expected_response: ExpectedResponse, response: ResponseModel) -> ValidationResult:
        passed = expected_response.status_code == response.status_code

        return ValidationResult(validator="Status Code", passed=passed, message=(f"Expected {expected_response.status_code}, received {response.status_code}"))
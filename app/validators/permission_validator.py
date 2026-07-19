from app.validators.base_validator import BaseValidator
from app.models.test_result import ResponseModel, ValidationResult
from app.models.test_case import ExpectedResponse

class PermissionsValidator(BaseValidator):
    def validate(self, expected_response: ExpectedResponse, response: ResponseModel) -> ValidationResult:
        return ValidationResult(validator="Permissions Validator", passed=True, message="Permissions validator is not implemented yet")
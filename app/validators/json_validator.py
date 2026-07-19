from jsonschema import ValidationError, validate

from app.validators.base_validator import BaseValidator
from app.models.test_result import ResponseModel, ValidationResult
from app.models.test_case import ExpectedResponse

class JsonValidator(BaseValidator):
    def validate(self, expected_response: ExpectedResponse, response: ResponseModel) -> ValidationResult:
        if expected_response.json_schema is None:
            return ValidationResult(validator="JSON Schema", passed=True, message="No JSON schema configured")
        try:
            validate(instance=response.body, schema=expected_response.json_schema)
            return ValidationResult(validator="JSON Schema", passed=True, message="JSON schema validation passed")
        except ValidationError as exc:
            return ValidationResult(validator="JSON Schema", passed=False, message=str(exc))
from app.validators.base_validator import BaseValidator
from app.models.test_result import ResponseModel, ValidationResult
from app.models.test_case import ExpectedResponse

class HeadersValidator(BaseValidator):
    def validate(self, expected_response: ExpectedResponse, response: ResponseModel) -> ValidationResult:
        missing = []
        incorrect = []

        for header, expected_value in expected_response.headers.items():
            actual_value = response.headers.get(header)
            if actual_value is None:
                missing.append(header)
            elif actual_value != expected_value:
                incorrect.append(f"{header}: expected '{expected_value}', got '{actual_value}'")
        
        passed = not missing and not incorrect

        if passed:
            message = "All expected headers are valid"
        else:
            parts = []

            if missing:
                parts.append(f"Missing headers: {', '.join(missing)}")
            if incorrect:
                parts.extend(incorrect)
            message = " | ".join(parts)

        return ValidationResult(validator="Headers", passed=passed, message=message)
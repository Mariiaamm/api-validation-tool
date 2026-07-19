from app.infra.http.client import HttpClient
from app.models.test_case import TestCase
from app.models.test_result import TestResult
from app.validators.headers_validator import HeadersValidator
from app.validators.json_validator import JsonValidator
from app.validators.permission_validator import PermissionsValidator
from app.validators.response_time_validator import ResponseTimeValidator
from app.validators.status_validator import StatusCodeValidator

class TestRunner:
    def __init__(self):
        self.client = HttpClient()
        self.validators = [
            HeadersValidator(),
            JsonValidator(),
            PermissionsValidator(),
            ResponseTimeValidator(),
            StatusCodeValidator()

        ]

    def execute(self, test_case: TestCase) -> TestResult:
        response = self.client.send(
            test_case.request
        )

        validation_result = [validator.validate(expected_response=test_case.expected_response,response=response,)
                                for validator in self.validators]

        for validator in self.validators:
            result = validator.validate(expected_response = test_case.expected_response, response=response)
            validation_result.append(result)

        passed = all(result.passed
                     for result in validation_result
                     )

        return TestResult(
            test_id=test_case.id, 
            test_name=test_case.name,
            passed=passed, 
            response=response,
            validations=validation_result
        )
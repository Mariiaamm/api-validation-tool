from app.infra.http.client import HttpClient
from app.models.test_case import TestCase
from app.models.test_result import TestResult
from app.validators.headers_validator import HeadersValidator
from app.validators.json_validator import JsonValidator
from app.validators.permission_validator import PermissionsValidator
from app.validators.response_time_validator import ResponseTimeValidator
from app.validators.status_validator import StatusCodeValidator
from app.application.services.environment_service import EnvironmentService

from app.core.logging.logging import get_logger

logger = get_logger(__name__)

class TestRunner:
    def __init__(self):
        self.client = HttpClient()
        self.environment_service = EnvironmentService()
        self.validators = [
            HeadersValidator(),
            JsonValidator(),
            PermissionsValidator(),
            ResponseTimeValidator(),
            StatusCodeValidator()

        ]

        logger.info(
            f"TestRunner initialized with {len(self.validators)} validators"
        )

    def execute(self, test_case: TestCase) -> TestResult:
        logger.info(
            f"Starting test execution: {test_case.name} "
            f"(id={test_case.id})"
        )

        url = self.environment_service.build_url(test_case.request.environment, test_case.request.endpoint)
        logger.info(
        f"Resolved URL: {url}"
                    )
        
        response = self.client.send(
            test_case.request, 
            url
        )
        logger.info(
            f"Received response: "
            f"status={response.status_code}, "
            f"time={response.response_time_ms}ms"
        )

        validation_result = []

        for validator in self.validators:
            validator_name = validator.__class__.__name__

            logger.info(
                f"Running validator: {validator_name}"
            )
            result = validator.validate(expected_response = test_case.expected_response, response=response)
            validation_result.append(result)

        passed = all(result.passed
                     for result in validation_result
                     )
        logger.info(
            f"Test completed: "
            f"{'PASSED' if passed else 'FAILED'}"
        )

        failed_validations = [
            result.validator
            for result in validation_result
            if not result.passed
        ]

        logger.info(
            f"Validation summary: "
            f"{len(validation_result)} executed, "
            f"{len(failed_validations)} failed"
        )

        return TestResult(
            test_id=test_case.id, 
            test_name=test_case.name,
            passed=passed, 
            response=response,
            validations=validation_result
        )
    

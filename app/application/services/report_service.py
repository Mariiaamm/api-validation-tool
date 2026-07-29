from app.models.test_result import TestResult
from app.models.report import TestReport, ValidationSummary

class ReportService:
    def create_report(self, result: TestResult) -> TestReport:
        validations = [
            ValidationSummary(
                validation = item.validator,
                passed=item.passed,
                message = item.message
            )
            for item in result.validations
        ]

        execution_time_ms = result.response.response_time_ms

        result = TestReport(
            test_id=result.test_id,
            test_name=result.test_name,
            status="PASSED" if result.passed else "FAILED",
            execution_time_ms=execution_time_ms,
            validations=validations
        )

        return result
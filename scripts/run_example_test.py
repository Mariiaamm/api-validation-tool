from pathlib import Path
from datetime import datetime
from app.infra.http.methods import HttpMethod
from app.models.test_case import (TestCase, RequestModel, ExpectedResponse)
from app.application.services.test_runner import TestRunner
from app.application.services.report_service import ReportService
from app.infra.reports.html_report import HtmlReportGenerator

test_case = TestCase(
    id = "JSON_Placeholder_001", 
    name = "Get existing post", 
    description="test", 
    request=RequestModel(
                    method=HttpMethod.GET,
                    environment="jsonplaceholder",
                    endpoint="/posts/1",
                    headers={},
                    query_params={},
                    body=None,
                    timeout=5,
                ),
    expected_response=ExpectedResponse(
        status_code=200, 
        headers={"Content-Type": "application/json; charset=utf-8"}, 
        json_schema={
                "type": "object",
                "required": [
                    "userId",
                    "id",
                    "title",
                    "body",
                ],
                "properties": {
                    "id": {
                        "type": "integer"
                    },
                    "title": {
                        "type": "string"
                    },
                },
            }, 
        max_response_time_ms=3000),
        )

runner=TestRunner()

result = runner.execute(test_case)

report_service = ReportService()
report = report_service.create_report(result)

generator = HtmlReportGenerator()
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output = Path("reports") / f"report_{timestamp}.html"
generator.generate(report, output)

print("\n============================")
print(f"Test: {result.test_name}")
print(f"Passed: {result.passed}")
print("============================")

for validation in result.validations:
    print(f"{validation.validator}: "
          f"{'PASS' if validation.passed else 'FAILED'}")
    print(validation.message)
    print()

print()
print(f"HTML report generated: {output.resolve()}")


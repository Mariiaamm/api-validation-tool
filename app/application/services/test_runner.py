from app.infra.http.client import HttpClient
from app.models.test_case import TestCase
from app.models.test_result import TestResult

class TestRunner:
    def __init__(self):
        self.client = HttpClient

    def execute(self, test_case: TestCase) -> TestResult:
        response = self.client.send(
            test_case.request
        )

        return TestResult(
            test_id=test_case.id, 
            test_name=test_case.name,
            passed=True, 
            response=response,
            validations=[]
        )
import pytest

from app.models.test_case import (TestCase, RequestModel, ExpectedResponse)
from app.models.test_result import (ResponseModel, ValidationResult, TestResult)

from app.validators.headers_validator import HeadersValidator
from app.validators.json_validator import JsonValidator
from app.validators.permission_validator import PermissionsValidator
from app.validators.response_time_validator import ResponseTimeValidator
from app.validators.status_validator import StatusCodeValidator
from app.application.services.report_service import ReportService

from app.infra.http.methods import HttpMethod

"""Test HTML report"""
@pytest.fixture
def report(test_result):
    service = ReportService()
    return service.create_report(test_result)

"""Test Result for report"""
@pytest.fixture
def test_result():
    validations = [
        ValidationResult(
                        validator="Status Code",
                        passed=True,
                        message="OK"
        ),
        ValidationResult(
                        validator="JSON",
                        passed=True,
                        message="OK"
                ),
        ValidationResult(
                        validator="Headers",
                        passed=True,
                        message="OK"
                ),
        ValidationResult(
                        validator="Permissions",
                        passed=True,
                        message="OK"
                ),
        ValidationResult(
                        validator="Response Time",
                        passed=True,
                        message="OK"
                ),
    ]

    response = ResponseModel(
        status_code=200,
        headers={},
        body={},
        response_time_ms=350
    )

    result = TestResult(
        test_id="TEST_001",
        test_name="Get Post",
        passed=True,
        response=response,
        validations=validations
    )

    return result

"""Test Runner"""
@pytest.fixture
def json_placeholder_test_case():
    testcase = TestCase(id="JSON_001", 
                        name="Get Existing Post",
                        description="Validate GET post endpoint",
                        request=RequestModel(
                            method=HttpMethod.GET,
                            environment="jsonplaceholder",
                            endpoint="/posts/1",
                            headers={},
                            query_params={},
                            body=None,
                            timeout=5
                        ),
                        expected_response=ExpectedResponse(
                            status_code=200,
                            headers={
                                "Content-Type": "application/json; charset=utf-8"
                            },
                            json_schema={
                                "type": "object",
                                "required": [
                                    "id",
                                    "title",
                                    "body"
                                ]
                            },
                            max_response_time_ms=3000,
                        ),
                        tags=[],
                        )
    return testcase

"""Expected Response"""
@pytest.fixture
def expected_response():
    return ExpectedResponse(
        status_code=200,
        headers={
            "Content-Type": "application/json"
        },
        json_schema={
            "type": "object",
            "required": [
                "id",
                "title"
            ],
            "properties": {
                "id": {"type": "integer"},
                "title": {"type": "string"},
            },
        },
        max_response_time_ms=1000,

    )

"""Actual Response"""
@pytest.fixture
def response():
    return ResponseModel(
        status_code=200,
        headers={"Content-Type": "application/json"},
        body={
            "id": 1,
            "title": "Hello"
        },
        response_time_ms=350
    )

"""Validators"""
@pytest.fixture
def headers_validator():
    return HeadersValidator()

@pytest.fixture
def json_validator():
    return JsonValidator()


@pytest.fixture
def permissions_validator():
    return PermissionsValidator()


@pytest.fixture
def response_time_validator():
    return ResponseTimeValidator()


@pytest.fixture
def status_validator():
    return StatusCodeValidator()


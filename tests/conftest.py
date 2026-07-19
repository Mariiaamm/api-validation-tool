import pytest

from app.models.test_case import ExpectedResponse
from app.models.test_result import ResponseModel

from app.validators.headers_validator import HeadersValidator
from app.validators.json_validator import JsonValidator
from app.validators.permission_validator import PermissionsValidator
from app.validators.response_time_validator import ResponseTimeValidator
from app.validators.status_validator import StatusCodeValidator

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
def actual_response():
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
    return HeadersValidator

@pytest.fixture
def json_validator():
    return JsonValidator


@pytest.fixture
def permissions_validator():
    return PermissionsValidator


@pytest.fixture
def response_time_validator():
    return ResponseTimeValidator


@pytest.fixture
def status_validator():
    return StatusCodeValidator


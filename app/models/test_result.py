from typing import Any
from pydantic import BaseModel, Field

class ValidationResult(BaseModel):
    validator: str
    passed: bool
    message: str

class ResponseModel(BaseModel):
    status_code: int
    headers: dict[str, str]
    body: Any | None = None
    response_time_ms: int

class TestResult(BaseModel):
    test_id: str
    test_name: str
    passed: bool
    response: ResponseModel
    validations: list[ValidationResult] = Field(default_factory=list)
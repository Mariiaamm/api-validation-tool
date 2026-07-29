from pydantic import BaseModel
from datetime import datetime

class ValidationSummary(BaseModel):
    validation: str
    passed: bool
    message: str

class TestReport(BaseModel):
    test_id: str
    test_name: str
    status: str
    execution_time_ms: int
    validations: list[ValidationSummary]
    created_at: datetime = datetime.now()
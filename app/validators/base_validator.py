from abc import ABC, abstractmethod
from app.models.test_result import ValidationResult
from app.models.test_case import ExpectedResponse
from app.models.test_result import ResponseModel as ActualResponse

class BaseValidator(ABC):
    @abstractmethod
    def validate(self, expected_response: ExpectedResponse, response: ActualResponse) -> ValidationResult:
        pass

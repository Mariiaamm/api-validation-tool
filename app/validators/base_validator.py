from abc import ABC, abstractmethod
from app.models.test_result import ValidationResult

class BaseValidator(ABC):
    @abstractmethod
    def validate(self, expected, actual) -> ValidationResult:
        pass

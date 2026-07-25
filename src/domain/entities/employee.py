"""Employee domain entity."""

from dataclasses import dataclass
from src.core.exceptions import ValidationError


@dataclass
class Employee:
    """Represents an employee in the system."""

    employee_id: str
    name: str
    designation: str
    department: str
    is_active: bool = True

    def validate(self) -> None:
        """Validates the employee data.

        Raises:
            ValidationError: If validation fails.
        """
        if not self.employee_id or not self.employee_id.strip():
            raise ValidationError("Employee ID cannot be empty.")
        if not self.name or not self.name.strip():
            raise ValidationError("Employee name cannot be empty.")

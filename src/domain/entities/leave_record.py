"""LeaveRecord domain entity."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.core.exceptions import ValidationError


@dataclass
class LeaveRecord:
    """Represents a leave record for an employee."""

    employee_id: str
    date_str: str  # Format: YYYY-MM-DD
    leave_type: str  # "CL", "LOP", "Leave", "TD", "Other"
    authorized_by: str
    details: Optional[str] = None

    def validate(self) -> None:
        """Validates the leave record.

        Raises:
            ValidationError: If validation fails.
        """
        if not self.employee_id or not self.employee_id.strip():
            raise ValidationError("Employee ID cannot be empty.")

        try:
            datetime.strptime(self.date_str, "%Y-%m-%d")
        except ValueError:
            raise ValidationError(f"Invalid date format: {self.date_str}. Must be YYYY-MM-DD.")

        valid_types = ("CL", "LOP", "Leave", "TD", "Other")
        if self.leave_type not in valid_types:
            raise ValidationError(f"Invalid leave type: {self.leave_type}. Must be one of {valid_types}.")

        if not self.authorized_by or not self.authorized_by.strip():
            raise ValidationError("Authorized-by field cannot be empty.")

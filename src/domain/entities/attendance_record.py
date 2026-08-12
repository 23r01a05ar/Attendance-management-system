"""AttendanceRecord domain entity."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.core.exceptions import ValidationError


@dataclass
class AttendanceRecord:
    """Represents a daily attendance record for an employee."""

    employee_id: str
    date_str: str  # Format: YYYY-MM-DD
    status: str    # "Present" or "Absent"
    remark: Optional[str] = None
    authorized_by: Optional[str] = None
    remark_date: Optional[str] = None  # Format: YYYY-MM-DD

    def validate(self) -> None:
        """Validates the attendance record.

        Raises:
            ValidationError: If validation fails.
        """
        if not self.employee_id or not self.employee_id.strip():
            raise ValidationError("Employee ID cannot be empty.")

        try:
            datetime.strptime(self.date_str, "%Y-%m-%d")
        except ValueError:
            raise ValidationError(f"Invalid date format: {self.date_str}. Must be YYYY-MM-DD.")

        if self.status not in ("Present", "Absent", "Half Day"):
            raise ValidationError(f"Invalid status: {self.status}. Must be 'Present', 'Absent', or 'Half Day'.")

        if self.remark:
            if not self.authorized_by or not self.authorized_by.strip():
                raise ValidationError("Authorized-by field is mandatory when a remark is applied.")
            if not self.remark_date or not self.remark_date.strip():
                raise ValidationError("Remark date is mandatory when a remark is applied.")
            try:
                datetime.strptime(self.remark_date, "%Y-%m-%d")
            except ValueError:
                raise ValidationError(f"Invalid remark date format: {self.remark_date}. Must be YYYY-MM-DD.")

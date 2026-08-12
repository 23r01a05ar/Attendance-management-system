"""AuditLog domain entity."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class AuditLog:
    """Represents an audit log entry for tracking system actions."""

    action: str
    details: str
    authorized_by: Optional[str] = None
    timestamp: Optional[str] = None
    id: Optional[int] = None

    def validate(self) -> None:
        """Validates the audit log.

        Raises:
            ValidationError: If validation fails.
        """
        from src.core.exceptions import ValidationError

        if not self.action or not self.action.strip():
            raise ValidationError("Audit log action cannot be empty.")
        if not self.details or not self.details.strip():
            raise ValidationError("Audit log details cannot be empty.")

"""AdminUser domain entity."""

from dataclasses import dataclass
from src.core.exceptions import ValidationError


@dataclass
class AdminUser:
    """Represents the admin user configuration."""

    username: str
    password_hash: str
    security_question: str = None
    security_answer_hash: str = None

    def validate(self) -> None:
        """Validates the admin user credentials format.

        Raises:
            ValidationError: If validation fails.
        """
        if not self.username or not self.username.strip():
            raise ValidationError("Username cannot be empty.")
        if not self.password_hash or not self.password_hash.strip():
            raise ValidationError("Password hash cannot be empty.")

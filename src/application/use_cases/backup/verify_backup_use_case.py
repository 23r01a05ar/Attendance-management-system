"""VerifyBackupUseCase implementation."""

from typing import Dict, Any
from src.core.exceptions import ValidationError, DatabaseError
from src.domain.interfaces.i_backup_service import IBackupService


class VerifyBackupUseCase:
    """Use case for verifying a database backup."""

    def __init__(self, backup_service: IBackupService):
        """Initializes the use case.

        Args:
            backup_service: The backup service.
        """
        self.backup_service = backup_service

    def execute(self, backup_filepath: str) -> Dict[str, Any]:
        """Verifies a backup and returns its statistics.

        Args:
            backup_filepath: Path to the backup file.

        Returns:
            Dictionary with statistics and validity.

        Raises:
            ValidationError: If input is invalid.
            DatabaseError: If verification encounters an error.
        """
        if not backup_filepath:
            raise ValidationError("Backup filepath must be provided.")

        try:
            return self.backup_service.get_backup_stats(backup_filepath)
        except Exception as e:
            raise DatabaseError(f"Error verifying backup: {e}") from e

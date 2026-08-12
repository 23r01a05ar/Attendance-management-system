"""BackupDatabaseUseCase implementation."""

import datetime
from src.domain.interfaces.i_backup_service import IBackupService
from src.core.exceptions import ValidationError


class BackupDatabaseUseCase:
    """Use case for creating a database backup."""

    def __init__(self, backup_service: IBackupService):
        """Initializes the use case.

        Args:
            backup_service: The backup service implementation.
        """
        self.backup_service = backup_service

    def execute(self, target_folder: str) -> str:
        """Executes the backup operation.

        Args:
            target_folder: Directory to save the backup in.

        Returns:
            The absolute path to the generated backup file.
            
        Raises:
            ValidationError: If the target folder is empty or invalid.
            DatabaseError: If the backup fails.
        """
        if not target_folder or not target_folder.strip():
            raise ValidationError("Target folder cannot be empty.")
            
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        return self.backup_service.create_backup(target_folder, timestamp)

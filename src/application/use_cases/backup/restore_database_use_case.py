"""RestoreDatabaseUseCase implementation."""

import os
import datetime
from src.core.exceptions import ValidationError, DatabaseError
from src.domain.interfaces.i_backup_service import IBackupService


class RestoreDatabaseUseCase:
    """Use case for restoring a database from a backup."""

    def __init__(self, backup_service: IBackupService):
        """Initializes the use case.

        Args:
            backup_service: The backup service implementation.
        """
        self.backup_service = backup_service

    def execute(self, backup_filepath: str) -> None:
        """Executes the restore operation with a safety net backup.

        Args:
            backup_filepath: Path to the backup file to restore.
            
        Raises:
            ValidationError: If the backup file is invalid, corrupt, or missing.
            DatabaseError: If safety net or restore operations fail.
        """
        if not backup_filepath or not backup_filepath.strip():
            raise ValidationError("Backup file path cannot be empty.")
            
        if not os.path.exists(backup_filepath):
            raise ValidationError(f"Backup file not found: {backup_filepath}")

        # 1. Verify schema integrity
        if not self.backup_service.verify_backup(backup_filepath):
            raise ValidationError("Invalid or corrupt backup file. Cannot restore.")

        # 2. Auto-backup before restore safety net
        safety_dir = os.path.dirname(backup_filepath)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_safetynet")
        
        try:
            self.backup_service.create_backup(safety_dir, timestamp)
        except Exception as e:
            raise DatabaseError(f"Aborting restore: Failed to create safety net backup. Reason: {e}") from e

        # 3. Restore
        self.backup_service.restore_backup(backup_filepath)

"""Backup and Restore ViewModel."""

from PyQt5.QtCore import QObject, pyqtSignal

from src.application.use_cases.backup.backup_database_use_case import BackupDatabaseUseCase
from src.application.use_cases.backup.verify_backup_use_case import VerifyBackupUseCase
from src.application.use_cases.backup.restore_database_use_case import RestoreDatabaseUseCase
from src.core.exceptions import ValidationError, DatabaseError


class BackupRestoreViewModel(QObject):
    """ViewModel for the Backup & Restore screen."""
    
    backup_success = pyqtSignal(str)
    backup_stats_loaded = pyqtSignal(dict)
    restore_success = pyqtSignal()
    error_occurred = pyqtSignal(str)
    
    def __init__(
        self,
        backup_uc: BackupDatabaseUseCase,
        verify_uc: VerifyBackupUseCase,
        restore_uc: RestoreDatabaseUseCase
    ):
        """Initializes the ViewModel."""
        super().__init__()
        self._backup_uc = backup_uc
        self._verify_uc = verify_uc
        self._restore_uc = restore_uc
        
    def create_backup(self, target_folder: str) -> None:
        """Initiates a database backup."""
        try:
            filepath = self._backup_uc.execute(target_folder)
            self.backup_success.emit(f"Backup created successfully at:\n{filepath}")
        except ValidationError as e:
            self.error_occurred.emit(str(e))
        except DatabaseError as e:
            self.error_occurred.emit(f"Database error: {e}")
        except Exception as e:
            self.error_occurred.emit(f"Unexpected error: {e}")

    def verify_backup(self, backup_filepath: str) -> None:
        """Verifies a database backup and emits stats."""
        try:
            stats = self._verify_uc.execute(backup_filepath)
            stats["filepath"] = backup_filepath
            self.backup_stats_loaded.emit(stats)
        except Exception as e:
            self.error_occurred.emit(f"Failed to verify backup: {e}")
            
    def restore_backup(self, backup_filepath: str) -> None:
        """Initiates a database restore from a backup file."""
        try:
            self._restore_uc.execute(backup_filepath)
            self.restore_success.emit()
        except ValidationError as e:
            self.error_occurred.emit(str(e))
        except DatabaseError as e:
            self.error_occurred.emit(f"Database restore failed: {e}")
        except Exception as e:
            self.error_occurred.emit(f"Unexpected error during restore: {e}")

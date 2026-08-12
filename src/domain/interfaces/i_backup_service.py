"""IBackupService interface."""

from abc import ABC, abstractmethod


class IBackupService(ABC):
    """Abstract interface for database backup and restore operations."""

    @abstractmethod
    def create_backup(self, target_folder: str, timestamp_suffix: str) -> str:
        """Creates a timestamped backup of the current database.

        Args:
            target_folder: Directory to save the backup in.
            timestamp_suffix: A timestamp string to append to the filename.

        Returns:
            The absolute path to the generated backup file.
        """

    @abstractmethod
    def verify_backup(self, backup_filepath: str) -> bool:
        """Verifies that a backup file is a valid application database.

        Args:
            backup_filepath: Path to the backup file.

        Returns:
            True if valid, False otherwise.
        """

    @abstractmethod
    def get_backup_stats(self, backup_filepath: str) -> dict:
        """Retrieves statistics and integrity status of a backup file.

        Args:
            backup_filepath: Path to the backup file.

        Returns:
            Dictionary containing stats like employee count, attendance count, etc.
        """

    @abstractmethod
    def restore_backup(self, backup_filepath: str) -> None:
        """Restores the database from a backup file.

        Args:
            backup_filepath: Path to the backup file.
        """

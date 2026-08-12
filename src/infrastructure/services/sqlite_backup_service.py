"""SqliteBackupService implementation."""

import os
import sqlite3
from src.core.exceptions import DatabaseError
from src.domain.interfaces.i_backup_service import IBackupService
from src.infrastructure.database.database_connection import DatabaseConnection


class SqliteBackupService(IBackupService):
    """SQLite implementation of the backup service using sqlite3.Connection.backup."""

    def __init__(self, db_conn: DatabaseConnection):
        """Initializes the backup service.

        Args:
            db_conn: The database connection manager.
        """
        self.db_conn = db_conn

    def create_backup(self, target_folder: str, timestamp_suffix: str) -> str:
        """Creates a timestamped backup of the current database.

        Args:
            target_folder: Directory to save the backup in.
            timestamp_suffix: A timestamp string to append to the filename.

        Returns:
            The absolute path to the generated backup file.
        
        Raises:
            DatabaseError: If backup generation fails.
        """
        if not os.path.exists(target_folder):
            try:
                os.makedirs(target_folder, exist_ok=True)
            except OSError as e:
                raise DatabaseError(f"Failed to create target folder: {e}") from e

        filename = f"attendance_backup_{timestamp_suffix}.db"
        filepath = os.path.join(target_folder, filename)

        try:
            with self.db_conn.get_connection() as live_conn:
                with sqlite3.connect(filepath) as backup_conn:
                    live_conn.backup(backup_conn)
            return filepath
        except sqlite3.Error as e:
            raise DatabaseError(f"Failed to create database backup: {e}") from e

    def verify_backup(self, backup_filepath: str) -> bool:
        """Verifies that a backup file is a valid application database.

        Args:
            backup_filepath: Path to the backup file.

        Returns:
            True if valid, False otherwise.
        """
        if not os.path.exists(backup_filepath):
            return False

        try:
            # Connect in read-only mode to prevent any modification
            uri = f"file:{os.path.abspath(backup_filepath)}?mode=ro"
            with sqlite3.connect(uri, uri=True) as conn:
                cursor = conn.cursor()
                # Check for critical tables to ensure schema validity
                tables = ["employees", "attendance_records", "leave_records", "admin_users"]
                for table in tables:
                    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?;", (table,))
                    if not cursor.fetchone():
                        return False
                return True
        except sqlite3.Error:
            return False

    def get_backup_stats(self, backup_filepath: str) -> dict:
        """Retrieves statistics and integrity status of a backup file."""
        stats = {
            "is_valid": False,
            "employee_count": 0,
            "attendance_count": 0,
            "leave_count": 0,
            "db_version": "Unknown",
            "backup_date": "Unknown"
        }
        
        if not os.path.exists(backup_filepath):
            return stats
            
        # Try getting backup date from file modification time
        try:
            mtime = os.path.getmtime(backup_filepath)
            import datetime
            stats["backup_date"] = datetime.datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            pass

        try:
            uri = f"file:{os.path.abspath(backup_filepath)}?mode=ro"
            with sqlite3.connect(uri, uri=True) as conn:
                cursor = conn.cursor()
                
                # Verify tables
                tables = ["employees", "attendance_records", "leave_records", "admin_users"]
                for table in tables:
                    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?;", (table,))
                    if not cursor.fetchone():
                        return stats
                        
                stats["is_valid"] = True
                
                # Get counts
                cursor.execute("SELECT COUNT(*) FROM employees;")
                stats["employee_count"] = cursor.fetchone()[0]
                
                cursor.execute("SELECT COUNT(*) FROM attendance_records;")
                stats["attendance_count"] = cursor.fetchone()[0]
                
                cursor.execute("SELECT COUNT(*) FROM leave_records;")
                stats["leave_count"] = cursor.fetchone()[0]
                
                stats["db_version"] = "v1" # Hardcoded for now unless PRAGMA user_version is used
                
        except sqlite3.Error:
            stats["is_valid"] = False
            
        return stats

    def restore_backup(self, backup_filepath: str) -> None:
        """Restores the database from a backup file.

        Args:
            backup_filepath: Path to the backup file.
            
        Raises:
            DatabaseError: If the restore operation fails.
        """
        try:
            # We restore by copying the backup database INTO the live database
            with self.db_conn.get_connection() as live_conn:
                # We need to make sure we open the backup connection cleanly
                uri = f"file:{os.path.abspath(backup_filepath)}?mode=ro"
                with sqlite3.connect(uri, uri=True) as backup_conn:
                    # SQLite's backup API safely replaces the destination (live_conn)
                    # with the contents of the source (backup_conn)
                    backup_conn.backup(live_conn)
        except sqlite3.Error as e:
            raise DatabaseError(f"Failed to restore database backup: {e}") from e

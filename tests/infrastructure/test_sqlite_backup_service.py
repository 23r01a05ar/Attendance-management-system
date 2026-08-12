"""Integration tests for SqliteBackupService."""

import os
import sqlite3
import pytest

from src.infrastructure.database.database_connection import DatabaseConnection
from src.infrastructure.services.sqlite_backup_service import SqliteBackupService


@pytest.fixture
def temp_db_conn(tmp_path):
    """Fixture providing an initialized temporary database connection."""
    db_path = tmp_path / "live.db"
    conn = DatabaseConnection(str(db_path))
    conn.initialize_database()
    
    # Insert some dummy data to verify during restore
    with conn.get_connection() as c:
        c.execute(
            "INSERT INTO employees (employee_id, name, designation, department) VALUES (?, ?, ?, ?)",
            ("EMP_TEST", "Test Employee", "Dev", "IT")
        )
    return conn


@pytest.fixture
def backup_service(temp_db_conn):
    return SqliteBackupService(temp_db_conn)


def test_create_and_verify_backup(backup_service, tmp_path):
    """Test creating a backup and verifying its integrity."""
    backup_folder = tmp_path / "backups"
    
    backup_path = backup_service.create_backup(str(backup_folder), "20231027")
    
    # Assert file was created
    assert os.path.exists(backup_path)
    assert backup_path.endswith("attendance_backup_20231027.db")
    
    # Assert verification succeeds
    is_valid = backup_service.verify_backup(backup_path)
    assert is_valid is True


def test_verify_backup_invalid_file(backup_service, tmp_path):
    """Test verification fails on non-database files."""
    invalid_file = tmp_path / "fake_backup.db"
    invalid_file.write_text("This is not a sqlite database")
    
    is_valid = backup_service.verify_backup(str(invalid_file))
    assert is_valid is False


def test_verify_backup_missing_schema(backup_service, tmp_path):
    """Test verification fails if tables are missing."""
    empty_db = tmp_path / "empty.db"
    with sqlite3.connect(str(empty_db)):
        pass # Create an empty valid sqlite db
        
    is_valid = backup_service.verify_backup(str(empty_db))
    assert is_valid is False


def test_restore_backup(temp_db_conn, backup_service, tmp_path):
    """Test restoring a backup overrides the live database."""
    # 1. Create a backup of the current state (contains EMP_TEST)
    backup_folder = tmp_path / "backups"
    backup_path = backup_service.create_backup(str(backup_folder), "test")
    
    # 2. Modify live database
    with temp_db_conn.get_connection() as c:
        c.execute("DELETE FROM employees WHERE employee_id = 'EMP_TEST'")
        
        # Verify it's gone
        cursor = c.execute("SELECT * FROM employees")
        assert len(cursor.fetchall()) == 0
        
    # 3. Restore from backup
    backup_service.restore_backup(backup_path)
    
    # 4. Verify live database is back to original state
    with temp_db_conn.get_connection() as c:
        cursor = c.execute("SELECT * FROM employees")
        rows = cursor.fetchall()
        assert len(rows) == 1
        assert rows[0]["employee_id"] == "EMP_TEST"

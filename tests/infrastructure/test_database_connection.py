"""Integration tests for DatabaseConnection."""

import os
import pytest
from src.core.exceptions import DatabaseError
from src.infrastructure.database.database_connection import DatabaseConnection


def test_database_connection_initialization(tmp_path) -> None:
    """Verifies database initialization, table creation, WAL mode, and FK constraints."""
    db_file = tmp_path / "test_attendance.db"
    db_path = str(db_file)

    db_conn = DatabaseConnection(db_path)

    # Run initialization
    db_conn.initialize_database()

    # Verify file is created
    assert os.path.exists(db_path)

    # Verify tables were created
    with db_conn.get_connection() as conn:
        cursor = conn.cursor()

        # Check employees table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='employees';")
        assert cursor.fetchone() is not None

        # Check WAL mode is active (returns 'wal')
        cursor.execute("PRAGMA journal_mode;")
        row = cursor.fetchone()
        assert row[0].lower() == "wal"

        # Check foreign keys are enabled (returns 1)
        cursor.execute("PRAGMA foreign_keys;")
        row = cursor.fetchone()
        assert row[0] == 1


def test_database_connection_transaction_commit(tmp_path) -> None:
    """Verifies that queries commit successfully if no exceptions occur."""
    db_path = str(tmp_path / "test_commit.db")
    db_conn = DatabaseConnection(db_path)
    db_conn.initialize_database()

    # Test commit on success
    with db_conn.get_connection() as conn:
        conn.execute(
            "INSERT INTO employees (employee_id, name, designation, department) VALUES (?, ?, ?, ?);",
            ("E001", "Alice", "Dev", "Eng"),
        )

    # Verify row exists in a new connection
    with db_conn.get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM employees WHERE employee_id = ?;", ("E001",))
        row = cursor.fetchone()
        assert row is not None
        assert row["name"] == "Alice"


def test_database_connection_transaction_rollback(tmp_path) -> None:
    """Verifies that changes are rolled back if an exception occurs inside the context."""
    db_path = str(tmp_path / "test_rollback.db")
    db_conn = DatabaseConnection(db_path)
    db_conn.initialize_database()

    # Test rollback on exception inside context manager
    with pytest.raises(ValueError, match="Forced error to test rollback"):
        with db_conn.get_connection() as conn:
            conn.execute(
                "INSERT INTO employees (employee_id, name, designation, department) VALUES (?, ?, ?, ?);",
                ("E002", "Bob", "Dev", "Eng"),
            )
            raise ValueError("Forced error to test rollback")

    # Verify row was NOT inserted
    with db_conn.get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM employees WHERE employee_id = ?;", ("E002",))
        row = cursor.fetchone()
        assert row is None

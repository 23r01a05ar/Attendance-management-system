"""Database connection and initialization manager."""

import os
import sqlite3
from contextlib import contextmanager
from typing import Generator
from src.core.constants import DEFAULT_DB_PATH
from src.core.exceptions import DatabaseError
from src.core.resource_helper import get_resource_path


class DatabaseConnection:
    """Manages SQLite connections and initialization."""

    def __init__(self, db_path: str = DEFAULT_DB_PATH):
        """Initializes the connection manager with a database path.

        Args:
            db_path: Path to the SQLite database file.
        """
        self.db_path = db_path

    def initialize_database(self) -> None:
        """Ensures the database folder exists and executes schema.sql if tables are missing.

        Raises:
            DatabaseError: If database initialization or file operations fail.
        """
        db_dir = os.path.dirname(self.db_path)
        if db_dir:
            try:
                os.makedirs(db_dir, exist_ok=True)
            except OSError as e:
                raise DatabaseError(f"Failed to create database directory {db_dir}: {e}") from e

        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                # Check if a core table already exists
                cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='employees';")
                if not cursor.fetchone():
                    schema_path = get_resource_path("src/infrastructure/database/schema.sql")
                    with open(schema_path, "r", encoding="utf-8") as f:
                        schema_sql = f.read()
                    conn.executescript(schema_sql)
                else:
                    # Migration check for admin_users security fields
                    cursor.execute("PRAGMA table_info(admin_users);")
                    columns = [row["name"] for row in cursor.fetchall()]
                    if "security_question" not in columns:
                        cursor.execute("ALTER TABLE admin_users ADD COLUMN security_question TEXT;")
                        cursor.execute("ALTER TABLE admin_users ADD COLUMN security_answer_hash TEXT;")
        except (sqlite3.Error, OSError) as e:
            raise DatabaseError(f"Database initialization failed: {e}") from e

    @contextmanager
    def get_connection(self) -> Generator[sqlite3.Connection, None, None]:
        """Exposes a connection context manager with foreign keys and WAL mode enabled.

        Yields:
            A configured sqlite3.Connection object.

        Raises:
            DatabaseError: If connection or query execution fails.
        """
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row

            # Enforce foreign key constraints and enable write-ahead logging (WAL)
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.execute("PRAGMA journal_mode = WAL;")

            yield conn
            conn.commit()
        except Exception as e:
            if conn:
                conn.rollback()
            if isinstance(e, sqlite3.Error):
                raise DatabaseError(f"Database error occurred: {e}") from e
            raise e
        finally:
            if conn:
                conn.close()

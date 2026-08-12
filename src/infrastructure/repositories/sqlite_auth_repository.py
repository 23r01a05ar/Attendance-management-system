"""SqliteAuthRepository implementation."""

import sqlite3
from typing import Optional
from src.core.exceptions import DatabaseError, ValidationError
from src.domain.entities.admin_user import AdminUser
from src.domain.interfaces.i_auth_repository import IAuthRepository
from src.infrastructure.database.database_connection import DatabaseConnection


class SqliteAuthRepository(IAuthRepository):
    """SQLite implementation of the authentication repository."""

    def __init__(self, db_conn: DatabaseConnection):
        """Initializes the repository with a DatabaseConnection.

        Args:
            db_conn: The database connection manager.
        """
        self.db_conn = db_conn

    def get_admin_user(self, username: str) -> Optional[AdminUser]:
        """Retrieves an admin user by username.

        Args:
            username: The admin username.

        Returns:
            The AdminUser entity if found, otherwise None.

        Raises:
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                cursor = conn.execute(
                    "SELECT username, password_hash, security_question, security_answer_hash FROM admin_users WHERE username = ?;",
                    (username,),
                )
                row = cursor.fetchone()
                if row:
                    return AdminUser(
                        username=row["username"],
                        password_hash=row["password_hash"],
                        security_question=row["security_question"],
                        security_answer_hash=row["security_answer_hash"]
                    )
                return None
        except DatabaseError as e:
            raise DatabaseError(f"Failed to fetch admin user: {e}") from e

    def create_admin_user(self, admin: AdminUser) -> None:
        """Creates a new admin user record.

        Args:
            admin: The AdminUser entity to create.

        Raises:
            ValidationError: If an admin user with the same username already exists.
            DatabaseError: If database execution fails.
        """
        admin.validate()
        try:
            with self.db_conn.get_connection() as conn:
                conn.execute(
                    "INSERT INTO admin_users (username, password_hash, security_question, security_answer_hash) VALUES (?, ?, ?, ?);",
                    (admin.username, admin.password_hash, admin.security_question, admin.security_answer_hash),
                )
        except DatabaseError as e:
            orig_err = e.__cause__ if e.__cause__ else e
            if isinstance(orig_err, sqlite3.IntegrityError):
                raise ValidationError(f"Admin user '{admin.username}' already exists.") from e
            raise DatabaseError(f"Failed to create admin user: {e}") from e

    def has_any_admin(self) -> bool:
        """Checks if at least one admin user exists.

        Returns:
            True if any admin exists, False otherwise.

        Raises:
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                cursor = conn.execute("SELECT 1 FROM admin_users LIMIT 1;")
                return cursor.fetchone() is not None
        except DatabaseError as e:
            raise DatabaseError(f"Failed to check for admins: {e}") from e

    def update_password(self, admin: AdminUser) -> None:
        """Updates the password hash for an existing admin user.

        Args:
            admin: The AdminUser entity with the new password_hash.
            
        Raises:
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                conn.execute(
                    "UPDATE admin_users SET password_hash = ? WHERE username = ?;",
                    (admin.password_hash, admin.username)
                )
        except DatabaseError as e:
            raise DatabaseError(f"Failed to update password: {e}") from e

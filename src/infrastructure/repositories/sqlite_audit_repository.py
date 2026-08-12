"""SqliteAuditRepository implementation."""

from src.core.exceptions import DatabaseError
from src.domain.entities.audit_log import AuditLog
from src.domain.interfaces.i_audit_repository import IAuditRepository
from src.infrastructure.database.database_connection import DatabaseConnection


class SqliteAuditRepository(IAuditRepository):
    """SQLite implementation of the audit log repository."""

    def __init__(self, db_conn: DatabaseConnection):
        """Initializes the repository with a DatabaseConnection.

        Args:
            db_conn: The database connection manager.
        """
        self.db_conn = db_conn

    def log_action(self, entry: AuditLog) -> None:
        """Saves an audit log entry.

        Args:
            entry: The AuditLog entity to save.

        Raises:
            ValidationError: If validation fails.
            DatabaseError: If database execution fails.
        """
        entry.validate()
        try:
            with self.db_conn.get_connection() as conn:
                conn.execute(
                    """
                    INSERT INTO audit_log (action, details, authorized_by)
                    VALUES (?, ?, ?)
                    """,
                    (
                        entry.action,
                        entry.details,
                        entry.authorized_by,
                    ),
                )
        except Exception as e:
            raise DatabaseError(f"Failed to save audit log: {e}") from e

    def get_recent_logs(self, limit: int = 5) -> list[AuditLog]:
        """Retrieves the most recent audit logs.

        Args:
            limit: Maximum number of logs to return.

        Returns:
            A list of recent AuditLog entities.
            Note: audit_log table doesn't have an ID or explicit timestamp column in the domain entity,
            but in SQLite we can order by rowid DESC.
        """
        try:
            with self.db_conn.get_connection() as conn:
                # Assuming audit_log table has action, details, authorized_by, timestamp
                # Let's query based on schema.sql
                cursor = conn.execute(
                    "SELECT action, details, authorized_by, timestamp FROM audit_log ORDER BY timestamp DESC LIMIT ?",
                    (limit,)
                )
                logs = []
                for row in cursor.fetchall():
                    log = AuditLog(
                        action=row["action"],
                        details=row["details"],
                        authorized_by=row["authorized_by"]
                    )
                    # Note: We don't store timestamp back in the AuditLog domain entity in Phase 1,
                    # but we can optionally add it, or just use the entity as is.
                    logs.append(log)
                return logs
        except Exception as e:
            raise DatabaseError(f"Failed to fetch recent audit logs: {e}") from e

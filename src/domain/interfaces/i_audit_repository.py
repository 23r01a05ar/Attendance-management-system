"""IAuditRepository interface."""

from abc import ABC, abstractmethod
from src.domain.entities.audit_log import AuditLog


class IAuditRepository(ABC):
    """Abstract interface for audit log operations."""

    @abstractmethod
    def log_action(self, entry: AuditLog) -> None:
        """Saves an audit log entry.

        Args:
            entry: The AuditLog entity to save.
        """

    @abstractmethod
    def get_recent_logs(self, limit: int = 5) -> list[AuditLog]:
        """Retrieves the most recent audit logs.

        Args:
            limit: Maximum number of logs to return.

        Returns:
            A list of recent AuditLog entities.
        """

"""IAuthRepository interface."""

from abc import ABC, abstractmethod
from typing import Optional
from src.domain.entities.admin_user import AdminUser


class IAuthRepository(ABC):
    """Abstract interface for administrator authentication data operations."""

    @abstractmethod
    def get_admin_user(self, username: str) -> Optional[AdminUser]:
        """Retrieves an admin user by username.

        Args:
            username: The admin username.

        Returns:
            The AdminUser entity if found, otherwise None.
        """
        pass

    @abstractmethod
    def create_admin_user(self, admin: AdminUser) -> None:
        """Creates a new admin user record.

        Args:
            admin: The AdminUser entity to create.
        """
        pass

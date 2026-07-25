"""IEmployeeRepository interface."""

from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.entities.employee import Employee


class IEmployeeRepository(ABC):
    """Abstract interface for employee data operations."""

    @abstractmethod
    def add(self, employee: Employee) -> None:
        """Adds a new employee.

        Args:
            employee: The Employee entity to add.
        """
        pass

    @abstractmethod
    def update(self, employee: Employee) -> None:
        """Updates an existing employee's details.

        Args:
            employee: The Employee entity with updated details.
        """
        pass

    @abstractmethod
    def delete(self, employee_id: str) -> None:
        """Soft deletes an employee by setting is_active=False.

        Args:
            employee_id: The unique ID of the employee to delete.
        """
        pass

    @abstractmethod
    def get_by_id(self, employee_id: str) -> Optional[Employee]:
        """Retrieves an employee by their unique ID.

        Args:
            employee_id: The unique ID of the employee.

        Returns:
            The Employee entity if found, otherwise None.
        """
        pass

    @abstractmethod
    def get_all(self, include_inactive: bool = False) -> List[Employee]:
        """Retrieves all employees.

        Args:
            include_inactive: Whether to include soft-deleted employees.

        Returns:
            A list of Employee entities.
        """
        pass

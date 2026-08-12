"""ListEmployeesUseCase implementation."""

from typing import List
from src.domain.entities.employee import Employee
from src.domain.interfaces.i_employee_repository import IEmployeeRepository


class ListEmployeesUseCase:
    """Use case for listing all employees."""

    def __init__(self, employee_repo: IEmployeeRepository):
        """Initializes the use case.

        Args:
            employee_repo: The employee repository.
        """
        self.employee_repo = employee_repo

    def execute(self, include_inactive: bool = False) -> List[Employee]:
        """Retrieves employees.

        Args:
            include_inactive: Whether to include soft-deleted employees.

        Returns:
            A list of Employee entities.

        Raises:
            DatabaseError: If database execution fails.
        """
        return self.employee_repo.get_all(include_inactive=include_inactive)

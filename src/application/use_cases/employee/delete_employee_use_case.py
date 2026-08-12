"""DeleteEmployeeUseCase implementation."""

from src.domain.interfaces.i_employee_repository import IEmployeeRepository


class DeleteEmployeeUseCase:
    """Use case for deleting an employee (soft delete)."""

    def __init__(self, employee_repo: IEmployeeRepository):
        """Initializes the use case.

        Args:
            employee_repo: The employee repository.
        """
        self.employee_repo = employee_repo

    def execute(self, employee_id: str) -> None:
        """Soft deletes an employee.

        Args:
            employee_id: The employee's unique ID.

        Raises:
            ValidationError: If employee is not found.
            DatabaseError: If database execution fails.
        """
        self.employee_repo.delete(employee_id)

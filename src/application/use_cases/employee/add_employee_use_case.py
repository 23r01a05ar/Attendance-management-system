"""AddEmployeeUseCase implementation."""

from src.domain.entities.employee import Employee
from src.domain.interfaces.i_employee_repository import IEmployeeRepository


class AddEmployeeUseCase:
    """Use case for adding a new employee."""

    def __init__(self, employee_repo: IEmployeeRepository):
        """Initializes the use case.

        Args:
            employee_repo: The employee repository.
        """
        self.employee_repo = employee_repo

    def execute(self, employee_id: str, name: str, designation: str, department: str) -> Employee:
        """Adds a new employee.

        Args:
            employee_id: The employee's unique ID.
            name: The employee's name.
            designation: The employee's designation.
            department: The employee's department.

        Returns:
            The created Employee entity.

        Raises:
            ValidationError: If validation fails or the ID already exists.
            DatabaseError: If database execution fails.
        """
        employee = Employee(
            employee_id=employee_id,
            name=name,
            designation=designation,
            department=department
        )
        employee.validate()
        self.employee_repo.add(employee)
        return employee

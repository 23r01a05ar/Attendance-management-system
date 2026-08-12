"""EditEmployeeUseCase implementation."""

from src.core.exceptions import ValidationError
from src.domain.entities.employee import Employee
from src.domain.interfaces.i_employee_repository import IEmployeeRepository


class EditEmployeeUseCase:
    """Use case for updating an existing employee."""

    def __init__(self, employee_repo: IEmployeeRepository):
        """Initializes the use case.

        Args:
            employee_repo: The employee repository.
        """
        self.employee_repo = employee_repo

    def execute(self, employee_id: str, name: str, designation: str, department: str) -> Employee:
        """Updates an existing employee's details.

        Args:
            employee_id: The employee's unique ID.
            name: The new name.
            designation: The new designation.
            department: The new department.

        Returns:
            The updated Employee entity.

        Raises:
            ValidationError: If validation fails or employee is not found.
            DatabaseError: If database execution fails.
        """
        employee = self.employee_repo.get_by_id(employee_id)
        if not employee:
            raise ValidationError(f"Employee with ID '{employee_id}' not found.")
        
        employee.name = name
        employee.designation = designation
        employee.department = department
        
        employee.validate()
        self.employee_repo.update(employee)
        return employee

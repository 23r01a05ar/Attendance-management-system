"""Unit tests for employee use cases."""

import pytest
from unittest.mock import Mock

from src.core.exceptions import ValidationError
from src.domain.entities.employee import Employee
from src.domain.interfaces.i_employee_repository import IEmployeeRepository
from src.application.use_cases.employee.add_employee_use_case import AddEmployeeUseCase
from src.application.use_cases.employee.edit_employee_use_case import EditEmployeeUseCase
from src.application.use_cases.employee.delete_employee_use_case import DeleteEmployeeUseCase
from src.application.use_cases.employee.list_employees_use_case import ListEmployeesUseCase


@pytest.fixture
def mock_employee_repo():
    """Mock repository."""
    return Mock(spec=IEmployeeRepository)


def test_add_employee_success(mock_employee_repo):
    """Test successfully adding an employee."""
    use_case = AddEmployeeUseCase(mock_employee_repo)
    result = use_case.execute("EMP001", "John Doe", "Developer", "Engineering")
    
    assert result.employee_id == "EMP001"
    assert result.name == "John Doe"
    mock_employee_repo.add.assert_called_once_with(result)


def test_add_employee_validation_failure(mock_employee_repo):
    """Test adding fails when entity validation fails (e.g. empty name)."""
    use_case = AddEmployeeUseCase(mock_employee_repo)
    with pytest.raises(ValidationError):
        use_case.execute("EMP001", "", "Developer", "Engineering")


def test_edit_employee_success(mock_employee_repo):
    """Test successfully editing an employee."""
    use_case = EditEmployeeUseCase(mock_employee_repo)
    
    existing_employee = Employee("EMP001", "Old Name", "Old Desig", "Old Dept")
    mock_employee_repo.get_by_id.return_value = existing_employee
    
    result = use_case.execute("EMP001", "New Name", "New Desig", "New Dept")
    
    assert result.name == "New Name"
    assert result.designation == "New Desig"
    assert result.department == "New Dept"
    mock_employee_repo.update.assert_called_once_with(existing_employee)


def test_edit_employee_not_found(mock_employee_repo):
    """Test editing an employee that does not exist."""
    use_case = EditEmployeeUseCase(mock_employee_repo)
    mock_employee_repo.get_by_id.return_value = None
    
    with pytest.raises(ValidationError, match="Employee with ID 'EMP001' not found."):
        use_case.execute("EMP001", "New Name", "New Desig", "New Dept")


def test_delete_employee_success(mock_employee_repo):
    """Test successfully deleting an employee."""
    use_case = DeleteEmployeeUseCase(mock_employee_repo)
    use_case.execute("EMP001")
    
    mock_employee_repo.delete.assert_called_once_with("EMP001")


def test_list_employees_success(mock_employee_repo):
    """Test retrieving employees."""
    use_case = ListEmployeesUseCase(mock_employee_repo)
    
    mock_employee_repo.get_all.return_value = [
        Employee("EMP001", "John Doe", "Dev", "IT"),
        Employee("EMP002", "Jane Doe", "QA", "IT", is_active=False),
    ]
    
    result = use_case.execute(include_inactive=True)
    assert len(result) == 2
    mock_employee_repo.get_all.assert_called_once_with(include_inactive=True)

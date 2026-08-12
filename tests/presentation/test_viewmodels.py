"""Unit tests for ViewModels."""

import pytest
from unittest.mock import Mock

from src.core.exceptions import ValidationError
from src.presentation.viewmodels.login_viewmodel import LoginViewModel
from src.presentation.viewmodels.employee_master_viewmodel import EmployeeMasterViewModel
from src.domain.entities.employee import Employee


def test_login_viewmodel_success(qtbot):
    """Test successful login emits login_success signal."""
    mock_auth_uc = Mock()
    mock_auth_uc.execute.return_value = None
    
    vm = LoginViewModel(mock_auth_uc)
    
    with qtbot.waitSignal(vm.login_success, timeout=1000):
        vm.login("admin", "password")
        
    mock_auth_uc.execute.assert_called_once_with("admin", "password")


def test_login_viewmodel_failure(qtbot):
    """Test login failure emits login_failed signal with error message."""
    mock_auth_uc = Mock()
    mock_auth_uc.execute.side_effect = ValidationError("Invalid credentials")
    
    vm = LoginViewModel(mock_auth_uc)
    
    with qtbot.waitSignal(vm.login_failed, timeout=1000) as blocker:
        vm.login("admin", "wrong")
        
    assert blocker.args == ["Invalid credentials"]


def test_employee_master_load_success(qtbot):
    """Test loading employees emits employees_loaded signal with mapped data."""
    mock_list_uc = Mock()
    mock_list_uc.execute.return_value = [
        Employee("EMP1", "Alice", "Dev", "IT")
    ]
    
    vm = EmployeeMasterViewModel(
        list_uc=mock_list_uc,
        add_uc=Mock(),
        edit_uc=Mock(),
        delete_uc=Mock()
    )
    
    with qtbot.waitSignal(vm.employees_loaded, timeout=1000) as blocker:
        vm.load_employees()
        
    emitted_data = blocker.args[0]
    assert len(emitted_data) == 1
    assert emitted_data[0]["employee_id"] == "EMP1"
    assert emitted_data[0]["name"] == "Alice"


def test_employee_master_add_success(qtbot):
    """Test adding employee emits success and reloads employees."""
    mock_add_uc = Mock()
    mock_list_uc = Mock()
    mock_list_uc.execute.return_value = []
    
    vm = EmployeeMasterViewModel(
        list_uc=mock_list_uc,
        add_uc=mock_add_uc,
        edit_uc=Mock(),
        delete_uc=Mock()
    )
    
    with qtbot.waitSignals([vm.operation_success, vm.employees_loaded], timeout=1000):
        vm.add_employee("EMP2", "Bob", "Tester", "QA")
        
    mock_add_uc.execute.assert_called_once_with("EMP2", "Bob", "Tester", "QA")


def test_employee_master_add_validation_error(qtbot):
    """Test adding employee with validation error emits error_occurred."""
    mock_add_uc = Mock()
    mock_add_uc.execute.side_effect = ValidationError("ID required")
    
    vm = EmployeeMasterViewModel(
        list_uc=Mock(),
        add_uc=mock_add_uc,
        edit_uc=Mock(),
        delete_uc=Mock()
    )
    
    with qtbot.waitSignal(vm.error_occurred, timeout=1000) as blocker:
        vm.add_employee("", "Bob", "Tester", "QA")
        
    assert "ID required" in blocker.args[0]

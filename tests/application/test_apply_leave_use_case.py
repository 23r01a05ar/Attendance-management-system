"""Unit tests for ApplyLeaveUseCase."""

import pytest
from unittest.mock import Mock, call

from src.core.exceptions import ValidationError
from src.domain.entities.leave_record import LeaveRecord
from src.domain.interfaces.i_attendance_repository import IAttendanceRepository
from src.domain.interfaces.i_audit_repository import IAuditRepository
from src.application.use_cases.attendance.apply_leave_use_case import ApplyLeaveUseCase


@pytest.fixture
def mock_attendance_repo():
    return Mock(spec=IAttendanceRepository)


@pytest.fixture
def mock_audit_repo():
    return Mock(spec=IAuditRepository)


def test_apply_leave_success(mock_attendance_repo, mock_audit_repo):
    """Test applying a standard leave without CL cap logic."""
    use_case = ApplyLeaveUseCase(mock_attendance_repo, mock_audit_repo)
    result = use_case.execute(
        employee_id="EMP001",
        date_str="2023-10-27",
        leave_type="Leave",
        authorized_by="Manager"
    )
    
    assert result.leave_type == "Leave"
    mock_attendance_repo.save_leave.assert_called_once_with(result)
    
    mock_audit_repo.log_action.assert_called_once()
    audit_call_args = mock_audit_repo.log_action.call_args[0][0]
    assert audit_call_args.action == "APPLY_LEAVE"
    assert "Applied Leave for employee EMP001" in audit_call_args.details


def test_apply_leave_cl_under_cap(mock_attendance_repo, mock_audit_repo):
    """Test applying CL when balance is available."""
    # Setup mock to return 0 existing leaves
    mock_attendance_repo.get_leave_records_by_year.return_value = []
    
    use_case = ApplyLeaveUseCase(mock_attendance_repo, mock_audit_repo)
    result = use_case.execute(
        employee_id="EMP001",
        date_str="2023-10-27",
        leave_type="CL",
        authorized_by="Manager"
    )
    
    assert result.leave_type == "CL"
    mock_attendance_repo.get_leave_records_by_year.assert_called_once_with("EMP001", 2023)
    mock_attendance_repo.save_leave.assert_called_once_with(result)


def test_apply_leave_cl_over_cap_converts_to_lop(mock_attendance_repo, mock_audit_repo):
    """Test applying CL when balance is 0 converts the leave to LOP."""
    # Setup mock to return 15 existing CLs (MAX_CL_PER_YEAR)
    existing_leaves = [
        LeaveRecord("EMP001", f"2023-01-{i:02d}", "CL", "Admin") 
        for i in range(1, 16)
    ]
    mock_attendance_repo.get_leave_records_by_year.return_value = existing_leaves
    
    use_case = ApplyLeaveUseCase(mock_attendance_repo, mock_audit_repo)
    result = use_case.execute(
        employee_id="EMP001",
        date_str="2023-10-27",
        leave_type="CL",
        authorized_by="Manager"
    )
    
    # Assert converted to LOP
    assert result.leave_type == "LOP"
    mock_attendance_repo.save_leave.assert_called_once_with(result)
    
    # Audit log should reflect LOP
    audit_call_args = mock_audit_repo.log_action.call_args[0][0]
    assert "Applied LOP for employee EMP001" in audit_call_args.details


def test_apply_leave_validation_failure(mock_attendance_repo, mock_audit_repo):
    """Test applying leave with invalid inputs raises ValidationError."""
    use_case = ApplyLeaveUseCase(mock_attendance_repo, mock_audit_repo)
    
    with pytest.raises(ValidationError):
        # Empty date
        use_case.execute("EMP001", "", "CL", "Manager")
        
    with pytest.raises(ValidationError):
        # Invalid leave type
        use_case.execute("EMP001", "2023-10-27", "INVALID", "Manager")

    # Ensure repositories were not called
    mock_attendance_repo.save_leave.assert_not_called()
    mock_audit_repo.log_action.assert_not_called()

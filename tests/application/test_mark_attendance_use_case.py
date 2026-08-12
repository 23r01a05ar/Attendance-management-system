"""Unit tests for MarkAttendanceUseCase."""

import pytest
from unittest.mock import Mock

from src.core.exceptions import ValidationError
from src.domain.interfaces.i_attendance_repository import IAttendanceRepository
from src.application.use_cases.attendance.mark_attendance_use_case import MarkAttendanceUseCase


@pytest.fixture
def mock_attendance_repo():
    """Mock attendance repository."""
    return Mock(spec=IAttendanceRepository)


def test_mark_attendance_success(mock_attendance_repo):
    """Test successfully marking attendance."""
    use_case = MarkAttendanceUseCase(mock_attendance_repo)
    result = use_case.execute(
        employee_id="EMP001",
        date_str="2023-10-27",
        status="Present"
    )
    
    assert result.employee_id == "EMP001"
    assert result.status == "Present"
    mock_attendance_repo.save_attendance.assert_called_once_with(result)


def test_mark_attendance_with_remark_success(mock_attendance_repo):
    """Test successfully marking attendance with a remark and authorization."""
    use_case = MarkAttendanceUseCase(mock_attendance_repo)
    result = use_case.execute(
        employee_id="EMP001",
        date_str="2023-10-27",
        status="Absent",
        remark="Sick leave",
        authorized_by="Admin",
        remark_date="2023-10-27"
    )
    
    assert result.remark == "Sick leave"
    assert result.authorized_by == "Admin"
    mock_attendance_repo.save_attendance.assert_called_once_with(result)


def test_mark_attendance_invalid_status(mock_attendance_repo):
    """Test validation failure for invalid status."""
    use_case = MarkAttendanceUseCase(mock_attendance_repo)
    with pytest.raises(ValidationError, match="Invalid status"):
        use_case.execute(
            employee_id="EMP001",
            date_str="2023-10-27",
            status="Late"
        )
    mock_attendance_repo.save_attendance.assert_not_called()


def test_mark_attendance_missing_authorizer(mock_attendance_repo):
    """Test validation failure when remark is present but authorizer is missing."""
    use_case = MarkAttendanceUseCase(mock_attendance_repo)
    with pytest.raises(ValidationError, match="Authorized-by field is mandatory"):
        use_case.execute(
            employee_id="EMP001",
            date_str="2023-10-27",
            status="Absent",
            remark="Sick leave",
            authorized_by=None,
            remark_date="2023-10-27"
        )
    mock_attendance_repo.save_attendance.assert_not_called()

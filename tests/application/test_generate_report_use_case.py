"""Unit tests for GenerateReportUseCase."""

import pytest
from unittest.mock import Mock

from src.core.exceptions import ValidationError
from src.application.use_cases.attendance.get_attendance_history_use_case import GetAttendanceHistoryUseCase
from src.domain.interfaces.i_report_generator import IReportGenerator
from src.application.use_cases.reports.generate_report_use_case import GenerateReportUseCase


@pytest.fixture
def mock_history_uc():
    return Mock(spec=GetAttendanceHistoryUseCase)


@pytest.fixture
def mock_report_generator():
    return Mock(spec=IReportGenerator)


def test_generate_report_success(mock_history_uc, mock_report_generator):
    """Test generating a report with valid inputs and proper aggregation."""
    
    # Mock history
    mock_history_uc.execute.return_value = [
        {"status": "Present", "leave_type": "", "employee_id": "E1", "employee_name": "Test", "department": "IT", "date": "2023-10-25", "remark": ""},
        {"status": "Present", "leave_type": "", "employee_id": "E1", "employee_name": "Test", "department": "IT", "date": "2023-10-26", "remark": ""},
        {"status": "Absent", "leave_type": "", "employee_id": "E1", "employee_name": "Test", "department": "IT", "date": "2023-10-27", "remark": ""},
        {"status": "Leave", "leave_type": "CL", "employee_id": "E1", "employee_name": "Test", "department": "IT", "date": "2023-10-28", "remark": ""},
    ]

    use_case = GenerateReportUseCase(mock_history_uc, mock_report_generator, Mock())
    use_case.execute(
        report_type="Employee", 
        start_date="2023-10-01", 
        end_date="2023-10-31", 
        output_path="/fake/path/report.pdf",
        employee_id="E1"
    )

    # Assert repository calls
    mock_history_uc.execute.assert_called_once_with(
        start_date="2023-10-01",
        end_date="2023-10-31",
        employee_id="E1",
        department=None,
        status_filter=None
    )

    # Assert report generator was called with correct summary and records
    mock_report_generator.generate_report.assert_called_once()
    call_kwargs = mock_report_generator.generate_report.call_args[1]

    assert call_kwargs["output_path"] == "/fake/path/report.pdf"
    records = call_kwargs["records"]
    assert len(records) == 4

    summary = call_kwargs["summary"]
    assert summary["total_days"] == 4
    assert summary["total_present"] == 2
    assert summary["total_absent"] == 1
    assert summary["total_leaves"] == 1
    assert summary["leave_breakdown"] == {"CL": 1}
    assert summary["attendance_percentage"] == 50.0


def test_generate_report_invalid_dates(mock_history_uc, mock_report_generator):
    """Test generating a report fails if start date > end date."""
    use_case = GenerateReportUseCase(mock_history_uc, mock_report_generator, Mock())
    with pytest.raises(ValidationError, match="Start date cannot be after end date"):
        use_case.execute("General", "2023-10-31", "2023-10-01", "/fake/path/report.pdf")

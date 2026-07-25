"""Unit tests for CLCalculator."""

from src.domain.entities.leave_record import LeaveRecord
from src.domain.services.cl_calculator import calculate_cl_balance


def test_cl_calculator_zero_cl() -> None:
    """Verifies balance when zero leave records are provided."""
    records = []
    result = calculate_cl_balance(records)
    assert result["used"] == 0
    assert result["remaining"] == 12
    assert result["converted_to_lop"] is False
    assert result["lop_count"] == 0


def test_cl_calculator_eleven_cl() -> None:
    """Verifies balance when 11 CL records are provided."""
    records = [
        LeaveRecord(employee_id="E001", date_str=f"2026-01-{i:02d}", leave_type="CL", authorized_by="Admin")
        for i in range(1, 12)
    ]
    result = calculate_cl_balance(records)
    assert result["used"] == 11
    assert result["remaining"] == 1
    assert result["converted_to_lop"] is False
    assert result["lop_count"] == 0


def test_cl_calculator_twelve_cl() -> None:
    """Verifies balance when exactly 12 CL records are provided."""
    records = [
        LeaveRecord(employee_id="E001", date_str=f"2026-01-{i:02d}", leave_type="CL", authorized_by="Admin")
        for i in range(1, 13)
    ]
    result = calculate_cl_balance(records)
    assert result["used"] == 12
    assert result["remaining"] == 0
    assert result["converted_to_lop"] is False
    assert result["lop_count"] == 0


def test_cl_calculator_thirteen_cl() -> None:
    """Verifies that 13 CL records results in 1 LOP conversion."""
    records = [
        LeaveRecord(employee_id="E001", date_str=f"2026-01-{i:02d}", leave_type="CL", authorized_by="Admin")
        for i in range(1, 14)
    ]
    result = calculate_cl_balance(records)
    assert result["used"] == 12
    assert result["remaining"] == 0
    assert result["converted_to_lop"] is True
    assert result["lop_count"] == 1


def test_cl_calculator_fifteen_cl() -> None:
    """Verifies that 15 CL records results in 3 LOP conversions."""
    records = [
        LeaveRecord(employee_id="E001", date_str=f"2026-01-{i:02d}", leave_type="CL", authorized_by="Admin")
        for i in range(1, 16)
    ]
    result = calculate_cl_balance(records)
    assert result["used"] == 12
    assert result["remaining"] == 0
    assert result["converted_to_lop"] is True
    assert result["lop_count"] == 3


def test_cl_calculator_mixed_cl_and_lop() -> None:
    """Verifies calculation with both CL and manual LOP records."""
    records = [
        LeaveRecord(employee_id="E001", date_str=f"2026-01-{i:02d}", leave_type="CL", authorized_by="Admin")
        for i in range(1, 11)
    ] + [
        LeaveRecord(employee_id="E001", date_str=f"2026-01-{i:02d}", leave_type="LOP", authorized_by="Admin")
        for i in range(11, 13)
    ]
    result = calculate_cl_balance(records)
    assert result["used"] == 10
    assert result["remaining"] == 2
    assert result["converted_to_lop"] is False
    assert result["lop_count"] == 2

"""Unit tests for domain entities."""

import pytest
from src.core.exceptions import ValidationError
from src.domain.entities.employee import Employee
from src.domain.entities.attendance_record import AttendanceRecord
from src.domain.entities.leave_record import LeaveRecord
from src.domain.entities.admin_user import AdminUser


def test_employee_validation() -> None:
    """Verifies that Employee validation correctly checks ID and name."""
    # Valid employee
    emp = Employee(employee_id="E001", name="Alice", designation="Developer", department="Engineering")
    emp.validate()  # Should not raise

    # Invalid ID
    with pytest.raises(ValidationError) as excinfo:
        Employee(employee_id="", name="Alice", designation="Developer", department="Engineering").validate()
    assert "Employee ID cannot be empty" in str(excinfo.value)

    # Invalid Name
    with pytest.raises(ValidationError) as excinfo:
        Employee(employee_id="E001", name="   ", designation="Developer", department="Engineering").validate()
    assert "Employee name cannot be empty" in str(excinfo.value)


def test_attendance_record_validation() -> None:
    """Verifies AttendanceRecord validation for dates, status, and remarks."""
    # Valid record
    rec = AttendanceRecord(employee_id="E001", date_str="2026-07-25", status="Present")
    rec.validate()  # Should not raise

    # Invalid date format
    with pytest.raises(ValidationError) as excinfo:
        AttendanceRecord(employee_id="E001", date_str="25-07-2026", status="Present").validate()
    assert "Invalid date format" in str(excinfo.value)

    # Invalid status
    with pytest.raises(ValidationError) as excinfo:
        AttendanceRecord(employee_id="E001", date_str="2026-07-25", status="Maybe").validate()
    assert "Invalid status" in str(excinfo.value)

    # Valid with remark
    rec_remark = AttendanceRecord(
        employee_id="E001",
        date_str="2026-07-25",
        status="Absent",
        remark="CL",
        authorized_by="Bob",
        remark_date="2026-07-25"
    )
    rec_remark.validate()

    # Remark missing authorized_by
    with pytest.raises(ValidationError) as excinfo:
        AttendanceRecord(
            employee_id="E001",
            date_str="2026-07-25",
            status="Absent",
            remark="CL",
            remark_date="2026-07-25"
        ).validate()
    assert "Authorized-by field is mandatory" in str(excinfo.value)

    # Remark missing remark_date
    with pytest.raises(ValidationError) as excinfo:
        AttendanceRecord(
            employee_id="E001",
            date_str="2026-07-25",
            status="Absent",
            remark="CL",
            authorized_by="Bob"
        ).validate()
    assert "Remark date is mandatory" in str(excinfo.value)


def test_leave_record_validation() -> None:
    """Verifies LeaveRecord validation for dates, leave types, and authorization."""
    # Valid leave
    leave = LeaveRecord(
        employee_id="E001",
        date_str="2026-07-25",
        leave_type="CL",
        authorized_by="Bob",
        details="Sick leave"
    )
    leave.validate()

    # Invalid type
    with pytest.raises(ValidationError) as excinfo:
        LeaveRecord(
            employee_id="E001",
            date_str="2026-07-25",
            leave_type="Sick",
            authorized_by="Bob"
        ).validate()
    assert "Invalid leave type" in str(excinfo.value)

    # Invalid date format
    with pytest.raises(ValidationError) as excinfo:
        LeaveRecord(
            employee_id="E001",
            date_str="2026/07/25",
            leave_type="CL",
            authorized_by="Bob"
        ).validate()
    assert "Invalid date format" in str(excinfo.value)


def test_admin_user_validation() -> None:
    """Verifies AdminUser validation for username and password hash."""
    # Valid
    admin = AdminUser(username="admin", password_hash="hashedpassword")
    admin.validate()

    # Empty username
    with pytest.raises(ValidationError):
        AdminUser(username="", password_hash="hash").validate()

    # Empty password_hash
    with pytest.raises(ValidationError):
        AdminUser(username="admin", password_hash="  ").validate()

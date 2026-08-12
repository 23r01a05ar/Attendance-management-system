"""Integration tests for SQLite repositories."""

import pytest
from src.core.exceptions import ValidationError
from src.domain.entities.employee import Employee
from src.domain.entities.attendance_record import AttendanceRecord
from src.domain.entities.leave_record import LeaveRecord
from src.domain.entities.admin_user import AdminUser
from src.infrastructure.database.database_connection import DatabaseConnection
from src.infrastructure.repositories.sqlite_employee_repository import SqliteEmployeeRepository
from src.infrastructure.repositories.sqlite_attendance_repository import SqliteAttendanceRepository
from src.infrastructure.repositories.sqlite_auth_repository import SqliteAuthRepository


@pytest.fixture
def db_conn(tmp_path) -> DatabaseConnection:
    """Fixture that provides an initialized temporary database connection."""
    db_file = tmp_path / "test_repos.db"
    conn_mgr = DatabaseConnection(str(db_file))
    conn_mgr.initialize_database()
    return conn_mgr


def test_sqlite_employee_repository(db_conn) -> None:
    """Tests CRUD and soft deletion operations in SqliteEmployeeRepository."""
    repo = SqliteEmployeeRepository(db_conn)

    # 1. Add Employee
    emp1 = Employee(employee_id="E001", name="Alice", designation="Dev", department="Eng")
    repo.add(emp1)

    # Verify retrieval
    retrieved = repo.get_by_id("E001")
    assert retrieved is not None
    assert retrieved.name == "Alice"
    assert retrieved.is_active is True

    # 2. Add Duplicate ID (should raise ValidationError)
    emp_dup = Employee(employee_id="E001", name="Duplicate Alice", designation="Lead", department="Eng")
    with pytest.raises(ValidationError, match="already exists"):
        repo.add(emp_dup)

    # 3. Update Employee
    emp1.name = "Alice Smith"
    emp1.designation = "Senior Dev"
    repo.update(emp1)

    retrieved = repo.get_by_id("E001")
    assert retrieved.name == "Alice Smith"
    assert retrieved.designation == "Senior Dev"

    # 4. Soft Delete Employee
    repo.delete("E001")
    retrieved = repo.get_by_id("E001")
    assert retrieved.is_active is False

    # 5. List Active vs All
    emp2 = Employee(employee_id="E002", name="Bob", designation="Designer", department="UX")
    repo.add(emp2)

    active_list = repo.get_all(include_inactive=False)
    assert len(active_list) == 1
    assert active_list[0].employee_id == "E002"

    all_list = repo.get_all(include_inactive=True)
    assert len(all_list) == 2

    # 6. Count Active
    assert repo.count_active() == 1


def test_sqlite_attendance_repository(db_conn) -> None:
    """Tests save, upsert, range queries, and leave operations in SqliteAttendanceRepository."""
    emp_repo = SqliteEmployeeRepository(db_conn)
    att_repo = SqliteAttendanceRepository(db_conn)

    # Setup active employee
    emp_repo.add(Employee(employee_id="E100", name="Bob", designation="Dev", department="Eng"))

    # 1. Save Attendance
    record = AttendanceRecord(employee_id="E100", date_str="2026-07-25", status="Present")
    att_repo.save_attendance(record)

    retrieved = att_repo.get_attendance("E100", "2026-07-25")
    assert retrieved is not None
    assert retrieved.status == "Present"

    # 2. Upsert (Overwriting same date)
    record.status = "Absent"
    record.remark = "CL"
    record.authorized_by = "Admin"
    record.remark_date = "2026-07-25"
    att_repo.save_attendance(record)

    retrieved = att_repo.get_attendance("E100", "2026-07-25")
    assert retrieved.status == "Absent"
    assert retrieved.remark == "CL"

    # 3. Foreign Key Violation (referencing invalid employee ID)
    bad_record = AttendanceRecord(employee_id="E999", date_str="2026-07-25", status="Present")
    with pytest.raises(ValidationError, match="does not exist"):
        att_repo.save_attendance(bad_record)

    # 4. Save Leave
    leave = LeaveRecord(
        employee_id="E100", date_str="2026-07-25", leave_type="CL", authorized_by="Admin", details="Casual Leave"
    )
    att_repo.save_leave(leave)

    # Fetch Leave by Year
    leaves = att_repo.get_leave_records_by_year("E100", 2026)
    assert len(leaves) == 1
    assert leaves[0].leave_type == "CL"

    # Delete Leave
    att_repo.delete_leave("E100", "2026-07-25")
    leaves = att_repo.get_leave_records_by_year("E100", 2026)
    assert len(leaves) == 0


def test_sqlite_auth_repository(db_conn) -> None:
    """Tests admin registration and credential retrieval in SqliteAuthRepository."""
    repo = SqliteAuthRepository(db_conn)

    # 1. Create Admin
    admin = AdminUser(username="admin", password_hash="hashed_pw_123")
    repo.create_admin_user(admin)

    # 2. Get Admin
    retrieved = repo.get_admin_user("admin")
    assert retrieved is not None
    assert retrieved.password_hash == "hashed_pw_123"

    # 3. Create Duplicate Admin (should raise ValidationError)
    admin_dup = AdminUser(username="admin", password_hash="new_hash")
    with pytest.raises(ValidationError, match="already exists"):
        repo.create_admin_user(admin_dup)

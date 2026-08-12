"""Unit tests for Phase 2/3 use cases."""

import pytest
from unittest.mock import Mock
from src.core.exceptions import ValidationError
from src.application.use_cases.get_dashboard_stats_use_case import GetDashboardStatsUseCase
from src.application.use_cases.attendance.get_attendance_history_use_case import GetAttendanceHistoryUseCase
from src.application.use_cases.backup.verify_backup_use_case import VerifyBackupUseCase
from src.domain.entities.employee import Employee
from src.domain.entities.attendance_record import AttendanceRecord
from src.domain.entities.leave_record import LeaveRecord
from src.domain.entities.audit_log import AuditLog

def test_get_dashboard_stats_use_case():
    emp_repo = Mock()
    att_repo = Mock()
    audit_repo = Mock()
    
    emp_repo.count_active.return_value = 10
    
    att_repo.get_attendance_for_date.return_value = [
        AttendanceRecord(employee_id="E01", date_str="2026-07-26", status="Present"),
        AttendanceRecord(employee_id="E02", date_str="2026-07-26", status="Absent")
    ]
    att_repo.get_leaves_by_date.return_value = [
        LeaveRecord(employee_id="E03", date_str="2026-07-26", leave_type="CL", authorized_by="Admin", details="")
    ]
    
    audit_repo.get_recent_logs.return_value = [
        AuditLog(action="TEST", details="test details", authorized_by="Admin")
    ]
    
    uc = GetDashboardStatsUseCase(emp_repo, att_repo, audit_repo)
    stats = uc.execute()
    
    assert stats["total_employees"] == 10
    assert stats["present_today"] == 1
    assert stats["absent_today"] == 1
    assert stats["on_leave_today"] == 1
    assert stats["attendance_percentage"] == 10.0
    assert len(stats["recent_activity"]) == 1
    assert "[TEST] test details" in stats["recent_activity"][0]

def test_verify_backup_use_case():
    backup_svc = Mock()
    backup_svc.get_backup_stats.return_value = {"is_valid": True, "employee_count": 5}
    
    uc = VerifyBackupUseCase(backup_svc)
    
    with pytest.raises(ValidationError):
        uc.execute("")
        
    stats = uc.execute("dummy.db")
    assert stats["is_valid"] is True
    assert stats["employee_count"] == 5

def test_get_attendance_history_use_case():
    att_repo = Mock()
    emp_repo = Mock()
    
    emp1 = Employee(employee_id="E01", name="Alice", designation="Dev", department="Eng")
    emp2 = Employee(employee_id="E02", name="Bob", designation="QA", department="QA")
    emp_repo.get_all.return_value = [emp1, emp2]
    emp_repo.get_by_id.return_value = emp1
    
    att_repo.get_all_attendance_history.return_value = [
        AttendanceRecord(employee_id="E01", date_str="2026-07-25", status="Present"),
        AttendanceRecord(employee_id="E02", date_str="2026-07-25", status="Absent")
    ]
    
    att_repo.get_all_leaves_history.return_value = [
        LeaveRecord(employee_id="E02", date_str="2026-07-26", leave_type="CL", authorized_by="Admin", details="")
    ]
    
    uc = GetAttendanceHistoryUseCase(att_repo, emp_repo)
    
    # 1. No filters
    results = uc.execute("2026-07-20", "2026-07-30")
    assert len(results) == 3 # 2 attendance + 1 standalone leave
    
    # 2. Filter by Department
    results_qa = uc.execute("2026-07-20", "2026-07-30", department="QA")
    assert len(results_qa) == 2 # Bob is QA (1 att, 1 leave)
    
    # 3. Filter by Status
    results_present = uc.execute("2026-07-20", "2026-07-30", status_filter="Present")
    assert len(results_present) == 1
    assert results_present[0]["employee_name"] == "Alice"
    
    # 4. Filter by Employee ID
    results_emp1 = uc.execute("2026-07-20", "2026-07-30", employee_id="E01")
    # Wait, the mocks are set to return both for attendance, but the filtering in python code limits it
    assert len(results_emp1) == 1
    assert results_emp1[0]["employee_id"] == "E01"

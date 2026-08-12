"""GetDashboardStatsUseCase implementation."""

from datetime import date
from typing import Dict, Any

from src.domain.interfaces.i_employee_repository import IEmployeeRepository
from src.domain.interfaces.i_attendance_repository import IAttendanceRepository
from src.domain.interfaces.i_audit_repository import IAuditRepository


class GetDashboardStatsUseCase:
    """Use case for retrieving dashboard statistics."""

    def __init__(
        self,
        employee_repo: IEmployeeRepository,
        attendance_repo: IAttendanceRepository,
        audit_repo: IAuditRepository,
    ):
        """Initializes the use case.

        Args:
            employee_repo: The employee repository.
            attendance_repo: The attendance repository.
            audit_repo: The audit repository.
        """
        self.employee_repo = employee_repo
        self.attendance_repo = attendance_repo
        self.audit_repo = audit_repo

    def execute(self) -> Dict[str, Any]:
        """Retrieves statistics for the dashboard.

        Returns:
            A dictionary containing:
            - total_employees: int
            - present_today: int
            - absent_today: int
            - on_leave_today: int
            - attendance_percentage: float
            - recent_activity: list of formatted string logs
        """
        today_str = date.today().strftime("%Y-%m-%d")

        # Total active employees
        total_employees = self.employee_repo.count_active()

        # To get today's attendance
        attendance_records = self.attendance_repo.get_attendance_for_date(today_str)
        leave_records = self.attendance_repo.get_leaves_by_date(today_str)

        present_today = sum(1 for r in attendance_records if r.status == "Present")
        half_day_today = sum(1 for r in attendance_records if r.status == "Half Day")
        
        # Merge leave records logic for today
        td_leave_emp_ids = {r.employee_id for r in leave_records if r.leave_type == "TD"}
        other_leave_emp_ids = {r.employee_id for r in leave_records if r.leave_type != "TD"}
        
        # If they have an attendance record as TD or they applied for TD leave and don't have an absent record, they are present.
        present_today = sum(1 for r in attendance_records if r.status in ("Present", "TD"))
        half_day_today = sum(1 for r in attendance_records if r.status == "Half Day")
        
        # Any employee who has a TD leave but wasn't caught in attendance_records
        present_att_emp_ids = {r.employee_id for r in attendance_records if r.status in ("Present", "TD", "Half Day")}
        td_only_present = len(td_leave_emp_ids - present_att_emp_ids)
        present_today += td_only_present

        absent_today = sum(1 for r in attendance_records if r.status == "Absent" and r.employee_id not in td_leave_emp_ids and r.employee_id not in other_leave_emp_ids)
        on_leave_today = len(other_leave_emp_ids)

        # Attendance Percentage based on active employees expected to work
        # Half Day counts as 0.5 present
        present_equivalent = present_today + (half_day_today * 0.5)
        attendance_percentage = (present_equivalent / total_employees * 100) if total_employees > 0 else 0.0

        # Recent activity
        recent_logs = self.audit_repo.get_recent_logs(limit=5)
        recent_activity = []
        for log in recent_logs:
            # We don't have timestamp in the entity, but we could just format the action and details
            recent_activity.append(f"[{log.action}] {log.details}")

        return {
            "total_employees": total_employees,
            "present_today": present_today,
            "half_day_today": half_day_today,
            "absent_today": absent_today,
            "on_leave_today": on_leave_today,
            "attendance_percentage": round(attendance_percentage, 1),
            "recent_activity": recent_activity
        }

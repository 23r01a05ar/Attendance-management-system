"""Get Attendance History Use Case."""

from typing import List, Dict, Any, Optional
from src.domain.interfaces.i_attendance_repository import IAttendanceRepository
from src.domain.interfaces.i_employee_repository import IEmployeeRepository


class GetAttendanceHistoryUseCase:
    """Use case for retrieving combined attendance and leave history."""

    def __init__(
        self,
        attendance_repo: IAttendanceRepository,
        employee_repo: IEmployeeRepository
    ):
        self.attendance_repo = attendance_repo
        self.employee_repo = employee_repo

    def execute(
        self,
        start_date: str,
        end_date: str,
        employee_id: Optional[str] = None,
        department: Optional[str] = None,
        status_filter: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Retrieves and formats history data.

        Args:
            start_date: Start date string.
            end_date: End date string.
            employee_id: Optional employee ID filter.
            department: Optional department filter.
            status_filter: Optional status filter ("Present", "Absent", "Leave").

        Returns:
            A list of dictionary records.
        """
        # Fetch employees for mapping and filtering
        # Fetch employees for mapping and filtering
        if employee_id:
            emp = self.employee_repo.get_by_id(employee_id)
            if not emp:
                return []
            if department and emp.department != department:
                return []
            employees = [emp]
            valid_emp_ids = {employee_id}
            emp_map = {employee_id: emp}
        else:
            employees = self.employee_repo.get_all(include_inactive=True)
            if department:
                employees = [e for e in employees if e.department == department]
            valid_emp_ids = {e.employee_id for e in employees}
            emp_map = {e.employee_id: e for e in employees}

        # Fetch records
        attendance_records = self.attendance_repo.get_all_attendance_history(start_date, end_date, employee_id)
        leave_records = self.attendance_repo.get_all_leaves_history(start_date, end_date, employee_id)
        
        results = []
        
        # Combine attendance and leaves
        # For simplicity, if there's a leave on a date, it might override absent/present or they can be merged.
        leave_map = {(r.employee_id, r.date_str): r for r in leave_records}
        
        # Process attendance
        for att in attendance_records:
            if att.employee_id not in valid_emp_ids:
                continue
                
            emp = emp_map[att.employee_id]
            is_leave = (att.employee_id, att.date_str) in leave_map
            
            final_status = att.status
            leave_type = ""
            if is_leave:
                lt = leave_map[(att.employee_id, att.date_str)].leave_type
                if lt == "TD":
                    final_status = "TD"
                else:
                    final_status = "Leave"
                    leave_type = lt
                
            if status_filter and final_status != status_filter:
                continue
                
            results.append({
                "date": att.date_str,
                "employee_id": att.employee_id,
                "employee_name": emp.name,
                "department": emp.department,
                "status": final_status,
                "leave_type": leave_type,
                "remark": att.remark
            })
            
        # Process standalone leaves (where no attendance record exists)
        att_map = {(r.employee_id, r.date_str) for r in attendance_records}
        for lr in leave_records:
            if lr.employee_id not in valid_emp_ids:
                continue
            if (lr.employee_id, lr.date_str) in att_map:
                continue # Already processed above
                
            final_status = "TD" if lr.leave_type == "TD" else "Leave"
            leave_type = "" if lr.leave_type == "TD" else lr.leave_type

            if status_filter and status_filter != final_status:
                continue
                
            emp = emp_map[lr.employee_id]
            results.append({
                "date": lr.date_str,
                "employee_id": lr.employee_id,
                "employee_name": emp.name,
                "department": emp.department,
                "status": final_status,
                "leave_type": leave_type,
                "remark": lr.details
            })
            
        # Sort by date descending, then employee_id
        results.sort(key=lambda x: (x["date"], x["employee_id"]), reverse=True)
        return results

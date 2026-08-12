"""Employee Mode ViewModel."""

from PyQt5.QtCore import QObject, pyqtSignal
from src.application.use_cases.attendance.mark_attendance_use_case import MarkAttendanceUseCase
from src.application.use_cases.employee.list_employees_use_case import ListEmployeesUseCase
from src.application.use_cases.attendance.apply_leave_use_case import ApplyLeaveUseCase
from src.core.exceptions import ValidationError, DatabaseError


class EmployeeModeViewModel(QObject):
    """ViewModel for the Employee Mode screen."""
    
    attendance_marked = pyqtSignal()
    mark_failed = pyqtSignal(str)
    
    def __init__(self, mark_attendance_use_case: MarkAttendanceUseCase, list_employees_use_case: ListEmployeesUseCase, apply_leave_use_case: ApplyLeaveUseCase):
        """Initializes the ViewModel.
        
        Args:
            mark_attendance_use_case: Use case for marking attendance.
            list_employees_use_case: Use case for validating employee IDs.
            apply_leave_use_case: Use case for applying leave.
        """
        super().__init__()
        self._mark_attendance_use_case = mark_attendance_use_case
        self._list_employees_use_case = list_employees_use_case
        self._apply_leave_use_case = apply_leave_use_case

    def mark_attendance(self, employee_id: str, date_str: str, status: str, remark: str = "") -> None:
        """Attempts to mark attendance for the employee.
        
        Args:
            employee_id: The employee's ID.
            date_str: Date in YYYY-MM-DD.
            status: Optional status string (None, CL, LOP, Half Day).
            remark: Optional remark.
        """
        if not employee_id or not employee_id.strip():
            self.mark_failed.emit("Employee ID is required.")
            return
            
        try:
            employees = self._list_employees_use_case.execute()
            if not any(emp.employee_id == employee_id.strip() for emp in employees):
                self.mark_failed.emit("Employee ID not found.")
                return
        except Exception as e:
            self.mark_failed.emit(f"Failed to validate employee: {e}")
            return

        final_status = "Present"
        leave_type = ""
        
        if status == "Leave":
            final_status = "Leave"
            leave_type = status
        elif status in ["Absent", "Half Day", "TD"]:
            final_status = status
            
        try:
            if final_status == "Leave":
                self._apply_leave_use_case.execute(
                    employee_id=employee_id.strip(),
                    date_str=date_str,
                    leave_type=leave_type,
                    authorized_by=employee_id.strip(),
                    details=remark.strip()
                )
            else:
                self._mark_attendance_use_case.execute(
                    employee_id=employee_id.strip(),
                    date_str=date_str,
                    status=final_status,
                    remark=remark.strip(),
                    authorized_by=employee_id.strip()
                )
            self.attendance_marked.emit()
        except (ValidationError, DatabaseError) as e:
            self.mark_failed.emit(str(e))
        except Exception as e:
            self.mark_failed.emit(f"An unexpected error occurred: {e}")

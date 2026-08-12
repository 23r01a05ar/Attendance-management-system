"""Attendance Entry ViewModel."""

from typing import Optional
from PyQt5.QtCore import QObject, pyqtSignal

from src.application.use_cases.employee.list_employees_use_case import ListEmployeesUseCase
from src.application.use_cases.attendance.mark_attendance_use_case import MarkAttendanceUseCase
from src.application.use_cases.attendance.apply_leave_use_case import ApplyLeaveUseCase
from src.application.use_cases.attendance.get_attendance_history_use_case import GetAttendanceHistoryUseCase
from src.core.exceptions import ValidationError, DatabaseError


class AttendanceEntryViewModel(QObject):
    """ViewModel for the Attendance Entry screen."""
    
    employees_loaded = pyqtSignal(list)
    history_loaded = pyqtSignal(list)
    operation_success = pyqtSignal(str)
    error_occurred = pyqtSignal(str)
    
    def __init__(
        self,
        list_employees_uc: ListEmployeesUseCase,
        mark_attendance_uc: MarkAttendanceUseCase,
        apply_leave_uc: ApplyLeaveUseCase,
        history_uc: GetAttendanceHistoryUseCase
    ):
        """Initializes the ViewModel.
        
        Args:
            list_employees_uc: Use case for listing employees.
            mark_attendance_uc: Use case for marking standard attendance.
            apply_leave_uc: Use case for applying leave.
            history_uc: Use case for retrieving history.
        """
        super().__init__()
        self._list_employees_uc = list_employees_uc
        self._mark_attendance_uc = mark_attendance_uc
        self._apply_leave_uc = apply_leave_uc
        self._history_uc = history_uc
        
    def load_employees(self) -> None:
        """Loads all active employees and emits them for the dropdown."""
        try:
            employees = self._list_employees_uc.execute()
            emp_data = [
                {
                    "employee_id": e.employee_id,
                    "name": e.name,
                    "department": e.department
                }
                for e in employees
            ]
            self.employees_loaded.emit(emp_data)
        except Exception as e:
            self.error_occurred.emit(f"Failed to load employees: {e}")
            
    def submit_entry(
        self,
        emp_id: str,
        date_str: str,
        status: str,
        leave_type: str,
        remark: str,
        authorized_by: str,
        remark_date: str
    ) -> None:
        """Submits an attendance or leave entry.
        
        Args:
            emp_id: Employee ID.
            date_str: Date (YYYY-MM-DD).
            status: "Present", "Absent", or "Leave".
            leave_type: "CL", "LOP", etc. (only if status is Leave).
            remark: Additional remark.
            authorized_by: Who authorized the remark/leave.
            remark_date: Date of authorization.
        """
        try:
            if status == "Leave":
                if not leave_type:
                    raise ValidationError("Leave Type is required for leave entries.")
                if not authorized_by:
                    raise ValidationError("Authorized By is required for leave entries.")
                    
                self._apply_leave_uc.execute(
                    employee_id=emp_id,
                    date_str=date_str,
                    leave_type=leave_type,
                    authorized_by=authorized_by,
                    details=remark if remark else None
                )
            else:
                # Standard attendance (Present, or Absent)
                opt_remark = remark if remark else None
                opt_auth = authorized_by if authorized_by else None
                opt_remark_date = remark_date if remark_date else None
                
                self._mark_attendance_uc.execute(
                    employee_id=emp_id,
                    date_str=date_str,
                    status=status,
                    remark=opt_remark,
                    authorized_by=opt_auth,
                    remark_date=opt_remark_date
                )
                
                
            self.operation_success.emit(f"Successfully recorded for {emp_id} on {date_str}.")
        except ValidationError as e:
            self.error_occurred.emit(str(e))
        except DatabaseError as e:
            self.error_occurred.emit(f"Database error: {e}")
        except Exception as e:
            self.error_occurred.emit(f"Unexpected error: {e}")

    def load_history(self, start_date: str, end_date: str, employee_id: Optional[str] = None, department: Optional[str] = None, status: Optional[str] = None) -> None:
        """Loads attendance history based on filters."""
        try:
            results = self._history_uc.execute(
                start_date=start_date,
                end_date=end_date,
                employee_id=employee_id,
                department=department,
                status_filter=status
            )
            self.history_loaded.emit(results)
        except Exception as e:
            self.error_occurred.emit(f"Failed to load history: {e}")

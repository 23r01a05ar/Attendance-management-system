"""Reports ViewModel."""

from typing import Optional
from PyQt5.QtCore import QObject, pyqtSignal

from src.application.use_cases.employee.list_employees_use_case import ListEmployeesUseCase
from src.application.use_cases.reports.generate_report_use_case import GenerateReportUseCase
from src.core.exceptions import ValidationError, DatabaseError


class ReportsViewModel(QObject):
    """ViewModel for the Reports screen."""
    
    employees_loaded = pyqtSignal(list)
    report_generated = pyqtSignal(str)
    error_occurred = pyqtSignal(str)
    generation_started = pyqtSignal()
    
    def __init__(
        self,
        list_employees_uc: ListEmployeesUseCase,
        generate_report_uc: GenerateReportUseCase
    ):
        """Initializes the ViewModel."""
        super().__init__()
        self._list_employees_uc = list_employees_uc
        self._generate_report_uc = generate_report_uc
        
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
            
    def generate_report(self, report_type: str, start_date: str, end_date: str, target_folder: str, emp_id: Optional[str] = None, dept: Optional[str] = None) -> None:
        """Generates a PDF report.
        
        Args:
            report_type: 'Employee', 'Department', 'Daily', 'Monthly', 'Leave'
            start_date: Start date (YYYY-MM-DD).
            end_date: End date (YYYY-MM-DD).
            target_folder: Directory to save the PDF.
            emp_id: Optional Employee ID.
            dept: Optional Department.
        """
        try:
            self.generation_started.emit()
            from PyQt5.QtWidgets import QApplication
            QApplication.processEvents()
            
            self._generate_report_uc.execute(
                report_type=report_type,
                start_date=start_date,
                end_date=end_date,
                output_path=target_folder,
                employee_id=emp_id,
                department=dept
            )
            self.report_generated.emit(f"Report successfully saved to:\n{target_folder}")
        except ValidationError as e:
            self.error_occurred.emit(str(e))
        except DatabaseError as e:
            self.error_occurred.emit(f"Database error: {e}")
        except Exception as e:
            self.error_occurred.emit(f"Unexpected error: {e}")

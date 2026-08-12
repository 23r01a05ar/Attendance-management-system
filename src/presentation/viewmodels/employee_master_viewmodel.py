"""Employee Master ViewModel."""

from PyQt5.QtCore import QObject, pyqtSignal
from src.application.use_cases.employee.list_employees_use_case import ListEmployeesUseCase
from src.application.use_cases.employee.add_employee_use_case import AddEmployeeUseCase
from src.application.use_cases.employee.edit_employee_use_case import EditEmployeeUseCase
from src.application.use_cases.employee.delete_employee_use_case import DeleteEmployeeUseCase
from src.core.exceptions import ValidationError, DatabaseError


class EmployeeMasterViewModel(QObject):
    """ViewModel for the Employee Master screen."""
    
    employees_loaded = pyqtSignal(list)
    error_occurred = pyqtSignal(str)
    operation_success = pyqtSignal(str)
    
    def __init__(
        self,
        list_uc: ListEmployeesUseCase,
        add_uc: AddEmployeeUseCase,
        edit_uc: EditEmployeeUseCase,
        delete_uc: DeleteEmployeeUseCase
    ):
        """Initializes the ViewModel.
        
        Args:
            list_uc: Use case for listing employees.
            add_uc: Use case for adding an employee.
            edit_uc: Use case for editing an employee.
            delete_uc: Use case for deleting an employee.
        """
        super().__init__()
        self._list_uc = list_uc
        self._add_uc = add_uc
        self._edit_uc = edit_uc
        self._delete_uc = delete_uc
        
    def load_employees(self) -> None:
        """Loads all active employees and emits them."""
        try:
            employees = self._list_uc.execute()
            # Convert domain entities to dicts for the view
            emp_data = [
                {
                    "employee_id": e.employee_id,
                    "name": e.name,
                    "designation": e.designation,
                    "department": e.department
                }
                for e in employees
            ]
            self.employees_loaded.emit(emp_data)
        except Exception as e:
            self.error_occurred.emit(f"Failed to load employees: {e}")
            
    def add_employee(self, emp_id: str, name: str, designation: str, department: str) -> None:
        """Adds a new employee.
        
        Args:
            emp_id: The employee ID.
            name: The employee's name.
            designation: The employee's designation.
            department: The employee's department.
        """
        try:
            self._add_uc.execute(emp_id, name, designation, department)
            self.operation_success.emit("Employee added successfully.")
            self.load_employees()
        except ValidationError as e:
            self.error_occurred.emit(str(e))
        except DatabaseError as e:
            self.error_occurred.emit(f"Database error: {e}")
            
    def update_employee(self, emp_id: str, name: str, designation: str, department: str) -> None:
        """Updates an existing employee.
        
        Args:
            emp_id: The employee ID.
            name: The new name.
            designation: The new designation.
            department: The new department.
        """
        try:
            self._edit_uc.execute(emp_id, name, designation, department)
            self.operation_success.emit("Employee updated successfully.")
            self.load_employees()
        except ValidationError as e:
            self.error_occurred.emit(str(e))
        except DatabaseError as e:
            self.error_occurred.emit(f"Database error: {e}")
            
    def delete_employee(self, emp_id: str) -> None:
        """Soft-deletes an employee.
        
        Args:
            emp_id: The employee ID to delete.
        """
        try:
            self._delete_uc.execute(emp_id)
            self.operation_success.emit("Employee deleted successfully.")
            self.load_employees()
        except ValidationError as e:
            self.error_occurred.emit(str(e))
        except DatabaseError as e:
            self.error_occurred.emit(f"Database error: {e}")

"""ApplyLeaveUseCase implementation."""

from typing import Optional
from src.domain.entities.leave_record import LeaveRecord
from src.domain.entities.audit_log import AuditLog
from src.domain.interfaces.i_attendance_repository import IAttendanceRepository
from src.domain.interfaces.i_audit_repository import IAuditRepository
from src.domain.services.cl_calculator import calculate_cl_balance
from src.core.exceptions import ValidationError


class ApplyLeaveUseCase:
    """Use case for applying a leave (CL, LOP, TD, etc)."""

    def __init__(self, attendance_repo: IAttendanceRepository, audit_repo: IAuditRepository):
        """Initializes the use case.

        Args:
            attendance_repo: The attendance repository.
            audit_repo: The audit log repository.
        """
        self.attendance_repo = attendance_repo
        self.audit_repo = audit_repo

    def execute(
        self,
        employee_id: str,
        date_str: str,
        leave_type: str,
        authorized_by: str,
        details: Optional[str] = None
    ) -> LeaveRecord:
        """Applies a leave for an employee.

        If leave_type is "CL", this uses the CLCalculator to determine if the cap is reached.
        If the cap is reached, the leave is automatically converted to "LOP".
        Writes an audit log entry upon success.

        Args:
            employee_id: The ID of the employee.
            date_str: The date (YYYY-MM-DD).
            leave_type: "CL", "LOP", "Leave", "TD", "Other".
            authorized_by: Who authorized the leave.
            details: Optional details/remark.

        Returns:
            The saved LeaveRecord entity.

        Raises:
            ValidationError: If validation fails.
            DatabaseError: If database execution fails.
        """
        if not date_str:
            raise ValidationError("Date cannot be empty.")
        if not leave_type or not leave_type.strip():
            raise ValidationError("Leave Type is required.")
        if not authorized_by or not authorized_by.strip():
            raise ValidationError("Authorized By is required.")
        
        try:
            year = int(date_str.split("-")[0])
        except (ValueError, IndexError):
            raise ValidationError(f"Invalid date format: {date_str}. Must be YYYY-MM-DD.")

        # Handle CL cap boundary
        if leave_type == "CL":
            existing_leaves = self.attendance_repo.get_leave_records_by_year(employee_id, year)
            balance = calculate_cl_balance(existing_leaves)
            if balance["remaining"] <= 0:
                leave_type = "LOP"

        # Create and validate leave record
        record = LeaveRecord(
            employee_id=employee_id,
            date_str=date_str,
            leave_type=leave_type,
            authorized_by=authorized_by,
            details=details,
        )
        record.validate()

        # Persist leave
        self.attendance_repo.save_leave(record)

        # Write audit log
        audit_details = f"Applied {leave_type} for employee {employee_id} on {date_str}."
        if details:
            audit_details += f" Details: {details}"

        audit_log = AuditLog(
            action="APPLY_LEAVE",
            details=audit_details,
            authorized_by=authorized_by,
        )
        self.audit_repo.log_action(audit_log)

        return record

"""MarkAttendanceUseCase implementation."""

from typing import Optional
from src.domain.entities.attendance_record import AttendanceRecord
from src.domain.interfaces.i_attendance_repository import IAttendanceRepository


class MarkAttendanceUseCase:
    """Use case for marking employee attendance."""

    def __init__(self, attendance_repo: IAttendanceRepository):
        """Initializes the use case.

        Args:
            attendance_repo: The attendance repository.
        """
        self.attendance_repo = attendance_repo

    def execute(
        self,
        employee_id: str,
        date_str: str,
        status: str,
        remark: Optional[str] = None,
        authorized_by: Optional[str] = None,
        remark_date: Optional[str] = None,
    ) -> AttendanceRecord:
        """Marks or updates an attendance record.

        Args:
            employee_id: The ID of the employee.
            date_str: The date of the attendance (YYYY-MM-DD).
            status: "Present" or "Absent".
            remark: Optional remark.
            authorized_by: Authorizer if remark is provided.
            remark_date: Date of remark authorization.

        Returns:
            The saved AttendanceRecord entity.
            
        Raises:
            ValidationError: If validation fails (e.g. invalid date/status, missing authorizer).
            DatabaseError: If database execution fails.
        """
        record = AttendanceRecord(
            employee_id=employee_id,
            date_str=date_str,
            status=status,
            remark=remark,
            authorized_by=authorized_by,
            remark_date=remark_date,
        )
        record.validate()
        
        self.attendance_repo.save_attendance(record)
        return record

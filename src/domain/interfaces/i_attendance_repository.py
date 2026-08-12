"""IAttendanceRepository interface."""

from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.entities.attendance_record import AttendanceRecord
from src.domain.entities.leave_record import LeaveRecord


class IAttendanceRepository(ABC):
    """Abstract interface for attendance and leave data operations."""

    @abstractmethod
    def save_attendance(self, record: AttendanceRecord) -> None:
        """Saves or updates an attendance record.

        Args:
            record: The AttendanceRecord entity to save.
        """

    @abstractmethod
    def get_attendance(self, employee_id: str, date_str: str) -> Optional[AttendanceRecord]:
        """Retrieves an attendance record for a specific employee and date.

        Args:
            employee_id: The ID of the employee.
            date_str: The date string (YYYY-MM-DD).

        Returns:
            The AttendanceRecord entity if found, otherwise None.
        """

    @abstractmethod
    def get_attendance_for_date(self, date_str: str) -> List[AttendanceRecord]:
        """Retrieves all attendance records for a specific date.

        Args:
            date_str: The date string (YYYY-MM-DD).

        Returns:
            A list of AttendanceRecord entities.
        """

    @abstractmethod
    def get_attendance_range(self, employee_id: str, start_date: str, end_date: str) -> List[AttendanceRecord]:
        """Retrieves attendance records for an employee within a date range.

        Args:
            employee_id: The ID of the employee.
            start_date: The start date string (YYYY-MM-DD).
            end_date: The end date string (YYYY-MM-DD).

        Returns:
            A list of AttendanceRecord entities.
        """

    @abstractmethod
    def get_leaves_by_date(self, date_str: str) -> list[LeaveRecord]:
        """Retrieves all leave records for a specific date.

        Args:
            date_str: The date to query.

        Returns:
            A list of LeaveRecord entities.
        """

    @abstractmethod
    def save_leave(self, record: LeaveRecord) -> None:
        """Saves a leave record.

        Args:
            record: The LeaveRecord entity to save.
        """

    @abstractmethod
    def get_leave_records_by_year(self, employee_id: str, year: int) -> List[LeaveRecord]:
        """Retrieves all leave records for an employee for a specific calendar year.

        Args:
            employee_id: The ID of the employee.
            year: The calendar year (e.g. 2026).

        Returns:
            A list of LeaveRecord entities.
        """

    @abstractmethod
    def delete_leave(self, employee_id: str, date_str: str) -> None:
        """Deletes a leave record for a specific employee and date.

        Args:
            employee_id: The ID of the employee.
            date_str: The date string (YYYY-MM-DD).
        """

    @abstractmethod
    def get_all_attendance_history(self, start_date: str, end_date: str, employee_id: Optional[str] = None) -> List[AttendanceRecord]:
        """Retrieves attendance records for all employees or a specific employee within a date range.

        Args:
            start_date: Start date string.
            end_date: End date string.
            employee_id: Optional employee ID filter.

        Returns:
            A list of AttendanceRecord entities.
        """

    @abstractmethod
    def get_all_leaves_history(self, start_date: str, end_date: str, employee_id: Optional[str] = None) -> List[LeaveRecord]:
        """Retrieves leave records for all employees or a specific employee within a date range.

        Args:
            start_date: Start date string.
            end_date: End date string.
            employee_id: Optional employee ID filter.

        Returns:
            A list of LeaveRecord entities.
        """

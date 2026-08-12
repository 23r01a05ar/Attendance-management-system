"""SqliteAttendanceRepository implementation."""

import sqlite3
from typing import List, Optional
from src.core.exceptions import DatabaseError, ValidationError
from src.domain.entities.attendance_record import AttendanceRecord
from src.domain.entities.leave_record import LeaveRecord
from src.domain.interfaces.i_attendance_repository import IAttendanceRepository
from src.infrastructure.database.database_connection import DatabaseConnection


class SqliteAttendanceRepository(IAttendanceRepository):
    """SQLite implementation of the attendance and leave repository."""

    def __init__(self, db_conn: DatabaseConnection):
        """Initializes the repository with a DatabaseConnection.

        Args:
            db_conn: The database connection manager.
        """
        self.db_conn = db_conn

    def save_attendance(self, record: AttendanceRecord) -> None:
        """Saves or updates an attendance record using upsert.

        Args:
            record: The AttendanceRecord entity to save.

        Raises:
            ValidationError: If the referenced employee ID does not exist.
            DatabaseError: If database execution fails.
        """
        record.validate()
        try:
            with self.db_conn.get_connection() as conn:
                conn.execute(
                    """
                    INSERT INTO attendance_records (employee_id, date, status, remark, authorized_by, remark_date)
                    VALUES (?, ?, ?, ?, ?, ?)
                    ON CONFLICT(employee_id, date) DO UPDATE SET
                        status = excluded.status,
                        remark = excluded.remark,
                        authorized_by = excluded.authorized_by,
                        remark_date = excluded.remark_date;
                    """,
                    (
                        record.employee_id,
                        record.date_str,
                        record.status,
                        record.remark,
                        record.authorized_by,
                        record.remark_date,
                    ),
                )
        except DatabaseError as e:
            orig_err = e.__cause__ if e.__cause__ else e
            if isinstance(orig_err, sqlite3.IntegrityError):
                raise ValidationError(f"Employee with ID '{record.employee_id}' does not exist.") from e
            raise DatabaseError(f"Failed to save attendance record: {e}") from e

    def get_attendance(self, employee_id: str, date_str: str) -> Optional[AttendanceRecord]:
        """Retrieves an attendance record for a specific employee and date.

        Args:
            employee_id: The ID of the employee.
            date_str: The date string (YYYY-MM-DD).

        Returns:
            The AttendanceRecord entity if found, otherwise None.

        Raises:
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                cursor = conn.execute(
                    """
                    SELECT employee_id, date, status, remark, authorized_by, remark_date
                    FROM attendance_records
                    WHERE employee_id = ? AND date = ?;
                    """,
                    (employee_id, date_str),
                )
                row = cursor.fetchone()
                if row:
                    return AttendanceRecord(
                        employee_id=row["employee_id"],
                        date_str=row["date"],
                        status=row["status"],
                        remark=row["remark"],
                        authorized_by=row["authorized_by"],
                        remark_date=row["remark_date"],
                    )
                return None
        except DatabaseError as e:
            raise DatabaseError(f"Failed to fetch attendance record: {e}") from e

    def get_attendance_for_date(self, date_str: str) -> List[AttendanceRecord]:
        """Retrieves all attendance records for a specific date.

        Args:
            date_str: The date string (YYYY-MM-DD).

        Returns:
            A list of AttendanceRecord entities.

        Raises:
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                cursor = conn.execute(
                    """
                    SELECT employee_id, date, status, remark, authorized_by, remark_date
                    FROM attendance_records
                    WHERE date = ?;
                    """,
                    (date_str,),
                )
                return [
                    AttendanceRecord(
                        employee_id=row["employee_id"],
                        date_str=row["date"],
                        status=row["status"],
                        remark=row["remark"],
                        authorized_by=row["authorized_by"],
                        remark_date=row["remark_date"],
                    )
                    for row in cursor.fetchall()
                ]
        except DatabaseError as e:
            raise DatabaseError(f"Failed to fetch attendance records for date: {e}") from e

    def get_attendance_range(self, employee_id: str, start_date: str, end_date: str) -> List[AttendanceRecord]:
        """Retrieves attendance records for an employee within a date range.

        Args:
            employee_id: The ID of the employee.
            start_date: The start date string (YYYY-MM-DD).
            end_date: The end date string (YYYY-MM-DD).

        Returns:
            A list of AttendanceRecord entities.

        Raises:
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                cursor = conn.execute(
                    """
                    SELECT employee_id, date, status, remark, authorized_by, remark_date
                    FROM attendance_records
                    WHERE employee_id = ? AND date BETWEEN ? AND ?
                    ORDER BY date ASC;
                    """,
                    (employee_id, start_date, end_date),
                )
                return [
                    AttendanceRecord(
                        employee_id=row["employee_id"],
                        date_str=row["date"],
                        status=row["status"],
                        remark=row["remark"],
                        authorized_by=row["authorized_by"],
                        remark_date=row["remark_date"],
                    )
                    for row in cursor.fetchall()
                ]
        except DatabaseError as e:
            raise DatabaseError(f"Failed to fetch attendance records in range: {e}") from e

    def save_leave(self, record: LeaveRecord) -> None:
        """Saves a leave record using upsert.

        Args:
            record: The LeaveRecord entity to save.

        Raises:
            ValidationError: If the referenced employee ID does not exist.
            DatabaseError: If database execution fails.
        """
        record.validate()
        try:
            with self.db_conn.get_connection() as conn:
                conn.execute(
                    """
                    INSERT INTO leave_records (employee_id, date, leave_type, authorized_by, details)
                    VALUES (?, ?, ?, ?, ?)
                    ON CONFLICT(employee_id, date) DO UPDATE SET
                        leave_type = excluded.leave_type,
                        authorized_by = excluded.authorized_by,
                        details = excluded.details;
                    """,
                    (
                        record.employee_id,
                        record.date_str,
                        record.leave_type,
                        record.authorized_by,
                        record.details,
                    ),
                )
        except DatabaseError as e:
            orig_err = e.__cause__ if e.__cause__ else e
            if isinstance(orig_err, sqlite3.IntegrityError):
                raise ValidationError(f"Employee with ID '{record.employee_id}' does not exist.") from e
            raise DatabaseError(f"Failed to save leave record: {e}") from e

    def get_leave_records_by_year(self, employee_id: str, year: int) -> List[LeaveRecord]:
        """Retrieves all leave records for an employee for a specific calendar year.

        Args:
            employee_id: The ID of the employee.
            year: The calendar year (e.g. 2026).

        Returns:
            A list of LeaveRecord entities.

        Raises:
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                start_date = f"{year}-01-01"
                end_date = f"{year}-12-31"
                cursor = conn.execute(
                    """
                    SELECT employee_id, date, leave_type, authorized_by, details
                    FROM leave_records
                    WHERE employee_id = ? AND date BETWEEN ? AND ?
                    ORDER BY date ASC;
                    """,
                    (employee_id, start_date, end_date),
                )
                return [
                    LeaveRecord(
                        employee_id=row["employee_id"],
                        date_str=row["date"],
                        leave_type=row["leave_type"],
                        authorized_by=row["authorized_by"],
                        details=row["details"],
                    )
                    for row in cursor.fetchall()
                ]
        except DatabaseError as e:
            raise DatabaseError(f"Failed to fetch leave records for year: {e}") from e

    def get_leaves_by_date(self, date_str: str) -> List[LeaveRecord]:
        """Retrieves all leave records for a specific date.

        Args:
            date_str: The date string (YYYY-MM-DD).

        Returns:
            A list of LeaveRecord entities.

        Raises:
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                cursor = conn.execute(
                    """
                    SELECT employee_id, date, leave_type, authorized_by, details
                    FROM leave_records
                    WHERE date = ?;
                    """,
                    (date_str,),
                )
                return [
                    LeaveRecord(
                        employee_id=row["employee_id"],
                        date_str=row["date"],
                        leave_type=row["leave_type"],
                        authorized_by=row["authorized_by"],
                        details=row["details"],
                    )
                    for row in cursor.fetchall()
                ]
        except DatabaseError as e:
            raise DatabaseError(f"Failed to fetch leave records for date: {e}") from e

    def delete_leave(self, employee_id: str, date_str: str) -> None:
        """Deletes a leave record for a specific employee and date.

        Args:
            employee_id: The ID of the employee.
            date_str: The date string (YYYY-MM-DD).

        Raises:
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                conn.execute(
                    "DELETE FROM leave_records WHERE employee_id = ? AND date = ?;",
                    (employee_id, date_str),
                )
        except DatabaseError as e:
            raise DatabaseError(f"Failed to delete leave record: {e}") from e

    def get_all_attendance_history(self, start_date: str, end_date: str, employee_id: Optional[str] = None) -> List[AttendanceRecord]:
        """Retrieves attendance records for all employees or a specific employee within a date range."""
        try:
            with self.db_conn.get_connection() as conn:
                query = """
                    SELECT employee_id, date, status, remark, authorized_by, remark_date
                    FROM attendance_records
                    WHERE date BETWEEN ? AND ?
                """
                params = [start_date, end_date]
                if employee_id:
                    query += " AND employee_id = ?"
                    params.append(employee_id)
                query += " ORDER BY date DESC, employee_id ASC;"
                
                cursor = conn.execute(query, tuple(params))
                return [
                    AttendanceRecord(
                        employee_id=row["employee_id"],
                        date_str=row["date"],
                        status=row["status"],
                        remark=row["remark"],
                        authorized_by=row["authorized_by"],
                        remark_date=row["remark_date"],
                    )
                    for row in cursor.fetchall()
                ]
        except DatabaseError as e:
            raise DatabaseError(f"Failed to fetch attendance history: {e}") from e

    def get_all_leaves_history(self, start_date: str, end_date: str, employee_id: Optional[str] = None) -> List[LeaveRecord]:
        """Retrieves leave records for all employees or a specific employee within a date range."""
        try:
            with self.db_conn.get_connection() as conn:
                query = """
                    SELECT employee_id, date, leave_type, authorized_by, details
                    FROM leave_records
                    WHERE date BETWEEN ? AND ?
                """
                params = [start_date, end_date]
                if employee_id:
                    query += " AND employee_id = ?"
                    params.append(employee_id)
                query += " ORDER BY date DESC, employee_id ASC;"
                
                cursor = conn.execute(query, tuple(params))
                return [
                    LeaveRecord(
                        employee_id=row["employee_id"],
                        date_str=row["date"],
                        leave_type=row["leave_type"],
                        authorized_by=row["authorized_by"],
                        details=row["details"],
                    )
                    for row in cursor.fetchall()
                ]
        except DatabaseError as e:
            raise DatabaseError(f"Failed to fetch leaves history: {e}") from e

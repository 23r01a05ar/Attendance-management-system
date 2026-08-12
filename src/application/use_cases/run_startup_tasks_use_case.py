"""Run Startup Tasks Use Case."""

import os
from datetime import date, timedelta
from src.infrastructure.database.database_connection import DatabaseConnection


class RunStartupTasksUseCase:
    """Handles background tasks to be run on application startup."""

    def __init__(self, db_conn: DatabaseConnection):
        """Initializes the use case.
        
        Args:
            db_conn: The database connection.
        """
        self.db_conn = db_conn

    def execute(self) -> None:
        """Executes all startup tasks.
        
        Tasks:
        1. Auto-absent employees for missed days.
        2. Auto-monthly backup if not already present.
        """
        self._auto_mark_absent()
        self._auto_monthly_backup()

    def _auto_mark_absent(self) -> None:
        """Marks active employees as Absent for any past days without an entry."""
        today = date.today()
        # Find the earliest date any employee was active, or just check the last 30 days to avoid massive loops.
        # It's better to find dates since the last recorded attendance or just loop over the last 30 days.
        
        try:
            with self.db_conn.get_connection() as conn:
                # Get all active employees
                cursor = conn.execute("SELECT employee_id FROM employees WHERE is_active = 1;")
                active_employees = [row["employee_id"] for row in cursor.fetchall()]
                
                if not active_employees:
                    return
                
                # Check for the last 30 days up to yesterday
                for days_ago in range(1, 31):
                    check_date = today - timedelta(days=days_ago)
                    # Skip weekends (Saturday=5, Sunday=6)
                    if check_date.weekday() >= 5:
                        continue
                        
                    date_str = check_date.strftime("%Y-%m-%d")
                    
                    for emp_id in active_employees:
                        # Check if attendance/leave exists
                        cursor.execute(
                            """
                            SELECT 1 FROM attendance_records WHERE employee_id = ? AND date = ?
                            UNION
                            SELECT 1 FROM leave_records WHERE employee_id = ? AND date = ?
                            """,
                            (emp_id, date_str, emp_id, date_str)
                        )
                        if not cursor.fetchone():
                            # No record exists, insert Absent
                            conn.execute(
                                """
                                INSERT INTO attendance_records 
                                (employee_id, date, status, remark, authorized_by, remark_date)
                                VALUES (?, ?, 'Absent', 'System Auto-Absent', 'System', ?)
                                """,
                                (emp_id, date_str, today.strftime("%Y-%m-%d"))
                            )
                            # Log audit
                            conn.execute(
                                """
                                INSERT INTO audit_log (action, details, authorized_by)
                                VALUES ('AUTO_ABSENT', ?, 'System')
                                """,
                                (f"Employee {emp_id} marked Absent for {date_str}",)
                            )
        except Exception:
            # We don't want startup tasks to crash the app, so we can swallow or log errors
            pass

    def _auto_monthly_backup(self) -> None:
        """Creates a backup for the previous month if it doesn't exist."""
        today = date.today()
        # Get last day of previous month
        first_of_this_month = today.replace(day=1)
        last_day_prev_month = first_of_this_month - timedelta(days=1)
        
        # Format: DD Month YYYY.db (e.g., 31 July 2026.db)
        backup_filename = f"{last_day_prev_month.strftime('%d %B %Y')}.db"
        
        # Determine backup directory
        db_dir = os.path.dirname(self.db_conn.db_path)
        if not db_dir:
            db_dir = "."
        backup_dir = os.path.join(db_dir, "backups")
        
        os.makedirs(backup_dir, exist_ok=True)
        backup_path = os.path.join(backup_dir, backup_filename)
        
        if not os.path.exists(backup_path):
            try:
                # Wait for any active transactions to finish and copy
                # Using SQLite backup API is safer
                import sqlite3
                
                with self.db_conn.get_connection() as src:
                    dst = sqlite3.connect(backup_path)
                    with dst:
                        src.backup(dst)
                    dst.close()
            except Exception:
                pass

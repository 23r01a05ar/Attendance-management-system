"""SqliteEmployeeRepository implementation."""

import sqlite3
from typing import List, Optional
from src.core.exceptions import DatabaseError, ValidationError
from src.domain.entities.employee import Employee
from src.domain.interfaces.i_employee_repository import IEmployeeRepository
from src.infrastructure.database.database_connection import DatabaseConnection


class SqliteEmployeeRepository(IEmployeeRepository):
    """SQLite implementation of the employee repository."""

    def __init__(self, db_conn: DatabaseConnection):
        """Initializes the repository with a DatabaseConnection.

        Args:
            db_conn: The database connection manager.
        """
        self.db_conn = db_conn

    def add(self, employee: Employee) -> None:
        """Adds a new employee.

        Args:
            employee: The Employee entity to add.

        Raises:
            ValidationError: If an employee with the same ID already exists.
            DatabaseError: If database execution fails.
        """
        employee.validate()
        try:
            with self.db_conn.get_connection() as conn:
                cursor = conn.execute("SELECT is_active FROM employees WHERE employee_id = ?", (employee.employee_id,))
                row = cursor.fetchone()
                
                if row:
                    if row["is_active"] == 0:
                        # Reactivate soft-deleted employee
                        conn.execute(
                            """
                            UPDATE employees
                            SET name = ?, designation = ?, department = ?, is_active = ?
                            WHERE employee_id = ?;
                            """,
                            (
                                employee.name,
                                employee.designation,
                                employee.department,
                                1 if employee.is_active else 0,
                                employee.employee_id,
                            ),
                        )
                        return
                    else:
                        raise ValidationError(f"Employee with ID '{employee.employee_id}' already exists.")

                # Insert new employee if it does not exist
                conn.execute(
                    """
                    INSERT INTO employees (employee_id, name, designation, department, is_active)
                    VALUES (?, ?, ?, ?, ?);
                    """,
                    (
                        employee.employee_id,
                        employee.name,
                        employee.designation,
                        employee.department,
                        1 if employee.is_active else 0,
                    ),
                )
        except ValidationError:
            raise
        except DatabaseError as e:
            orig_err = e.__cause__ if e.__cause__ else e
            if isinstance(orig_err, sqlite3.IntegrityError):
                raise ValidationError(f"Employee with ID '{employee.employee_id}' already exists.") from e
            raise DatabaseError(f"Failed to add employee: {e}") from e

    def update(self, employee: Employee) -> None:
        """Updates an existing employee's details.

        Args:
            employee: The Employee entity with updated details.

        Raises:
            ValidationError: If the employee to update is not found.
            DatabaseError: If database execution fails.
        """
        employee.validate()
        try:
            with self.db_conn.get_connection() as conn:
                cursor = conn.execute(
                    """
                    UPDATE employees
                    SET name = ?, designation = ?, department = ?, is_active = ?
                    WHERE employee_id = ?;
                    """,
                    (
                        employee.name,
                        employee.designation,
                        employee.department,
                        1 if employee.is_active else 0,
                        employee.employee_id,
                    ),
                )
                if cursor.rowcount == 0:
                    raise ValidationError(f"Employee with ID '{employee.employee_id}' not found.")
        except DatabaseError as e:
            raise DatabaseError(f"Failed to update employee: {e}") from e

    def delete(self, employee_id: str) -> None:
        """Soft deletes an employee by setting is_active = 0.

        Args:
            employee_id: The ID of the employee to delete.

        Raises:
            ValidationError: If the employee to delete is not found.
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                cursor = conn.execute(
                    """
                    UPDATE employees
                    SET is_active = 0
                    WHERE employee_id = ?;
                    """,
                    (employee_id,),
                )
                if cursor.rowcount == 0:
                    raise ValidationError(f"Employee with ID '{employee_id}' not found.")
        except DatabaseError as e:
            raise DatabaseError(f"Failed to soft delete employee: {e}") from e

    def get_by_id(self, employee_id: str) -> Optional[Employee]:
        """Retrieves an employee by their unique ID.

        Args:
            employee_id: The ID of the employee.

        Returns:
            The Employee entity if found, otherwise None.

        Raises:
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                cursor = conn.execute(
                    "SELECT employee_id, name, designation, department, is_active FROM employees WHERE employee_id = ?;",
                    (employee_id,),
                )
                row = cursor.fetchone()
                if row:
                    return Employee(
                        employee_id=row["employee_id"],
                        name=row["name"],
                        designation=row["designation"],
                        department=row["department"],
                        is_active=bool(row["is_active"]),
                    )
                return None
        except DatabaseError as e:
            raise DatabaseError(f"Failed to fetch employee: {e}") from e

    def get_all(self, include_inactive: bool = False) -> List[Employee]:
        """Retrieves all employees.

        Args:
            include_inactive: Whether to include soft-deleted employees.

        Returns:
            A list of Employee entities.

        Raises:
            DatabaseError: If database execution fails.
        """
        try:
            with self.db_conn.get_connection() as conn:
                if include_inactive:
                    cursor = conn.execute("SELECT employee_id, name, designation, department, is_active FROM employees;")
                else:
                    cursor = conn.execute("SELECT employee_id, name, designation, department, is_active FROM employees WHERE is_active = 1;")

                return [
                    Employee(
                        employee_id=row["employee_id"],
                        name=row["name"],
                        designation=row["designation"],
                        department=row["department"],
                        is_active=bool(row["is_active"]),
                    )
                    for row in cursor.fetchall()
                ]
        except DatabaseError as e:
            raise DatabaseError(f"Failed to fetch employees: {e}") from e

    def count_active(self) -> int:
        """Returns the total number of active employees."""
        try:
            with self.db_conn.get_connection() as conn:
                cursor = conn.execute("SELECT COUNT(*) as count FROM employees WHERE is_active = 1;")
                row = cursor.fetchone()
                return row["count"] if row else 0
        except DatabaseError as e:
            raise DatabaseError(f"Failed to count active employees: {e}") from e

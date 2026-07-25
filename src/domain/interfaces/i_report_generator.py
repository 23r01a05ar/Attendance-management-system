"""IReportGenerator interface."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
from src.domain.entities.employee import Employee
from src.domain.entities.attendance_record import AttendanceRecord


class IReportGenerator(ABC):
    """Abstract interface for report generation operations."""

    @abstractmethod
    def generate_report(
        self,
        employee: Employee,
        start_date: str,
        end_date: str,
        summary: Dict[str, Any],
        records: List[AttendanceRecord],
        output_path: str,
    ) -> None:
        """Generates a PDF report for a given employee and date range.

        Args:
            employee: The Employee entity.
            start_date: The start date of the report range (YYYY-MM-DD).
            end_date: The end date of the report range (YYYY-MM-DD).
            summary: A dictionary of compiled statistics (e.g. attendance percentage, leave counts).
            records: A list of AttendanceRecord entities in the range.
            output_path: The filesystem path where the PDF will be saved.
        """
        pass

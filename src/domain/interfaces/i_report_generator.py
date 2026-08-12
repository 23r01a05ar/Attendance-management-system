"""IReportGenerator interface."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any


class IReportGenerator(ABC):
    """Abstract interface for report generation operations."""

    @abstractmethod
    def generate_report(
        self,
        start_date: str,
        end_date: str,
        summary: Dict[str, Any],
        records: List[Dict[str, Any]],
        output_path: str,
    ) -> None:
        """Generates a report.

        Args:
            start_date: The start date string.
            end_date: The end date string.
            summary: Dictionary containing summary statistics.
            records: List of dictionary records.
            output_path: The file path to save the report to.
        """

    @abstractmethod
    def generate_annual_calendar_report(
        self,
        year: int,
        reports_data: List[Dict[str, Any]],
        output_path: str,
    ) -> None:
        """Generates an annual calendar report.
        
        Args:
            year: The year.
            reports_data: List of dictionary containing 'summary' and 'records' for each employee.
            output_path: The file path.
        """

    @abstractmethod
    def generate_monthly_calendar_report(
        self,
        year: int,
        month: int,
        reports_data: List[Dict[str, Any]],
        output_path: str,
    ) -> None:
        """Generates a monthly calendar report.
        
        Args:
            year: The year.
            month: The month.
            reports_data: List of dictionary containing 'summary' and 'records' for each employee.
            output_path: The file path.
        """

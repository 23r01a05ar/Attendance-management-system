"""GenerateReportUseCase implementation."""

from typing import Optional
from src.core.exceptions import ValidationError
from src.domain.interfaces.i_report_generator import IReportGenerator
from src.application.use_cases.attendance.get_attendance_history_use_case import GetAttendanceHistoryUseCase
from src.application.use_cases.employee.list_employees_use_case import ListEmployeesUseCase


class GenerateReportUseCase:
    """Use case for generating flexible attendance reports."""

    def __init__(
        self,
        history_uc: GetAttendanceHistoryUseCase,
        report_generator: IReportGenerator,
        list_emp_uc: ListEmployeesUseCase
    ):
        """Initializes the use case.

        Args:
            history_uc: The use case to fetch attendance history data.
            report_generator: The report generator (e.g. PDF).
            list_emp_uc: Use case to list employees.
        """
        self.history_uc = history_uc
        self.report_generator = report_generator
        self.list_emp_uc = list_emp_uc

    def execute(
        self, 
        report_type: str, 
        start_date: str, 
        end_date: str, 
        output_path: str,
        employee_id: Optional[str] = None,
        department: Optional[str] = None
    ) -> None:
        """Generates a report based on provided filters.

        Args:
            report_type: Type of report (e.g., 'Employee', 'Department', 'Daily', 'Leave').
            start_date: Start date (YYYY-MM-DD).
            end_date: End date (YYYY-MM-DD).
            output_path: Path where the report will be saved.
            employee_id: Optional employee filter.
            department: Optional department filter.

        Raises:
            ValidationError: If inputs are invalid.
            DatabaseError: If database operations fail.
        """
        if not start_date or not end_date:
            raise ValidationError("Start date and end date must be provided.")
        if start_date > end_date:
            raise ValidationError("Start date cannot be after end date.")
        if not output_path:
            raise ValidationError("Output path is required.")

        # If it's a leave report, we can filter for status="Leave"
        status_filter = "Leave" if report_type == "Leave" else None
        
        # Determine the year for Annual report
        year = None
        month = None
        if report_type == "Annual Calendar":
            year = start_date[:4]
            # Override dates to fetch the whole year
            start_date = f"{year}-01-01"
            end_date = f"{year}-12-31"
        elif report_type == "Monthly Calendar":
            year = start_date[:4]
            month = start_date[5:7]
            import calendar
            last_day = calendar.monthrange(int(year), int(month))[1]
            start_date = f"{year}-{month}-01"
            end_date = f"{year}-{month}-{last_day}"

        is_multi_emp_calendar = (report_type in ["Annual Calendar", "Monthly Calendar"])

        if is_multi_emp_calendar:
            all_emps = self.list_emp_uc.execute()
            if department:
                emps = [e for e in all_emps if e.department == department]
            else:
                emps = all_emps
            
            if employee_id:
                emps = [e for e in emps if e.employee_id == employee_id]
                
            emps.sort(key=lambda e: (e.department or "", e.name or ""))
            
            reports_data = []
            for e in emps:
                raw_data = self.history_uc.execute(
                    start_date=start_date,
                    end_date=end_date,
                    employee_id=e.employee_id,
                    department=e.department,
                    status_filter=status_filter
                )
                summary = self._generate_summary(raw_data, report_type, e.employee_id, e.department)
                reports_data.append({
                    "employee_id": e.employee_id,
                    "employee_name": e.name,
                    "department": e.department,
                    "summary": summary,
                    "records": raw_data
                })
                
            if not reports_data:
                raise ValidationError("No employees found for the selected criteria.")
                
            if report_type == "Annual Calendar":
                self.report_generator.generate_annual_calendar_report(
                    year=int(year),
                    reports_data=reports_data,
                    output_path=output_path,
                )
            elif report_type == "Monthly Calendar":
                self.report_generator.generate_monthly_calendar_report(
                    year=int(year),
                    month=int(month),
                    reports_data=reports_data,
                    output_path=output_path,
                )
            return

        # Old logic for other reports
        raw_data = self.history_uc.execute(
            start_date=start_date,
            end_date=end_date,
            employee_id=employee_id,
            department=department,
            status_filter=status_filter
        )
        summary = self._generate_summary(raw_data, report_type, employee_id, department)
        
        self.report_generator.generate_report(
            start_date=start_date,
            end_date=end_date,
            summary=summary,
            records=raw_data,
            output_path=output_path,
        )

    def _generate_summary(self, raw_data, report_type, employee_id, department):
        total_present = 0
        total_half_day = 0
        total_absent = 0
        total_leaves = 0
        leave_breakdown = {}

        for rec in raw_data:
            status = rec["status"]
            leave_type = rec.get("leave_type", "")
            
            is_td = False
            if status == "TD" or (status == "Leave" and leave_type == "TD"):
                is_td = True
                
            if is_td:
                total_present += 1
                leave_breakdown["TD"] = leave_breakdown.get("TD", 0) + 1
            elif status == "Present":
                total_present += 1
            elif status == "Half Day":
                total_half_day += 1
            elif status == "Absent":
                total_absent += 1
            elif status == "Leave":
                total_leaves += 1
                lt = leave_type or "Unknown"
                leave_breakdown[lt] = leave_breakdown.get(lt, 0) + 1

        total_days = total_present + total_half_day + total_absent + total_leaves
        
        present_equivalent = total_present + (total_half_day * 0.5)
        attendance_percentage = (present_equivalent / total_days * 100) if total_days > 0 else 0.0

        return {
            "report_type": report_type,
            "total_days": total_days,
            "total_present": total_present,
            "total_half_day": total_half_day,
            "total_absent": total_absent,
            "total_leaves": total_leaves,
            "leave_breakdown": leave_breakdown,
            "attendance_percentage": round(attendance_percentage, 2),
            "filters": {
                "employee_id": employee_id,
                "department": department
            }
        }

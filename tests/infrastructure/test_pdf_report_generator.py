"""Unit tests for PdfReportGenerator."""

import os
import tempfile
from src.infrastructure.reports.pdf_report_generator import PdfReportGenerator


def test_pdf_report_generation():
    """Test generating a PDF report creates a non-empty file."""
    generator = PdfReportGenerator()

    start_date = "2023-11-01"
    end_date = "2023-11-30"

    summary = {
        "report_type": "Employee",
        "total_days": 2,
        "total_present": 1,
        "total_absent": 1,
        "total_leaves": 0,
        "leave_breakdown": {},
        "attendance_percentage": 50.0,
        "filters": {"employee_id": "EMP001", "department": None}
    }

    records = [
        {"date": "2023-11-01", "employee_id": "EMP001", "employee_name": "Jane", "status": "Present", "leave_type": "", "remark": ""},
        {"date": "2023-11-02", "employee_id": "EMP001", "employee_name": "Jane", "status": "Absent", "leave_type": "", "remark": ""}
    ]

    with tempfile.TemporaryDirectory() as temp_dir:
        # Generate with directory path (should use filename convention)
        generator.generate_report(
            start_date=start_date,
            end_date=end_date,
            summary=summary,
            records=records,
            output_path=temp_dir
        )

        # Verify a PDF was created
        files = os.listdir(temp_dir)
        assert len(files) == 1
        
        pdf_path = os.path.join(temp_dir, files[0])
        assert pdf_path.endswith(".pdf")
        assert "Report_Employee" in pdf_path
        
        # Verify it's not empty
        assert os.path.getsize(pdf_path) > 1000  # Should be a few KB at least

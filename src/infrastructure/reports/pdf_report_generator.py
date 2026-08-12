"""PdfReportGenerator implementation using ReportLab."""

import os
import time
from typing import List, Dict, Any

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

from src.domain.interfaces.i_report_generator import IReportGenerator


class PdfReportGenerator(IReportGenerator):
    """Generates PDF attendance reports."""

    def generate_report(
        self,
        start_date: str,
        end_date: str,
        summary: Dict[str, Any],
        records: List[Dict[str, Any]],
        output_path: str,
    ) -> None:
        """Generates a PDF report.

        If output_path is a directory, appends the conventional filename.

        Args:
            start_date: The start date string.
            end_date: The end date string.
            summary: Dictionary containing summary statistics.
            records: List of dictionary records.
            output_path: The file path to save the report to.
        """
        report_type = summary.get("report_type", "General")
        filters = summary.get("filters", {})
        emp_filter = filters.get("employee_id")
        dept_filter = filters.get("department")

        if os.path.isdir(output_path):
            timestamp = int(time.time())
            filename = f"Report_{report_type}_{start_date}_{end_date}_{timestamp}.pdf".replace(" ", "_")
            filepath = os.path.join(output_path, filename)
        else:
            filepath = output_path

        doc = SimpleDocTemplate(filepath, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()

        from datetime import datetime
        def fmt_date(d: str) -> str:
            if not d: return "-"
            try:
                return datetime.strptime(d, "%Y-%m-%d").strftime("%d-%m-%Y")
            except ValueError:
                return d

        # Title
        title_text = f"Attendance Report: {report_type}"
        elements.append(Paragraph(title_text, styles["Title"]))
        elements.append(Paragraph(f"Period: {fmt_date(start_date)} to {fmt_date(end_date)}", styles["Normal"]))
        if dept_filter:
            elements.append(Paragraph(f"Department Filter: {dept_filter}", styles["Normal"]))
        if emp_filter:
            elements.append(Paragraph(f"Employee ID Filter: {emp_filter}", styles["Normal"]))
        elements.append(Spacer(1, 20))

        # Summary Section
        elements.append(Paragraph("Summary", styles["Heading2"]))
        elements.append(Paragraph(f"Total Days: {summary.get('total_days', 0)}", styles["Normal"]))
        elements.append(Paragraph(f"Total Present: {summary.get('total_present', 0)}", styles["Normal"]))
        if summary.get("total_half_day"):
            elements.append(Paragraph(f"Total Half Day: {summary.get('total_half_day', 0)}", styles["Normal"]))
        elements.append(Paragraph(f"Total Absent: {summary.get('total_absent', 0)}", styles["Normal"]))
        elements.append(Paragraph(f"Total Leaves: {summary.get('total_leaves', 0)}", styles["Normal"]))
        
        att_pct = summary.get('attendance_percentage', 0)
        elements.append(Paragraph(f"Attendance Percentage: {att_pct}%", styles["Normal"]))
        
        elements.append(Spacer(1, 10))

        # Leave Breakdown
        leave_breakdown = summary.get("leave_breakdown", {})
        if leave_breakdown:
            elements.append(Paragraph("Leave Breakdown", styles["Heading3"]))
            for leave_type, count in leave_breakdown.items():
                elements.append(Paragraph(f"{leave_type}: {count}", styles["Normal"]))
            elements.append(Spacer(1, 15))
        else:
            elements.append(Spacer(1, 10))

        # Records Table
        elements.append(Paragraph("Records", styles["Heading2"]))
        elements.append(Spacer(1, 10))

        data = [["Date", "Emp ID", "Name", "Status", "Leave Type", "Remark"]]
        for r in records:
            data.append([
                fmt_date(r.get("date", "-")),
                r.get("employee_id", "-"),
                r.get("employee_name", "-"),
                r.get("status", "-"),
                r.get("leave_type", "-") or "-",
                r.get("remark", "-") or "-"
            ])

        # Table Styling
        # Adjust column widths so it fits within Letter page size (total approx 500-540 pts)
        col_widths = [70, 70, 120, 60, 70, 110]
        table = Table(data, colWidths=col_widths)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
            ('BACKGROUND', (0, 1), (-1, -1), colors.aliceblue),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.whitesmoke, colors.lightgrey])
        ]))
        
        elements.append(table)

        # Build PDF
        doc.build(elements)

    def generate_annual_calendar_report(
        self,
        year: int,
        reports_data: List[Dict[str, Any]],
        output_path: str,
    ) -> None:
        """Generates an annual calendar report for one or more employees in a single PDF."""
        import calendar
        from reportlab.pdfgen import canvas

        if os.path.isdir(output_path):
            timestamp = int(time.time())
            filename = f"Annual_Report_{year}_{timestamp}.pdf".replace(" ", "_")
            filepath = os.path.join(output_path, filename)
        else:
            filepath = output_path

        c = canvas.Canvas(filepath, pagesize=letter)
        width, height = letter
        
        # Legend Colors
        colors_map = {
            "Present": colors.HexColor("#16A34A"),
            "Absent": colors.HexColor("#DC2626"),
            "Half Day": colors.HexColor("#EAB308"),
            "CL": colors.HexColor("#9333EA"),
            "TD": colors.HexColor("#064E3B"), # Dark Green
            "LOP": colors.HexColor("#F97316"),
            "Weekend": colors.HexColor("#F1F5F9"),
            "Default": colors.white
        }
        
        for idx, emp_data in enumerate(reports_data):
            employee_id = emp_data["employee_id"]
            emp_name = emp_data["employee_name"]
            dept = emp_data["department"]
            summary = emp_data["summary"]
            records = emp_data["records"]
            
            # Draw Header
            c.setFont("Helvetica-Bold", 16)
            c.drawString(50, height - 50, f"Annual Attendance Calendar - {year}")
            
            c.setFont("Helvetica", 10)
            c.drawString(50, height - 70, f"Employee ID: {employee_id}")
            c.drawString(50, height - 85, f"Name: {emp_name}")
            c.drawString(250, height - 70, f"Department: {dept}")
            
            record_map = {}
            for r in records:
                dt = r.get("date")
                if dt:
                    status = r.get("status")
                    if status == "Leave":
                        status = r.get("leave_type") or "Leave"
                    record_map[dt] = status
                    
            start_x = 40
            start_y = height - 140
            box_w = 18
            box_h = 18
            col_spacing = 135
            row_spacing = 160
            
            c.setFont("Helvetica-Bold", 10)
            for month in range(1, 13):
                col = (month - 1) % 4
                row = (month - 1) // 4
                
                x_offset = start_x + (col * col_spacing)
                y_offset = start_y - (row * row_spacing)
                
                c.setStrokeColor(colors.HexColor("#CBD5E1"))
                c.setFillColor(colors.HexColor("#F8FAFC"))
                c.rect(x_offset - 5, y_offset - 135, 136, 155, fill=1, stroke=1)
                
                month_name = calendar.month_name[month]
                c.setFillColor(colors.black)
                c.drawString(x_offset, y_offset + 5, month_name)
                
                days = ["M", "T", "W", "T", "F", "S", "S"]
                c.setFont("Helvetica", 7)
                for i, d in enumerate(days):
                    header_x = x_offset + (i * box_w) + (box_w - c.stringWidth(d, "Helvetica", 7)) / 2
                    c.drawString(header_x, y_offset - 12, d)
                    
                cal = calendar.monthcalendar(year, month)
                c.setFont("Helvetica", 7)
                for w_idx, week in enumerate(cal):
                    for d_idx, day in enumerate(week):
                        if day != 0:
                            dx = x_offset + (d_idx * box_w)
                            dy = y_offset - 30 - (w_idx * box_h)
                            
                            date_str = f"{year}-{month:02d}-{day:02d}"
                            status = record_map.get(date_str)
                            
                            bg_color = colors_map["Default"]
                            if status in colors_map:
                                bg_color = colors_map[status]
                            elif d_idx >= 5:
                                bg_color = colors_map["Weekend"]
                                
                            pad_x = 1.5
                            pad_y = 1.5
                            drawn_w = box_w - (pad_x * 2)
                            drawn_h = box_h - (pad_y * 2)

                            c.setFillColor(bg_color)
                            c.rect(dx + pad_x, dy + pad_y, drawn_w, drawn_h, fill=1, stroke=1)
                            
                            c.setFillColor(colors.black if bg_color in (colors_map["Weekend"], colors_map["Default"]) else colors.white)
                            text_x = dx + (box_w - c.stringWidth(str(day), "Helvetica", 7)) / 2
                            text_y = dy + (box_h / 2) - 2.5
                            c.drawString(text_x, text_y, str(day))
                            
                c.setFont("Helvetica-Bold", 10)

            legend_x = 50
            legend_y = start_y - (3 * row_spacing)
            c.setFillColor(colors.black)
            c.setFont("Helvetica-Bold", 10)
            c.drawString(legend_x, legend_y, "Legend:")
            
            c.setFont("Helvetica", 8)
            lx = legend_x + 50
            for name, col in colors_map.items():
                if name in ("Weekend", "Default"): continue
                c.setFillColor(col)
                c.rect(lx, legend_y - 2, 10, 10, fill=1)
                c.setFillColor(colors.black)
                c.drawString(lx + 15, legend_y, name)
                lx += 60

            sy = legend_y - 40
            c.setFont("Helvetica-Bold", 10)
            c.drawString(50, sy, "Summary for Year")
            c.setFont("Helvetica", 9)
            
            t_present = summary.get("total_present", 0)
            t_absent = summary.get("total_absent", 0)
            t_half = summary.get("total_half_day", 0)
            summary.get("total_leaves", 0)
            lb = summary.get("leave_breakdown", {})
            cl = lb.get("CL", 0)
            td = lb.get("TD", 0)
            lop = lb.get("LOP", 0)
            pct = summary.get("attendance_percentage", 0)
            total_days = summary.get("total_days", 0)

            c.drawString(50, sy - 15, f"Total Working Days Recorded: {total_days}")
            c.drawString(50, sy - 30, f"Present: {t_present}")
            c.drawString(150, sy - 30, f"Absent: {t_absent}")
            c.drawString(250, sy - 30, f"Half Day: {t_half}")
            
            c.drawString(50, sy - 45, f"CL: {cl}")
            c.drawString(150, sy - 45, f"TD: {td}")
            c.drawString(250, sy - 45, f"LOP: {lop}")
            
            c.setFont("Helvetica-Bold", 10)
            c.drawString(50, sy - 65, f"Attendance Percentage: {pct}%")
            
            c.showPage()
            
        c.save()

    def generate_monthly_calendar_report(
        self,
        year: int,
        month: int,
        reports_data: List[Dict[str, Any]],
        output_path: str,
    ) -> None:
        """Generates a monthly calendar report for one or more employees in a single PDF."""
        import calendar
        from reportlab.pdfgen import canvas
        
        if os.path.isdir(output_path):
            timestamp = int(time.time())
            filename = f"Monthly_Calendar_{year}_{month:02d}_{timestamp}.pdf".replace(" ", "_")
            filepath = os.path.join(output_path, filename)
        else:
            filepath = output_path

        c = canvas.Canvas(filepath, pagesize=letter)
        width, height = letter
        
        colors_map = {
            "Present": colors.HexColor("#16A34A"),
            "Absent": colors.HexColor("#DC2626"),
            "Half Day": colors.HexColor("#EAB308"),
            "CL": colors.HexColor("#9333EA"),
            "TD": colors.HexColor("#064E3B"), # Dark Green
            "LOP": colors.HexColor("#F97316"),
            "Weekend": colors.HexColor("#F1F5F9"),
            "Default": colors.white
        }
        
        for idx, emp_data in enumerate(reports_data):
            employee_id = emp_data["employee_id"]
            emp_name = emp_data["employee_name"]
            dept = emp_data["department"]
            summary = emp_data["summary"]
            records = emp_data["records"]
            
            month_name = calendar.month_name[month]
            
            c.setFont("Helvetica-Bold", 18)
            c.drawString(50, height - 50, f"Monthly Attendance Calendar - {month_name} {year}")
            
            c.setFont("Helvetica", 12)
            c.drawString(50, height - 75, f"Employee ID: {employee_id}")
            c.drawString(50, height - 95, f"Name: {emp_name}")
            c.drawString(250, height - 75, f"Department: {dept}")
            
            record_map = {}
            for r in records:
                dt = r.get("date")
                if dt:
                    status = r.get("status")
                    if status == "Leave":
                        status = r.get("leave_type") or "Leave"
                    record_map[dt] = status
                    
            start_x = 50
            start_y = height - 160
            box_w = (width - 100) / 7.0
            box_h = 70
            
            c.setStrokeColor(colors.HexColor("#CBD5E1"))
            
            days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            c.setFont("Helvetica-Bold", 10)
            c.setFillColor(colors.HexColor("#F8FAFC"))
            c.rect(start_x, start_y, width - 100, 30, fill=1, stroke=1)
            
            c.setFillColor(colors.black)
            for i, d in enumerate(days):
                text_x = start_x + (i * box_w) + (box_w - c.stringWidth(d, "Helvetica-Bold", 10)) / 2
                c.drawString(text_x, start_y + 10, d)
                
            cal = calendar.monthcalendar(year, month)
            c.setFont("Helvetica-Bold", 12)
            
            for w_idx, week in enumerate(cal):
                for d_idx, day in enumerate(week):
                    dx = start_x + (d_idx * box_w)
                    dy = start_y - 30 - ((w_idx + 1) * box_h)
                    
                    bg_color = colors_map["Default"]
                    
                    if day != 0:
                        date_str = f"{year}-{month:02d}-{day:02d}"
                        status = record_map.get(date_str)
                        
                        if status in colors_map:
                            bg_color = colors_map[status]
                        elif d_idx >= 5:
                            bg_color = colors_map["Weekend"]
                            
                    c.setFillColor(bg_color)
                    c.rect(dx, dy, box_w, box_h, fill=1, stroke=1)
                    
                    if day != 0:
                        c.setFillColor(colors.black if bg_color in (colors_map["Weekend"], colors_map["Default"]) else colors.white)
                        c.drawString(dx + 5, dy + box_h - 15, str(day))
                        
                        if status and status != "Leave":
                            c.setFont("Helvetica", 9)
                            text_w = c.stringWidth(status, "Helvetica", 9)
                            c.drawString(dx + (box_w - text_w) / 2, dy + (box_h / 2), status)
                            c.setFont("Helvetica-Bold", 12)

            legend_y = start_y - 30 - (len(cal) * box_h) - 40
            c.setFillColor(colors.black)
            c.setFont("Helvetica-Bold", 10)
            c.drawString(50, legend_y, "Legend:")
            
            c.setFont("Helvetica", 10)
            lx = 110
            for name, col in colors_map.items():
                if name in ("Weekend", "Default"): continue
                c.setFillColor(col)
                c.rect(lx, legend_y - 2, 12, 12, fill=1)
                c.setFillColor(colors.black)
                c.drawString(lx + 18, legend_y, name)
                lx += 75
                if lx > width - 100:
                    lx = 110
                    legend_y -= 20

            sy = legend_y - 40
            c.setFont("Helvetica-Bold", 12)
            c.drawString(50, sy, "Summary for Month")
            c.setFont("Helvetica", 11)
            
            t_present = summary.get("total_present", 0)
            t_absent = summary.get("total_absent", 0)
            t_half = summary.get("total_half_day", 0)
            summary.get("total_leaves", 0)
            lb = summary.get("leave_breakdown", {})
            cl = lb.get("CL", 0)
            td = lb.get("TD", 0)
            lop = lb.get("LOP", 0)
            pct = summary.get("attendance_percentage", 0)
            total_days = summary.get("total_days", 0)

            c.drawString(50, sy - 20, f"Working Days: {total_days}")
            c.drawString(200, sy - 20, f"Present: {t_present}")
            c.drawString(350, sy - 20, f"Absent: {t_absent}")
            c.drawString(500, sy - 20, f"Half Day: {t_half}")
            
            c.drawString(50, sy - 40, f"CL: {cl}")
            c.drawString(200, sy - 40, f"TD: {td}")
            c.drawString(350, sy - 40, f"LOP: {lop}")
            
            c.setFont("Helvetica-Bold", 12)
            c.drawString(50, sy - 65, f"Attendance Percentage: {pct}%")
            
            c.showPage()
            
        c.save()

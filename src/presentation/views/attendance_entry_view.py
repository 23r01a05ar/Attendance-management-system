"""Attendance Entry View."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QComboBox, QDateEdit, QLineEdit, QFormLayout, 
    QTabWidget, QTableView, QHeaderView, QCompleter, 
    QDialog, QCalendarWidget
)
from PyQt5.QtCore import Qt, QDate, QAbstractTableModel, QVariant
from PyQt5.QtWidgets import QStyledItemDelegate
from PyQt5.QtGui import QPainter, QColor, QBrush, QFont
from src.presentation.viewmodels.attendance_entry_viewmodel import AttendanceEntryViewModel
from src.presentation.components import (
    Panel, PrimaryButton, SecondaryButton, StandardDialogs
)

class StatusDelegate(QStyledItemDelegate):
    def paint(self, painter, option, index):
        status = index.data(Qt.DisplayRole)
        
        # Colors mapped from styles.py chip classes
        bg_color = QColor("#f1f5f9")
        text_color = QColor("#475569")
        
        if not status:
            return super().paint(painter, option, index)
            
        status_lower = status.lower()
        if status_lower == "present":
            bg_color, text_color = QColor("#dcfce7"), QColor("#166534")
        elif status_lower == "absent":
            bg_color, text_color = QColor("#fee2e2"), QColor("#991b1b")
        elif status_lower == "half day":
            bg_color, text_color = QColor("#fef9c3"), QColor("#854d0e")
        elif status_lower == "td":
            bg_color, text_color = QColor("#d1fae5"), QColor("#064E3B")
        elif status_lower in ["leave", "cl", "lop"]:
            bg_color, text_color = QColor("#dbeafe"), QColor("#1e40af")
            
        # Draw background pill
        painter.save()
        painter.setRenderHint(QPainter.Antialiasing)
        
        rect = option.rect
        rect.adjust(5, 5, -5, -5)
        
        painter.setPen(Qt.NoPen)
        painter.setBrush(QBrush(bg_color))
        painter.drawRoundedRect(rect, 4, 4)
        
        # Draw text
        font = QFont(painter.font())
        font.setBold(True)
        painter.setFont(font)
        painter.setPen(text_color)
        
        painter.drawText(rect, Qt.AlignCenter, status)
        painter.restore()

class HistoryTableModel(QAbstractTableModel):
    """Table model for attendance history."""
    
    def __init__(self, data=None):
        super().__init__()
        self._data = data or []
        self._headers = ["Date", "Employee ID", "Name", "Dept", "Status", "Leave Type", "Remark"]
        
    def data(self, index, role):
        if role == Qt.DisplayRole:
            row_data = self._data[index.row()]
            col = index.column()
            if col == 0: 
                raw_date = row_data.get("date", "")
                if raw_date:
                    try:
                        from datetime import datetime
                        return datetime.strptime(raw_date, "%Y-%m-%d").strftime("%d-%m-%Y")
                    except ValueError:
                        return raw_date
                return ""
            if col == 1: return row_data.get("employee_id", "")
            if col == 2: return row_data.get("employee_name", "")
            if col == 3: return row_data.get("department", "")
            if col == 4: return row_data.get("status", "")
            if col == 5: return row_data.get("leave_type", "")
            if col == 6: return row_data.get("remark", "")
        return QVariant()
        
    def rowCount(self, index):
        return len(self._data)
        
    def columnCount(self, index):
        return len(self._headers)
        
    def headerData(self, section, orientation, role):
        if role == Qt.DisplayRole and orientation == Qt.Horizontal:
            return self._headers[section]
        return QVariant()
        
    def update_data(self, new_data):
        self.beginResetModel()
        self._data = new_data
        self.endResetModel()


class AttendanceEntryView(QWidget):
    """The Attendance Entry screen."""
    
    def __init__(self, viewmodel: AttendanceEntryViewModel):
        """Initializes the view."""
        super().__init__()
        self.viewmodel = viewmodel
        self.all_employees = []
        self.setup_ui()
        self.bind_viewmodel()
        
    def setup_ui(self):
        """Sets up the UI layout and widgets."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Header Row
        header_container = QWidget()
        header_container.setStyleSheet("background-color: transparent;")
        header_layout = QHBoxLayout(header_container)
        header_layout.setContentsMargins(0, 0, 0, 0)
        
        title_layout = QVBoxLayout()
        title_layout.setSpacing(4)
        title = QLabel("Attendance Entry")
        title.setStyleSheet("font-size: 24px; font-weight: 600; color: #191b23; letter-spacing: -0.02em;")
        subtitle = QLabel("Record and manage daily attendance records.")
        subtitle.setStyleSheet("font-size: 14px; color: #424754;")
        
        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
        
        header_layout.addLayout(title_layout)
        header_layout.addStretch()
        
        main_layout.addWidget(header_container)
        
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("margin-top: 16px;")
        
        # Tab 1: Record
        self.tab_record = QWidget()
        self.setup_record_tab(self.tab_record)
        self.tabs.addTab(self.tab_record, "Record Attendance")
        
        # Tab 2: History
        self.tab_history = QWidget()
        self.setup_history_tab(self.tab_history)
        self.tabs.addTab(self.tab_history, "Attendance History")
        
        main_layout.addWidget(self.tabs)
        
    def setup_record_tab(self, parent: QWidget):
        layout = QVBoxLayout(parent)
        layout.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        layout.setContentsMargins(0, 0, 0, 0)
        
        form_panel = Panel()
        form_panel.setMinimumWidth(500)
        form_panel_layout = QVBoxLayout(form_panel)
        form_panel_layout.setContentsMargins(24, 24, 24, 24)
        form_panel_layout.setSpacing(16)
        
        header = QLabel("Record Entry")
        header.setStyleSheet("font-size: 16px; font-weight: 600; color: #191b23;")
        form_panel_layout.addWidget(header)
        
        form_layout = QFormLayout()
        form_layout.setSpacing(16)
        
        date_layout = QHBoxLayout()
        self.date_label = QLabel(QDate.currentDate().toString("dd-MM-yyyy"))
        self.date_label.setProperty("cssClass", "mono")
        self.btn_change_date = SecondaryButton("Change Date")
        self.btn_change_date.clicked.connect(self.on_change_date_clicked)
        date_layout.addWidget(self.date_label)
        date_layout.addWidget(self.btn_change_date)
        date_layout.addStretch()
        form_layout.addRow("Date:", date_layout)
        
        self.selected_date = QDate.currentDate()
        
        self.employee_dropdown = QComboBox()
        self.employee_dropdown.setEditable(True)
        self.employee_dropdown.setInsertPolicy(QComboBox.NoInsert)
        self.employee_dropdown.completer().setCompletionMode(QCompleter.PopupCompletion)
        self.employee_dropdown.completer().setFilterMode(Qt.MatchContains)
        form_layout.addRow("Employee:", self.employee_dropdown)
        
        self.status_dropdown = QComboBox()
        self.status_dropdown.addItems(["Select Status", "Present", "Absent", "Half Day", "Leave", "TD"])
        self.status_dropdown.currentTextChanged.connect(self.on_status_changed)
        form_layout.addRow("Status:", self.status_dropdown)
        
        self.leave_type_label = QLabel("Leave Type:")
        self.leave_type_dropdown = QComboBox()
        self.leave_type_dropdown.addItems(["", "CL", "LOP", "Other"])
        form_layout.addRow(self.leave_type_label, self.leave_type_dropdown)
        self.leave_type_label.hide()
        self.leave_type_dropdown.hide()
        
        self.remark_input = QLineEdit()
        self.remark_input.setPlaceholderText("Remark / Details (Optional)")
        form_layout.addRow("Remark:", self.remark_input)
        
        self.authorizer_input = QLineEdit()
        self.authorizer_input.setPlaceholderText("Authorized By (Required for Leave)")
        form_layout.addRow("Authorized By:", self.authorizer_input)
        
        self.submit_btn = PrimaryButton("Submit Entry")
        self.submit_btn.setMinimumHeight(36)
        self.submit_btn.clicked.connect(self.on_submit_clicked)
        form_layout.addRow(self.submit_btn)
        
        form_panel_layout.addLayout(form_layout)
        layout.addWidget(form_panel)
        
    def setup_history_tab(self, parent: QWidget):
        layout = QVBoxLayout(parent)
        layout.setContentsMargins(0, 16, 0, 0)
        layout.setSpacing(16)
        
        # Filters Toolbar
        filter_panel = QWidget()
        filter_panel.setStyleSheet("background-color: #ffffff; border: 1px solid #cbd5e1; border-radius: 4px;")
        filter_layout = QHBoxLayout(filter_panel)
        filter_layout.setContentsMargins(12, 12, 12, 12)
        filter_layout.setSpacing(16)
        
        self.hist_start_date = QDateEdit()
        self.hist_start_date.setCalendarPopup(True)
        self.hist_start_date.setDisplayFormat("dd-MM-yyyy")
        self.hist_start_date.setDate(QDate.currentDate().addDays(-7))
        filter_layout.addWidget(QLabel("Start:"))
        filter_layout.addWidget(self.hist_start_date)
        
        self.hist_end_date = QDateEdit()
        self.hist_end_date.setCalendarPopup(True)
        self.hist_end_date.setDisplayFormat("dd-MM-yyyy")
        self.hist_end_date.setDate(QDate.currentDate())
        filter_layout.addWidget(QLabel("End:"))
        filter_layout.addWidget(self.hist_end_date)
        
        self.hist_dept = QComboBox()
        self.hist_dept.addItem("All Departments", "")
        self.hist_dept.setEditable(True)
        self.hist_dept.setInsertPolicy(QComboBox.NoInsert)
        self.hist_dept.completer().setFilterMode(Qt.MatchContains)
        self.hist_dept.currentIndexChanged.connect(self.on_hist_dept_changed)
        filter_layout.addWidget(QLabel("Dept:"))
        filter_layout.addWidget(self.hist_dept)
        
        self.hist_emp = QComboBox()
        self.hist_emp.addItem("All Employees", "")
        self.hist_emp.setEditable(True)
        self.hist_emp.setInsertPolicy(QComboBox.NoInsert)
        self.hist_emp.completer().setCompletionMode(QCompleter.PopupCompletion)
        self.hist_emp.completer().setFilterMode(Qt.MatchContains)
        filter_layout.addWidget(QLabel("Emp:"))
        filter_layout.addWidget(self.hist_emp)
        
        self.hist_status = QComboBox()
        self.hist_status.addItems(["All", "Present", "Absent", "Half Day", "Leave", "TD"])
        filter_layout.addWidget(QLabel("Status:"))
        filter_layout.addWidget(self.hist_status)
        
        self.btn_search = PrimaryButton("Search")
        self.btn_search.clicked.connect(self.on_search_clicked)
        filter_layout.addWidget(self.btn_search)
        
        filter_layout.addStretch()
        layout.addWidget(filter_panel)
        
        # Table
        self.table = QTableView()
        self.table_model = HistoryTableModel()
        self.table.setModel(self.table_model)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableView.SelectRows)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("border-radius: 4px;")
        self.table.setItemDelegateForColumn(4, StatusDelegate(self.table))
        self.table.setItemDelegateForColumn(5, StatusDelegate(self.table))
        layout.addWidget(self.table)
        
    def bind_viewmodel(self):
        """Binds signals from the ViewModel."""
        self.viewmodel.employees_loaded.connect(self.on_employees_loaded)
        self.viewmodel.history_loaded.connect(self.on_history_loaded)
        self.viewmodel.error_occurred.connect(self.show_error)
        self.viewmodel.operation_success.connect(self.show_success)
        
    def showEvent(self, event):
        """Called when the view is shown."""
        super().showEvent(event)
        self.viewmodel.load_employees()
        self.on_search_clicked()
        
    def on_employees_loaded(self, employees: list):
        self.all_employees = employees
        self.employee_dropdown.clear()
        
        for emp in employees:
            display_text = f"{emp['employee_id']} - {emp['name']}"
            self.employee_dropdown.addItem(display_text, emp["employee_id"])
            
        self.hist_dept.blockSignals(True)
        self.hist_dept.clear()
        self.hist_dept.addItem("All Departments", "")
        
        depts = set()
        for emp in employees:
            if emp.get("department"):
                depts.add(emp["department"])
                
        for d in sorted(depts):
            self.hist_dept.addItem(d, d)
        self.hist_dept.blockSignals(False)
        
        self._populate_hist_emp_dropdown()

    def _populate_hist_emp_dropdown(self, dept_filter: str = ""):
        self.hist_emp.clear()
        self.hist_emp.addItem("All Employees", "")
        
        for emp in getattr(self, 'all_employees', []):
            if not dept_filter or emp.get("department") == dept_filter:
                display_text = f"{emp['employee_id']} - {emp['name']}"
                self.hist_emp.addItem(display_text, emp["employee_id"])
                
    def on_hist_dept_changed(self, index: int):
        dept = self.hist_dept.itemData(index)
        self._populate_hist_emp_dropdown(dept)
            
    def on_status_changed(self, text: str):
        """Shows/Hides Leave Type based on status."""
        if text == "Leave":
            self.leave_type_label.show()
            self.leave_type_dropdown.show()
        else:
            self.leave_type_label.hide()
            self.leave_type_dropdown.hide()
            self.leave_type_dropdown.setCurrentIndex(0)

    def on_submit_clicked(self):
        """Handles submit button click."""
        emp_data = self.employee_dropdown.currentData()
        if not emp_data:
            self.show_error("Please select an employee.")
            return
            
        date_str = self.selected_date.toString("yyyy-MM-dd")
        status = self.status_dropdown.currentText()
        if status == "Select Status":
            self.show_error("Please select a valid attendance status.")
            return
            
        leave_type = self.leave_type_dropdown.currentText()
        remark = self.remark_input.text().strip()
        authorizer = self.authorizer_input.text().strip()
        
        remark_date = QDate.currentDate().toString("yyyy-MM-dd") if authorizer else ""
        
        self.viewmodel.submit_entry(
            emp_id=emp_data,
            date_str=date_str,
            status=status,
            leave_type=leave_type,
            remark=remark,
            authorized_by=authorizer,
            remark_date=remark_date
        )
        
    def on_search_clicked(self):
        start_date = self.hist_start_date.date().toString("yyyy-MM-dd")
        end_date = self.hist_end_date.date().toString("yyyy-MM-dd")
        emp_id = self.hist_emp.currentData()
        dept = self.hist_dept.currentData()
        
        status = self.hist_status.currentText()
        if status == "All":
            status = None
            
        self.viewmodel.load_history(start_date, end_date, emp_id, dept, status)
        
    def on_history_loaded(self, records: list):
        self.table_model.update_data(records)

    def show_error(self, message: str):
        StandardDialogs.show_error(self, message)
        
    def show_success(self, message: str):
        StandardDialogs.show_success(self, message)
        self.leave_type_dropdown.setCurrentIndex(0)
        self.remark_input.clear()
        self.authorizer_input.clear()
        # Refresh history
        self.on_search_clicked()

    def on_change_date_clicked(self):
        """Opens a calendar dialog to select a date."""
        dialog = QDialog(self)
        dialog.setWindowTitle("Select Date")
        dialog.setModal(True)
        
        layout = QVBoxLayout(dialog)
        
        calendar = QCalendarWidget()
        calendar.setSelectedDate(self.selected_date)
        calendar.setGridVisible(True)
        calendar.setNavigationBarVisible(True)
        layout.addWidget(calendar)
        
        btn_layout = QHBoxLayout()
        btn_ok = PrimaryButton("OK")
        btn_cancel = SecondaryButton("Cancel")
        btn_ok.clicked.connect(dialog.accept)
        btn_cancel.clicked.connect(dialog.reject)
        btn_layout.addWidget(btn_ok)
        btn_layout.addWidget(btn_cancel)
        
        layout.addLayout(btn_layout)
        
        if dialog.exec_() == QDialog.Accepted:
            self.selected_date = calendar.selectedDate()
            self.date_label.setText(self.selected_date.toString("dd-MM-yyyy"))

"""Reports View."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QComboBox, QFormLayout, QFileDialog, QCompleter, QListWidget, QStackedWidget
)
from PyQt5.QtCore import Qt, QDate
from src.presentation.viewmodels.reports_viewmodel import ReportsViewModel
from src.presentation.components import (
    SectionHeader, Panel, PrimaryButton, StandardDialogs, LoadingState
)

class ReportsView(QWidget):
    """The Reports generation screen."""
    
    def __init__(self, viewmodel: ReportsViewModel):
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
        title = QLabel("Reports & Analytics")
        title.setStyleSheet("font-size: 24px; font-weight: 600; color: #191b23; letter-spacing: -0.02em;")
        subtitle = QLabel("Generate and download attendance reports.")
        subtitle.setStyleSheet("font-size: 14px; color: #424754;")
        
        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
        
        header_layout.addLayout(title_layout)
        header_layout.addStretch()
        
        main_layout.addWidget(header_container)
        
        # Main split layout
        split_layout = QHBoxLayout()
        split_layout.setSpacing(24)
        
        # Sidebar for Report Types
        sidebar_panel = Panel()
        sidebar_panel.setFixedWidth(250)
        sidebar_layout = QVBoxLayout(sidebar_panel)
        sidebar_layout.setContentsMargins(15, 15, 15, 15)
        
        sidebar_layout.addWidget(SectionHeader("Report Types"))
        
        self.report_list = QListWidget()
        self.report_list.setProperty("cssClass", "report-list")
        report_types = [
            "Monthly Calendar", "Annual Calendar", "Individual Report"
        ]
        self.report_list.addItems(report_types)
        self.report_list.setCurrentRow(0)
        self.report_list.currentRowChanged.connect(self.on_report_type_changed)
        
        # We need a small style override for the list widget to make it look clean
        self.report_list.setStyleSheet("""
            QListWidget {
                border: none;
                background-color: transparent;
                outline: 0;
            }
            QListWidget::item {
                padding: 12px;
                border-radius: 6px;
                color: #475569;
                font-size: 14px;
                margin-bottom: 4px;
            }
            QListWidget::item:hover {
                background-color: #f1f5f9;
                color: #0f172a;
            }
            QListWidget::item:selected {
                background-color: #eff6ff;
                color: #2563eb;
                font-weight: bold;
            }
        """)
        
        sidebar_layout.addWidget(self.report_list)
        split_layout.addWidget(sidebar_panel)
        
        # Right side Stacked Widget for settings vs loading state
        self.right_stack = QStackedWidget()
        
        # Page 0: Settings Form
        self.settings_page = QWidget()
        self.setup_settings_page()
        self.right_stack.addWidget(self.settings_page)
        
        # Page 1: Loading
        self.loading_page = LoadingState(parent=self)
        self.right_stack.addWidget(self.loading_page)
        
        split_layout.addWidget(self.right_stack)
        main_layout.addLayout(split_layout)
        
        self.on_report_type_changed(0)
        
    def setup_settings_page(self):
        layout = QVBoxLayout(self.settings_page)
        layout.setContentsMargins(0, 0, 0, 0)
        
        settings_panel = Panel()
        settings_layout = QVBoxLayout(settings_panel)
        settings_layout.setContentsMargins(30, 30, 30, 30)
        settings_layout.setSpacing(25)
        
        self.current_report_header = SectionHeader("Report Configuration")
        settings_layout.addWidget(self.current_report_header)
        
        form_layout = QFormLayout()
        form_layout.setSpacing(20)
        
        self.year_dropdown = QComboBox()
        current_year = QDate.currentDate().year()
        self.year_dropdown.addItems([str(y) for y in range(2020, 2036)])
        self.year_dropdown.setCurrentText(str(current_year))
        self.year_dropdown.currentIndexChanged.connect(self.validate_form)
        form_layout.addRow("Year:", self.year_dropdown)
        
        self.month_dropdown = QComboBox()
        import calendar
        self.months = ["All Months"] + list(calendar.month_name)[1:]
        self.month_dropdown.addItems(self.months)
        current_month = QDate.currentDate().month()
        self.month_dropdown.setCurrentIndex(current_month)
        self.month_dropdown.currentIndexChanged.connect(self.validate_form)
        form_layout.addRow("Month:", self.month_dropdown)
        
        self.dept_dropdown = QComboBox()
        self.dept_dropdown.addItem("All Departments", "")
        self.dept_dropdown.currentIndexChanged.connect(self.on_department_changed)
        form_layout.addRow("Department:", self.dept_dropdown)
        
        self.employee_dropdown = QComboBox()
        self.employee_dropdown.addItem("All Employees", "")
        self.employee_dropdown.setEditable(True)
        self.employee_dropdown.setInsertPolicy(QComboBox.NoInsert)
        self.emp_completer = QCompleter(self)
        self.emp_completer.setCaseSensitivity(Qt.CaseInsensitive)
        self.emp_completer.setFilterMode(Qt.MatchContains)
        self.employee_dropdown.setCompleter(self.emp_completer)
        self.employee_dropdown.currentIndexChanged.connect(self.validate_form)
        form_layout.addRow("Employee:", self.employee_dropdown)
        
        settings_layout.addLayout(form_layout)
        settings_layout.addStretch()
        
        self.generate_btn = PrimaryButton("Generate Report")
        self.generate_btn.setMinimumHeight(45)
        self.generate_btn.clicked.connect(self.on_generate_clicked)
        self.generate_btn.setEnabled(False)
        settings_layout.addWidget(self.generate_btn)
        
        layout.addWidget(settings_panel)
        
    def bind_viewmodel(self):
        """Binds signals from the ViewModel."""
        self.viewmodel.employees_loaded.connect(self.on_employees_loaded)
        self.viewmodel.error_occurred.connect(self.show_error)
        self.viewmodel.report_generated.connect(self.show_success)
        self.viewmodel.generation_started.connect(self.on_generation_started)
        
    def showEvent(self, event):
        """Called when the view is shown."""
        super().showEvent(event)
        self.viewmodel.load_employees()
        
    def on_employees_loaded(self, employees: list):
        self.all_employees = employees
        
        self.dept_dropdown.blockSignals(True)
        self.dept_dropdown.clear()
        self.dept_dropdown.addItem("All Departments", "")
        
        depts = set()
        for emp in employees:
            if emp.get("department"):
                depts.add(emp["department"])
                
        for d in sorted(depts):
            self.dept_dropdown.addItem(d, d)
        self.dept_dropdown.blockSignals(False)
        
        self._populate_employee_dropdown()

    def _populate_employee_dropdown(self, dept_filter: str = ""):
        """Populates employee dropdown, optionally filtered by department."""
        self.employee_dropdown.clear()
        self.employee_dropdown.addItem("All Employees", "")
        
        for emp in getattr(self, 'all_employees', []):
            if not dept_filter or emp.get("department") == dept_filter:
                display_text = f"{emp['employee_id']} - {emp['name']}"
                self.employee_dropdown.addItem(display_text, emp["employee_id"])
                
        self.emp_completer.setModel(self.employee_dropdown.model())
        
    def on_department_changed(self, index: int):
        """Handle department selection change to cascade to employee dropdown."""
        dept = self.dept_dropdown.itemData(index)
        self._populate_employee_dropdown(dept)
        self.validate_form()

    def on_report_type_changed(self, row: int):
        """Enables/Disables filters based on report type."""
        item = self.report_list.item(row)
        if not item:
            return
        text = item.text()
        self.current_report_header.setText(f"{text} Configuration")
        
        if text == "Monthly Calendar":
            self.year_dropdown.show()
            self.month_dropdown.show()
            self.dept_dropdown.show()
            self.employee_dropdown.show()
            
            # Disable 'All Months'
            if self.month_dropdown.count() > 0:
                if self.month_dropdown.currentText() == "All Months":
                    current_month = QDate.currentDate().month()
                    self.month_dropdown.setCurrentIndex(current_month)
                self.month_dropdown.model().item(0).setEnabled(False)
                
        elif text == "Annual Calendar":
            self.year_dropdown.show()
            self.month_dropdown.hide()
            self.dept_dropdown.show()
            self.employee_dropdown.show()
            
            if self.month_dropdown.count() > 0:
                self.month_dropdown.model().item(0).setEnabled(True)
                
        elif text == "Individual Report":
            self.year_dropdown.show()
            self.month_dropdown.show()
            self.dept_dropdown.show()
            self.employee_dropdown.show()
            
            if self.month_dropdown.count() > 0:
                self.month_dropdown.model().item(0).setEnabled(True)
                
        self.validate_form()

    def validate_form(self):
        """Validates if all required fields are filled."""
        item = self.report_list.currentItem()
        if not item:
            self.generate_btn.setEnabled(False)
            return
            
        report_type = item.text()
        is_valid = True
        
        emp_id = self.employee_dropdown.currentData() if self.employee_dropdown.isEnabled() and not self.employee_dropdown.isHidden() else None
        dept = self.dept_dropdown.currentData() if self.dept_dropdown.isEnabled() and not self.dept_dropdown.isHidden() else None
        month = self.month_dropdown.currentText()
        year = self.year_dropdown.currentText()
        
        if not year:
            is_valid = False
            
        if report_type == "Monthly Calendar":
            if not month or month == "All Months":
                is_valid = False
        elif report_type == "Individual Report":
            if not emp_id or not dept:
                is_valid = False
                
        self.generate_btn.setEnabled(is_valid)

    def on_generate_clicked(self):
        """Handles generate button click."""
        report_type = self.report_list.currentItem().text()
        emp_id = self.employee_dropdown.currentData() if not self.employee_dropdown.isHidden() else None
        dept = self.dept_dropdown.currentData() if not self.dept_dropdown.isHidden() else None
        
        year_str = self.year_dropdown.currentText()
        month_str = self.month_dropdown.currentText()
        
        if month_str == "All Months" or self.month_dropdown.isHidden():
            start_date = f"{year_str}-01-01"
            end_date = f"{year_str}-12-31"
        else:
            month_num = self.month_dropdown.currentIndex()
            import calendar
            _, last_day = calendar.monthrange(int(year_str), month_num)
            start_date = f"{year_str}-{month_num:02d}-01"
            end_date = f"{year_str}-{month_num:02d}-{last_day:02d}"
            
        folder_path = QFileDialog.getExistingDirectory(self, "Select Folder to Save Report")
        if not folder_path:
            return
            
        backend_report_type = report_type
        if report_type == "Annual Calendar":
            backend_report_type = "Annual"
            
        self.viewmodel.generate_report(
            report_type=backend_report_type,
            start_date=start_date,
            end_date=end_date,
            target_folder=folder_path,
            emp_id=emp_id,
            dept=dept
        )
        
    def on_generation_started(self):
        """Shows loading state."""
        self.right_stack.setCurrentIndex(1)
        
    def show_error(self, message: str):
        """Shows an error message box."""
        self.right_stack.setCurrentIndex(0)
        StandardDialogs.show_error(self, message)
        
    def show_success(self, message: str):
        """Shows a success message box."""
        self.right_stack.setCurrentIndex(0)
        StandardDialogs.show_success(self, message)

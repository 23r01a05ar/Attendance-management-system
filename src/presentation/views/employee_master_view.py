"""Employee Master View."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QTableWidget,
    QTableWidgetItem, QHeaderView, QFormLayout, 
    QAbstractItemView
)
from src.presentation.viewmodels.employee_master_viewmodel import EmployeeMasterViewModel
from src.presentation.components import (
    SectionHeader, Panel, PrimaryButton, SuccessButton, 
    DangerButton, SecondaryButton, SearchBar, 
    FilterBar, StandardDialogs
)

class EmployeeMasterView(QWidget):
    """The Employee Master screen for CRUD operations."""
    
    def __init__(self, viewmodel: EmployeeMasterViewModel):
        """Initializes the view.
        
        Args:
            viewmodel: The ViewModel bound to this view.
        """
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
        title = QLabel("Employee Management")
        title.setStyleSheet("font-size: 24px; font-weight: 600; color: #191b23; letter-spacing: -0.02em;")
        subtitle = QLabel("Manage personnel records and access.")
        subtitle.setStyleSheet("font-size: 14px; color: #424754;")
        
        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
        
        header_layout.addLayout(title_layout)
        header_layout.addStretch()
        
        main_layout.addWidget(header_container)
        
        # Split layout: Form on left, Table on right
        content_layout = QHBoxLayout()
        content_layout.setSpacing(24)
        main_layout.addLayout(content_layout)
        
        # Left side: Form
        form_panel = Panel()
        form_panel.setMaximumWidth(400)
        form_panel_layout = QVBoxLayout(form_panel)
        form_panel_layout.setContentsMargins(16, 16, 16, 16)
        form_panel_layout.setSpacing(15)
        
        form_panel_layout.addWidget(SectionHeader("Employee Details"))
        
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        
        self.emp_id_input = QLineEdit()
        self.name_input = QLineEdit()
        self.desig_input = QLineEdit()
        self.dept_input = QLineEdit()
        
        form_layout.addRow("Employee ID:", self.emp_id_input)
        form_layout.addRow("Name:", self.name_input)
        form_layout.addRow("Designation:", self.desig_input)
        form_layout.addRow("Department:", self.dept_input)
        
        form_panel_layout.addLayout(form_layout)
        
        # Form buttons
        button_layout = QHBoxLayout()
        self.add_btn = PrimaryButton("Add")
        self.update_btn = SuccessButton("Update")
        self.delete_btn = DangerButton("Delete")
        self.clear_btn = SecondaryButton("Clear")
        
        self.update_btn.setEnabled(False)
        self.delete_btn.setEnabled(False)
        
        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.update_btn)
        button_layout.addWidget(self.delete_btn)
        button_layout.addWidget(self.clear_btn)
            
        form_panel_layout.addLayout(button_layout)
        form_panel_layout.addStretch()
        content_layout.addWidget(form_panel)
        
        # Right side: Search, Filter, and Table
        right_panel = QWidget()
        right_panel_layout = QVBoxLayout(right_panel)
        right_panel_layout.setContentsMargins(0, 0, 0, 0)
        right_panel_layout.setSpacing(16)
        
        # Toolbar (Search & Filter)
        toolbar = QWidget()
        toolbar.setStyleSheet("background-color: #ffffff; border: 1px solid #cbd5e1; border-radius: 4px;")
        toolbar_layout = QHBoxLayout(toolbar)
        toolbar_layout.setContentsMargins(12, 8, 12, 8)
        toolbar_layout.setSpacing(16)
        
        self.search_bar = SearchBar("Search by ID or Name...")
        self.search_bar.setMinimumHeight(32)
        
        self.filter_bar = FilterBar()
        self.filter_bar.addItem("All Departments")
        self.filter_bar.setMinimumHeight(32)
        
        toolbar_layout.addWidget(self.search_bar, 1)
        
        divider = QWidget()
        divider.setFixedSize(1, 24)
        divider.setStyleSheet("background-color: #cbd5e1;")
        toolbar_layout.addWidget(divider)
        
        dept_label = QLabel("DEPARTMENT:")
        dept_label.setStyleSheet("color: #475569; font-size: 11px; font-weight: 700; letter-spacing: 0.05em;")
        toolbar_layout.addWidget(dept_label)
        
        toolbar_layout.addWidget(self.filter_bar)
        
        right_panel_layout.addWidget(toolbar)
        
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Employee Name", "Designation", "Department"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("border-radius: 4px;")
        right_panel_layout.addWidget(self.table)
        
        content_layout.addWidget(right_panel, 1)
        
        # Connect signals
        self.add_btn.clicked.connect(self.on_add_clicked)
        self.update_btn.clicked.connect(self.on_update_clicked)
        self.delete_btn.clicked.connect(self.on_delete_clicked)
        self.clear_btn.clicked.connect(self.clear_form)
        self.table.itemSelectionChanged.connect(self.on_table_selection_changed)
        self.search_bar.textChanged.connect(self.filter_table)
        self.filter_bar.currentTextChanged.connect(self.filter_table)
        
    def bind_viewmodel(self):
        """Binds signals from the ViewModel."""
        self.viewmodel.employees_loaded.connect(self.on_employees_loaded)
        self.viewmodel.error_occurred.connect(self.show_error)
        self.viewmodel.operation_success.connect(self.show_success)
        
    def showEvent(self, event):
        """Called when the view is shown."""
        super().showEvent(event)
        self.viewmodel.load_employees()
        
    def clear_form(self):
        """Clears the form inputs and resets buttons."""
        self.emp_id_input.clear()
        self.name_input.clear()
        self.desig_input.clear()
        self.dept_input.clear()
        
        self.emp_id_input.setEnabled(True)
        self.add_btn.setEnabled(True)
        self.update_btn.setEnabled(False)
        self.delete_btn.setEnabled(False)
        
    def on_add_clicked(self):
        """Handles Add button click."""
        self.viewmodel.add_employee(
            self.emp_id_input.text().strip(),
            self.name_input.text().strip(),
            self.desig_input.text().strip(),
            self.dept_input.text().strip()
        )
        
    def on_update_clicked(self):
        """Handles Update button click."""
        self.viewmodel.update_employee(
            self.emp_id_input.text().strip(),
            self.name_input.text().strip(),
            self.desig_input.text().strip(),
            self.dept_input.text().strip()
        )
        
    def on_delete_clicked(self):
        """Handles Delete button click."""
        if StandardDialogs.confirm(self, "Confirm Delete", "Are you sure you want to delete this employee?"):
            self.viewmodel.delete_employee(self.emp_id_input.text().strip())
            
    def on_table_selection_changed(self):
        """Handles table row selection."""
        selected_items = self.table.selectedItems()
        if not selected_items:
            self.clear_form()
            return
            
        row = selected_items[0].row()
        self.emp_id_input.setText(self.table.item(row, 0).text())
        self.name_input.setText(self.table.item(row, 1).text())
        self.desig_input.setText(self.table.item(row, 2).text())
        self.dept_input.setText(self.table.item(row, 3).text())
        
        self.emp_id_input.setEnabled(False)
        self.add_btn.setEnabled(False)
        self.update_btn.setEnabled(True)
        self.delete_btn.setEnabled(True)
        
    def on_employees_loaded(self, employees: list):
        """Populates the table with employee data."""
        self.all_employees = employees
        
        # Update filter bar options
        current_filter = self.filter_bar.currentText()
        self.filter_bar.blockSignals(True)
        self.filter_bar.clear()
        self.filter_bar.addItem("All Departments")
        
        departments = sorted(list(set(emp["department"] for emp in employees if emp.get("department"))))
        for dept in departments:
            self.filter_bar.addItem(dept)
            
        # Restore filter selection if it still exists
        index = self.filter_bar.findText(current_filter)
        if index >= 0:
            self.filter_bar.setCurrentIndex(index)
        self.filter_bar.blockSignals(False)
        
        self.table.setRowCount(0)
        for row, emp in enumerate(employees):
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(emp["employee_id"]))
            self.table.setItem(row, 1, QTableWidgetItem(emp["name"]))
            self.table.setItem(row, 2, QTableWidgetItem(emp["designation"]))
            self.table.setItem(row, 3, QTableWidgetItem(emp["department"]))
            
        self.filter_table()
        
    def filter_table(self):
        """Filters the table rows based on search text and department filter."""
        search_text = self.search_bar.text().strip().lower()
        dept_filter = self.filter_bar.currentText()
        
        for row in range(self.table.rowCount()):
            emp_id = self.table.item(row, 0).text().lower()
            name = self.table.item(row, 1).text().lower()
            dept = self.table.item(row, 3).text()
            
            matches_search = not search_text or search_text in emp_id or search_text in name
            matches_dept = dept_filter == "All Departments" or dept == dept_filter
            
            self.table.setRowHidden(row, not (matches_search and matches_dept))
            
    def show_error(self, message: str):
        """Shows an error message box."""
        StandardDialogs.show_error(self, message)
        
    def show_success(self, message: str):
        """Shows a success message box and clears the form."""
        StandardDialogs.show_success(self, message)
        self.clear_form()

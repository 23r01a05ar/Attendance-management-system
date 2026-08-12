"""Employee Mode View."""

from datetime import date
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit,
    QComboBox, QStackedWidget
)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer
from src.presentation.viewmodels.employee_mode_viewmodel import EmployeeModeViewModel
from src.presentation.components import (
    Panel, PageHeader, PrimaryButton, SecondaryButton
)

class EmployeeModeView(QWidget):
    """The screen where employees can mark their own attendance."""
    
    back_requested = pyqtSignal()
    
    def __init__(self, viewmodel: EmployeeModeViewModel):
        """Initializes the employee mode view."""
        super().__init__()
        self.viewmodel = viewmodel
        self.setup_ui()
        self.bind_viewmodel()
        
    def setup_ui(self):
        """Sets up the UI layout and widgets."""
        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignCenter)
        
        self.stacked_widget = QStackedWidget()
        
        # Page 0: Entry Form
        self.entry_page = QWidget()
        self.setup_entry_page()
        self.stacked_widget.addWidget(self.entry_page)
        
        # Page 1: Success Screen
        self.success_page = QWidget()
        self.setup_success_page()
        self.stacked_widget.addWidget(self.success_page)
        
        main_layout.addWidget(self.stacked_widget)
        
    def setup_entry_page(self):
        layout = QVBoxLayout(self.entry_page)
        layout.setAlignment(Qt.AlignCenter)
        
        card = Panel()
        card.setFixedSize(450, 520)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(40, 40, 40, 40)
        card_layout.setSpacing(20)
        
        # Title
        title = PageHeader("Mark Attendance")
        title.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(title)
        
        subtitle = QLabel("Please enter your ID to register your current status.")
        subtitle.setStyleSheet("color: #475569; font-size: 14px;")
        subtitle.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(subtitle)
        
        # Inputs
        self.employee_id_input = QLineEdit()
        self.employee_id_input.setPlaceholderText("Enter Employee ID")
        self.employee_id_input.setMinimumHeight(40)
        card_layout.addWidget(self.employee_id_input)
        
        self.status_dropdown = QComboBox()
        self.status_dropdown.addItems(["None (Present)", "TD", "CL", "LOP", "Half Day"])
        self.status_dropdown.setMinimumHeight(40)
        card_layout.addWidget(self.status_dropdown)
        
        self.remark_input = QLineEdit()
        self.remark_input.setPlaceholderText("Remark (Optional)")
        self.remark_input.setMinimumHeight(40)
        card_layout.addWidget(self.remark_input)
        
        # Error Label
        self.error_label = QLabel("")
        self.error_label.setProperty("cssClass", "error-text")
        self.error_label.setStyleSheet("color: #ba1a1a; font-weight: 600; font-size: 13px;")
        self.error_label.setAlignment(Qt.AlignCenter)
        self.error_label.setWordWrap(True)
        self.error_label.hide()
        card_layout.addWidget(self.error_label)
        
        # Mark Button
        self.mark_button = PrimaryButton("Record Attendance")
        self.mark_button.setMinimumHeight(45)
        self.mark_button.clicked.connect(self.on_mark_clicked)
        card_layout.addWidget(self.mark_button)
        
        # Back Button
        self.back_button = SecondaryButton("Back to Modes")
        self.back_button.setMinimumHeight(40)
        self.back_button.clicked.connect(self.back_requested.emit)
        card_layout.addWidget(self.back_button)
        
        layout.addWidget(card)
        
        # Bottom Date
        self.date_label = QLabel(date.today().strftime('%B %d, %Y'))
        self.date_label.setProperty("cssClass", "clock-text")
        self.date_label.setAlignment(Qt.AlignRight | Qt.AlignBottom)
        self.date_label.setStyleSheet("color: #475569; font-size: 14px; font-weight: 600; margin-top: 10px;")
        layout.addWidget(self.date_label)
        
    def setup_success_page(self):
        layout = QVBoxLayout(self.success_page)
        layout.setAlignment(Qt.AlignCenter)
        
        card = Panel()
        card.setFixedSize(450, 300)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(40, 40, 40, 40)
        card_layout.setSpacing(20)
        card_layout.setAlignment(Qt.AlignCenter)
        
        success_icon = QLabel("✓")
        success_icon.setStyleSheet("color: #15803d; font-size: 64px; font-weight: bold;")
        success_icon.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(success_icon)
        
        title = PageHeader("Attendance Marked!")
        title.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(title)
        
        msg = QLabel("Your attendance has been recorded successfully.")
        msg.setProperty("cssClass", "clock-text")
        msg.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(msg)
        
        layout.addWidget(card)
        
    def bind_viewmodel(self):
        """Binds signals from the ViewModel."""
        self.viewmodel.attendance_marked.connect(self.on_mark_success)
        self.viewmodel.mark_failed.connect(self.on_mark_failed)
        
    def on_mark_clicked(self):
        """Handles mark button click."""
        self.error_label.hide()
        emp_id = self.employee_id_input.text()
        status_text = self.status_dropdown.currentText()
        
        status = "None" if "None" in status_text else status_text
        remark = self.remark_input.text()
        
        # Internal date format for DB is YYYY-MM-DD
        date_str = date.today().strftime("%Y-%m-%d")
        
        self.mark_button.setEnabled(False)
        self.viewmodel.mark_attendance(emp_id, date_str, status, remark)
        self.mark_button.setEnabled(True)
        
    def on_mark_success(self):
        """Handles successful marking of attendance."""
        self.stacked_widget.setCurrentIndex(1)
        
        # Auto reset after 3 seconds
        QTimer.singleShot(3000, self.reset_state)
        
    def on_mark_failed(self, error_message: str):
        """Displays error message."""
        self.error_label.setText(error_message)
        self.error_label.show()
        
    def reset_state(self):
        """Resets the view to initial state."""
        self.employee_id_input.clear()
        self.status_dropdown.setCurrentIndex(0)
        self.remark_input.clear()
        self.error_label.hide()
        self.date_label.setText(date.today().strftime('%B %d, %Y'))
        self.stacked_widget.setCurrentIndex(0)

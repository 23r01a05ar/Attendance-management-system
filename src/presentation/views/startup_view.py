"""Startup View."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel
)
from PyQt5.QtCore import Qt, pyqtSignal
from src.presentation.components import Panel, PageHeader, SecondaryButton

class StartupView(QWidget):
    """The screen to choose between Employee Mode and Admin Mode."""
    
    admin_mode_selected = pyqtSignal()
    employee_mode_selected = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
        
    def setup_ui(self):
        """Sets up the UI layout and widgets."""
        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignCenter)
        
        # Center card
        card = Panel()
        card.setFixedSize(640, 360)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(40, 40, 40, 40)
        card_layout.setSpacing(30)
        
        header_layout = QVBoxLayout()
        header_layout.setSpacing(8)
        
        # Title
        title = PageHeader("Welcome to Attendance Management")
        title.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(title)
        
        # Subtitle
        subtitle = QLabel("Choose how you want to continue.")
        subtitle.setStyleSheet("color: #475569; font-size: 14px;")
        subtitle.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(subtitle)
        
        card_layout.addLayout(header_layout)
        
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(20)
        
        # Employee Mode Button
        self.emp_btn = SecondaryButton("EMPLOYEE\nMark your attendance")
        self.emp_btn.setFixedSize(260, 140)
        self.emp_btn.setStyleSheet("QPushButton { font-size: 16px; font-weight: 700; text-align: center; border: 1px solid #cbd5e1; border-radius: 8px; } QPushButton:hover { border-color: #3b82f6; background-color: #f2f3fd; color: #3b82f6; }")
        self.emp_btn.clicked.connect(self.employee_mode_selected.emit)
        btn_layout.addWidget(self.emp_btn)
        
        # Admin Mode Button
        self.admin_btn = SecondaryButton("ADMIN\nManage attendance system")
        self.admin_btn.setFixedSize(260, 140)
        self.admin_btn.setStyleSheet("QPushButton { font-size: 16px; font-weight: 700; text-align: center; border: 1px solid #cbd5e1; border-radius: 8px; } QPushButton:hover { border-color: #3b82f6; background-color: #f2f3fd; color: #3b82f6; }")
        self.admin_btn.clicked.connect(self.admin_mode_selected.emit)
        btn_layout.addWidget(self.admin_btn)
        
        card_layout.addLayout(btn_layout)
        
        # Version
        version = QLabel("VERSION 2.4.1")
        version.setStyleSheet("color: #727785; font-size: 11px; font-weight: 700; letter-spacing: 0.05em;")
        version.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(version)
        
        main_layout.addWidget(card)

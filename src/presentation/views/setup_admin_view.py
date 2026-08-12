"""Setup Admin View."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QHBoxLayout,
    QLineEdit, QToolButton, QComboBox
)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt
from src.presentation.viewmodels.setup_admin_viewmodel import SetupAdminViewModel
from src.presentation.components import Panel, PrimaryButton


class SetupAdminView(QWidget):
    """The Setup Admin screen for creating the first administrator."""
    
    def __init__(self, viewmodel: SetupAdminViewModel):
        """Initializes the setup admin view.
        
        Args:
            viewmodel: The ViewModel bound to this view.
        """
        super().__init__()
        self.viewmodel = viewmodel
        self.setup_ui()
        self.bind_viewmodel()
        
    def setup_ui(self):
        """Sets up the UI layout and widgets."""
        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignCenter)
        
        # Center card
        card = Panel()
        card.setFixedSize(400, 560)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        card_layout.setSpacing(0)
        
        # Header Area
        header_area = QWidget()
        header_area.setStyleSheet("background-color: #f8fafc; border-bottom: 1px solid #cbd5e1;")
        header_layout = QVBoxLayout(header_area)
        header_layout.setContentsMargins(24, 16, 24, 16)
        
        title = QLabel("Setup Initial Admin")
        title.setStyleSheet("font-size: 18px; font-weight: 600; color: #191b23; letter-spacing: -0.01em;")
        header_layout.addWidget(title)
        
        subtitle = QLabel("Create the first administrator account.")
        subtitle.setStyleSheet("color: #475569; font-size: 13px;")
        header_layout.addWidget(subtitle)
        
        card_layout.addWidget(header_area)
        
        # Form Body
        form_area = QWidget()
        form_layout = QVBoxLayout(form_area)
        form_layout.setContentsMargins(24, 24, 24, 24)
        form_layout.setSpacing(16)
        
        # Inputs
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Admin Username")
        self.username_input.setMinimumHeight(40)
        form_layout.addWidget(self.username_input)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setMinimumHeight(40)
        
        pwd_layout = QHBoxLayout()
        pwd_layout.setContentsMargins(0, 0, 0, 0)
        pwd_layout.setSpacing(0)
        pwd_layout.addWidget(self.password_input)
        
        self.toggle_pwd_btn = QToolButton()
        self.toggle_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_open.svg"))
        self.toggle_pwd_btn.setStyleSheet("border: none; background: transparent;")
        self.toggle_pwd_btn.setMinimumHeight(40)
        self.toggle_pwd_btn.setCursor(Qt.PointingHandCursor)
        self.toggle_pwd_btn.setCheckable(True)
        self.toggle_pwd_btn.clicked.connect(self.toggle_passwords)
        pwd_layout.addWidget(self.toggle_pwd_btn)
        
        form_layout.addLayout(pwd_layout)
        
        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setPlaceholderText("Confirm Password")
        self.confirm_password_input.setEchoMode(QLineEdit.Password)
        self.confirm_password_input.setMinimumHeight(40)
        
        conf_pwd_layout = QHBoxLayout()
        conf_pwd_layout.setContentsMargins(0, 0, 0, 0)
        conf_pwd_layout.setSpacing(0)
        conf_pwd_layout.addWidget(self.confirm_password_input)
        
        self.toggle_conf_pwd_btn = QToolButton()
        self.toggle_conf_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_open.svg"))
        self.toggle_conf_pwd_btn.setStyleSheet("border: none; background: transparent;")
        self.toggle_conf_pwd_btn.setMinimumHeight(40)
        self.toggle_conf_pwd_btn.setCursor(Qt.PointingHandCursor)
        self.toggle_conf_pwd_btn.setCheckable(True)
        self.toggle_conf_pwd_btn.clicked.connect(self.toggle_conf_passwords)
        conf_pwd_layout.addWidget(self.toggle_conf_pwd_btn)
        
        form_layout.addLayout(conf_pwd_layout)
        
        # Security Question
        self.security_question_input = QComboBox()
        self.security_question_input.addItems([
            "What is your mother's maiden name?",
            "What was the name of your first school?",
            "What is your favourite colour?",
            "What is your birth city?",
            "What was your childhood nickname?"
        ])
        self.security_question_input.setMinimumHeight(40)
        form_layout.addWidget(self.security_question_input)
        
        self.security_answer_input = QLineEdit()
        self.security_answer_input.setPlaceholderText("Security Answer")
        self.security_answer_input.setMinimumHeight(40)
        form_layout.addWidget(self.security_answer_input)
        
        # Error Label
        self.error_label = QLabel("")
        self.error_label.setProperty("cssClass", "error-text")
        self.error_label.setStyleSheet("color: #ba1a1a; font-size: 13px; font-weight: 600;")
        self.error_label.setWordWrap(True)
        self.error_label.hide()
        form_layout.addWidget(self.error_label)
        
        card_layout.addWidget(form_area)
        
        # Footer
        footer_area = QWidget()
        footer_area.setStyleSheet("background-color: #f8fafc; border-top: 1px solid #cbd5e1;")
        footer_layout = QHBoxLayout(footer_area)
        footer_layout.setContentsMargins(24, 16, 24, 16)
        
        # Create Admin Button
        self.create_button = PrimaryButton("Create Admin")
        self.create_button.setMinimumHeight(32)
        self.create_button.clicked.connect(self.on_create_clicked)
        footer_layout.addStretch()
        footer_layout.addWidget(self.create_button)
        
        card_layout.addWidget(footer_area)
        
        # Add card to main layout
        main_layout.addWidget(card)
        
        # Connect return key to create button
        self.username_input.returnPressed.connect(self.create_button.click)
        self.password_input.returnPressed.connect(self.create_button.click)
        self.confirm_password_input.returnPressed.connect(self.create_button.click)
        
    def bind_viewmodel(self):
        """Binds signals from the ViewModel."""
        self.viewmodel.setup_failed.connect(self.on_setup_failed)
        
    def on_create_clicked(self):
        """Handles create button click."""
        self.error_label.hide()
        username = self.username_input.text().strip()
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()
        security_q = self.security_question_input.currentText().strip()
        security_a = self.security_answer_input.text().strip()
        
        self.create_button.setEnabled(False)
        self.create_button.setText("Creating...")
        
        self.viewmodel.setup_admin(username, password, confirm_password, security_q, security_a)
        
        self.create_button.setEnabled(True)
        self.create_button.setText("Create Admin")
        
    def on_setup_failed(self, error_message: str):
        """Displays error message on setup failure."""
        self.error_label.setText(error_message)
        self.error_label.show()
        self.password_input.clear()
        self.confirm_password_input.clear()
        self.password_input.setFocus()
        
    def toggle_passwords(self):
        """Toggles password visibility."""
        if self.toggle_pwd_btn.isChecked():
            self.password_input.setEchoMode(QLineEdit.Normal)
            self.toggle_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_closed.svg"))
        else:
            self.password_input.setEchoMode(QLineEdit.Password)
            self.toggle_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_open.svg"))

    def toggle_conf_passwords(self):
        """Toggles confirm password visibility."""
        if self.toggle_conf_pwd_btn.isChecked():
            self.confirm_password_input.setEchoMode(QLineEdit.Normal)
            self.toggle_conf_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_closed.svg"))
        else:
            self.confirm_password_input.setEchoMode(QLineEdit.Password)
            self.toggle_conf_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_open.svg"))

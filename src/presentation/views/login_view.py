"""Login View."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QToolButton, QPushButton
)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt, pyqtSignal
from src.presentation.viewmodels.login_viewmodel import LoginViewModel
from src.presentation.components import Panel, PrimaryButton


class LoginView(QWidget):
    """The Login screen."""
    
    forgot_password_clicked = pyqtSignal()
    
    
    def __init__(self, viewmodel: LoginViewModel):
        """Initializes the login view.
        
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
        card.setFixedSize(400, 360)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        card_layout.setSpacing(0)
        
        # Header Area
        header_area = QWidget()
        header_area.setStyleSheet("background-color: #f8fafc; border-bottom: 1px solid #cbd5e1;")
        header_layout = QVBoxLayout(header_area)
        header_layout.setContentsMargins(24, 16, 24, 16)
        
        title = QLabel("Administrator Login")
        title.setStyleSheet("font-size: 18px; font-weight: 600; color: #191b23; letter-spacing: -0.01em;")
        header_layout.addWidget(title)
        
        subtitle = QLabel("Authenticate to access enterprise controls.")
        subtitle.setStyleSheet("color: #475569; font-size: 13px;")
        header_layout.addWidget(subtitle)
        
        card_layout.addWidget(header_area)
        
        # Form Body
        form_area = QWidget()
        form_layout = QVBoxLayout(form_area)
        form_layout.setContentsMargins(24, 24, 24, 24)
        form_layout.setSpacing(20)
        
        # Inputs
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Admin Username / ID")
        self.username_input.setMinimumHeight(40)
        form_layout.addWidget(self.username_input)
        
        pwd_label_layout = QHBoxLayout()
        pwd_label = QLabel("PASSWORD")
        pwd_label.setStyleSheet("color: #475569; font-size: 11px; font-weight: 700; letter-spacing: 0.05em;")
        pwd_label_layout.addWidget(pwd_label)
        
        self.forgot_btn = QPushButton("Forgot Password?")
        self.forgot_btn.setStyleSheet("color: #3b82f6; font-size: 13px; text-decoration: none; border: none; padding: 0;")
        self.forgot_btn.setCursor(Qt.PointingHandCursor)
        self.forgot_btn.clicked.connect(self.forgot_password_clicked.emit)
        pwd_label_layout.addWidget(self.forgot_btn, alignment=Qt.AlignRight)
        
        form_layout.addLayout(pwd_label_layout)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("••••••••")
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
        self.toggle_pwd_btn.clicked.connect(self.toggle_password)
        pwd_layout.addWidget(self.toggle_pwd_btn)
        
        form_layout.addLayout(pwd_layout)
        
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
        
        # Login Button
        self.login_button = PrimaryButton("Login")
        self.login_button.setMinimumHeight(32)
        self.login_button.clicked.connect(self.on_login_clicked)
        footer_layout.addStretch()
        footer_layout.addWidget(self.login_button)
        
        card_layout.addWidget(footer_area)
        
        # Add card to main layout
        main_layout.addWidget(card)
        
        # Connect return key to login
        self.username_input.returnPressed.connect(self.login_button.click)
        self.password_input.returnPressed.connect(self.login_button.click)
        
    def bind_viewmodel(self):
        """Binds signals from the ViewModel."""
        self.viewmodel.login_failed.connect(self.on_login_failed)
        
    def on_login_clicked(self):
        """Handles login button click."""
        self.error_label.hide()
        username = self.username_input.text().strip()
        password = self.password_input.text()
        
        if not username or not password:
            self.on_login_failed("Username and password are required.")
            return
            
        self.login_button.setEnabled(False)
        self.login_button.setText("Logging in...")
        
        self.viewmodel.login(username, password)
        
        self.login_button.setEnabled(True)
        self.login_button.setText("Login")
        
    def on_login_failed(self, error_message: str):
        """Displays error message on login failure."""
        self.error_label.setText(error_message)
        self.error_label.show()
        self.password_input.clear()
        self.password_input.setFocus()

    def toggle_password(self):
        """Toggles password visibility."""
        if self.toggle_pwd_btn.isChecked():
            self.password_input.setEchoMode(QLineEdit.Normal)
            self.toggle_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_closed.svg"))
        else:
            self.password_input.setEchoMode(QLineEdit.Password)
            self.toggle_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_open.svg"))

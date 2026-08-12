"""Reset Password View."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QPushButton, QToolButton, QStackedWidget
)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt
from src.presentation.viewmodels.reset_password_viewmodel import ResetPasswordViewModel
from src.presentation.components import Panel, PrimaryButton, SectionHeader


class ResetPasswordView(QWidget):
    """The Reset Password screen."""
    
    def __init__(self, viewmodel: ResetPasswordViewModel):
        """Initializes the view.
        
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
        card.setFixedSize(400, 420)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        card_layout.setSpacing(0)
        
        # Header Area
        header_area = QWidget()
        header_area.setStyleSheet("background-color: #f8fafc; border-bottom: 1px solid #cbd5e1;")
        header_layout = QVBoxLayout(header_area)
        header_layout.setContentsMargins(24, 16, 24, 16)
        
        title = QLabel("Reset Password")
        title.setStyleSheet("font-size: 18px; font-weight: 600; color: #191b23; letter-spacing: -0.01em;")
        header_layout.addWidget(title)
        
        subtitle = QLabel("Recover access to your account.")
        subtitle.setStyleSheet("color: #475569; font-size: 13px;")
        header_layout.addWidget(subtitle)
        
        card_layout.addWidget(header_area)
        
        self.stack = QStackedWidget()
        
        # --- Page 0: Fetch Question ---
        page0 = QWidget()
        page0_layout = QVBoxLayout(page0)
        page0_layout.setContentsMargins(24, 24, 24, 24)
        page0_layout.setSpacing(16)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Admin Username")
        self.username_input.setMinimumHeight(40)
        page0_layout.addWidget(self.username_input)
        
        self.fetch_error_label = QLabel("")
        self.fetch_error_label.setProperty("cssClass", "error-text")
        self.fetch_error_label.setStyleSheet("color: #ba1a1a; font-size: 13px; font-weight: 600;")
        self.fetch_error_label.setWordWrap(True)
        self.fetch_error_label.hide()
        page0_layout.addWidget(self.fetch_error_label)
        
        self.fetch_btn = PrimaryButton("Next")
        self.fetch_btn.setMinimumHeight(32)
        self.fetch_btn.clicked.connect(self.on_fetch_clicked)
        page0_layout.addWidget(self.fetch_btn)
        
        self.cancel_btn0 = QPushButton("Cancel / Back to Login")
        self.cancel_btn0.setStyleSheet("color: #475569; font-size: 13px; text-decoration: underline; border: none; padding: 0;")
        self.cancel_btn0.setCursor(Qt.PointingHandCursor)
        self.cancel_btn0.clicked.connect(self.viewmodel.cancel_requested.emit)
        page0_layout.addWidget(self.cancel_btn0, alignment=Qt.AlignCenter)
        page0_layout.addStretch()
        
        self.stack.addWidget(page0)
        
        # --- Page 1: Answer & New Password ---
        page1 = QWidget()
        page1_layout = QVBoxLayout(page1)
        page1_layout.setContentsMargins(24, 24, 24, 24)
        page1_layout.setSpacing(16)
        
        self.question_label = SectionHeader("Question: ")
        self.question_label.setWordWrap(True)
        page1_layout.addWidget(self.question_label)
        
        self.answer_input = QLineEdit()
        self.answer_input.setPlaceholderText("Security Answer")
        self.answer_input.setMinimumHeight(40)
        page1_layout.addWidget(self.answer_input)
        
        # New Password
        self.new_password_input = QLineEdit()
        self.new_password_input.setPlaceholderText("New Password")
        self.new_password_input.setEchoMode(QLineEdit.Password)
        self.new_password_input.setMinimumHeight(40)
        
        pwd_layout = QHBoxLayout()
        pwd_layout.setContentsMargins(0, 0, 0, 0)
        pwd_layout.setSpacing(0)
        pwd_layout.addWidget(self.new_password_input)
        
        self.toggle_pwd_btn = QToolButton()
        self.toggle_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_open.svg"))
        self.toggle_pwd_btn.setStyleSheet("border: none; background: transparent;")
        self.toggle_pwd_btn.setMinimumHeight(40)
        self.toggle_pwd_btn.setCursor(Qt.PointingHandCursor)
        self.toggle_pwd_btn.setCheckable(True)
        self.toggle_pwd_btn.clicked.connect(self.toggle_passwords)
        pwd_layout.addWidget(self.toggle_pwd_btn)
        
        page1_layout.addLayout(pwd_layout)
        
        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setPlaceholderText("Confirm New Password")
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
        
        page1_layout.addLayout(conf_pwd_layout)
        
        self.reset_error_label = QLabel("")
        self.reset_error_label.setProperty("cssClass", "error-text")
        self.reset_error_label.setStyleSheet("color: #ba1a1a; font-size: 13px; font-weight: 600;")
        self.reset_error_label.setWordWrap(True)
        self.reset_error_label.hide()
        page1_layout.addWidget(self.reset_error_label)
        
        self.reset_btn = PrimaryButton("Reset Password")
        self.reset_btn.setMinimumHeight(32)
        self.reset_btn.clicked.connect(self.on_reset_clicked)
        page1_layout.addWidget(self.reset_btn)
        
        self.cancel_btn1 = QPushButton("Cancel / Back to Login")
        self.cancel_btn1.setStyleSheet("color: #475569; font-size: 13px; text-decoration: underline; border: none; padding: 0;")
        self.cancel_btn1.setCursor(Qt.PointingHandCursor)
        self.cancel_btn1.clicked.connect(self.viewmodel.cancel_requested.emit)
        page1_layout.addWidget(self.cancel_btn1, alignment=Qt.AlignCenter)
        page1_layout.addStretch()
        
        self.stack.addWidget(page1)
        
        card_layout.addWidget(self.stack)
        
        main_layout.addWidget(card)
        
        self.username_input.returnPressed.connect(self.fetch_btn.click)
        self.answer_input.returnPressed.connect(self.reset_btn.click)
        self.new_password_input.returnPressed.connect(self.reset_btn.click)
        self.confirm_password_input.returnPressed.connect(self.reset_btn.click)
        
    def bind_viewmodel(self):
        """Binds signals from the ViewModel."""
        self.viewmodel.question_loaded.connect(self.on_question_loaded)
        self.viewmodel.load_failed.connect(self.on_load_failed)
        self.viewmodel.reset_failed.connect(self.on_reset_failed)
        
    def on_fetch_clicked(self):
        self.fetch_error_label.hide()
        username = self.username_input.text()
        self.fetch_btn.setEnabled(False)
        self.fetch_btn.setText("Loading...")
        self.viewmodel.fetch_question(username)
        self.fetch_btn.setEnabled(True)
        self.fetch_btn.setText("Next")
        
    def on_question_loaded(self, question: str):
        self.question_label.setText(f"Question: {question}")
        self.stack.setCurrentIndex(1)
        self.answer_input.setFocus()
        
    def on_load_failed(self, error: str):
        self.fetch_error_label.setText(error)
        self.fetch_error_label.show()
        
    def on_reset_clicked(self):
        self.reset_error_label.hide()
        answer = self.answer_input.text()
        new_pwd = self.new_password_input.text()
        conf_pwd = self.confirm_password_input.text()
        
        self.reset_btn.setEnabled(False)
        self.reset_btn.setText("Resetting...")
        self.viewmodel.reset_password(answer, new_pwd, conf_pwd)
        self.reset_btn.setEnabled(True)
        self.reset_btn.setText("Reset Password")
        
    def on_reset_failed(self, error: str):
        self.reset_error_label.setText(error)
        self.reset_error_label.show()
        
    def toggle_passwords(self):
        """Toggles password visibility."""
        if self.toggle_pwd_btn.isChecked():
            self.new_password_input.setEchoMode(QLineEdit.Normal)
            self.toggle_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_closed.svg"))
        else:
            self.new_password_input.setEchoMode(QLineEdit.Password)
            self.toggle_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_open.svg"))
            
    def toggle_conf_passwords(self):
        """Toggles confirm password visibility."""
        if self.toggle_conf_pwd_btn.isChecked():
            self.confirm_password_input.setEchoMode(QLineEdit.Normal)
            self.toggle_conf_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_closed.svg"))
        else:
            self.confirm_password_input.setEchoMode(QLineEdit.Password)
            self.toggle_conf_pwd_btn.setIcon(QIcon("src/presentation/assets/eye_open.svg"))
            
    def reset_state(self):
        """Resets the view state to initial."""
        self.stack.setCurrentIndex(0)
        self.username_input.clear()
        self.answer_input.clear()
        self.new_password_input.clear()
        self.confirm_password_input.clear()
        self.fetch_error_label.hide()
        self.reset_error_label.hide()
        self.toggle_pwd_btn.setChecked(False)
        self.toggle_passwords()
        self.toggle_conf_pwd_btn.setChecked(False)
        self.toggle_conf_passwords()

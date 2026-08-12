"""Setup Admin ViewModel."""

from PyQt5.QtCore import QObject, pyqtSignal
from src.application.use_cases.setup_admin_use_case import SetupAdminUseCase
from src.core.exceptions import ValidationError, AuthenticationError


class SetupAdminViewModel(QObject):
    """ViewModel for the Setup Admin screen."""
    
    setup_success = pyqtSignal()
    setup_failed = pyqtSignal(str)
    
    def __init__(self, setup_admin_use_case: SetupAdminUseCase):
        """Initializes the ViewModel.
        
        Args:
            setup_admin_use_case: The use case for setting up admin users.
        """
        super().__init__()
        self._setup_admin_use_case = setup_admin_use_case
        
    def setup_admin(self, username: str, password: str, confirm_password: str, security_question: str, security_answer: str) -> None:
        """Attempts to create the initial admin user.
        
        Args:
            username: The admin username.
            password: The admin password.
            confirm_password: The confirmation password.
            security_question: The offline reset question.
            security_answer: The offline reset answer.
        """
        import re

        if not username or not username.strip():
            self.setup_failed.emit("Username is required.")
            return
            
        if not password:
            self.setup_failed.emit("Password is required.")
            return
            
        if password != confirm_password:
            self.setup_failed.emit("Passwords do not match.")
            return
            
        if not security_question or not security_question.strip():
            self.setup_failed.emit("Security question is required.")
            return
            
        if not security_answer or not security_answer.strip():
            self.setup_failed.emit("Security answer is required.")
            return
            
        if not re.match(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^a-zA-Z0-9]).{8,}$', password):
            self.setup_failed.emit("Password must be at least 8 chars with 1 uppercase, 1 lowercase, 1 number, and 1 special char.")
            return

        try:
            self._setup_admin_use_case.execute(username.strip(), password, security_question, security_answer)
            self.setup_success.emit()
        except (ValidationError, AuthenticationError) as e:
            self.setup_failed.emit(str(e))
        except Exception as e:
            self.setup_failed.emit(f"An unexpected error occurred: {e}")

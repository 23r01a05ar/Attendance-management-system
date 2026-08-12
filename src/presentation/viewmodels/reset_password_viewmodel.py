"""Reset Password ViewModel."""

import re
from PyQt5.QtCore import QObject, pyqtSignal
from src.application.use_cases.reset_password_use_case import ResetPasswordUseCase
from src.core.exceptions import ValidationError, AuthenticationError


class ResetPasswordViewModel(QObject):
    """ViewModel for the Reset Password screen."""
    
    question_loaded = pyqtSignal(str)
    load_failed = pyqtSignal(str)
    reset_success = pyqtSignal()
    reset_failed = pyqtSignal(str)
    cancel_requested = pyqtSignal()
    
    def __init__(self, reset_password_use_case: ResetPasswordUseCase):
        """Initializes the ViewModel.
        
        Args:
            reset_password_use_case: The use case for resetting passwords.
        """
        super().__init__()
        self._reset_password_use_case = reset_password_use_case
        self._current_username = None

    def fetch_question(self, username: str) -> None:
        """Fetches the security question for the given username.
        
        Args:
            username: The admin username.
        """
        if not username or not username.strip():
            self.load_failed.emit("Username is required.")
            return

        try:
            question = self._reset_password_use_case.get_security_question(username.strip())
            self._current_username = username.strip()
            self.question_loaded.emit(question)
        except AuthenticationError as e:
            self.load_failed.emit(str(e))
        except Exception as e:
            self.load_failed.emit(f"An unexpected error occurred: {e}")

    def reset_password(self, security_answer: str, new_password: str, confirm_password: str) -> None:
        """Attempts to verify the answer and reset the password.
        
        Args:
            security_answer: The security answer.
            new_password: The new password.
            confirm_password: The confirmation password.
        """
        if not self._current_username:
            self.reset_failed.emit("Please enter a valid username first.")
            return
            
        if not security_answer or not security_answer.strip():
            self.reset_failed.emit("Security answer is required.")
            return
            
        if not new_password:
            self.reset_failed.emit("New password is required.")
            return
            
        if new_password != confirm_password:
            self.reset_failed.emit("Passwords do not match.")
            return
            
        if not re.match(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^a-zA-Z0-9]).{8,}$', new_password):
            self.reset_failed.emit("Password must be at least 8 chars with 1 uppercase, 1 lowercase, 1 number, and 1 special char.")
            return

        try:
            self._reset_password_use_case.execute(self._current_username, security_answer, new_password)
            self.reset_success.emit()
        except (ValidationError, AuthenticationError) as e:
            self.reset_failed.emit(str(e))
        except Exception as e:
            self.reset_failed.emit(f"An unexpected error occurred: {e}")

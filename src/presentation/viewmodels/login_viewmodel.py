"""Login ViewModel."""

from PyQt5.QtCore import QObject, pyqtSignal
from src.application.use_cases.authenticate_admin_use_case import AuthenticateAdminUseCase
from src.core.exceptions import ValidationError


class LoginViewModel(QObject):
    """ViewModel for the Login screen."""
    
    login_success = pyqtSignal()
    login_failed = pyqtSignal(str)
    
    def __init__(self, auth_use_case: AuthenticateAdminUseCase):
        """Initializes the ViewModel.
        
        Args:
            auth_use_case: The use case for authenticating admin users.
        """
        super().__init__()
        self._auth_use_case = auth_use_case
        
    def login(self, username: str, password: str) -> None:
        """Attempts to log in with provided credentials.
        
        Args:
            username: The admin username.
            password: The admin password.
        """
        try:
            self._auth_use_case.execute(username, password)
            self.login_success.emit()
        except ValidationError as e:
            self.login_failed.emit(str(e))
        except Exception as e:
            self.login_failed.emit(f"An unexpected error occurred: {e}")

"""AuthenticateAdminUseCase implementation."""

import time
import bcrypt
from typing import Dict
from src.core.exceptions import AuthenticationError
from src.domain.interfaces.i_auth_repository import IAuthRepository


class AuthenticateAdminUseCase:
    """Use case for authenticating an admin user."""

    # In-memory lockout state
    _attempts: Dict[str, int] = {}
    _lockouts: Dict[str, float] = {}

    MAX_ATTEMPTS = 3
    LOCKOUT_DURATION_SEC = 30.0

    def __init__(self, auth_repo: IAuthRepository):
        """Initializes the use case.

        Args:
            auth_repo: The authentication repository.
        """
        self.auth_repo = auth_repo

    def execute(self, username: str, password: str) -> bool:
        """Authenticates an admin user.

        Args:
            username: The admin username.
            password: The plaintext password.

        Returns:
            True if authentication succeeds.

        Raises:
            AuthenticationError: If authentication fails or the account is locked.
        """
        current_time = time.time()

        # Check lockout
        if username in self._lockouts:
            lockout_time = self._lockouts[username]
            if current_time - lockout_time < self.LOCKOUT_DURATION_SEC:
                raise AuthenticationError("Account locked due to too many failed attempts. Try again later.")
            else:
                # Lockout expired, clear it
                del self._lockouts[username]
                self._attempts[username] = 0

        # Fetch admin user
        admin = self.auth_repo.get_admin_user(username)
        if not admin:
            self._record_failure(username)
            raise AuthenticationError("Invalid username or password.")

        # Verify password
        password_bytes = password.encode('utf-8')
        hash_bytes = admin.password_hash.encode('utf-8')
        if not bcrypt.checkpw(password_bytes, hash_bytes):
            self._record_failure(username)
            raise AuthenticationError("Invalid username or password.")

        # Success, clear failures
        if username in self._attempts:
            del self._attempts[username]

        return True

    def _record_failure(self, username: str) -> None:
        """Records a failed authentication attempt."""
        attempts = self._attempts.get(username, 0) + 1
        self._attempts[username] = attempts

        if attempts >= self.MAX_ATTEMPTS:
            self._lockouts[username] = time.time()

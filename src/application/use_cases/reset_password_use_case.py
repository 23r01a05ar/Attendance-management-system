"""ResetPasswordUseCase implementation."""

import bcrypt
from src.core.exceptions import AuthenticationError
from src.domain.interfaces.i_auth_repository import IAuthRepository


class ResetPasswordUseCase:
    """Use case for resetting an admin's password offline via security question."""

    def __init__(self, auth_repo: IAuthRepository):
        """Initializes the use case.

        Args:
            auth_repo: The authentication repository.
        """
        self.auth_repo = auth_repo

    def get_security_question(self, username: str) -> str:
        """Retrieves the security question for a user.

        Args:
            username: The admin username.

        Returns:
            The security question.

        Raises:
            AuthenticationError: If the user is not found or has no security question.
        """
        admin = self.auth_repo.get_admin_user(username)
        if not admin or not admin.security_question:
            raise AuthenticationError(f"User '{username}' not found or lacks a security question.")
        return admin.security_question

    def execute(self, username: str, security_answer: str, new_password: str) -> None:
        """Verifies the security answer and resets the password.

        Args:
            username: The admin username.
            security_answer: The plaintext offline reset answer.
            new_password: The new plaintext password.

        Raises:
            AuthenticationError: If verification fails.
            ValidationError: If password format is invalid.
        """
        admin = self.auth_repo.get_admin_user(username)
        if not admin or not admin.security_answer_hash:
            raise AuthenticationError("Invalid username or missing security answer.")

        # Verify answer
        answer_bytes = security_answer.strip().lower().encode('utf-8')
        hash_bytes = admin.security_answer_hash.encode('utf-8')
        if not bcrypt.checkpw(answer_bytes, hash_bytes):
            raise AuthenticationError("Incorrect security answer.")

        # Hash new password
        password_bytes = new_password.encode('utf-8')
        hashed_bytes = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
        admin.password_hash = hashed_bytes.decode('utf-8')

        self.auth_repo.update_password(admin)

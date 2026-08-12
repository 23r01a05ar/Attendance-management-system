"""SetupAdminUseCase implementation."""

import bcrypt
from src.core.exceptions import AuthenticationError
from src.domain.entities.admin_user import AdminUser
from src.domain.interfaces.i_auth_repository import IAuthRepository


class SetupAdminUseCase:
    """Use case for seeding the first admin account."""

    def __init__(self, auth_repo: IAuthRepository):
        """Initializes the use case.

        Args:
            auth_repo: The authentication repository.
        """
        self.auth_repo = auth_repo

    def execute(self, username: str, password: str, security_question: str, security_answer: str) -> None:
        """Creates the initial admin user.

        Args:
            username: The admin username.
            password: The plaintext password.
            security_question: The offline reset question.
            security_answer: The plaintext offline reset answer.

        Raises:
            AuthenticationError: If an admin already exists.
        """
        if self.auth_repo.has_any_admin():
            raise AuthenticationError("An admin account already exists. Setup can only be run once.")

        password_bytes = password.encode('utf-8')
        hashed_bytes = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
        password_hash = hashed_bytes.decode('utf-8')
        
        answer_bytes = security_answer.strip().lower().encode('utf-8')
        hashed_ans_bytes = bcrypt.hashpw(answer_bytes, bcrypt.gensalt())
        answer_hash = hashed_ans_bytes.decode('utf-8')

        admin = AdminUser(
            username=username, 
            password_hash=password_hash,
            security_question=security_question.strip(),
            security_answer_hash=answer_hash
        )
        self.auth_repo.create_admin_user(admin)

"""Unit tests for AuthenticateAdminUseCase."""

import time
import pytest
import bcrypt
from unittest.mock import Mock

from src.core.exceptions import AuthenticationError
from src.domain.entities.admin_user import AdminUser
from src.domain.interfaces.i_auth_repository import IAuthRepository
from src.application.use_cases.authenticate_admin_use_case import AuthenticateAdminUseCase


@pytest.fixture
def mock_auth_repo():
    """Mock repository with a predefined admin user."""
    repo = Mock(spec=IAuthRepository)
    # The password is 'secret123'
    hashed_pw = bcrypt.hashpw(b"secret123", bcrypt.gensalt()).decode("utf-8")
    
    def get_admin_user(username: str):
        if username == "admin":
            return AdminUser(username="admin", password_hash=hashed_pw)
        return None

    repo.get_admin_user.side_effect = get_admin_user
    return repo


@pytest.fixture
def auth_use_case(mock_auth_repo):
    """Fixture for AuthenticateAdminUseCase."""
    # Reset class-level state for isolation between tests
    AuthenticateAdminUseCase._attempts.clear()
    AuthenticateAdminUseCase._lockouts.clear()
    return AuthenticateAdminUseCase(mock_auth_repo)


def test_authenticate_success(auth_use_case):
    """Test successful authentication."""
    result = auth_use_case.execute("admin", "secret123")
    assert result is True


def test_authenticate_wrong_password(auth_use_case):
    """Test authentication fails with wrong password."""
    with pytest.raises(AuthenticationError, match="Invalid username or password."):
        auth_use_case.execute("admin", "wrongpassword")


def test_authenticate_unknown_user(auth_use_case):
    """Test authentication fails with unknown user."""
    with pytest.raises(AuthenticationError, match="Invalid username or password."):
        auth_use_case.execute("unknown", "secret123")


def test_lockout_trigger(auth_use_case):
    """Test that account locks out after 3 failed attempts."""
    for _ in range(3):
        with pytest.raises(AuthenticationError, match="Invalid username or password."):
            auth_use_case.execute("admin", "wrongpassword")
            
    # The 4th attempt should raise lockout error, even with correct password
    with pytest.raises(AuthenticationError, match="Account locked due to too many failed attempts. Try again later."):
        auth_use_case.execute("admin", "secret123")


def test_lockout_expiry(auth_use_case, monkeypatch):
    """Test that lockout expires after the duration."""
    # Trigger lockout
    for _ in range(3):
        with pytest.raises(AuthenticationError, match="Invalid username or password."):
            auth_use_case.execute("admin", "wrongpassword")

    # Fast-forward time
    original_time = time.time
    
    def mock_time():
        # Fast forward 31 seconds
        return original_time() + 31.0
        
    monkeypatch.setattr(time, "time", mock_time)

    # Now authentication should succeed
    result = auth_use_case.execute("admin", "secret123")
    assert result is True

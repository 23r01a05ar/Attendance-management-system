"""Unit tests for SetupAdminUseCase."""

import pytest
from unittest.mock import Mock

from src.core.exceptions import AuthenticationError
from src.domain.interfaces.i_auth_repository import IAuthRepository
from src.application.use_cases.setup_admin_use_case import SetupAdminUseCase


@pytest.fixture
def mock_auth_repo():
    """Mock repository."""
    repo = Mock(spec=IAuthRepository)
    repo.has_any_admin.return_value = False
    return repo


@pytest.fixture
def setup_use_case(mock_auth_repo):
    """Fixture for SetupAdminUseCase."""
    return SetupAdminUseCase(mock_auth_repo)


def test_setup_admin_success(setup_use_case, mock_auth_repo):
    """Test successful setup of first admin."""
    setup_use_case.execute("admin", "newpassword", "First pet?", "Fluffy")
    
    mock_auth_repo.create_admin_user.assert_called_once()
    created_admin = mock_auth_repo.create_admin_user.call_args[0][0]
    
    assert created_admin.username == "admin"
    assert created_admin.password_hash != "newpassword"
    assert len(created_admin.password_hash) > 20  # bcrypted
    assert created_admin.security_question == "First pet?"
    assert created_admin.security_answer_hash != "fluffy"


def test_setup_admin_already_exists(setup_use_case, mock_auth_repo):
    """Test setup fails when an admin already exists."""
    mock_auth_repo.has_any_admin.return_value = True
    
    with pytest.raises(AuthenticationError, match="An admin account already exists. Setup can only be run once."):
        setup_use_case.execute("admin", "newpassword", "Q", "A")

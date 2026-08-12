import pytest
from unittest.mock import Mock
from src.presentation.viewmodels.setup_admin_viewmodel import SetupAdminViewModel
from src.core.exceptions import ValidationError, AuthenticationError

@pytest.fixture
def mock_setup_use_case():
    return Mock()

@pytest.fixture
def viewmodel(mock_setup_use_case):
    return SetupAdminViewModel(mock_setup_use_case)

def test_setup_admin_success(viewmodel, mock_setup_use_case, qtbot):
    with qtbot.waitSignal(viewmodel.setup_success, timeout=1000):
        viewmodel.setup_admin("admin", "ValidP@ss1", "ValidP@ss1", "Q", "A")
    
    mock_setup_use_case.execute.assert_called_once_with("admin", "ValidP@ss1", "Q", "A")

def test_setup_admin_missing_username(viewmodel, mock_setup_use_case, qtbot):
    with qtbot.waitSignal(viewmodel.setup_failed, timeout=1000) as blocker:
        viewmodel.setup_admin("", "ValidP@ss1", "ValidP@ss1", "Q", "A")
    
    assert blocker.args[0] == "Username is required."
    mock_setup_use_case.execute.assert_not_called()

def test_setup_admin_missing_password(viewmodel, mock_setup_use_case, qtbot):
    with qtbot.waitSignal(viewmodel.setup_failed, timeout=1000) as blocker:
        viewmodel.setup_admin("admin", "", "", "Q", "A")
    
    assert blocker.args[0] == "Password is required."
    mock_setup_use_case.execute.assert_not_called()

def test_setup_admin_password_mismatch(viewmodel, mock_setup_use_case, qtbot):
    with qtbot.waitSignal(viewmodel.setup_failed, timeout=1000) as blocker:
        viewmodel.setup_admin("admin", "ValidP@ss1", "ValidP@ss2", "Q", "A")
    
    assert blocker.args[0] == "Passwords do not match."
    mock_setup_use_case.execute.assert_not_called()

def test_setup_admin_password_too_short(viewmodel, mock_setup_use_case, qtbot):
    with qtbot.waitSignal(viewmodel.setup_failed, timeout=1000) as blocker:
        viewmodel.setup_admin("admin", "short", "short", "Q", "A")
    
    assert blocker.args[0] == "Password must be at least 8 chars with 1 uppercase, 1 lowercase, 1 number, and 1 special char."
    mock_setup_use_case.execute.assert_not_called()

def test_setup_admin_use_case_error(viewmodel, mock_setup_use_case, qtbot):
    mock_setup_use_case.execute.side_effect = AuthenticationError("Admin already exists.")
    
    with qtbot.waitSignal(viewmodel.setup_failed, timeout=1000) as blocker:
        viewmodel.setup_admin("admin", "ValidP@ss1", "ValidP@ss1", "Q", "A")
        
    assert blocker.args[0] == "Admin already exists."
    mock_setup_use_case.execute.assert_called_once_with("admin", "ValidP@ss1", "Q", "A")

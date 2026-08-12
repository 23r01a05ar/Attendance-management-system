"""Unit tests for backup and restore use cases."""

import pytest
from unittest.mock import Mock

from src.core.exceptions import ValidationError, DatabaseError
from src.domain.interfaces.i_backup_service import IBackupService
from src.application.use_cases.backup.backup_database_use_case import BackupDatabaseUseCase
from src.application.use_cases.backup.restore_database_use_case import RestoreDatabaseUseCase


@pytest.fixture
def mock_backup_service():
    return Mock(spec=IBackupService)


def test_backup_database_success(mock_backup_service):
    """Test successful database backup."""
    mock_backup_service.create_backup.return_value = "/fake/dir/backup_20231027_120000.db"
    
    use_case = BackupDatabaseUseCase(mock_backup_service)
    result = use_case.execute("/fake/dir")
    
    assert result == "/fake/dir/backup_20231027_120000.db"
    mock_backup_service.create_backup.assert_called_once()
    args = mock_backup_service.create_backup.call_args[0]
    assert args[0] == "/fake/dir"
    assert isinstance(args[1], str)  # timestamp


def test_backup_database_empty_folder(mock_backup_service):
    """Test backup fails if target folder is empty."""
    use_case = BackupDatabaseUseCase(mock_backup_service)
    
    with pytest.raises(ValidationError, match="Target folder cannot be empty"):
        use_case.execute("")


def test_restore_database_success(mock_backup_service, tmp_path):
    """Test successful database restore with safety net."""
    backup_file = tmp_path / "backup.db"
    backup_file.touch()  # Create dummy file so os.path.exists passes
    
    mock_backup_service.verify_backup.return_value = True
    
    use_case = RestoreDatabaseUseCase(mock_backup_service)
    use_case.execute(str(backup_file))
    
    mock_backup_service.verify_backup.assert_called_once_with(str(backup_file))
    mock_backup_service.create_backup.assert_called_once()
    mock_backup_service.restore_backup.assert_called_once_with(str(backup_file))


def test_restore_database_invalid_file(mock_backup_service, tmp_path):
    """Test restore fails if verification fails."""
    backup_file = tmp_path / "backup.db"
    backup_file.touch()
    
    mock_backup_service.verify_backup.return_value = False
    
    use_case = RestoreDatabaseUseCase(mock_backup_service)
    with pytest.raises(ValidationError, match="Invalid or corrupt backup file"):
        use_case.execute(str(backup_file))
        
    mock_backup_service.restore_backup.assert_not_called()


def test_restore_database_missing_file(mock_backup_service):
    """Test restore fails if file doesn't exist."""
    use_case = RestoreDatabaseUseCase(mock_backup_service)
    
    with pytest.raises(ValidationError, match="Backup file not found"):
        use_case.execute("/non/existent/path.db")


def test_restore_database_safetynet_failure(mock_backup_service, tmp_path):
    """Test restore aborts if safety net backup fails."""
    backup_file = tmp_path / "backup.db"
    backup_file.touch()
    
    mock_backup_service.verify_backup.return_value = True
    mock_backup_service.create_backup.side_effect = DatabaseError("Disk full")
    
    use_case = RestoreDatabaseUseCase(mock_backup_service)
    
    with pytest.raises(DatabaseError, match="Aborting restore: Failed to create safety net backup"):
        use_case.execute(str(backup_file))
        
    mock_backup_service.restore_backup.assert_not_called()

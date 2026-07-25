"""Unit test for logger configuration."""

import os
from src.core.logger_config import setup_logger
from src.core.constants import LOG_FILE_PATH


def test_logger_writes_to_file() -> None:
    """Verifies that the logger successfully writes messages to the log file."""
    # Ensure logs file path is clean for test (or we can just append and verify)
    if os.path.exists(LOG_FILE_PATH):
        try:
            os.remove(LOG_FILE_PATH)
        except OSError:
            pass

    logger = setup_logger("test_logger")
    test_message = "Test log message for verifying setup_logger"
    logger.info(test_message)

    # Check if the file exists
    assert os.path.exists(LOG_FILE_PATH), "Log file was not created"

    # Check if the message is in the file
    with open(LOG_FILE_PATH, "r", encoding="utf-8") as f:
        content = f.read()
        assert test_message in content, "Log message not found in file"

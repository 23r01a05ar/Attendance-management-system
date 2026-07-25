"""Logging configuration module."""

import logging
import os
from logging.handlers import RotatingFileHandler
from src.core.constants import LOG_FILE_PATH


def setup_logger(name: str = "attendance_app") -> logging.Logger:
    """Sets up a logger with a rotating file handler.

    Args:
        name: The name of the logger to configure.

    Returns:
        A configured logging.Logger instance.
    """
    logger = logging.getLogger(name)

    # Avoid duplicate handlers if setup_logger is called multiple times
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    # Ensure log directory exists
    log_dir = os.path.dirname(LOG_FILE_PATH)
    if log_dir:
        os.makedirs(log_dir, exist_ok=True)

    # Create rotating file handler (5 MB max, keeping 5 backups)
    file_handler = RotatingFileHandler(
        LOG_FILE_PATH, maxBytes=5 * 1024 * 1024, backupCount=5, encoding="utf-8"
    )

    # Standard format: timestamp - logger name - level - file:line - message
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s"
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # Ensure logger does not propagate to root logger if not desired
    logger.propagate = False

    return logger

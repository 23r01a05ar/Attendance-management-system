"""Application constants module."""

# Leave configurations
MAX_CL_PER_YEAR: int = 12

# Security / Authentication configurations
MAX_FAILED_LOGIN_ATTEMPTS: int = 3
LOGIN_LOCKOUT_DURATION_SECONDS: int = 30

import os

def get_app_data_dir() -> str:
    """Returns the path to the application data directory in the user's profile."""
    base_dir = os.environ.get("LOCALAPPDATA", os.path.expanduser("~"))
    app_dir = os.path.join(base_dir, "AttendanceApp")
    os.makedirs(app_dir, exist_ok=True)
    return app_dir

APP_DATA_DIR = get_app_data_dir()

# File system paths
DEFAULT_DB_PATH: str = os.path.join(APP_DATA_DIR, "attendance.db")
LOG_FILE_PATH: str = os.path.join(APP_DATA_DIR, "app.log")

"""Application constants module."""

# Leave configurations
MAX_CL_PER_YEAR: int = 12

# Security / Authentication configurations
MAX_FAILED_LOGIN_ATTEMPTS: int = 3
LOGIN_LOCKOUT_DURATION_SECONDS: int = 30

# File system paths
DEFAULT_DB_PATH: str = "data/attendance.db"
LOG_FILE_PATH: str = "logs/app.log"

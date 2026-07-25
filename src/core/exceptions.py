"""Custom exception classes for the attendance application."""

class AttendanceAppException(Exception):
    """Base exception for all application-specific errors."""
    pass


class DatabaseError(AttendanceAppException):
    """Raised when a database operation fails."""
    pass


class ValidationError(AttendanceAppException):
    """Raised when business logic or input validation fails."""
    pass


class AuthenticationError(AttendanceAppException):
    """Raised when login or authorization fails."""
    pass


class NotFoundError(AttendanceAppException):
    """Raised when a requested resource is not found."""
    pass

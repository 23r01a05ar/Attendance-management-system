"""Custom exception classes for the attendance application."""

class AttendanceAppException(Exception):
    """Base exception for all application-specific errors."""


class DatabaseError(AttendanceAppException):
    """Raised when a database operation fails."""


class ValidationError(AttendanceAppException):
    """Raised when business logic or input validation fails."""


class AuthenticationError(AttendanceAppException):
    """Raised when login or authorization fails."""


class NotFoundError(AttendanceAppException):
    """Raised when a requested resource is not found."""

"""Helper for resolving paths to bundled resources."""

import os
import sys

def get_resource_path(relative_path: str) -> str:
    """Gets the absolute path to a resource, works for dev and for PyInstaller.
    
    Args:
        relative_path: The relative path to the resource (e.g. "src/infrastructure/database/schema.sql").
        
    Returns:
        The absolute path to the resource.
    """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        # Fallback to the current working directory or absolute project root in development
        base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

    return os.path.join(base_path, relative_path)

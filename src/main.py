"""Application Entry Point."""

import sys
import os

# Add the project root to sys.path so we can run directly via python src/main.py if desired
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon
from src.composition_root import build_app
from src.core.logger_config import setup_logger
from src.presentation.styles import GLOBAL_STYLES


def main():
    """Main application loop."""

    print("1. main() started")

    # Setup application logging
    logger = setup_logger()
    print("2. Logger initialized")
    logger.info("Starting Attendance Management System...")

    # Initialize PyQt application
    app = QApplication(sys.argv)
    print("3. QApplication created")

    app.setStyle("Fusion")
    app.setStyleSheet(GLOBAL_STYLES)
    
    icon_path = os.path.join(os.path.dirname(__file__), "..", "app_icon.ico")
    if os.path.exists(icon_path):
        app.setWindowIcon(QIcon(icon_path))
        
    print("4. Global stylesheet applied")

    try:
        print("5. Calling build_app()")
        main_window = build_app()
        print("6. build_app() completed")

        print("7. Showing main window")
        main_window.show()

        print("8. Starting event loop")
        sys.exit(app.exec_())

    except Exception as e:
        print("\n===== STARTUP ERROR =====")
        print(type(e).__name__)
        print(e)
        print("=========================\n")

        logger.error(
            f"Fatal error starting application: {e}",
            exc_info=True
        )

        raise


if __name__ == "__main__":
    main()
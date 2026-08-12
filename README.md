# Attendance Management System

A robust, offline-first Desktop Application for managing employees, daily attendance, leaves, and generating highly detailed reports. Built with Python, PyQt5, and SQLite, adhering to Clean Architecture and MVVM design patterns.

## 🌟 Overview
This system is designed to provide a comprehensive offline solution for employee attendance tracking. It offers dedicated modes for administrators and employees, extensive reporting capabilities, and secure data management, all packaged in a modern, unified UI built with Google Stitch design principles.

## ✨ Key Features

- **Employee Mode**: Dedicated kiosk interface allowing employees to securely mark their own daily attendance or Temporary Duty (TD) without accessing administrative controls.
- **Admin Mode**: Full administrative dashboard with real-time metrics, system logs, and comprehensive access to all modules.
- **Employee Management**: Add, edit, and safely archive (soft-delete) employee records. Includes search and filtering by department.
- **Attendance Management**: Log daily attendance natively (Present, Absent, Half Day).
- **Leave Management**: Granular control over leaves including CL, LOP, and others with conflict resolution and calendar tracking.
- **Dashboard**: Real-time overview of active employees, today's attendance metrics, and recent system activity logs.
- **Reports Generation**: Generate highly customizable PDF reports:
  - **Monthly Calendar**: A grid-based calendar view of attendance across a specific month for selected employees or departments.
  - **Annual Calendar**: A comprehensive year-long visual grid for selected employees or departments.
  - **Individual Report**: Detailed breakdown of a specific employee's attendance metrics and leave history.
- **Backup & Restore**: Generate timestamped SQLite database backups and safely restore them directly from the UI with pre-flight integrity verification.
- **Password Reset**: Secure, offline security question-based password recovery for the administrative account.
- **Offline Operation**: 100% offline functionality. No internet connection is required, ensuring complete data privacy and availability.

### 📌 Understanding TD (Temporary Duty)
The system tracks **TD (Temporary Duty)** as a distinct status:
- **Definition**: Indicates the employee is away on official/business Temporary Duty.
- **Calculation**: TD is treated exactly as **Present** for all attendance calculations and percentages.
- **Visuals**: Displayed uniformly across the application in a distinct **Dark Green** color to visually separate it from normal presence or leave.

## 🏗 Architecture & Technology Stack

- **Language**: Python 3.9+
- **GUI Framework**: PyQt5
- **Database**: SQLite3
- **PDF Generation**: ReportLab
- **Design Pattern**: **Clean Architecture + MVVM**
  - **Domain Layer**: Core business entities and Repository Interfaces.
  - **Application Layer**: Use Cases orchestrating business rules (e.g., `GetDashboardStatsUseCase`).
  - **Infrastructure Layer**: Concrete implementations of Repositories (SQLite) and Services (PDF Generator).
  - **Presentation Layer**: PyQt5 Views and ViewModels handling UI and state.

## 📂 Project Structure

```text
├── docs/                   # Documentation and user guides
├── src/                    # Source code
│   ├── core/               # Exceptions, constants, and shared utilities
│   ├── domain/             # Entities and repository interfaces
│   ├── application/        # Use cases representing business logic
│   ├── infrastructure/     # Database setup, SQLite repositories, and PDF generation
│   ├── presentation/       # PyQt5 Views, ViewModels, and UI components
│   └── main.py             # Application entry point
├── tests/                  # Pytest unit and integration tests
├── .gitignore              # Git ignore rules
├── requirements.txt        # Python dependencies
└── build_exe.py            # Automated PyInstaller build script
```

## 🚀 Installation & Running from Source

### Prerequisites
- Python 3.9+
- Virtual environment (recommended)

### Setup
1. Clone the repository.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows: venv\Scripts\activate
   # On macOS/Linux: source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   python src/main.py
   ```
*Note: On first launch, you will be prompted to create the initial Admin account.*

## 🧪 Testing

To run the full test suite using `pytest`:
```bash
python -m pytest tests/
```
The test suite covers Use Cases, Repositories, ViewModels, and domain logic to ensure robust stability.

## 📦 Executable (EXE) Usage & Build Instructions

The application can be compiled into a standalone Windows executable.

### Building the EXE
Instead of manual PyInstaller commands, use the provided build script for safe packaging:
```bash
python build_exe.py
```
*Important Deployment Notes (`--onedir`):* 
The build script intentionally uses PyInstaller's `--onedir` mode rather than `--onefile`. This ensures that the embedded SQLite database (`attendance.db`) persists correctly across application restarts and is not overwritten or lost in a temporary extraction folder.

### Running the EXE
1. Navigate to `dist/AttendanceManager/`.
2. Run `AttendanceManager.exe`.
3. Do **not** move the EXE outside of its generated directory, as it relies on adjacent bundled data files and folders.

## 📚 Documentation
- [User Guide](docs/USER_GUIDE.md)
- [Installation Guide](docs/INSTALLATION_GUIDE.md)
- [Release Notes](docs/RELEASE_NOTES.md)

## 📄 License
This project is open-source and available for educational and portfolio purposes.

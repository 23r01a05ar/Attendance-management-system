# Project Logbook

## How to use this file (AI: read this first, every session)
This is the ONLY file you need to read to resume work. Do not re-scan entire repo.

## Current Status
- Last completed step: Final Phase 5 & 6 (Testing, Documentation, Release)
- Next step to do: Maintenance (Project is Complete)

## Architecture Snapshot
- Layers implemented so far: Domain, Core, Infrastructure, Application (Use Cases)
- Folder structure: matches docs/05_FOLDER_STRUCTURE.md — no deviations

## Log Entries (newest on top)

### [Final Phase 5 & 6] — 2026-07-26
- What was built: Final release readiness. Added missing use case tests, README, PyInstaller build.
- Key decisions:
  - Mocked Repositories to isolate Use Case testing for `GetDashboardStatsUseCase`, `VerifyBackupUseCase`, and `GetAttendanceHistoryUseCase`.
  - Added a comprehensive `README.md` with installation, usage, features, and build instructions.
  - Executed PyInstaller to package the application with embedded SQLite schema.
- Tests run:
  - `pytest tests/` - 65/65 passed.
  - Use case coverage significantly increased for new logic.
- Issues/blockers: None.
- Files touched:
  - `tests/application/test_final_phase_use_cases.py` (New)
  - `README.md` (New)

### [Final Phase 4] — 2026-07-26
- What was built: Database optimizations, schema updates, code refactoring.
- Key decisions:
  - Added an index on `timestamp` in `schema.sql` for the `audit_log` table to optimize recent logs query.
  - Added `count_active()` to `IEmployeeRepository` and implemented it in `SqliteEmployeeRepository` to optimize dashboard count queries (replaced in-memory Python `len()` on full lists).
  - Optimized `GetAttendanceHistoryUseCase` to only fetch a single employee by ID if the `employee_id` filter is supplied, rather than fetching all employees into an in-memory map.
  - Verified that soft-delete (`is_active`) logic correctly respects inactive employees in reports vs. active employee displays.
- Tests run:
  - Added unit test for `count_active()`.
  - Full repo test suite (62 items) — all passed. No functional regressions.
- Issues/blockers: None.
- Files touched:
  - `src/infrastructure/database/schema.sql`
  - `src/domain/interfaces/i_employee_repository.py`
  - `src/infrastructure/repositories/sqlite_employee_repository.py`
  - `src/application/use_cases/get_dashboard_stats_use_case.py`
  - `src/application/use_cases/attendance/get_attendance_history_use_case.py`
  - `tests/infrastructure/test_repositories.py`

### [Final Phase 3] — 2026-07-26
- What was built: Comprehensive UI/UX Polish with a global stylesheet.
- Key decisions:
  - Created `GLOBAL_STYLES` in `styles.py` to standardize colors, fonts, buttons, tables, and dialogs.
  - Used a professional Slate/Blue color palette inspired by modern enterprise UI.
  - Replaced ad-hoc `setStyleSheet()` calls with object properties like `cssClass="primary"` across all views.
  - Improved `QTableView` and `QTabWidget` styles for better selection visibility and consistency.
  - Removed duplicate inline styling in `main_window.py`, `login_view.py`, `setup_admin_view.py`, `dashboard_view.py`, `employee_master_view.py`, `attendance_entry_view.py`, `reports_view.py`, and `backup_restore_view.py`.
- Tests run:
  - Full repo test suite (62 items) — all passed. No functional regressions.
- Issues/blockers: None.
- Files touched:
  - `src/presentation/styles.py` (New)
  - `src/main.py`
  - All View files in `src/presentation/views/` and `main_window.py`.

### [Final Phase 2] — 2026-07-26
- What was built: Home Dashboard, Attendance History tab, Reusable Reports Engine, Backup Verification Dialog.
- Key decisions:
  - Added `GetDashboardStatsUseCase` to fetch live data (today's attendance, total employees, leaves) for the Dashboard.
  - Set the Home Dashboard as the default landing page.
  - Built `GetAttendanceHistoryUseCase` to merge attendance and leaves dynamically, enabling advanced filtering by Date, Department, Employee, and Status.
  - Refactored `GenerateReportUseCase`, `IReportGenerator`, and `PdfReportGenerator` into a generic reporting engine supporting Employee, Department, Daily, Monthly, and Leave report types.
  - Replaced the standalone form in `AttendanceEntryView` with a `QTabWidget` containing both the Record form and the new History table.
  - Integrated `VerifyBackupUseCase` into `BackupRestoreView` using a pre-restore `BackupVerificationDialog` showing integrity status and database counts before allowing overwrite.
- Tests run:
  - Added / updated unit tests for `GetAttendanceHistoryUseCase` and `GenerateReportUseCase`.
  - Updated `test_pdf_report_generator.py` for generic PDF generation.
  - Full repo test suite (62 items) — all passed.
- Issues/blockers: None.
- Files touched:
  - Multiple components across `domain`, `infrastructure`, `application`, and `presentation` layers.

### [Final Phase 1] — 2026-07-26
- What was built: Fixed 5 critical bugs in the system.
- Key decisions:
  - **Bug #1:** Modified `SqliteEmployeeRepository.add()` to do an UPSERT for soft-deleted employees to allow re-adding them without IntegrityErrors.
  - **Bug #2 & #3:** Updated `AttendanceEntryView` to separate "Leave Type" from "Remark" and conditionally require "Leave Type" and "Authorized By" when the status is "Leave". Added corresponding backend validations in `ApplyLeaveUseCase`.
  - **Bug #4:** Added a global stylesheet to `main.py` overriding `QTableView::item:selected` to fix the white-on-white text selection issue.
  - **Bug #5:** Fixed keyword arguments `start_date_str` vs `start_date` mismatch in `ReportsViewModel.generate_report`.
- Tests run:
  - Full repo test suite (63 items) — all passed.
- Issues/blockers: None.
- Files touched:
  - `src/infrastructure/repositories/sqlite_employee_repository.py`
  - `src/application/use_cases/attendance/apply_leave_use_case.py`
  - `src/presentation/viewmodels/attendance_entry_viewmodel.py`
  - `src/presentation/views/attendance_entry_view.py`
  - `src/presentation/viewmodels/reports_viewmodel.py`
  - `src/main.py`


### [Phase 7.1] — 2026-07-25
- What was built: Backup and Restore functionality (`IBackupService`, `SqliteBackupService`, `BackupDatabaseUseCase`, `RestoreDatabaseUseCase`).
- Key decisions:
  - Leveraged SQLite's native `.backup()` API in python's `sqlite3` module to perform safe backups even when WAL mode is active, avoiding file locking issues and corruptions.
  - Implemented schema verification by checking for essential tables before allowing a restore.
  - Included a safety net in `RestoreDatabaseUseCase` that creates a pre-restore backup in the same directory as the target backup before replacing the live database.
- Tests run:
  - `tests/application/test_backup_use_cases.py` (Unit tests covering backup, restore validation, safety net failures)
  - `tests/infrastructure/test_sqlite_backup_service.py` (Integration tests executing real `.backup()` commands on temporary databases).
  - Full repo test suite (60 items) — all passed.
- Issues/blockers: None.
- Files touched:
  - `src/domain/interfaces/i_backup_service.py`
  - `src/infrastructure/services/sqlite_backup_service.py`
  - `src/application/use_cases/backup/backup_database_use_case.py`
  - `src/application/use_cases/backup/restore_database_use_case.py`
  - `tests/application/test_backup_use_cases.py`
  - `tests/infrastructure/test_sqlite_backup_service.py`

### [Phase 6.2] — 2026-07-25
- What was built: `PdfReportGenerator` (implements `IReportGenerator`) in the infrastructure layer.
- Key decisions:
  - Added `reportlab` dependency and pinned it in `requirements.txt`.
  - Report output incorporates the required filename convention `{EmployeeID}_{Name}_{StartDate}_{EndDate}.pdf`.
  - Tabular layout includes all summary statistics, attendance counts, percentages, and leave breakdown.
- Tests run:
  - `tests/infrastructure/test_pdf_report_generator.py` (Integration test: generates PDF to temp dir, verifies existence and non-zero size) — passed.
  - Full repo test suite (51 items) — all passed.
- Issues/blockers: None.
- Files touched:
  - `src/infrastructure/reports/pdf_report_generator.py`
  - `tests/infrastructure/test_pdf_report_generator.py`
  - `requirements.txt`

### [Phase 6.1] — 2026-07-25
- What was built: `GenerateReportUseCase` in application layer.
- Key decisions:
  - Ensured the use case does not format the report directly. It calculates `total_days`, `total_present`, `total_absent`, `leave_breakdown`, and `attendance_percentage`, then delegates PDF generation to `IReportGenerator.generate_report()`.
  - Merged leave records dynamically over the `AttendanceRecord` dataset in-memory inside the use case so the report generator receives a unified view of attendance/leave.
- Tests run:
  - `tests/application/test_generate_report_use_case.py` (3 tests: success, invalid date range, employee not found).
  - Full repo suite (50 items) — all passed.
- Issues/blockers: None.
- Files touched:
  - [src/application/use_cases/reports/generate_report_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/application/use_cases/reports/generate_report_use_case.py)
  - [tests/application/test_generate_report_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/tests/application/test_generate_report_use_case.py)

### [Phase 5.2] — 2026-07-25
- What was built: `ApplyLeaveUseCase`, `AuditLog` domain entity, `IAuditRepository`, and `SqliteAuditRepository`.
- Key decisions:
  - Adhered strictly to Clean Architecture by introducing `IAuditRepository` for the audit logging requirement rather than coupling it tightly to the `SqliteAttendanceRepository`.
  - Used `calculate_cl_balance` from the domain service to evaluate the CL limit and automatically transform any overflowing CL request into an LOP before persistence.
- Tests run:
  - `tests/application/test_apply_leave_use_case.py` (4 tests covering standard leave, CL under cap, CL over cap, and validation failures) — passed.
  - Full repo test suite (47 items) — passed.
- Issues/blockers: None.
- Files touched:
  - [src/domain/entities/audit_log.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/entities/audit_log.py)
  - [src/domain/interfaces/i_audit_repository.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/interfaces/i_audit_repository.py)
  - [src/infrastructure/repositories/sqlite_audit_repository.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/infrastructure/repositories/sqlite_audit_repository.py)
  - [src/application/use_cases/attendance/apply_leave_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/application/use_cases/attendance/apply_leave_use_case.py)
  - [tests/application/test_apply_leave_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/tests/application/test_apply_leave_use_case.py)

### [Phase 5.1] — 2026-07-25
- What was built: `MarkAttendanceUseCase`.
- Key decisions:
  - Invokes `AttendanceRecord.validate()` in the application layer to enforce domain invariants (valid status, mandatory authorizer for remarks).
  - Depends on `IAttendanceRepository.save_attendance()` which intrinsically handles upserting on conflicting dates.
- Tests run:
  - `tests/application/test_mark_attendance_use_case.py` (4 tests covering success and validation rules) — passed.
- Issues/blockers: None.
- Files touched:
  - [src/application/use_cases/attendance/mark_attendance_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/application/use_cases/attendance/mark_attendance_use_case.py)
  - [tests/application/test_mark_attendance_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/tests/application/test_mark_attendance_use_case.py)

### [Phase 4.1] — 2026-07-25
- What was built: `AddEmployeeUseCase`, `EditEmployeeUseCase`, `DeleteEmployeeUseCase`, `ListEmployeesUseCase`.
- Key decisions:
  - Explictly invoked `.validate()` on the entity within the application layer use case instead of solely depending on infrastructure layer validation.
- Tests run:
  - `tests/application/test_employee_use_cases.py` (6 tests covering success and validation failures) — passed.
- Issues/blockers: None.
- Files touched:
  - [src/application/use_cases/employee/add_employee_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/application/use_cases/employee/add_employee_use_case.py)
  - [src/application/use_cases/employee/edit_employee_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/application/use_cases/employee/edit_employee_use_case.py)
  - [src/application/use_cases/employee/delete_employee_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/application/use_cases/employee/delete_employee_use_case.py)
  - [src/application/use_cases/employee/list_employees_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/application/use_cases/employee/list_employees_use_case.py)
  - [tests/application/test_employee_use_cases.py](file:///e:/ATTENDANCE%20MANAGEMENT/tests/application/test_employee_use_cases.py)

### [Phase 3.2] — 2026-07-25
- What was built: `SetupAdminUseCase` and `seed_admin.py` root script to initialize the first admin account. Also added `has_any_admin` to `IAuthRepository`.
- Key decisions:
  - Added a fast path check (`SELECT 1 FROM admin_users LIMIT 1`) in SQLite repository to prevent duplicate setup.
  - Script relies on Python `getpass` to securely prompt for the initial password.
- Tests run:
  - `tests/application/test_setup_admin_use_case.py` (2 tests: success, already exists) — passed.
- Issues/blockers: None.
- Files touched:
  - [src/domain/interfaces/i_auth_repository.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/interfaces/i_auth_repository.py)
  - [src/infrastructure/repositories/sqlite_auth_repository.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/infrastructure/repositories/sqlite_auth_repository.py)
  - [src/application/use_cases/setup_admin_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/application/use_cases/setup_admin_use_case.py)
  - [tests/application/test_setup_admin_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/tests/application/test_setup_admin_use_case.py)
  - [seed_admin.py](file:///e:/ATTENDANCE%20MANAGEMENT/seed_admin.py)

### [Phase 3.1] — 2026-07-25
- What was built: `AuthenticateAdminUseCase` with bcrypt password verification and in-memory 3-attempt 30s lockout. Also applied list-comprehension simplification to repositories.
- Key decisions:
  - Stored lockouts and attempts as class-level dictionaries in the use case.
  - Mocked `IAuthRepository` and time for unit tests.
- Tests run:
  - `tests/application/test_authenticate_admin_use_case.py` (5 tests covering success, wrong password, unknown user, lockout trigger, lockout expiry) — passed.
- Issues/blockers: None.
- Files touched:
  - [src/application/use_cases/authenticate_admin_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/application/use_cases/authenticate_admin_use_case.py)
  - [tests/application/test_authenticate_admin_use_case.py](file:///e:/ATTENDANCE%20MANAGEMENT/tests/application/test_authenticate_admin_use_case.py)
  - Repositories updated with list comprehensions.

### [Phase 2.3] — 2026-07-25
- What was built: `SqliteEmployeeRepository`, `SqliteAttendanceRepository`, and `SqliteAuthRepository` implementing the domain interfaces.
- Key decisions:
  - All queries parameterized strictly.
  - Used `INSERT ... ON CONFLICT` for attendance/leave upserts to manage constraint uniqueness efficiently.
  - Soft delete implemented in employee repository by toggling the `is_active` integer column (0/1).
  - Foreign Key constraint checks verified with SQLite pragmas correctly.
- Tests run:
  - `tests/infrastructure/test_repositories.py` (Integration tests for CRUD, upserts, FK violations, unique constraints) — passed.
- Issues/blockers: None.
- Files touched:
  - [src/infrastructure/repositories/sqlite_employee_repository.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/infrastructure/repositories/sqlite_employee_repository.py)
  - [src/infrastructure/repositories/sqlite_attendance_repository.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/infrastructure/repositories/sqlite_attendance_repository.py)
  - [src/infrastructure/repositories/sqlite_auth_repository.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/infrastructure/repositories/sqlite_auth_repository.py)
  - [tests/infrastructure/test_repositories.py](file:///e:/ATTENDANCE%20MANAGEMENT/tests/infrastructure/test_repositories.py)

### [Phase 2.2] — 2026-07-25
- What was built: `DatabaseConnection` connection manager and its integration tests.
- Key decisions:
  - Enabled WAL journal mode and foreign key constraints on every connection via context manager setup.
  - Implemented automatic schema bootstrapping by reading and running `schema.sql` if key tables are missing during initialization.
  - Updated context manager exception handling to catch all exceptions during transaction execution, triggering an explicit rollback to prevent partial writes.
  - Used pytest's `tmp_path` fixture for integration testing to isolate environment testing.
- Tests run:
  - `tests/infrastructure/test_database_connection.py` (3 integration test cases covering initialization/setup, commits, and rollbacks on error) — passed.
- Issues/blockers: None.
- Files touched:
  - [src/infrastructure/database/database_connection.py](file:///e:/ATTENDANCE MANAGEMENT/src/infrastructure/database/database_connection.py)
  - [tests/infrastructure/test_database_connection.py](file:///e:/ATTENDANCE MANAGEMENT/tests/infrastructure/test_database_connection.py)

### [Phase 2.1] — 2026-07-25
- What was built: `src/infrastructure/database/schema.sql` database schema definition.
- Key decisions:
  - Modeled BOOLEAN fields as INTEGER (0/1) for SQLite compatibility.
  - Used composite primary keys on `attendance_records` to enforce the unique constraint (employee_id, date).
  - Used unique constraints on `leave_records` (employee_id, date) to prevent duplicate leaves per day.
  - Added indexes on `date` and `employee_id` columns across attendance and leave tables to optimize query speeds for dashboards and reports.
- Tests run: None (scaffolding schema.sql verified in next step 2.2).
- Issues/blockers: None.
- Files touched:
  - [src/infrastructure/database/schema.sql](file:///e:/ATTENDANCE%20MANAGEMENT/src/infrastructure/database/schema.sql)

### [Phase 1.3] — 2026-07-25
- What was built: `CLCalculator` domain service to compute Casual Leave balances and overflow to LOP.
- Key decisions:
  - Process records chronologically by sorting by `date_str` to accurately determine which leave requests cause the overflow past the 12 CL/year limit.
  - Added a `# ponytail:` comment documenting that the service assumes single-employee and single-year filtered data (upgrade path is batching/grouping).
- Tests run:
  - `tests/domain/test_cl_calculator.py` (6 test cases covering 0, 11, 12, 13, 15 CL and mixed CL/LOP cases) — passed.
- Issues/blockers: None.
- Files touched:
  - [src/domain/services/cl_calculator.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/services/cl_calculator.py)
  - [tests/domain/test_cl_calculator.py](file:///e:/ATTENDANCE%20MANAGEMENT/tests/domain/test_cl_calculator.py)

### [Phase 1.2] — 2026-07-25
- What was built: Abstract repository and report generator interfaces (`IEmployeeRepository`, `IAttendanceRepository`, `IAuthRepository`, `IReportGenerator`).
- Key decisions:
  - Put all daily attendance and leave record data methods in a single repository interface (`IAttendanceRepository`) since there is no separate leave repository folder.
  - Used standard `abc.ABC` and `abc.abstractmethod` to define contracts.
  - Excluded any dependencies or details regarding PyQt5, sqlite3, or reportlab to keep the domain interfaces pure.
- Tests run: None (abstract definitions verified via compilation in general test suite).
- Issues/blockers: None.
- Files touched:
  - [src/domain/interfaces/i_employee_repository.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/interfaces/i_employee_repository.py)
  - [src/domain/interfaces/i_attendance_repository.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/interfaces/i_attendance_repository.py)
  - [src/domain/interfaces/i_auth_repository.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/interfaces/i_auth_repository.py)
  - [src/domain/interfaces/i_report_generator.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/interfaces/i_report_generator.py)

### [Phase 1.1] — 2026-07-25
- What was built: Plain domain entities (`Employee`, `AttendanceRecord`, `LeaveRecord`, `AdminUser`) as dataclasses with self-contained `validate()` methods.
- Key decisions:
  - Used `Optional` type hints from the standard library `typing` module to ensure compatibility with the system's Python 3.9 interpreter, avoiding the `|` type union operator.
  - Implemented `.validate()` methods on dataclasses to enforce constraints (non-empty fields, correct date formats, specific status/leave types) raising `ValidationError`.
- Tests run:
  - `tests/domain/test_entities.py` (4 test cases) — passed.
- Issues/blockers: None.
- Files touched:
  - [src/domain/entities/employee.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/entities/employee.py)
  - [src/domain/entities/attendance_record.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/entities/attendance_record.py)
  - [src/domain/entities/leave_record.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/entities/leave_record.py)
  - [src/domain/entities/admin_user.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/domain/entities/admin_user.py)
  - [tests/domain/test_entities.py](file:///e:/ATTENDANCE%20MANAGEMENT/tests/domain/test_entities.py)

### [Phase 0.2] — 2026-07-25
- What was built: Constants, exceptions, logger configuration, and a unit test for logging.
- Key decisions:
  - Setup a standard `setup_logger` that logs to a local file (`logs/app.log`), rotating at 5 MB and keeping 5 backup files.
  - Defined base exception `AttendanceAppException` and specific custom exceptions like `DatabaseError`, `ValidationError`, `AuthenticationError`, `NotFoundError`.
- Tests run:
  - `tests/test_logger.py::test_logger_writes_to_file` — passed.
- Issues/blockers: None.
- Files touched:
  - [src/core/constants.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/core/constants.py)
  - [src/core/exceptions.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/core/exceptions.py)
  - [src/core/logger_config.py](file:///e:/ATTENDANCE%20MANAGEMENT/src/core/logger_config.py)
  - [tests/test_logger.py](file:///e:/ATTENDANCE%20MANAGEMENT/tests/test_logger.py)

### [Phase 0.1] — 2026-07-25
- What was built: Project folder structure, requirements, git repository, and Git ignore configuration.
- Key decisions:
  - Setup local Python virtual environment (`venv`) to run unit tests and manage dependencies.
  - Created `.gitignore` ignoring data files, log files, python caching files, build/dist targets, and virtual environment.
- Tests run: None (scaffolding).
- Issues/blockers: None.
- Files touched:
  - [.gitignore](file:///e:/ATTENDANCE%20MANAGEMENT/.gitignore)
  - [requirements.txt](file:///e:/ATTENDANCE%20MANAGEMENT/requirements.txt)
  - All initial package directories populated with `__init__.py` files.

## Known Deferred Items
- Kiosk mode/biometric check inclusion (pending user/PRD final feedback, currently out of scope for v1).

## Do NOT Repeat
- None.

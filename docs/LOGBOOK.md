# Project Logbook

## How to use this file (AI: read this first, every session)
This is the ONLY file you need to read to resume work. Do not re-scan entire repo.

## Current Status
- Last completed step: Phase 2.2
- Next step to do: Phase 2.3 (see docs/06_PROMPT_PLAN.md)

## Architecture Snapshot
- Layers implemented so far: Domain (entities, interfaces, services), Core (constants, exceptions, logger config), Infrastructure (database schema, database connection)
- Folder structure: matches docs/05_FOLDER_STRUCTURE.md — no deviations

## Log Entries (newest on top)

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

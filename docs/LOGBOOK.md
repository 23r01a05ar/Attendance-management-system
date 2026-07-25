# Project Logbook

## How to use this file (AI: read this first, every session)
This is the ONLY file you need to read to resume work. Do not re-scan entire repo.

## Current Status
- Last completed step: Phase 1.1
- Next step to do: Phase 1.2 (see docs/06_PROMPT_PLAN.md)

## Architecture Snapshot
- Layers implemented so far: Domain (entities), Core (constants, exceptions, logger config)
- Folder structure: matches docs/05_FOLDER_STRUCTURE.md — no deviations

## Log Entries (newest on top)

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

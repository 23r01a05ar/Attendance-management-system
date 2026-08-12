# Prompt Plan — Phased Build Instructions for AI

## How This Works
1. AI picks next unchecked step below.
2. AI runs the step's prompt exactly.
3. AI builds it.
4. AI checks/tests it (unit test if logic, manual checklist if UI).
5. AI ticks the checkbox `[x]` here.
6. AI updates `docs/LOGBOOK.md` (template at bottom of this file) with what was built, files touched, decisions made, test results.
7. **Next session**: AI reads ONLY `docs/LOGBOOK.md` first (not the whole repo) to resume context, then continues from the next unchecked step here.

---

## Phase 0 — Project Skeleton
- [x] **0.1** Prompt: "Create folder structure exactly as defined in `docs/05_FOLDER_STRUCTURE.md`. Add empty `__init__.py` where needed. Create `requirements.txt` with PyQt5, reportlab, pyinstaller, bcrypt, pytest. Initialize git repo, add `.gitignore` (data/, logs/, __pycache__, *.pyc, dist/, build/)."
- [x] **0.2** Prompt: "Create `src/core/constants.py`, `src/core/exceptions.py`, `src/core/logger_config.py` per coding standards doc. Add unit test confirming logger writes to `logs/app.log`."

## Phase 1 — Domain Layer
- [x] **1.1** Prompt: "Create Domain entities: `Employee`, `AttendanceRecord`, `LeaveRecord`, `AdminUser` in `src/domain/entities/` as plain dataclasses, type-hinted, zero external imports. Add unit tests for entity creation/validation."
- [x] **1.2** Prompt: "Create repository interfaces (`ABC`) in `src/domain/interfaces/`: `IEmployeeRepository`, `IAttendanceRepository`, `IAuthRepository`, `IReportGenerator`. Define method signatures only, no implementation."
- [x] **1.3** Prompt: "Create `CLCalculator` in `src/domain/services/cl_calculator.py`. Pure function: input = list of leave records for a year, output = {used, remaining, converted_to_lop: bool, lop_count}. Max CL = `constants.MAX_CL_PER_YEAR` (12). Write exhaustive unit tests: 0 CL, 11 CL, 12 CL, 13 CL (1 LOP), 15 CL (3 LOP)."

## Phase 2 — Infrastructure: Database
- [x] **2.1** Prompt: "Create `src/infrastructure/database/schema.sql` with tables: employees, attendance_records, leave_records, admin_users, audit_log. Include unique constraints (employee_id+date on attendance), foreign keys, indexes on date/employee_id."
- [x] **2.2** Prompt: "Create `DatabaseConnection` class — opens SQLite at `data/attendance.db`, enables WAL mode + foreign_keys=ON, runs schema.sql if tables don't exist, exposes context-manager `get_connection()`. Add integration test using temp file DB."
- [x] **2.3** Prompt: "Implement `SqliteEmployeeRepository`, `SqliteAttendanceRepository`, `SqliteAuthRepository` implementing their Domain interfaces. All queries parameterized (no string concat). Add integration tests for CRUD + unique constraint violations."

## Phase 3 — Application: Auth
- [x] **3.1** Prompt: "Implement `AuthenticateAdminUseCase`: verifies username + bcrypt-checked password against `IAuthRepository`, enforces 3-attempt lockout (30s, in-memory). Add unit tests: correct login, wrong password, lockout trigger, lockout expiry."
- [x] **3.2** Prompt: "Create one-time setup script/use case to seed first admin account (prompt for username/password, hash with bcrypt, insert into DB) — used only if no admin exists yet."

## Phase 4 — Application: Employee Master
- [x] **4.1** Prompt: "Implement `AddEmployeeUseCase`, `EditEmployeeUseCase`, `DeleteEmployeeUseCase` (soft delete), `ListEmployeesUseCase`. Validation: unique ID, non-empty name. Unit tests with mocked repository for each."

## Phase 5 — Application: Attendance + Leave
- [x] **5.1** Prompt: "Implement `MarkAttendanceUseCase`: saves Present/Absent per employee/date, enforces one record per employee per date (upsert)."
- [x] **5.2** Prompt: "Implement `ApplyLeaveUseCase`: applies remark (Leave/TD/CL/Other), requires authorized-by + date, calls `CLCalculator` when remark=CL to determine CL vs LOP, writes audit_log entry. Unit tests covering CL cap boundary via mocked repo."

## Phase 6 — Application: Reports
- [x] **6.1** Prompt: "Implement `GenerateReportUseCase`: aggregates total/present/absent/leave-by-type/attendance% for employee + date range from repository data."
- [x] **6.2** Prompt: "Implement `PdfReportGenerator` (Infrastructure, ReportLab) implementing `IReportGenerator`. Output matches filename convention in Features doc. Integration test: generate PDF to temp path, assert file exists + non-zero size."

## Phase 7 — Application: Backup/Restore
- [x] **7.1** Prompt: "Implement `BackupDatabaseUseCase` (timestamped copy) and `RestoreDatabaseUseCase` (schema-version check, auto-backup-before-restore safety net). Unit + integration tests including corrupt-file rejection."

## Phase 8 — Presentation (MVVM + PyQt5)
- [x] **8.1** Prompt: "Build `LoginView` + `LoginViewModel` per MVVM rules in architecture doc. ViewModel calls `AuthenticateAdminUseCase` via DI, emits `login_success`/`login_failed` signals."
- [x] **8.2** Prompt: "Build `EmployeeMasterView` + `EmployeeMasterViewModel` — table view + add/edit/delete forms, bound via signals."
- [x] **8.3** Prompt: "Build `AttendanceEntryView` + `AttendanceEntryViewModel` — date picker + employee list with Present/Absent dropdown + remark dropdown + authorized-by/date fields."
- [x] **8.4** Prompt: "Build `ReportsView` + `ReportsViewModel` — employee picker + date range + Generate PDF button, opens save-file dialog."
- [x] **8.5** Prompt: "Build `BackupRestoreView` + `BackupRestoreViewModel` — backup button (folder picker), restore button (file picker + confirmation dialog)."
- [x] **8.6** Prompt: "Build `MainWindow` with navigation between views, wire up `composition_root.py` DI container, apply clean/minimal UI styling (consistent spacing, readable fonts, no clutter)."

## Phase 9 — Hardening & Offline Verification
- [x] **9.1** Prompt: "Run repo-wide grep for network imports (`requests`, `socket`, `urllib`, `http.client`) — confirm zero matches outside allow-list. Document result in logbook."
- [x] **9.2** Prompt: "Run full test suite, confirm coverage on domain+application layers. Fix any failing tests."
- [x] **9.3** Prompt: "Manual UI test checklist pass (login, CRUD employee, mark attendance, apply CL past cap → verify auto-LOP, generate PDF, backup, restore, restart app with network adapter disabled)."

## Phase 10 — Packaging
- [x] **10.1** Prompt: "Create/update `AttendanceApp.spec` + `build_scripts/build.bat` for PyInstaller one-file build. Test resulting `.exe` on clean machine/VM with no Python installed and no internet."
- [x] **10.2** Prompt: "Final logbook entry: mark project v1 complete, list any known issues/deferred items (e.g. kiosk mode decision from Features doc)."

## Final Development Phase
- [x] **Final Phase 1 (Bug Fixes)**: Fix deleted employee re-add, mandatory leave validations, selection color bug, and reports parameter mismatch.
- [x] **Final Phase 2: Missing Functionality & New Features (COMPLETE)**
This phase addresses incomplete modules, turning the MVP into a fully featured system.

### Tasks:
1. **Home Dashboard**
   - Design a dashboard as the default landing page.
   - Show live statistics (Today's Present/Absent/Leave, Total Employees).
2. **Attendance History**
   - Add a history tab in the Attendance screen.
   - Implement filters for Date, Department, Employee, and Status.
3. **Reusable Reporting Engine**
   - Refactor the existing one-off PDF generator into a flexible engine.
   - Support Employee, Department, Daily, Monthly, and Leave report types.
4. **Backup Verification**
   - Update the Restore process to display a `BackupVerificationDialog`.
   - Show Backup Date, Integrity Status, and Record Counts before applying the restore.

*Status: COMPLETE - All features integrated seamlessly into the existing architecture.*
- [x] **Final Phase 3: UI / UX Polish (COMPLETE)**: Unified stylesheets, professional dialogs, standardized tables.
- [x] **Final Phase 4: Database & Code Optimization (COMPLETE)**: Optimize queries, check indexes, code cleanups.
- [ ] **Final Phase 5 (Testing)**: Unit test coverage for new use cases and ensure full regression passes.
- [ ] **Final Phase 6 (Documentation & Release)**: Update README, package PyInstaller build for final release.

---

## `docs/LOGBOOK.md` Template (create this file, AI fills after each step)

```markdown
# Project Logbook

## How to use this file (AI: read this first, every session)
This is the ONLY file you need to read to resume work. Do not re-scan entire repo.

## Current Status
- Last completed step: Phase X.Y
- Next step to do: Phase X.Y (see docs/06_PROMPT_PLAN.md)

## Architecture Snapshot
- Layers implemented so far: [Domain / Application / Infrastructure / Presentation — list what exists]
- Folder structure: matches docs/05_FOLDER_STRUCTURE.md — [note any deviations]

## Log Entries (newest on top)

### [Phase X.Y] — <date/session marker>
- What was built: <files created/modified, list paths>
- Key decisions: <e.g. "used bcrypt cost factor 12", "CL year = calendar year">
- Tests run: <unit/integration test names + pass/fail>
- Issues/blockers: <any>
- Files touched:
  - src/...
  - tests/...

### [Phase X.Y] — <prev entry>
...

## Known Deferred Items
- <e.g. kiosk mode inclusion — pending user confirmation>

## Do NOT Repeat
- <mistakes already fixed, so AI doesn't reintroduce them — e.g. "don't put SQL in Domain layer">
```

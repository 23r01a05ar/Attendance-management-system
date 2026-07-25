# Product Requirements Document (PRD)
## Offline Attendance Management System (Windows Desktop)

### 1. Purpose
Standalone Windows desktop app to manage daily employee attendance, leave (CL), and reporting — fully offline, single admin, no network dependency.

### 2. Problem Statement
Small offices need attendance tracking without internet/cloud dependency, without recurring SaaS cost, and without data leaving the machine.

### 3. Goals
- 100% offline operation (no internet calls, no telemetry).
- Single admin, password-protected access.
- Fast daily attendance marking for all employees.
- Auto CL (Casual Leave) tracking, max 12/year, auto-convert excess to Loss of Pay (LOP).
- Per-employee PDF report generation.
- Manual DB backup/restore.
- Packaged as single `.exe` via PyInstaller.

### 4. Non-Goals
- No multi-user roles (no manager/employee login — admin only).
- No cloud sync, no network API, no auto-update over internet.
- No biometric/hardware integration (v1).

### 5. Target User
Office admin / HR person, non-technical, Windows PC, no IT support.

### 6. Success Criteria
- App runs on clean Windows machine with no internet, no Python installed (via `.exe`).
- Admin can mark attendance for N employees in < 2 min/day.
- CL math never goes wrong (12/year hard cap, auto LOP).
- PDF report generation < 3 sec/employee.
- DB backup/restore is a simple file copy, no data loss.
- Zero crashes on empty states (0 employees, 0 attendance records).

### 7. Constraints
- Python + PyQt5 + SQLite + ReportLab + PyInstaller (fixed stack).
- No internet permissions required by app — must work with network adapter disabled.
- Single file DB: `attendance.db`.

### 8. Assumptions
- Single admin account, credentials stored locally (hashed).
- Financial year for CL = calendar year (Jan–Dec) unless changed later.
- One admin machine — no concurrent multi-machine access to same DB.

### 9. Risks
- SQLite file corruption if app killed mid-write → mitigate with transactions + WAL mode.
- Admin forgets password → needs local recovery mechanism (documented, not cloud-based).
- PyInstaller false-positive AV flags → document workaround (code-sign later if needed).

### 10. High-Level Milestones (see Prompt Plan doc for phase breakdown)
1. Architecture + DB layer rebuild (Clean Architecture/MVVM).
2. Auth module.
3. Employee master module.
4. Attendance entry module.
5. CL/LOP engine.
6. PDF reporting module.
7. Backup/restore module.
8. Packaging + polish.

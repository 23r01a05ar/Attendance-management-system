# Feature Specification Document

Scope frozen to v1 zip feature set. No new features added — only rebuilt clean.

## F1. Offline-Only Operation
- No network calls anywhere in codebase (enforce via code review checklist + CI grep for `requests`, `socket`, `urllib` outside allowed local use).
- All assets bundled in `.exe`.

## F2. Admin Authentication
- Single admin account.
- Login screen: username + password.
- Password stored as salted hash (bcrypt/argon2), never plaintext.
- 3 failed attempts → 30 sec lockout (local, in-memory).
- No password recovery over network; local reset via secure recovery flow (documented in security doc).

## F3. Employee Master
- Fields: Employee ID (unique), Name, Designation, Department.
- CRUD: Add / Edit / Delete / List.
- Delete = soft delete (`is_active` flag) — preserves attendance history integrity.
- Validation: ID unique, Name non-empty.

## F4. Daily Attendance Entry
- Screen lists all active employees for selected date.
- Per employee: Present / Absent dropdown.
- Default state: unmarked (must force explicit selection, no silent default to Present).
- Save = one attendance record per employee per date (unique constraint: employee_id + date).
- Edit allowed for past dates (admin-only, logged).

## F5. Remark / Leave Entry
- Dropdown: Leave / Temporary Duty / CL / Other.
- If "Other" → manual text entry required.
- Authorized-by (name, free text) + Date fields mandatory when remark applied.
- Remark attached to specific attendance record (per employee per date).

## F6. CL Auto-Tracking
- Running CL counter per employee per calendar year.
- Max 12 CL/year (configurable constant, not hardcoded magic number).
- On marking remark = "CL":
  - If employee's CL count for year < 12 → count it as CL.
  - If count already = 12 → auto-convert this entry to "Loss of Pay" (LOP), flag it, notify admin in UI.
- CL balance visible per employee (used / remaining).

## F7. PDF Report (Per Employee)
- Inputs: employee + date range (or full year).
- Contents: Total working days in range, Present count, Absent count, Leave count (broken by type: Leave/TD/CL/LOP/Other), Attendance %.
- Generated via ReportLab, saved to user-chosen local path.
- Filename convention: `{EmployeeID}_{Name}_{StartDate}_{EndDate}.pdf`.

## F8. Backup / Restore
- Backup: copy `attendance.db` to admin-chosen folder with timestamp suffix.
- Restore: admin picks a `.db` backup file → app validates schema version before replacing live DB.
- Warn admin before overwrite; auto-backup current DB before restore (safety net).

## F9. Packaging
- PyInstaller one-file `.exe`.
- No installer required for v1 (single exe + db file in same folder).
- App must run without admin/elevated Windows rights.

## Out of Scope (explicitly, for v1)
- Kiosk mode / biometric — present in old zip's `kiosk_screen.py` but not in your listed 10 requirements. Flag to confirm: keep or drop kiosk mode?

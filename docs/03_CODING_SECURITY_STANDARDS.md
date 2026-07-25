# Coding & Security Standards

## 1. Coding Standards

### 1.1 Language/Style
- Python 3.11+, PEP8 strict, `black` formatter, `ruff`/`flake8` linter — zero lint errors before commit.
- Type hints mandatory on all function signatures (`def foo(x: int) -> str:`).
- Docstrings (Google style) on every public class/method.
- No function > 40 lines. No file > 300 lines — split if exceeded.
- No magic numbers/strings — use constants module (e.g. `MAX_CL_PER_YEAR = 12`).

### 1.2 Naming
- Classes: `PascalCase`. Functions/vars: `snake_case`. Constants: `UPPER_SNAKE_CASE`.
- ViewModels suffixed `*ViewModel`, Repositories `*Repository`, Models plain nouns (`Employee`, `AttendanceRecord`).

### 1.3 Error Handling
- No bare `except:`. Always catch specific exceptions.
- All DB operations wrapped in try/except + logged (never silently swallowed).
- User-facing errors = friendly dialog. Technical detail = log file only.

### 1.4 Logging
- Use Python `logging` module, rotating file handler, local file only (`logs/app.log`).
- Log levels: DEBUG (dev only), INFO (actions: login, save, backup), WARNING (validation fails), ERROR (exceptions).
- Never log passwords or password hashes.

### 1.5 Testing
- `pytest` for all business logic (CL calculation, LOP conversion, attendance %, repository CRUD).
- Target: every ViewModel + Repository has unit tests before phase is marked done.
- UI (View layer) tested manually via checklist (PyQt not easily unit-testable) — documented in logbook.

### 1.6 Version Control
- Git required even for local-only project (local repo, no remote needed if truly offline-only environment; remote optional for backup).
- Commit per completed step (see Prompt Plan doc), message format: `[Phase X.Y] short description`.

## 2. Security Standards

### 2.1 Authentication
- Password hashed with `bcrypt` (cost factor 12) or `argon2`. Never MD5/SHA1/plaintext.
- Salt auto-handled by bcrypt/argon2 libraries — no custom salting.
- Session = in-memory only, cleared on app close. No persistent "remember me".

### 2.2 Data at Rest
- `attendance.db` stored in app's local data folder (`%APPDATA%/AttendanceApp/`), not `Program Files` (write permission issues).
- No plaintext credentials anywhere in repo or config files.
- DB file permissions: default OS user-level (single-user machine assumption documented).
- Optional (Phase 8 stretch): SQLCipher encryption of `attendance.db` if admin wants encryption at rest.

### 2.3 Input Validation
- All UI inputs validated before DB write (type, length, required fields).
- SQL: parameterized queries ONLY — never string-concatenated SQL (prevents injection even though local-only, it's still a hard rule).
- Date fields validated as real calendar dates.

### 2.4 No Network Surface
- Zero outbound network calls. Enforced by:
  - No `requests`, `urllib`, `socket`, `http.client` imports anywhere except in a documented allow-list (none expected).
  - CI/lint step (or manual grep) run at end of each phase: `grep -rn "import requests\|import socket\|urllib" src/` must return empty.
- PyInstaller build: verify offline by testing with network adapter disabled.

### 2.5 Backup/Restore Safety
- Backup files are just DB copies — same security rules apply (no cloud upload, ever).
- Restore validates schema version/hash before overwrite to prevent corrupt/malicious DB swap.

### 2.6 Least Privilege
- App must not require Windows admin/elevated rights to run or install.
- No writes outside app's own data folder + user-chosen export folder (for PDFs/backups).

### 2.7 Audit Trail
- Every attendance edit, remark entry, CL override, backup, restore → logged with timestamp + "authorized by" field where applicable.
- Audit log stored in DB (separate table), not just text log — queryable.

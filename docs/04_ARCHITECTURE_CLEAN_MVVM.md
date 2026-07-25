# Architecture Document — Clean Architecture + MVVM

## 1. Why
Old zip = monolith (`db.py` 354 lines mixed with UI screens directly calling SQL). Rebuild separates concerns → testable, maintainable, swappable storage later.

## 2. Layers (Clean Architecture, inner → outer)

```
┌─────────────────────────────────────────┐
│  Presentation (PyQt5 Views + ViewModels) │  ← outermost
├─────────────────────────────────────────┤
│  Application (Use Cases / Services)      │
├─────────────────────────────────────────┤
│  Domain (Entities + Interfaces)          │  ← innermost, no dependencies
├─────────────────────────────────────────┤
│  Infrastructure (SQLite Repos, PDF, FS)  │  ← implements Domain interfaces
└─────────────────────────────────────────┘
```

Dependency Rule: outer layers depend on inner layers, NEVER reverse. Domain layer imports nothing from PyQt5, SQLite, or ReportLab.

## 3. Layer Responsibilities

### 3.1 Domain (core, pure Python, zero external libs)
- Entities: `Employee`, `AttendanceRecord`, `LeaveRecord`, `AdminUser`.
- Repository Interfaces (abstract): `IEmployeeRepository`, `IAttendanceRepository`, `IAuthRepository`.
- Domain services: `CLCalculator` (pure logic: given year's leave records, returns used/remaining/LOP conversion).
- No PyQt5, no sqlite3, no reportlab imports here. Ever.

### 3.2 Application (use cases)
- One class per use case, single `execute()` method:
  - `AddEmployeeUseCase`, `MarkAttendanceUseCase`, `ApplyLeaveUseCase` (invokes `CLCalculator`), `GenerateReportUseCase`, `BackupDatabaseUseCase`, `RestoreDatabaseUseCase`, `AuthenticateAdminUseCase`.
- Use cases depend on Domain interfaces, injected via constructor (dependency injection, no globals).

### 3.3 Infrastructure
- `SqliteEmployeeRepository`, `SqliteAttendanceRepository`, `SqliteAuthRepository` — implement Domain interfaces, contain all raw SQL.
- `PdfReportGenerator` — wraps ReportLab, implements `IReportGenerator`.
- `FileBackupService` — file copy logic.
- `DatabaseConnection` — single SQLite connection/session manager (WAL mode, foreign keys ON).

### 3.4 Presentation (MVVM inside PyQt5)
- **View** (`*_view.py`): pure PyQt5 widgets, zero business logic. Binds to ViewModel signals/slots only.
- **ViewModel** (`*_viewmodel.py`): holds UI state, calls Use Cases, exposes PyQt `pyqtSignal`s for View to bind to. No direct SQL, no direct PyQt widget references.
- **Model**: reuses Domain entities directly (no duplicate UI-only models unless UI needs extra transient state).

Example flow — marking attendance:
```
AttendanceView (dropdown changed)
   → AttendanceViewModel.mark_present(employee_id, date)
      → MarkAttendanceUseCase.execute(employee_id, date, status)
         → IAttendanceRepository.save(record)
            → SqliteAttendanceRepository (actual SQL)
      ← returns Result
   ← ViewModel emits `attendance_saved` signal
View updates row color / status label
```

## 4. Dependency Injection
- Simple manual DI (no framework needed for this scale): a `composition_root.py` (or `di_container.py`) at app startup wires: Infrastructure repos → Use Cases → ViewModels → Views.
- Views never instantiate repositories directly.

## 5. Data Flow Rules
- View → ViewModel: via Qt signals (button click, dropdown change).
- ViewModel → View: via Qt signals (`data_changed`, `error_occurred`), View subscribes in `__init__`.
- ViewModel → Use Case → Repository: plain method calls (sync, since local SQLite is fast; no async needed for v1).
- Errors: Repository raises typed exceptions (`DatabaseError`, `ValidationError`) → Use Case may wrap → ViewModel catches, emits `error_occurred` signal with user-friendly message.

## 6. Testability
- Domain + Application layers: 100% unit-testable with mocked repository interfaces (no real SQLite needed in tests).
- Infrastructure: integration tests against temp SQLite file.
- Presentation: manual test checklist (documented per phase in logbook).

## 7. Key Principle Recap
- Single Responsibility per class.
- Depend on abstractions (interfaces), not concretions.
- No layer skipping (View never calls Repository directly — always through ViewModel → Use Case).

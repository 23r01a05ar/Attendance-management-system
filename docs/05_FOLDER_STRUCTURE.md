# Folder Structure Document

```
attendance_app/
├── src/
│   ├── domain/
│   │   ├── entities/
│   │   │   ├── employee.py
│   │   │   ├── attendance_record.py
│   │   │   ├── leave_record.py
│   │   │   └── admin_user.py
│   │   ├── interfaces/
│   │   │   ├── i_employee_repository.py
│   │   │   ├── i_attendance_repository.py
│   │   │   ├── i_auth_repository.py
│   │   │   └── i_report_generator.py
│   │   └── services/
│   │       └── cl_calculator.py
│   │
│   ├── application/
│   │   └── use_cases/
│   │       ├── auth/
│   │       │   └── authenticate_admin_use_case.py
│   │       ├── employee/
│   │       │   ├── add_employee_use_case.py
│   │       │   ├── edit_employee_use_case.py
│   │       │   ├── delete_employee_use_case.py
│   │       │   └── list_employees_use_case.py
│   │       ├── attendance/
│   │       │   ├── mark_attendance_use_case.py
│   │       │   └── apply_leave_use_case.py
│   │       ├── reports/
│   │       │   └── generate_report_use_case.py
│   │       └── backup/
│   │           ├── backup_database_use_case.py
│   │           └── restore_database_use_case.py
│   │
│   ├── infrastructure/
│   │   ├── database/
│   │   │   ├── database_connection.py
│   │   │   ├── schema.sql
│   │   │   └── migrations/
│   │   ├── repositories/
│   │   │   ├── sqlite_employee_repository.py
│   │   │   ├── sqlite_attendance_repository.py
│   │   │   └── sqlite_auth_repository.py
│   │   ├── reporting/
│   │   │   └── pdf_report_generator.py
│   │   └── backup/
│   │       └── file_backup_service.py
│   │
│   ├── presentation/
│   │   ├── views/
│   │   │   ├── login_view.py
│   │   │   ├── employee_master_view.py
│   │   │   ├── attendance_entry_view.py
│   │   │   ├── reports_view.py
│   │   │   └── backup_restore_view.py
│   │   ├── viewmodels/
│   │   │   ├── login_viewmodel.py
│   │   │   ├── employee_master_viewmodel.py
│   │   │   ├── attendance_entry_viewmodel.py
│   │   │   ├── reports_viewmodel.py
│   │   │   └── backup_restore_viewmodel.py
│   │   └── main_window.py
│   │
│   ├── core/
│   │   ├── constants.py          # MAX_CL_PER_YEAR etc.
│   │   ├── exceptions.py         # DatabaseError, ValidationError
│   │   └── logger_config.py
│   │
│   ├── composition_root.py       # DI wiring
│   └── main.py                   # entry point
│
├── tests/
│   ├── domain/
│   ├── application/
│   ├── infrastructure/
│   └── conftest.py
│
├── docs/
│   ├── 01_PRD.md
│   ├── 02_FEATURES.md
│   ├── 03_CODING_SECURITY_STANDARDS.md
│   ├── 04_ARCHITECTURE_CLEAN_MVVM.md
│   ├── 05_FOLDER_STRUCTURE.md
│   ├── 06_PROMPT_PLAN.md
│   └── LOGBOOK.md                # ← AI updates this after every step
│
├── data/                         # attendance.db lives here at runtime (gitignored)
├── logs/                         # app.log (gitignored)
├── build_scripts/
│   └── build.bat                 # PyInstaller build command
├── requirements.txt
├── AttendanceApp.spec
└── README.md
```

## Rules
- `domain/` never imports from `infrastructure/` or `presentation/`.
- `data/` and `logs/` are gitignored — runtime-generated only.
- `docs/LOGBOOK.md` is the single source of truth for "where did we leave off" — see Prompt Plan doc.

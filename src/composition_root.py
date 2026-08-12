"""Composition Root.

Wires the dependency graph from Infrastructure -> Domain -> Application -> Presentation.
"""

from src.core.constants import DEFAULT_DB_PATH
from src.infrastructure.database.database_connection import DatabaseConnection
from src.infrastructure.repositories.sqlite_employee_repository import SqliteEmployeeRepository
from src.infrastructure.repositories.sqlite_attendance_repository import SqliteAttendanceRepository
from src.infrastructure.repositories.sqlite_auth_repository import SqliteAuthRepository
from src.infrastructure.repositories.sqlite_audit_repository import SqliteAuditRepository
from src.infrastructure.reports.pdf_report_generator import PdfReportGenerator
from src.infrastructure.services.sqlite_backup_service import SqliteBackupService

from src.application.use_cases.authenticate_admin_use_case import AuthenticateAdminUseCase
from src.application.use_cases.setup_admin_use_case import SetupAdminUseCase
from src.application.use_cases.reset_password_use_case import ResetPasswordUseCase
from src.application.use_cases.employee.add_employee_use_case import AddEmployeeUseCase
from src.application.use_cases.employee.edit_employee_use_case import EditEmployeeUseCase
from src.application.use_cases.employee.delete_employee_use_case import DeleteEmployeeUseCase
from src.application.use_cases.employee.list_employees_use_case import ListEmployeesUseCase
from src.application.use_cases.attendance.mark_attendance_use_case import MarkAttendanceUseCase
from src.application.use_cases.attendance.apply_leave_use_case import ApplyLeaveUseCase
from src.application.use_cases.attendance.get_attendance_history_use_case import GetAttendanceHistoryUseCase
from src.application.use_cases.reports.generate_report_use_case import GenerateReportUseCase
from src.application.use_cases.backup.backup_database_use_case import BackupDatabaseUseCase
from src.application.use_cases.backup.restore_database_use_case import RestoreDatabaseUseCase
from src.application.use_cases.backup.verify_backup_use_case import VerifyBackupUseCase
from src.application.use_cases.get_dashboard_stats_use_case import GetDashboardStatsUseCase
from src.application.use_cases.run_startup_tasks_use_case import RunStartupTasksUseCase

from src.presentation.viewmodels.login_viewmodel import LoginViewModel
from src.presentation.viewmodels.setup_admin_viewmodel import SetupAdminViewModel
from src.presentation.viewmodels.reset_password_viewmodel import ResetPasswordViewModel
from src.presentation.viewmodels.employee_master_viewmodel import EmployeeMasterViewModel
from src.presentation.viewmodels.attendance_entry_viewmodel import AttendanceEntryViewModel
from src.presentation.viewmodels.reports_viewmodel import ReportsViewModel
from src.presentation.viewmodels.backup_restore_viewmodel import BackupRestoreViewModel
from src.presentation.viewmodels.dashboard_viewmodel import DashboardViewModel
from src.presentation.viewmodels.employee_mode_viewmodel import EmployeeModeViewModel

from src.presentation.views.login_view import LoginView
from src.presentation.views.setup_admin_view import SetupAdminView
from src.presentation.views.reset_password_view import ResetPasswordView
from src.presentation.views.employee_master_view import EmployeeMasterView
from src.presentation.views.attendance_entry_view import AttendanceEntryView
from src.presentation.views.reports_view import ReportsView
from src.presentation.views.backup_restore_view import BackupRestoreView
from src.presentation.views.dashboard_view import DashboardView
from src.presentation.views.startup_view import StartupView
from src.presentation.views.employee_mode_view import EmployeeModeView
from src.presentation.main_window import MainWindow


def build_app(db_path: str = DEFAULT_DB_PATH) -> MainWindow:
    """Wires the entire application together.
    
    Args:
        db_path: Path to the SQLite database.
        
    Returns:
        The fully wired MainWindow instance.
    """
    # 1. Database Connection
    db_conn = DatabaseConnection(db_path)
    db_conn.initialize_database()
    
    # 1.5 Run Startup Tasks
    startup_tasks_uc = RunStartupTasksUseCase(db_conn)
    startup_tasks_uc.execute()
    
    # 2. Repositories & Services (Infrastructure)
    emp_repo = SqliteEmployeeRepository(db_conn)
    att_repo = SqliteAttendanceRepository(db_conn)
    auth_repo = SqliteAuthRepository(db_conn)
    audit_repo = SqliteAuditRepository(db_conn)
    pdf_gen = PdfReportGenerator()
    backup_service = SqliteBackupService(db_conn)
    
    # 3. Use Cases (Application)
    auth_uc = AuthenticateAdminUseCase(auth_repo)
    setup_admin_uc = SetupAdminUseCase(auth_repo)
    reset_pwd_uc = ResetPasswordUseCase(auth_repo)
    
    add_emp_uc = AddEmployeeUseCase(emp_repo)
    edit_emp_uc = EditEmployeeUseCase(emp_repo)
    del_emp_uc = DeleteEmployeeUseCase(emp_repo)
    list_emp_uc = ListEmployeesUseCase(emp_repo)
    
    mark_att_uc = MarkAttendanceUseCase(att_repo)
    apply_leave_uc = ApplyLeaveUseCase(att_repo, audit_repo)
    history_uc = GetAttendanceHistoryUseCase(att_repo, emp_repo)
    
    gen_rep_uc = GenerateReportUseCase(history_uc, pdf_gen, list_emp_uc)
    
    backup_uc = BackupDatabaseUseCase(backup_service)
    verify_uc = VerifyBackupUseCase(backup_service)
    restore_uc = RestoreDatabaseUseCase(backup_service)
    
    get_stats_uc = GetDashboardStatsUseCase(emp_repo, att_repo, audit_repo)
    
    # 4. ViewModels (Presentation)
    login_vm = LoginViewModel(auth_uc)
    setup_admin_vm = SetupAdminViewModel(setup_admin_uc)
    reset_pwd_vm = ResetPasswordViewModel(reset_pwd_uc)
    emp_vm = EmployeeMasterViewModel(list_emp_uc, add_emp_uc, edit_emp_uc, del_emp_uc)
    att_vm = AttendanceEntryViewModel(list_emp_uc, mark_att_uc, apply_leave_uc, history_uc)
    rep_vm = ReportsViewModel(list_emp_uc, gen_rep_uc)
    bak_vm = BackupRestoreViewModel(backup_uc, verify_uc, restore_uc)
    dash_vm = DashboardViewModel(get_stats_uc)
    emp_mode_vm = EmployeeModeViewModel(mark_att_uc, list_emp_uc, apply_leave_uc)
    
    # 5. Views (Presentation)
    login_view = LoginView(login_vm)
    setup_admin_view = SetupAdminView(setup_admin_vm)
    reset_pwd_view = ResetPasswordView(reset_pwd_vm)
    emp_view = EmployeeMasterView(emp_vm)
    att_view = AttendanceEntryView(att_vm)
    rep_view = ReportsView(rep_vm)
    bak_view = BackupRestoreView(bak_vm)
    dash_view = DashboardView(dash_vm)
    startup_view = StartupView()
    emp_mode_view = EmployeeModeView(emp_mode_vm)
    
    # 6. Main Window
    has_admin = auth_repo.has_any_admin()
    main_window = MainWindow(
        login_view=login_view,
        setup_admin_view=setup_admin_view,
        reset_pwd_view=reset_pwd_view,
        employee_view=emp_view,
        attendance_view=att_view,
        reports_view=rep_view,
        backup_view=bak_view,
        dashboard_view=dash_view,
        startup_view=startup_view,
        emp_mode_view=emp_mode_view,
        has_admin=has_admin
    )
    
    return main_window

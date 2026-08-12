"""Main Window of the Application."""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QStackedWidget, QPushButton, QFrame, QLabel
)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt

from src.presentation.views.login_view import LoginView
from src.presentation.views.setup_admin_view import SetupAdminView
from src.presentation.views.employee_master_view import EmployeeMasterView
from src.presentation.views.attendance_entry_view import AttendanceEntryView
from src.presentation.views.reports_view import ReportsView
from src.presentation.views.backup_restore_view import BackupRestoreView
from src.presentation.views.dashboard_view import DashboardView
from src.presentation.views.reset_password_view import ResetPasswordView
from src.presentation.views.startup_view import StartupView
from src.presentation.views.employee_mode_view import EmployeeModeView
from src.presentation.components import StandardDialogs


class MainWindow(QMainWindow):
    """The main application window holding navigation and views."""
    
    def __init__(
        self,
        login_view: LoginView,
        setup_admin_view: SetupAdminView,
        employee_view: EmployeeMasterView,
        attendance_view: AttendanceEntryView,
        reports_view: ReportsView,
        backup_view: BackupRestoreView,
        dashboard_view: DashboardView,
        reset_pwd_view: ResetPasswordView,
        startup_view: StartupView,
        emp_mode_view: EmployeeModeView,
        has_admin: bool
    ):
        """Initializes the main window.
        
        Args:
            login_view: The login screen.
            setup_admin_view: The setup admin screen.
            employee_view: The employee master screen.
            attendance_view: The attendance entry screen.
            reports_view: The reports generation screen.
            backup_view: The backup and restore screen.
            dashboard_view: The home dashboard screen.
            reset_pwd_view: The reset password screen.
            startup_view: The startup mode selector screen.
            emp_mode_view: The employee mode screen.
            has_admin: Flag indicating if an admin exists.
        """
        super().__init__()
        
        self.has_admin = has_admin
        self.login_view = login_view
        self.setup_admin_view = setup_admin_view
        self.employee_view = employee_view
        self.attendance_view = attendance_view
        self.reports_view = reports_view
        self.backup_view = backup_view
        self.dashboard_view = dashboard_view
        self.reset_pwd_view = reset_pwd_view
        self.startup_view = startup_view
        self.emp_mode_view = emp_mode_view
        
        self.setup_ui()
        self.bind_events()
        
    def setup_ui(self):
        """Sets up the layout, sidebar, and stacked widget."""
        self.setWindowTitle("Attendance Management System")
        self.setMinimumSize(1000, 600)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        self.main_layout = QHBoxLayout(central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Sidebar (initially hidden)
        self.sidebar = QFrame()
        self.sidebar.setObjectName("Sidebar")
        self.sidebar.setFixedWidth(240)
        self.sidebar.setStyleSheet("background-color: #1e293b; border-right: 1px solid #cbd5e1;")
        self.sidebar.hide()
        
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(0, 0, 0, 0)
        sidebar_layout.setSpacing(0)
        
        # Sidebar Header
        sidebar_header = QWidget()
        sidebar_header_layout = QHBoxLayout(sidebar_header)
        sidebar_header_layout.setContentsMargins(24, 24, 24, 24)
        sidebar_header_layout.setSpacing(12)
        
        logo = QLabel("AP")
        logo.setFixedSize(32, 32)
        logo.setAlignment(Qt.AlignCenter)
        logo.setStyleSheet("background-color: #0058be; color: white; border-radius: 4px; font-weight: bold; font-size: 14px;")
        sidebar_header_layout.addWidget(logo)
        
        title_layout = QVBoxLayout()
        title_layout.setSpacing(0)
        
        app_title = QLabel("Attendance Pro")
        app_title.setStyleSheet("color: white; font-weight: bold; font-size: 16px; border: none;")
        title_layout.addWidget(app_title)
        
        app_subtitle = QLabel("Enterprise Edition")
        app_subtitle.setStyleSheet("color: #94a3b8; font-size: 11px; text-transform: uppercase; letter-spacing: 0.05em; border: none;")
        title_layout.addWidget(app_subtitle)
        
        sidebar_header_layout.addLayout(title_layout)
        sidebar_header_layout.addStretch()
        
        sidebar_layout.addWidget(sidebar_header)
        
        # Navigation Buttons Container
        nav_container = QWidget()
        nav_layout = QVBoxLayout(nav_container)
        nav_layout.setContentsMargins(0, 8, 0, 8)
        nav_layout.setSpacing(4)
        
        self.nav_btns = []
        
        def create_nav_btn(text, icon_name):
            btn = QPushButton(text)
            btn.setIcon(QIcon(f"src/presentation/assets/{icon_name}.svg"))
            btn.setCheckable(True)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setProperty("cssClass", "nav-btn")
            return btn
            
        self.btn_dash = create_nav_btn("Dashboard", "dashboard")
        self.btn_emp = create_nav_btn("Employees", "group")
        self.btn_att = create_nav_btn("Attendance", "fact_check")
        self.btn_rep = create_nav_btn("Reports", "analytics")
        self.btn_bak = create_nav_btn("Backup", "backup")
        
        for btn in (self.btn_dash, self.btn_emp, self.btn_att, self.btn_rep, self.btn_bak):
            nav_layout.addWidget(btn)
            self.nav_btns.append(btn)
            
        sidebar_layout.addWidget(nav_container)
        sidebar_layout.addStretch()
        
        # Footer Container
        footer_container = QWidget()
        footer_container.setStyleSheet("border-top: 1px solid #334155;")
        footer_layout = QVBoxLayout(footer_container)
        footer_layout.setContentsMargins(0, 16, 0, 16)
        
        self.btn_logout = create_nav_btn("Logout", "logout")
        footer_layout.addWidget(self.btn_logout)
        
        sidebar_layout.addWidget(footer_container)
        
        # Stacked Widget for Views
        self.stacked_widget = QStackedWidget()
        
        # Add views to stack (indexes: 0=Login, 1=Emp, 2=Att, 3=Rep, 4=Bak, 5=SetupAdmin, 6=Dashboard, 7=ResetPwd, 8=Startup, 9=EmpMode)
        self.stacked_widget.addWidget(self.login_view)
        self.stacked_widget.addWidget(self.employee_view)
        self.stacked_widget.addWidget(self.attendance_view)
        self.stacked_widget.addWidget(self.reports_view)
        self.stacked_widget.addWidget(self.backup_view)
        self.stacked_widget.addWidget(self.setup_admin_view)
        self.stacked_widget.addWidget(self.dashboard_view)
        self.stacked_widget.addWidget(self.reset_pwd_view)
        self.stacked_widget.addWidget(self.startup_view)
        self.stacked_widget.addWidget(self.emp_mode_view)
        
        if not self.has_admin:
            self.stacked_widget.setCurrentIndex(5)
        else:
            self.stacked_widget.setCurrentIndex(8)
        
        # Assemble main layout
        self.main_layout.addWidget(self.sidebar)
        self.main_layout.addWidget(self.stacked_widget)
        
    def bind_events(self):
        """Binds view model events to UI state."""
        self.login_view.viewmodel.login_success.connect(self.on_login_success)
        self.login_view.forgot_password_clicked.connect(self.on_forgot_password)
        self.setup_admin_view.viewmodel.setup_success.connect(self.on_setup_success)
        
        self.reset_pwd_view.viewmodel.reset_success.connect(self.on_reset_success)
        self.reset_pwd_view.viewmodel.cancel_requested.connect(self.on_reset_cancel)
        
        self.startup_view.admin_mode_selected.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        self.startup_view.employee_mode_selected.connect(lambda: self.stacked_widget.setCurrentIndex(9))
        self.emp_mode_view.back_requested.connect(lambda: self.stacked_widget.setCurrentIndex(8))
        
        self.btn_dash.clicked.connect(lambda: self.switch_view(6, self.btn_dash))
        self.btn_emp.clicked.connect(lambda: self.switch_view(1, self.btn_emp))
        self.btn_att.clicked.connect(lambda: self.switch_view(2, self.btn_att))
        self.btn_rep.clicked.connect(lambda: self.switch_view(3, self.btn_rep))
        self.btn_bak.clicked.connect(lambda: self.switch_view(4, self.btn_bak))
        
        self.btn_logout.clicked.connect(self.on_logout)
        
    def switch_view(self, index: int, active_btn: QPushButton):
        """Switches the stacked widget view and updates button states."""
        self.stacked_widget.setCurrentIndex(index)
        for btn in self.nav_btns:
            btn.setChecked(btn == active_btn)
            
    def on_login_success(self):
        """Handles successful login by showing sidebar and switching to default view."""
        self.sidebar.show()
        # Default to Dashboard view
        self.switch_view(6, self.btn_dash)
        
    def on_setup_success(self):
        """Handles successful setup of the initial admin."""
        StandardDialogs.show_success(self, "Admin created successfully. Please login.")
        self.has_admin = True
        # Clear setup form
        self.setup_admin_view.username_input.clear()
        self.setup_admin_view.password_input.clear()
        self.setup_admin_view.confirm_password_input.clear()
        self.setup_admin_view.error_label.hide()
        self.stacked_widget.setCurrentIndex(8)
        
    def on_forgot_password(self):
        """Switches to the reset password view."""
        self.reset_pwd_view.reset_state()
        self.stacked_widget.setCurrentIndex(7)
        
    def on_reset_success(self):
        """Handles successful password reset."""
        StandardDialogs.show_success(self, "Password reset successfully. Please login with your new password.")
        self.reset_pwd_view.reset_state()
        self.stacked_widget.setCurrentIndex(0)
        
    def on_reset_cancel(self):
        """Cancels password reset and returns to login."""
        self.reset_pwd_view.reset_state()
        self.stacked_widget.setCurrentIndex(0)
        
    def on_logout(self):
        """Handles logout by returning to login screen."""
        self.sidebar.hide()
        # Clear login form
        self.login_view.username_input.clear()
        self.login_view.password_input.clear()
        self.login_view.error_label.hide()
        self.stacked_widget.setCurrentIndex(8)

"""Dashboard View."""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QGridLayout
)
from PyQt5.QtCore import QTimer, QDateTime
from src.presentation.viewmodels.dashboard_viewmodel import DashboardViewModel


from src.presentation.components import InfoCard, StandardDialogs


class DashboardView(QWidget):
    """The Home Dashboard screen."""
    
    def __init__(self, viewmodel: DashboardViewModel, navigate_callback=None):
        """Initializes the view.
        
        Args:
            viewmodel: The ViewModel bound to this view.
            navigate_callback: Optional callback to navigate to other screens.
        """
        super().__init__()
        self.viewmodel = viewmodel
        self.navigate_callback = navigate_callback
        self.setup_ui()
        self.bind_viewmodel()
        
        # Setup timer for live clock
        self.clock_timer = QTimer(self)
        self.clock_timer.timeout.connect(self.update_clock)
        self.clock_timer.start(1000)
        
    def setup_ui(self):
        """Sets up the UI layout and widgets."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Header Row
        header_container = QWidget()
        header_container.setStyleSheet("background-color: #ffffff; border-bottom: 1px solid #cbd5e1;")
        header_layout = QHBoxLayout(header_container)
        header_layout.setContentsMargins(24, 0, 24, 0)
        header_layout.setSpacing(16)
        
        title = QLabel("Dashboard")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #191b23; letter-spacing: -0.01em; min-height: 40px;")
        
        self.clock_label = QLabel()
        self.clock_label.setStyleSheet("color: #475569; font-size: 13px; font-family: 'ui-monospace', monospace;")
        self.update_clock()
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.clock_label)
        
        main_layout.addWidget(header_container)
        
        # Scrollable content area
        content_area = QWidget()
        content_layout = QVBoxLayout(content_area)
        content_layout.setContentsMargins(24, 24, 24, 24)
        content_layout.setSpacing(24)
        
        # Welcome Section
        welcome_layout = QVBoxLayout()
        welcome_layout.setSpacing(4)
        
        welcome_title = QLabel("Dashboard")
        welcome_title.setStyleSheet("font-size: 24px; font-weight: 600; color: #191b23; letter-spacing: -0.02em;")
        welcome_layout.addWidget(welcome_title)
        
        welcome_subtitle = QLabel("Welcome back, Admin. Here is the overview for today.")
        welcome_subtitle.setStyleSheet("font-size: 14px; color: #424754;")
        welcome_layout.addWidget(welcome_subtitle)
        
        content_layout.addLayout(welcome_layout)
        
        # Stats Grid
        stats_layout = QGridLayout()
        stats_layout.setSpacing(16)
        
        self.card_total = InfoCard("TOTAL EMPLOYEES", "0")
        self.card_present = InfoCard("PRESENT TODAY", "0")
        self.card_half_day = InfoCard("HALF DAY TODAY", "0")
        self.card_absent = InfoCard("ABSENT TODAY", "0")
        self.card_leave = InfoCard("ON LEAVE", "0")
        self.card_percent = InfoCard("ATTENDANCE %", "0")
        
        # Adding a left border style to info cards dynamically
        self.card_present.setStyleSheet("border-left: 4px solid #22c55e;")
        self.card_half_day.setStyleSheet("border-left: 4px solid #f59e0b;")
        self.card_absent.setStyleSheet("border-left: 4px solid #ef4444;")
        self.card_leave.setStyleSheet("border-left: 4px solid #b75b00;")
        self.card_percent.setStyleSheet("border-left: 4px solid #3b82f6;")
        
        stats_layout.addWidget(self.card_total, 0, 0)
        stats_layout.addWidget(self.card_present, 0, 1)
        stats_layout.addWidget(self.card_half_day, 0, 2)
        stats_layout.addWidget(self.card_absent, 1, 0)
        stats_layout.addWidget(self.card_leave, 1, 1)
        stats_layout.addWidget(self.card_percent, 1, 2)
        
        content_layout.addLayout(stats_layout)
        
        # Recent Activity
        activity_label = QLabel("Recent Attendance Activity")
        activity_label.setStyleSheet("font-size: 14px; font-weight: 600; color: #191b23; margin-top: 8px;")
        content_layout.addWidget(activity_label)
        
        self.activity_container = QVBoxLayout()
        self.activity_container.setSpacing(10)
        content_layout.addLayout(self.activity_container)
        
        content_layout.addStretch()
        
        main_layout.addWidget(content_area)
        
    def bind_viewmodel(self):
        """Binds signals from the ViewModel."""
        self.viewmodel.stats_loaded.connect(self.on_stats_loaded)
        self.viewmodel.error_occurred.connect(self.show_error)
        
    def showEvent(self, event):
        """Called when the view is shown."""
        super().showEvent(event)
        self.viewmodel.load_stats()
        
    def update_clock(self):
        current_time = QDateTime.currentDateTime().toString("dd-MM-yyyy hh:mm:ss ap")
        self.clock_label.setText(current_time)
        
    def on_stats_loaded(self, stats: dict):
        """Updates the UI with loaded stats."""
        self.card_total.set_value(stats.get("total_employees", 0))
        self.card_present.set_value(stats.get("present_today", 0))
        self.card_half_day.set_value(stats.get("half_day_today", 0))
        self.card_absent.set_value(stats.get("absent_today", 0))
        self.card_leave.set_value(stats.get("on_leave_today", 0))
        self.card_percent.set_value(f"{stats.get('attendance_percentage', 0.0)}%")
        
        # Clear recent activity
        for i in reversed(range(self.activity_container.count())):
            widget = self.activity_container.itemAt(i).widget()
            if widget:
                widget.setParent(None)
                
        # Populate recent activity
        activities = stats.get("recent_activity", [])
        if not activities:
            lbl = QLabel("No recent activity.")
            lbl.setProperty("cssClass", "clock-text")
            self.activity_container.addWidget(lbl)
        else:
            for act in activities:
                lbl = QLabel(act)
                lbl.setProperty("cssClass", "activity-item")
                self.activity_container.addWidget(lbl)
        
    def show_error(self, message: str):
        """Shows an error message box."""
        StandardDialogs.show_error(self, message)

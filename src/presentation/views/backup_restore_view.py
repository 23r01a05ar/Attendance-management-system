"""Backup and Restore View."""

import os
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QFileDialog, QDialog, QFormLayout
)
from PyQt5.QtCore import Qt
from src.presentation.viewmodels.backup_restore_viewmodel import BackupRestoreViewModel
from src.presentation.components import (
    SectionHeader, Panel, SecondaryButton, DangerButton, 
    SuccessButton, StandardDialogs
)


class BackupVerificationDialog(QDialog):
    """Dialog to show backup verification details before restoring."""
    
    def __init__(self, stats: dict, parent=None):
        super().__init__(parent)
        self.stats = stats
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle("Verify Backup")
        self.setMinimumWidth(400)
        
        layout = QVBoxLayout(self)
        
        layout.addWidget(SectionHeader("Backup Verification"))
        
        info = QLabel("Please review the backup details before proceeding with the restore.")
        info.setWordWrap(True)
        layout.addWidget(info)
        
        form = QFormLayout()
        
        status_lbl = QLabel("Valid") if self.stats.get("is_valid") else QLabel("INVALID")
        status_lbl.setStyleSheet("color: #166534; font-weight: bold;" if self.stats.get("is_valid") else "color: #991b1b; font-weight: bold;")
        
        form.addRow("Integrity Status:", status_lbl)
        raw_date = self.stats.get("backup_date", "Unknown")
        fmt_date_str = raw_date
        if raw_date != "Unknown":
            try:
                from datetime import datetime
                fmt_date_str = datetime.strptime(raw_date, "%Y-%m-%d %H:%M:%S").strftime("%d-%m-%Y %H:%M:%S")
            except ValueError:
                pass
                
        form.addRow("Backup Date:", QLabel(fmt_date_str))
        form.addRow("Database Version:", QLabel(str(self.stats.get("db_version", "Unknown"))))
        form.addRow("Employees Count:", QLabel(str(self.stats.get("employee_count", 0))))
        form.addRow("Attendance Records:", QLabel(str(self.stats.get("attendance_count", 0))))
        form.addRow("Leave Records:", QLabel(str(self.stats.get("leave_count", 0))))
        
        layout.addLayout(form)
        
        btn_layout = QHBoxLayout()
        self.btn_cancel = SecondaryButton("Cancel")
        self.btn_proceed = DangerButton("Proceed with Restore")
        
        if not self.stats.get("is_valid"):
            self.btn_proceed.setEnabled(False)
            self.btn_proceed.setText("Cannot Restore Invalid Backup")
            
        self.btn_cancel.clicked.connect(self.reject)
        self.btn_proceed.clicked.connect(self.accept)
        
        btn_layout.addWidget(self.btn_cancel)
        btn_layout.addWidget(self.btn_proceed)
        
        layout.addLayout(btn_layout)


class BackupRestoreView(QWidget):
    """The Backup and Restore screen."""
    
    def __init__(self, viewmodel: BackupRestoreViewModel):
        """Initializes the view."""
        super().__init__()
        self.viewmodel = viewmodel
        self.setup_ui()
        self.bind_viewmodel()
        
    def setup_ui(self):
        """Sets up the UI layout and widgets."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setAlignment(Qt.AlignTop)
        main_layout.setSpacing(30)
        
        # Header Row
        header_container = QWidget()
        header_container.setStyleSheet("background-color: transparent;")
        header_layout = QHBoxLayout(header_container)
        header_layout.setContentsMargins(0, 0, 0, 0)
        
        title_layout = QVBoxLayout()
        title_layout.setSpacing(4)
        title = QLabel("System Backup & Restore")
        title.setStyleSheet("font-size: 24px; font-weight: 600; color: #191b23; letter-spacing: -0.02em;")
        subtitle = QLabel("Create or restore a safe copy of your attendance data.")
        subtitle.setStyleSheet("font-size: 14px; color: #424754;")
        
        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
        
        header_layout.addLayout(title_layout)
        header_layout.addStretch()
        
        main_layout.addWidget(header_container)
        
        # Content Panel
        content_panel = Panel()
        content_panel.setFixedWidth(500)
        content_layout = QVBoxLayout(content_panel)
        content_layout.setContentsMargins(30, 30, 30, 30)
        content_layout.setSpacing(30)
        
        # Backup Section
        backup_layout = QVBoxLayout()
        backup_layout.addWidget(SectionHeader("Backup Database"))
        
        backup_info = QLabel(
            "Create a safe, timestamped copy of the entire attendance database. "
            "It is highly recommended to perform backups weekly."
        )
        backup_info.setWordWrap(True)
        backup_layout.addWidget(backup_info)
        
        self.backup_btn = SuccessButton("Create Backup")
        self.backup_btn.setMinimumHeight(40)
        self.backup_btn.clicked.connect(self.on_backup_clicked)
        backup_layout.addWidget(self.backup_btn)
        
        content_layout.addLayout(backup_layout)
        
        # Separator line could go here, but spacing handles it
        
        # Restore Section
        restore_layout = QVBoxLayout()
        restore_layout.addWidget(SectionHeader("Restore Database"))
        
        restore_info = QLabel(
            "Restore the database from a previous backup file. "
            "WARNING: This will overwrite the current live database. "
            "A temporary safety net backup will be created automatically."
        )
        restore_info.setStyleSheet("color: #d32f2f;")
        restore_info.setWordWrap(True)
        restore_layout.addWidget(restore_info)
        
        self.restore_btn = DangerButton("Restore from Backup")
        self.restore_btn.setMinimumHeight(40)
        self.restore_btn.clicked.connect(self.on_restore_clicked)
        restore_layout.addWidget(self.restore_btn)
        
        content_layout.addLayout(restore_layout)
        
        # Center the content panel
        center_layout = QHBoxLayout()
        center_layout.addStretch()
        center_layout.addWidget(content_panel)
        center_layout.addStretch()
        
        main_layout.addLayout(center_layout)
        
    def bind_viewmodel(self):
        """Binds signals from the ViewModel."""
        self.viewmodel.error_occurred.connect(self.show_error)
        self.viewmodel.backup_success.connect(self.show_backup_success)
        self.viewmodel.restore_success.connect(self.show_restore_success)
        self.viewmodel.backup_stats_loaded.connect(self.on_backup_stats_loaded)
            
    def on_backup_clicked(self):
        """Handles backup button click."""
        folder_path = QFileDialog.getExistingDirectory(self, "Select folder to save backup", os.path.expanduser("~"))
        if not folder_path:
            return
            
        self.viewmodel.create_backup(target_folder=folder_path)
        
    def on_restore_clicked(self):
        """Handles restore button click."""
        if not StandardDialogs.ask_confirmation(
            self, 
            "Confirm Restore", 
            "Are you sure you want to restore the database?\n\nThis will OVERWRITE the current live data."
        ):
            return
            
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select backup file to restore", os.path.expanduser("~"), "SQLite Database (*.db);;All Files (*)"
        )
        if not file_path:
            return
            
        # First verify the backup
        self.viewmodel.verify_backup(backup_filepath=file_path)
        
    def on_backup_stats_loaded(self, stats: dict):
        """Shows the verification dialog."""
        dialog = BackupVerificationDialog(stats, self)
        if dialog.exec_() == QDialog.Accepted:
            # Proceed with restore
            self.viewmodel.restore_backup(backup_filepath=stats["filepath"])
        
    def show_error(self, message: str):
        """Shows an error message box."""
        StandardDialogs.show_error(self, message)
        
    def show_backup_success(self, message: str):
        """Shows a success message box for backup."""
        StandardDialogs.show_success(self, message)
        
    def show_restore_success(self):
        """Shows a success message box for restore."""
        StandardDialogs.show_success(
            self, 
            "The database was successfully restored.\nThe application will now restart or continue with the restored data."
        )

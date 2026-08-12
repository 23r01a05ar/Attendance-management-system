"""Reusable UI Components based on design.md."""

from PyQt5.QtWidgets import (
    QPushButton, QFrame, QLabel, QLineEdit, QComboBox, 
    QVBoxLayout, QWidget
)
from PyQt5.QtCore import Qt

class PrimaryButton(QPushButton):
    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self.setProperty("cssClass", "primary")
        self.setCursor(Qt.PointingHandCursor)

class SecondaryButton(QPushButton):
    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self.setCursor(Qt.PointingHandCursor)

class DangerButton(QPushButton):
    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self.setProperty("cssClass", "danger")
        self.setCursor(Qt.PointingHandCursor)

class SuccessButton(QPushButton):
    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self.setProperty("cssClass", "success")
        self.setCursor(Qt.PointingHandCursor)

class Panel(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setProperty("cssClass", "panel")

class PageHeader(QLabel):
    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self.setProperty("cssClass", "header")

class SectionHeader(QLabel):
    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self.setStyleSheet("font-size: 14px; font-weight: 700; color: #191b23; margin-top: 10px; margin-bottom: 5px;")

class SearchBar(QLineEdit):
    def __init__(self, placeholder="Search...", parent=None):
        super().__init__(parent)
        self.setPlaceholderText(placeholder)
        self.setClearButtonEnabled(True)

class FilterBar(QComboBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumWidth(150)

class StatusChip(QLabel):
    def __init__(self, status: str, parent=None):
        super().__init__(status, parent)
        self.setAlignment(Qt.AlignCenter)
        if status.lower() == "present":
            self.setProperty("cssClass", "chip-present")
        elif status.lower() == "absent":
            self.setProperty("cssClass", "chip-absent")
        elif "leave" in status.lower():
            self.setProperty("cssClass", "chip-leave")
        elif status.lower() == "td":
            self.setProperty("cssClass", "chip-td")
        else:
            self.setStyleSheet("background-color: #f1f5f9; color: #475569; border-radius: 2px; padding: 2px 6px; font-weight: 600; font-size: 13px;")

class InfoCard(QFrame):
    def __init__(self, title: str, value: str, parent=None):
        super().__init__(parent)
        self.setProperty("cssClass", "stat-card")
        layout = QVBoxLayout(self)
        
        self.title_label = QLabel(title)
        self.title_label.setProperty("cssClass", "stat-card-title")
        
        self.value_label = QLabel(value)
        self.value_label.setProperty("cssClass", "stat-card-value")
        
        layout.addWidget(self.title_label)
        layout.addWidget(self.value_label)
        layout.addStretch()
        
    def set_value(self, value: str):
        self.value_label.setText(str(value))

class EmptyState(QWidget):
    def __init__(self, message: str, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        label = QLabel(message)
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("color: #727785; font-size: 14px; font-style: italic;")
        layout.addWidget(label)

class LoadingState(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        label = QLabel("Loading...")
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("color: #475569; font-size: 14px; font-weight: 600;")
        layout.addWidget(label)

from PyQt5.QtWidgets import QMessageBox

class StandardDialogs:
    @staticmethod
    def show_success(parent, message: str):
        QMessageBox.information(parent, "Success", message)
        
    @staticmethod
    def show_error(parent, message: str):
        QMessageBox.critical(parent, "Error", message)
        
    @staticmethod
    def show_warning(parent, message: str):
        QMessageBox.warning(parent, "Warning", message)
        
    @staticmethod
    def confirm(parent, title: str, message: str) -> bool:
        reply = QMessageBox.question(
            parent, title, message,
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        return reply == QMessageBox.Yes


"""Global Stylesheet for the Application."""

GLOBAL_STYLES = """
/* Global Font & Window Background */
QWidget {
    font-family: 'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Arial, sans-serif;
    font-size: 14px;
    color: #191b23;
}

QMainWindow, QStackedWidget {
    background-color: #f1f5f9;
}

/* Sidebar Styles */
#Sidebar {
    background-color: #1e293b;
    border-right: 1px solid #0f172a;
}
#Sidebar QLabel[cssClass="sidebar-title"] {
    color: #94a3b8;
    font-size: 14px;
    font-weight: bold;
    margin-bottom: 16px;
    margin-left: 16px;
}
#Sidebar QPushButton[cssClass="nav-btn"] {
    background-color: transparent;
    color: #cbd5e1;
    text-align: left;
    padding: 8px 16px;
    border: none;
    border-left: 3px solid transparent;
    font-size: 14px;
    font-weight: 500;
    border-radius: 0px;
    margin: 4px 0px;
}
#Sidebar QPushButton[cssClass="nav-btn"]:hover {
    background-color: #334155;
    color: #ffffff;
}
#Sidebar QPushButton[cssClass="nav-btn"]:checked {
    background-color: rgba(59, 130, 246, 0.15);
    color: #ffffff;
    border-left: 3px solid #3b82f6;
    font-weight: 600;
}

/* Headers */
QLabel[cssClass="header"] {
    font-size: 24px;
    font-weight: 600;
    color: #191b23;
    letter-spacing: -0.02em;
    padding-bottom: 8px;
}
QLabel[cssClass="table-header"] {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: #475569;
}
QLabel[cssClass="mono"] {
    font-family: 'ui-monospace', 'SFMono-Regular', 'Menlo', 'Monaco', 'Consolas', monospace;
    font-size: 13px;
}

/* Panels (Cards) */
QGroupBox {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    margin-top: 15px;
    padding: 16px;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 15px;
    padding: 0 4px;
    color: #191b23;
    font-weight: 600;
    font-size: 14px;
}
QFrame[cssClass="panel"] {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
}

QFrame[cssClass="stat-card"] {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
}
QLabel[cssClass="stat-card-title"] {
    color: #475569;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    border: none;
}
QLabel[cssClass="stat-card-value"] {
    color: #191b23;
    font-size: 30px;
    font-weight: 600;
    border: none;
}
QLabel[cssClass="activity-item"] {
    background-color: #ffffff;
    padding: 12px;
    border-radius: 4px;
    border: 1px solid #cbd5e1;
}
QLabel[cssClass="clock-text"] {
    font-size: 13px;
    color: #475569;
    font-weight: 600;
}

/* Utilities */
QLabel[cssClass="error-text"] {
    color: #b91c1c;
    font-size: 12px;
}

QPushButton[cssClass="link-btn"] {
    color: #3b82f6;
    border: none;
    background: transparent;
    text-align: right;
    padding: 0px;
    height: auto;
}
QPushButton[cssClass="link-btn"]:hover {
    text-decoration: underline;
    background: transparent;
}

/* Form Controls */
QLineEdit, QComboBox, QDateEdit, QSpinBox {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 4px 12px;
    min-height: 30px;
    height: 30px;
    font-size: 13px;
}
QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QSpinBox:focus {
    border: 1px solid #3b82f6;
    background-color: #ffffff;
}
QComboBox::drop-down {
    border-left: 1px solid #cbd5e1;
    width: 24px;
}

/* Buttons */
QPushButton {
    background-color: transparent;
    color: #0f172a;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 0px 16px;
    font-weight: 600;
    font-size: 14px;
    height: 32px;
}
QPushButton:hover {
    background-color: #f2f3fd;
    border: 1px solid #3b82f6;
}
QPushButton:pressed {
    background-color: #e2e8f0;
}

QPushButton[cssClass="primary"] {
    background-color: #3b82f6;
    color: #ffffff;
    border: none;
}
QPushButton[cssClass="primary"]:hover {
    background-color: #2563eb;
}
QPushButton[cssClass="primary"]:pressed {
    background-color: #1d4ed8;
}
QPushButton[cssClass="primary"]:disabled {
    background-color: #93c5fd;
}

QPushButton[cssClass="danger"] {
    background-color: #ba1a1a;
    color: #ffffff;
    border: none;
}
QPushButton[cssClass="danger"]:hover {
    background-color: #93000a;
}

QPushButton[cssClass="success"] {
    background-color: #15803d;
    color: #ffffff;
    border: none;
}
QPushButton[cssClass="success"]:hover {
    background-color: #166534;
}

/* Status Chips */
QLabel[cssClass="chip-present"] {
    background-color: #dcfce7;
    color: #15803d;
    border-radius: 2px;
    padding: 2px 6px;
    font-weight: 600;
    font-size: 13px;
}
QLabel[cssClass="chip-absent"] {
    background-color: #fee2e2;
    color: #ba1a1a;
    border-radius: 2px;
    padding: 2px 6px;
    font-weight: 600;
    font-size: 13px;
}
QLabel[cssClass="chip-leave"] {
    background-color: #fef9c3;
    color: #b75b00;
    border-radius: 2px;
    padding: 2px 6px;
    font-weight: 600;
    font-size: 13px;
}
QLabel[cssClass="chip-td"] {
    background-color: #d1fae5;
    color: #064E3B;
    border-radius: 2px;
    padding: 2px 6px;
    font-weight: 600;
    font-size: 13px;
}

/* Tab Widgets */
QTabWidget::pane {
    border: 1px solid #cbd5e1;
    border-radius: 0px 4px 4px 4px;
    background: #ffffff;
    padding: 16px;
}
QTabBar::tab {
    background-color: #f1f5f9;
    color: #475569;
    border: 1px solid #cbd5e1;
    border-bottom: none;
    border-top-left-radius: 0px;
    border-top-right-radius: 0px;
    padding: 10px 20px;
    min-width: 180px;
    font-weight: 500;
    margin-right: -1px;
}
QTabBar::tab:selected {
    background-color: #ffffff;
    color: #3b82f6;
    border-bottom: 1px solid #ffffff;
}
QTabBar::tab:hover:!selected {
    background-color: #e2e8f0;
    color: #1e293b;
}

/* Tables */
QTableView {
    background-color: #ffffff;
    alternate-background-color: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 0px;
    gridline-color: #e2e8f0;
    selection-background-color: rgba(59, 130, 246, 0.1);
    selection-color: #191b23;
    outline: 0;
    font-family: 'ui-monospace', 'SFMono-Regular', 'Menlo', 'Monaco', 'Consolas', monospace;
    font-size: 13px;
}
QHeaderView::section {
    background-color: #f8fafc;
    color: #475569;
    padding: 6px 12px;
    border: none;
    border-right: 1px solid #cbd5e1;
    border-bottom: 1px solid #cbd5e1;
    font-weight: 700;
    font-size: 11px;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}
QTableView::item {
    padding: 0 12px;
    border-bottom: 1px solid #f1f5f9;
}
QTableView::item:selected {
    background-color: rgba(59, 130, 246, 0.1);
    color: #191b23;
    border-left: 2px solid #3b82f6;
}

/* Dialogs */
QMessageBox {
    background-color: #ffffff;
}
QMessageBox QLabel {
    color: #1e293b;
    font-size: 13px;
}
QMessageBox QPushButton {
    min-width: 80px;
}
"""

-- SQLite Database Schema for Offline Attendance Management System

-- 1. Employees Table (with soft delete support)
CREATE TABLE IF NOT EXISTS employees (
    employee_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    designation TEXT NOT NULL,
    department TEXT NOT NULL,
    is_active INTEGER NOT NULL DEFAULT 1 -- 0 for inactive/deleted, 1 for active
);

-- 2. Daily Attendance Records Table
CREATE TABLE IF NOT EXISTS attendance_records (
    employee_id TEXT NOT NULL,
    date TEXT NOT NULL, -- Format: YYYY-MM-DD
    status TEXT NOT NULL, -- 'Present' or 'Absent'
    remark TEXT,
    authorized_by TEXT,
    remark_date TEXT, -- Format: YYYY-MM-DD
    PRIMARY KEY (employee_id, date),
    FOREIGN KEY (employee_id) REFERENCES employees (employee_id) ON UPDATE CASCADE
);

-- 3. Leave Records Table (tracks CL balance and other leaves)
CREATE TABLE IF NOT EXISTS leave_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id TEXT NOT NULL,
    date TEXT NOT NULL, -- Format: YYYY-MM-DD
    leave_type TEXT NOT NULL, -- 'CL', 'LOP', 'Leave', 'TD', 'Other'
    authorized_by TEXT NOT NULL,
    details TEXT,
    UNIQUE (employee_id, date), -- One leave entry per employee per date
    FOREIGN KEY (employee_id) REFERENCES employees (employee_id) ON UPDATE CASCADE
);

-- 4. Admin Users Table (credentials)
CREATE TABLE IF NOT EXISTS admin_users (
    username TEXT PRIMARY KEY,
    password_hash TEXT NOT NULL,
    security_question TEXT,
    security_answer_hash TEXT
);

-- 5. Audit Log Table (security compliance & edit tracking)
CREATE TABLE IF NOT EXISTS audit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    action TEXT NOT NULL, -- e.g., 'EDIT_ATTENDANCE', 'BACKUP_DB', etc.
    details TEXT NOT NULL,
    authorized_by TEXT
);

-- Indexes for performance on date ranges and employee queries
CREATE INDEX IF NOT EXISTS idx_attendance_date ON attendance_records (date);
CREATE INDEX IF NOT EXISTS idx_attendance_employee_date ON attendance_records (employee_id, date);
CREATE INDEX IF NOT EXISTS idx_leave_date ON leave_records (date);
CREATE INDEX IF NOT EXISTS idx_leave_employee_date ON leave_records (employee_id, date);
CREATE INDEX IF NOT EXISTS idx_employees_active ON employees (is_active);
CREATE INDEX IF NOT EXISTS idx_audit_timestamp ON audit_log (timestamp);

# User Guide: Attendance Management System

Welcome to the Attendance Management System. This guide provides an overview of the core workflows and how to navigate the system effectively.

## 1. Getting Started

### Startup Mode
When you launch the application, you will see a startup screen asking you to select a mode:
- **Employee Mode**: A dedicated kiosk mode designed for employees to check in/out.
- **Admin Mode**: The full dashboard for HR administrators to manage data, reports, and backups.

### Admin Login
Select **Admin Mode** and enter your credentials. 
*Note: Upon first launch, the system will prompt you to create an initial Admin account with a security question for password recovery.*

## 2. Dashboard
The Dashboard is your main control center.
- **Top Bar**: Displays a live clock and a "Recent Activity" log.
- **Stat Cards**: Provides real-time metrics on:
  - Total Employees
  - Present Today
  - Absent Today
  - On Leave
  - Half Day Today
  - Overall Attendance Percentage

## 3. Employee Management
Navigate here to add, edit, or delete employees.
- **Add Employee**: Click the "Add Employee" button to fill out the form (Name, Dept, Designation, Join Date).
- **Edit/Delete**: Select an employee from the table and use the corresponding buttons.
- **Search & Filter**: Quickly find employees using the real-time search bar or the department filter dropdown.

## 4. Attendance & Leaves
This section allows manual override and historical tracking.
- **Record Attendance**: Allows admins to manually log attendance for an employee on any given date. You can also log Leaves (CL, TD, LOP).
- **Attendance History**: A comprehensive, filterable log of all past attendance records. Statuses are color-coded (Green for Present, Red for Absent, Blue for Leave).

## 5. Reports
Generate PDF reports using the flexible Master-Detail report interface.
1. Select the **Report Type** from the left sidebar (Daily, Monthly, Annual, Monthly Calendar, Annual Calendar, Department, Individual).
2. Configure the required filters on the right pane (Date Range, Department, Employee).
3. Click **Generate Report** and select a destination folder.

## 6. Backup & Restore
Protect your data using the Backup utility.
- **Create Backup**: Generates a timestamped SQLite database copy.
- **Restore Backup**: Allows you to restore an older database safely. The system automatically creates a safety-net backup before overwriting.
- *Note*: The application also automatically captures a backup on the 1st of every month upon startup.

## 7. Password Recovery
If you forget your password, click **Forgot Password?** on the login screen. You will be prompted to enter your Admin Username and answer your Security Question before setting a new password.

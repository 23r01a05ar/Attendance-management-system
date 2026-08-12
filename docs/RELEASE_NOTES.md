# Release Notes

## Version 1.0.0 (Initial Release)

### Features & Highlights
- **High-Density Modern UI**: A complete UX redesign delivering a corporate, minimalistic interface using native Windows fonts and unified component libraries.
- **Clean Architecture & MVVM**: Built on solid architectural principles ensuring separation of concerns, easy maintainability, and testability.
- **Employee Kiosk Mode**: A fast, distraction-free environment for employees to mark their daily attendance.
- **Comprehensive Admin Dashboard**: Real-time statistics, recent activity monitoring, and seamless navigation between HR functions.
- **Advanced Leave Management**: Support for Casual Leaves (CL), Tour Duty (TD), Loss of Pay (LOP), and Half-Days. Includes automatic CL computation based on join dates and pro-rata rules.
- **Master-Detail Reporting Engine**: Generate highly customizable PDF reports (Daily, Monthly, Annual, Calendar-views) directly from the application with robust filtering.
- **Built-in Backup & Restore**: Secure SQLite database handling with one-click manual backups, timestamped automatic monthly backups, and safe-restore mechanisms.
- **Offline Password Recovery**: Secure Admin password resets using locally stored security questions without requiring internet access.
- **Installer Support**: Bundled Inno Setup installer for easy deployment, creating start menu icons, desktop shortcuts, and safe uninstallation routines.

### Technical Details
- Implemented in Python 3.9 utilizing PyQt5.
- Embedded SQLite Database.
- Packaged natively via PyInstaller.

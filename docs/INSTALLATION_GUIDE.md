# Installation Guide

## 1. System Requirements
- **OS**: Windows 10 or Windows 11 (64-bit)
- **Disk Space**: At least 150 MB for installation, plus extra for PDF reports and database backups.

## 2. Using the Installer (Recommended)
1. Download the `AttendanceManager_Setup.exe` from the latest release.
2. Double-click the installer to launch the Setup Wizard.
3. Follow the on-screen instructions:
   - Accept the license agreement (if applicable).
   - Select the installation folder (default is `C:\Program Files\Attendance Manager`).
   - Check the box to create a **Desktop Shortcut** (recommended).
4. Click **Install**.
5. Once installation finishes, click **Finish**. The application will be available in your Start Menu and Desktop.

## 3. Running the Application
Double-click the **Attendance Manager** desktop icon. On the first launch, the application will initialize its secure local SQLite database and prompt you to create the initial Administrator account.

## 4. Uninstallation
To remove the software:
1. Open Windows **Settings** > **Apps**.
2. Locate **Attendance Manager**.
3. Click **Uninstall**.
4. Follow the prompts. (Note: The uninstaller preserves your `attendance.db` and backup files located in your user AppData directory to prevent accidental data loss).

## 5. Manual Build from Source (For Developers)
If you wish to build the application manually:
1. Clone the repository.
2. Ensure Python 3.9+ is installed.
3. Run `python -m venv venv` and `venv\Scripts\activate`.
4. Install dependencies: `pip install -r requirements.txt`.
5. Run the build script: `python build_exe.py`.
6. The executable will be generated in the `dist` folder.
7. To compile the installer, open `installer.iss` in **Inno Setup Compiler** and click **Compile**.

[Setup]
AppName=Attendance Management System
AppVersion=1.0
DefaultDirName={pf}\AttendanceManagement
DefaultGroupName=Attendance Management
OutputDir=Output
OutputBaseFilename=AttendanceManagement_Setup
Compression=lzma2
SolidCompression=yes
SetupIconFile=app_icon.ico
UninstallDisplayIcon={app}\AttendanceManager.exe

[Files]
Source: "dist\AttendanceManager\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Attendance Management System"; Filename: "{app}\AttendanceManager.exe"
Name: "{group}\Uninstall Attendance Management System"; Filename: "{uninstallexe}"
Name: "{commondesktop}\Attendance Management System"; Filename: "{app}\AttendanceManager.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a &desktop icon"; GroupDescription: "Additional icons:"

[Run]
Filename: "{app}\AttendanceManager.exe"; Description: "Launch Attendance Management System"; Flags: nowait postinstall skipifsilent

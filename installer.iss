; Inno Setup 6 script for the independent BudgieAuto demo
[Setup]
AppId={{A8B82B4D-1A8D-4A72-9F8A-1C7C7B8A9001}
AppName=BudgieAuto Demo
AppVersion=1.0.0
DefaultDirName={autopf}\BudgieAuto
DefaultGroupName=BudgieAuto
OutputDir=Output
OutputBaseFilename=BudgieAuto_Setup
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Files]
Source: "dist\BudgieAuto.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\BudgieAuto"; Filename: "{app}\BudgieAuto.exe"
Name: "{autodesktop}\BudgieAuto"; Filename: "{app}\BudgieAuto.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional icons:"

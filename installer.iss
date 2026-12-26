; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.1.0"
#endif

[Setup]
AppId={{20DFC9C8-56C6-538D-A1CF-6B7EE1F7A070}
AppName=LED Space Defense
AppVersion={#AppVersion}
AppVerName=LED Space Defense {#AppVersion}
DefaultDirName={autopf}\LED Space Defense
DefaultGroupName=LED Space Defense
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDSpaceDefenseSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDSpaceDefense.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDSpaceDefense\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Space Defense"; Filename: "{app}\LEDSpaceDefense.exe"
Name: "{autodesktop}\LED Space Defense"; Filename: "{app}\LEDSpaceDefense.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDSpaceDefense.exe"; Description: "&Play LED Space Defense now"; Flags: nowait postinstall skipifsilent

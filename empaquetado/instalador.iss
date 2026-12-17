; Instalador de Windows (Inno Setup). Lo compila el workflow «Release»; se ejecuta con: iscc /DVersion=0.1.0 /DOrigen=RUTA empaquetado\instalador.iss
#ifndef Version
  #define Version "0.1.0"
#endif
[Setup]
AppName=Aprender a investigar
AppVersion={#Version}
AppPublisher=Vladimir Acuña
DefaultDirName={autopf}\Aprender a investigar
DefaultGroupName=Aprender a investigar
OutputDir=salida
OutputBaseFilename=aprender-a-investigar-{#Version}-windows-instalador
Compression=lzma2/fast
SolidCompression=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
DisableProgramGroupPage=yes
UninstallDisplayName=Aprender a investigar
[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"
[Files]
Source: "{#Origen}\aprender-a-investigar\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
[Icons]
Name: "{group}\Abrir el programa"; Filename: "{app}\sitio\index.html"
Name: "{group}\Programa completo (PDF)"; Filename: "{app}\Programa-completo.pdf"
Name: "{group}\Desinstalar"; Filename: "{uninstallexe}"
Name: "{autodesktop}\Aprender a investigar"; Filename: "{app}\sitio\index.html"; Tasks: icono
[Tasks]
Name: "icono"; Description: "Crear un acceso directo en el escritorio"
[Run]
Filename: "{app}\sitio\index.html"; Description: "Abrir el programa ahora"; Flags: postinstall shellexec skipifsilent

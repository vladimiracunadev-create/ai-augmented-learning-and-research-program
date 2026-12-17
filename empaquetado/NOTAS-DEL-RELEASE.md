# Aprender a investigar · versión 0.1.0

Programa de aprendizaje en español: **209 clases, 44 bloques, 788 horas** para aprender a investigar, desde cómo se aprende hasta publicar y sostener una carrera. No es una aplicación ni un agente de IA: se estudia leyendo y haciendo los ejercicios. Esta página explica cómo descargarlo e instalarlo en tu equipo, para estudiar **sin conexión**.

> **Si solo quieres leer, no hace falta instalar nada.** Abre el [sitio web](https://vladimiracunadev-create.github.io/ai-augmented-learning-and-research-program/) o descarga el PDF.

## 1. Qué descargar

| Quiero… | Descarga | Pesa aprox. |
|---|---|---|
| Leerlo todo en un solo archivo | `aprender-a-investigar.pdf` | 23 MB |
| Usarlo en **Windows** con instalación | `…-windows-instalador.exe` | 50 MB |
| Usarlo en **Windows** sin instalar (pendrive, equipo ajeno) | `…-windows-portable.zip` | 51 MB |
| Usarlo en **macOS** | `…-macos.dmg` (64 MB) o `…-macos-portable.zip` | 51 MB |
| Usarlo en **Debian, Ubuntu y derivados** (también Chromebook con Linux) | `…-debian-amd64.deb` | 45 MB |
| Usarlo en **otro Linux** | `…-linux-portable.tar.gz` | 62 MB |
| Usarlo en **Android** | `…-android.apk` | 23 MB |
| Solo el sitio, para cualquier sistema | `…-sitio-sin-conexion.zip` | 19 MB |
| Las clases en Markdown, tal como están en GitHub | `…-contenido-fuente.zip` | 5 MB |
| La herramienta de terminal, en cualquier sistema con Python 3.11 o superior | `aprender-herramienta-0.1.0.pyz` | 0,1 MB |

Todos los archivos que empiezan con `aprender-a-investigar-0.1.0-` vienen en la lista de abajo («Assets»). Si dudas, descarga el PDF y el que corresponda a tu sistema.

## 2. Antes de instalar: comprueba la descarga (opcional)

El archivo `SHA256SUMS.txt` trae la huella de cada archivo. Si coincide con la tuya, la descarga llegó completa.

```bash
# Linux y macOS
sha256sum aprender-a-investigar-0.1.0-debian-amd64.deb     # en macOS: shasum -a 256 <archivo>
```

```powershell
# Windows (PowerShell)
Get-FileHash .\aprender-a-investigar-0.1.0-windows-instalador.exe -Algorithm SHA256
```

## 3. Instalar paso a paso

### Windows

**Con instalador (recomendado)**

1. Descarga `aprender-a-investigar-0.1.0-windows-instalador.exe`.
2. Haz doble clic. Si Windows muestra «Windows protegió su PC», pulsa **Más información** y luego **Ejecutar de todas formas** (el instalador no está firmado con un certificado de pago).
3. Sigue los pasos y deja marcada «Abrir el programa ahora».
4. Después lo encuentras en el menú Inicio: **Aprender a investigar**.

Instalación silenciosa, por línea de comandos (PowerShell):

```powershell
.\aprender-a-investigar-0.1.0-windows-instalador.exe /SILENT
```

Para desinstalar: Configuración → Aplicaciones, o el acceso «Desinstalar» del menú Inicio.

**Sin instalar (portable)**

```powershell
Expand-Archive .\aprender-a-investigar-0.1.0-windows-portable.zip -DestinationPath $HOME\Documentos
& "$HOME\Documentos\aprender-a-investigar\Abrir el programa.bat"
```

También puedes descomprimir con clic derecho → Extraer todo y hacer doble clic en `Abrir el programa.bat`. Para quitarlo, borra la carpeta.

### macOS

1. Descarga `aprender-a-investigar-0.1.0-macos.dmg` y ábrelo con doble clic.
2. Arrastra la carpeta **aprender-a-investigar** a tu carpeta de Documentos.
3. Abre `Abrir el programa.command`. Si macOS dice que no puede verificar al desarrollador, haz clic derecho sobre el archivo → **Abrir** → **Abrir**.

Lo mismo por terminal:

```bash
hdiutil attach ~/Downloads/aprender-a-investigar-0.1.0-macos.dmg
cp -R "/Volumes/Aprender a investigar" ~/Documents/aprender-a-investigar
hdiutil detach "/Volumes/Aprender a investigar"
xattr -dr com.apple.quarantine ~/Documents/aprender-a-investigar   # quita el aviso de archivo descargado
open ~/Documents/aprender-a-investigar/sitio/index.html
```

La herramienta de terminal incluida es para Mac con chip Apple (M1 o posterior). En un Mac con Intel el sitio y el PDF funcionan igual; usa la herramienta `.pyz` (más abajo) si la necesitas.

### Debian, Ubuntu y derivados (incluye Chromebook con Linux)

```bash
sudo apt install ./aprender-a-investigar-0.1.0-debian-amd64.deb
aprender-a-investigar          # abre el programa en tu navegador
aprender-herramienta plan --hours 6   # herramienta opcional de terminal
```

También aparece en el menú de aplicaciones como **Aprender a investigar**. Para quitarlo:

```bash
sudo apt remove aprender-a-investigar
```

Si el comando `apt install` pide dependencias, ejecuta antes `sudo apt update`.

### Otro Linux (portable)

```bash
tar -xzf aprender-a-investigar-0.1.0-linux-portable.tar.gz -C ~/
~/aprender-a-investigar/abrir-el-programa.sh
```

### Android

1. Descarga `aprender-a-investigar-0.1.0-android.apk` en el teléfono o la tableta.
2. Ábrelo. Android pedirá permiso para **instalar apps de esta fuente**: concédelo solo para tu navegador o administrador de archivos. El APK está firmado con una clave de pruebas, por eso no viene de Google Play.
3. Abre **Aprender a investigar**. Funciona sin internet; el botón Atrás vuelve a la página anterior.

Con un computador y el teléfono conectado por USB (depuración USB activada):

```bash
adb install aprender-a-investigar-0.1.0-android.apk
```

Para quitarla: mantén pulsado el ícono → Desinstalar.

### Cualquier sistema: solo el sitio

```bash
unzip aprender-a-investigar-0.1.0-sitio-sin-conexion.zip -d aprender
# abre aprender/index.html con un doble clic o desde el navegador
```

## 4. La herramienta de terminal (opcional)

Sirve para buscar en las clases, calcular en cuántas semanas harías el curso y correr los laboratorios. **No hace falta para estudiar.**

Con el instalador, el portable o el `.deb` ya viene incluida. En cualquier sistema con Python 3.11 o superior:

```bash
python3 aprender-herramienta-0.1.0.pyz plan --hours 6
python3 aprender-herramienta-0.1.0.pyz --help
```

Algunos comandos necesitan leer las clases: ejecútalos desde la carpeta `contenido/` del paquete (en el `.deb`, `aprender-herramienta` ya lo hace por ti).

## 5. Cosas que conviene saber

- **Diagramas:** en el sitio sin conexión los diagramas dibujados por código (mermaid) necesitan internet la primera vez; en el PDF aparecen siempre.
- **PDF:** no incluye emojis, para que no salgan como cuadros; el contenido es el mismo.
- **Seguridad:** los instaladores no están firmados con certificados de pago (Windows, macOS, Android). Descárgalos solo desde esta página y compara las sumas de `SHA256SUMS.txt`.
- **Contenido:** el programa fue elaborado con asistencia de IA y aún no lo ha revisado una persona experta; lo que no se pudo verificar está dicho en cada clase.

## 6. Licencias y ayuda

Contenidos bajo CC BY-NC-SA 4.0 y código bajo MIT. ¿Algo no funciona? Abre un [issue](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/issues) indicando tu sistema operativo y el archivo que descargaste.

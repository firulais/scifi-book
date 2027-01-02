@echo off
rem Gemeinsamer Ablauf aller PDF-Dateien. Nicht selbst starten.
rem Aufruf aus dem Hauptordner: call tools\bat\pdf.bat ART [band1..band5] [/nopause]
rem ART: alle, romane, missionen, charakterbuch

setlocal
set ARGS=
set NOPAUSE=
:parameter
if "%~1"=="" goto start
if /i "%~1"=="/nopause" (set NOPAUSE=1) else set ARGS=%ARGS% %~1
shift
goto parameter

:start
call tools\bat\vorbereiten.bat pakete
if errorlevel 1 goto fehler

set PDF_FEHLER=
python tools\baue_pdf.py %ARGS%
if errorlevel 1 set PDF_FEHLER=1

rem Auch bei einzelnen Fehlern: Links fuer die gebauten PDFs nachziehen
python tools\baue.py
if errorlevel 1 goto fehler
if defined PDF_FEHLER goto fehler

echo.
echo PDFs gebaut, sie liegen in docs\pdf. Veroeffentlichen: publish_web.bat
if not defined NOPAUSE pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht alles gebaut. Bitte die Ausgabe an Claude schicken.
if not defined NOPAUSE pause
exit /b 1

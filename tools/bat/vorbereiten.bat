@echo off
rem Gemeinsamer Anfang aller build- und new-Dateien. Nicht selbst starten.
rem Aufruf aus dem Hauptordner: call tools\bat\vorbereiten.bat [pakete]
rem Prueft Python, holt den neuesten Stand und prueft auf Konflikte.
rem Mit "pakete" werden auch die Pakete fuer Karten und PDFs installiert.

where python >nul 2>nul
if errorlevel 1 (
  echo Python nicht gefunden.
  echo Installieren: winget install Python.Python.3.12
  echo Danach Fenster schliessen und neu starten.
  exit /b 1
)

git pull --rebase --autostash
if errorlevel 1 exit /b 1
git diff --name-only --diff-filter=U | findstr . >nul
if not errorlevel 1 (
  echo Konflikt nach dem Pull:
  git diff --name-only --diff-filter=U
  exit /b 1
)

if /i not "%~1"=="pakete" exit /b 0
python -c "import PIL, markdown, pypdf, playwright, fontTools, tzdata, reportlab" 2>nul || python -m pip install pillow markdown pypdf playwright fonttools tzdata reportlab
if errorlevel 1 exit /b 1
rem Browser fuer die Karten-PDFs. Ist er schon da, passiert nichts.
python -m playwright install chromium
if errorlevel 1 exit /b 1
exit /b 0

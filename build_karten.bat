@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Spielkarten bauen - Open or Burn
rem Holt den neuesten Stand und baut die Spielkarten (PDF, Webseite, Vorschaubild).
rem Veroeffentlicht nichts. Zum Veroeffentlichen danach publish_all.bat starten.

where python >nul 2>nul
if errorlevel 1 (
  echo Python nicht gefunden.
  echo Installieren: winget install Python.Python.3.12
  echo Danach Fenster schliessen und build_karten.bat neu starten.
  goto fehler
)

git pull --rebase --autostash
if errorlevel 1 goto fehler
git diff --name-only --diff-filter=U | findstr . >nul
if not errorlevel 1 (
  echo Konflikt nach dem Pull:
  git diff --name-only --diff-filter=U
  goto fehler
)

python -c "import PIL, markdown, pypdf, playwright, fontTools, tzdata" 2>nul || python -m pip install pillow markdown pypdf playwright fonttools tzdata
if errorlevel 1 goto fehler
rem Browser fuer die PDFs. Ist er schon da, passiert nichts.
python -m playwright install chromium
if errorlevel 1 goto fehler

set PDF=n
set /p PDF=Auch PDFs bauen (je Karte etwa 2 MB)? j/n [n]: 
if /i "%PDF%"=="j" (python tools\baue_karten.py) else (python tools\baue_karten.py --nur-web)
if errorlevel 1 goto fehler
python tools\baue.py
if errorlevel 1 goto fehler

echo.
echo Fertig. Die PDFs liegen in docs\pdf
start "" "docs\pdf"
pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht gebaut. Bitte die Ausgabe an Claude schicken.
pause
exit /b 1

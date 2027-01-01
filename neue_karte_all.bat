@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Alle Spielkarten - Open or Burn
rem Erzeugt die Textdateien aller Figuren und baut die Webkarten.
rem   neue_karte_all.bat           nur fehlende, vorhandene bleiben (eine Karte je Ausruestung, ca. 155)
rem   neue_karte_all.bat neu       auch vorhandene ueberschreiben
rem   neue_karte_all.bat pdf       dazu die PDFs (je Karte etwa 2 MB, zusammen ca. 300 MB)
rem Veroeffentlicht nichts. Zum Veroeffentlichen danach publish_all.bat starten.

where python >nul 2>nul
if errorlevel 1 (
  echo Python nicht gefunden.
  echo Installieren: winget install Python.Python.3.12
  echo Danach Fenster schliessen und neue_karte_all.bat neu starten.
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

set OPT=--alle --bauen
set NEU=
:parameter
if "%~1"=="" goto start
if /i "%~1"=="neu" (set NEU=1) else if /i "%~1"=="pdf" (set OPT=%OPT% --pdf) else (
  echo Unbekannter Parameter: %~1   Erlaubt: neu, pdf
  goto fehler
)
shift
goto parameter

:start
if not defined NEU goto bauen
echo.
echo ACHTUNG: Alle vorhandenen Kartendateien werden neu geschrieben.
echo Auch die von Hand gemachten, z. B. Mara Voss. Eigene Aenderungen gehen verloren.
set OK=n
set /p OK=Wirklich ueberschreiben? j/n [n]: 
if /i not "%OK%"=="j" exit /b 0
set OPT=%OPT% --neu

:bauen
if "%DEEPSEEK_API_KEY%"=="" echo Hinweis: DEEPSEEK_API_KEY fehlt, die Karten bekommen Standardsaetze.
python tools\karten\neue_karte.py %OPT%
if errorlevel 1 goto fehler
python tools\baue.py
if errorlevel 1 goto fehler

echo.
echo Fertig. Ansehen: docs\charaktere.html. Veroeffentlichen: publish_all.bat
pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht gebaut. Bitte die Ausgabe an Claude schicken.
pause
exit /b 1

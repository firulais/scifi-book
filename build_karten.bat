@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Spielkarten bauen - Open or Burn
rem Holt den neuesten Stand und baut die Spielkarten und die Webseite.
rem Veroeffentlicht nichts.

call tools\bat\vorbereiten.bat pakete
if errorlevel 1 goto fehler

set PDF=n
if not "%~1"=="/nopause" set /p PDF=Auch PDFs bauen, je Karte etwa 2 MB? j/n [n]: 
if /i "%PDF%"=="j" (python tools\baue_karten.py) else (python tools\baue_karten.py --nur-web)
if errorlevel 1 goto fehler
python tools\baue.py
if errorlevel 1 goto fehler
if not "%~1"=="/nopause" start "" "docs\pdf"

echo.
echo Spielkarten gebaut. Veroeffentlichen: publish_web.bat
if not "%~1"=="/nopause" pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht gebaut. Bitte die Ausgabe an Claude schicken.
if not "%~1"=="/nopause" pause
exit /b 1

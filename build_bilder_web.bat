@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Bilder fuer die Webseite - Open or Burn
rem Macht aus den Quellbildern unter bilder\ die kleinen Web-Bilder und baut die Webseite.
rem Erzeugt keine neuen Bilder. Veroeffentlicht nichts.

call tools\bat\vorbereiten.bat pakete
if errorlevel 1 goto fehler
python tools\bilder_web.py
if errorlevel 1 goto fehler
python tools\baue.py
if errorlevel 1 goto fehler

echo.
echo Bilder fertig. Veroeffentlichen: publish_web.bat
if not "%~1"=="/nopause" pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht gebaut. Bitte die Ausgabe an Claude schicken.
if not "%~1"=="/nopause" pause
exit /b 1

@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Nur hochladen - Open or Burn
rem Baut nichts. Laedt hoch, was schon gebaut ist.
call tools\bat\vorbereiten.bat
if errorlevel 1 goto fehler

call tools\bat\hochladen.bat
if errorlevel 1 goto fehler

if not "%~1"=="/nopause" pause
exit /b 0

:fehler
echo.
echo FEHLER: bitte die Ausgabe an Claude schicken.
if not "%~1"=="/nopause" pause
exit /b 1

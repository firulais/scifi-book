@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title PDFs veroeffentlichen - Open or Burn
rem Baut alle PDFs und die Webseite und stellt sie online.
call build_pdf.bat /nopause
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

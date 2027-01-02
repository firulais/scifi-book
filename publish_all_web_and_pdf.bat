@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Alles bauen und veroeffentlichen - Open or Burn
rem Ruft nacheinander build_all_pdf.bat und publish_all.bat auf.
rem Baut alle PDFs und die Webseite und stellt beides online. Keine Hoerbuecher.
rem Scheitert ein PDF, wird nichts veroeffentlicht.

call build_all_pdf.bat /nopause
if errorlevel 1 goto fehler

call publish_all.bat
exit /b %errorlevel%

:fehler
echo.
echo FEHLER: nicht veroeffentlicht. Bitte die Ausgabe an Claude schicken.
pause
exit /b 1

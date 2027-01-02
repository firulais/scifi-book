@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Alles veroeffentlichen - Open or Burn
rem Baut alle PDFs und die Webseite und stellt beides online.
rem Ruft build_pdf.bat auf und laedt das Ergebnis hoch. Keine Hoerbuecher.

call build_pdf.bat /nopause
if errorlevel 1 goto fehler
call tools\bat\hochladen.bat
if errorlevel 1 goto fehler

echo.
echo Fertig. In etwa 10 Minuten online: https://firulais.github.io/scifi-book/
if not "%~1"=="/nopause" pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht veroeffentlicht. Bitte die Ausgabe an Claude schicken.
if not "%~1"=="/nopause" pause
exit /b 1

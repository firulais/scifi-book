@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title PDFs bauen - Open or Burn
rem Holt den neuesten Stand, baut alle PDFs nach docs\pdf und danach die
rem Webseite, damit Seitenzahl und Stand neben den Links stimmen.
rem Veroeffentlicht nichts.

call tools\bat\vorbereiten.bat pakete
if errorlevel 1 goto fehler

set PDF_FEHLER=
python tools\baue_pdf.py
if errorlevel 1 set PDF_FEHLER=1

rem Auch bei einzelnen Fehlern: Links fuer die gebauten PDFs nachziehen
python tools\baue.py
if errorlevel 1 goto fehler
if defined PDF_FEHLER goto fehler

echo.
echo PDFs gebaut, sie liegen in docs\pdf. Veroeffentlichen: publish_web.bat
if not "%~1"=="/nopause" pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht alles gebaut. Bitte die Ausgabe an Claude schicken.
if not "%~1"=="/nopause" pause
exit /b 1

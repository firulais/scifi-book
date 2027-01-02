@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title PDFs bauen - Open or Burn
rem Holt den neuesten Stand, baut alle PDFs nach docs\pdf und danach die
rem Webseite (Seitenzahl und Stand neben den Links). Veroeffentlicht nichts.

git pull --rebase --autostash
if errorlevel 1 goto fehler
git diff --name-only --diff-filter=U | findstr . >nul
if not errorlevel 1 (
  echo Konflikt nach dem Pull:
  git diff --name-only --diff-filter=U
  goto fehler
)

python -c "import PIL, markdown, pypdf, playwright, fontTools, tzdata, reportlab" 2>nul || python -m pip install pillow markdown pypdf playwright fonttools tzdata reportlab
if errorlevel 1 goto fehler
rem Browser fuer die Karten-PDFs. Ist er schon da, passiert nichts.
python -m playwright install chromium
if errorlevel 1 goto fehler

set PDF_FEHLER=
python tools\baue_pdf.py
if errorlevel 1 set PDF_FEHLER=1

rem Auch bei einzelnen Fehlern: Links fuer die gebauten PDFs nachziehen
python tools\baue.py
if errorlevel 1 goto fehler
if defined PDF_FEHLER goto fehler

echo.
echo Fertig. PDFs in docs\pdf. Veroeffentlichen mit publish_all.bat
if not "%~1"=="/nopause" pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht alles gebaut. Bitte die Ausgabe an Claude schicken.
if not "%~1"=="/nopause" pause
exit /b 1

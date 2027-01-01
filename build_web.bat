@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Webseite bauen - Open or Burn
rem Holt den neuesten Stand und baut docs\. Veroeffentlicht nichts.

git pull --rebase --autostash
if errorlevel 1 goto fehler
git diff --name-only --diff-filter=U | findstr . >nul
if not errorlevel 1 (
  echo Konflikt nach dem Pull:
  git diff --name-only --diff-filter=U
  goto fehler
)

python tools\baue.py
if errorlevel 1 goto fehler

echo.
echo Webseite gebaut. Ansehen: docs\index.html
if not "%~1"=="/nopause" pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht gebaut. Bitte die Ausgabe an Claude schicken.
if not "%~1"=="/nopause" pause
exit /b 1

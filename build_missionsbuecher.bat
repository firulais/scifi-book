@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Missionsbuecher als PDF - Open or Burn
rem Baut die Missionsbuecher. Nur ein Band: build_missionsbuecher.bat band5
rem Veroeffentlicht nichts.
call tools\bat\pdf.bat missionen %*
exit /b %errorlevel%

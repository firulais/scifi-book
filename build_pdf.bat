@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title PDFs bauen - Open or Burn
rem Baut alle PDFs nach docs\pdf und danach die Webseite.
rem Veroeffentlicht nichts.
call tools\bat\pdf.bat alle %*
exit /b %errorlevel%

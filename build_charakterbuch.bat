@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Charakterbuch als PDF - Open or Burn
rem Baut das Charakterbuch-PDF.
rem Veroeffentlicht nichts.
call tools\bat\pdf.bat charakterbuch %*
exit /b %errorlevel%

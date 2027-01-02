@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Romane als PDF - Open or Burn
rem Baut die Roman-PDFs. Nur ein Band: build_romane.bat band5
rem Veroeffentlicht nichts.
call tools\bat\pdf.bat romane %*
exit /b %errorlevel%

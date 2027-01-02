@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Webseite veroeffentlichen - Open or Burn
rem Baut die Webseite und stellt sie online.
rem Ruft build_web.bat auf und laedt das Ergebnis hoch. Keine Hoerbuecher.

call build_web.bat /nopause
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

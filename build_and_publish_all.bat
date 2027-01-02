@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Alles bauen und veroeffentlichen - Open or Burn
rem Baut wirklich alles: Hoerbuecher, Spielkarten, PDFs, Webseite, und stellt es online.
rem Dauert lange (Hoerbuecher, Nachtlauf). Ohne Hoerbuecher: publish_all.bat
rem Ruft build_hoerbuch_alle.bat und publish_all.bat auf.

where ffmpeg >nul 2>nul
if errorlevel 1 (
  echo ffmpeg nicht gefunden. Installieren: winget install Gyan.FFmpeg
  goto fehler
)
call tools\bat\vorbereiten.bat
if errorlevel 1 goto fehler

call build_hoerbuch_alle.bat
if errorlevel 1 goto fehler
call publish_all.bat /nopause
if errorlevel 1 goto fehler

echo.
echo Fertig. Bitte oben nach "FEHLER" bei den Hoerbuechern schauen.
if not "%~1"=="/nopause" pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht alles gebaut oder veroeffentlicht. Bitte die Ausgabe an Claude schicken.
if not "%~1"=="/nopause" pause
exit /b 1

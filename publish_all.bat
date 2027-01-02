@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Wirklich alles veroeffentlichen - Open or Burn
rem Wirklich alles: Ton, PDFs, Spielkarten, Webseite. Laeuft lange.
rem Ohne Ton: publish_pdf.bat
where ffmpeg >nul 2>nul
if errorlevel 1 (
  echo ffmpeg nicht gefunden. Installieren: winget install Gyan.FFmpeg
  goto fehler
)
call tools\bat\vorbereiten.bat
if errorlevel 1 goto fehler
rem Tonfehler halten nicht auf, sie stehen am Ende gesammelt da.
call build_hoerbuch_alle.bat /hochladen
call build_pdf.bat /nopause
if errorlevel 1 goto fehler

call tools\bat\hochladen.bat --ton
if errorlevel 1 goto fehler

if not "%~1"=="/nopause" pause
exit /b 0

:fehler
echo.
echo FEHLER: bitte die Ausgabe an Claude schicken.
if not "%~1"=="/nopause" pause
exit /b 1

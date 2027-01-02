@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Alle Spielkarten - Open or Burn
rem Erzeugt die Textdateien aller Figuren und baut die Webkarten.
rem   new_karte_alle.bat           nur fehlende, vorhandene bleiben (eine Karte je Ausruestung, ca. 155)
rem   new_karte_alle.bat neu       auch vorhandene ueberschreiben
rem   new_karte_alle.bat pdf       dazu die PDFs (je Karte etwa 2 MB, zusammen ca. 300 MB)
rem Veroeffentlicht nichts. Zum Veroeffentlichen danach publish_web.bat starten.

call tools\bat\vorbereiten.bat pakete
if errorlevel 1 goto fehler

set OPT=--alle --bauen
set NEU=
:parameter
if "%~1"=="" goto start
if /i "%~1"=="neu" (set NEU=1) else if /i "%~1"=="pdf" (set OPT=%OPT% --pdf) else (
  echo Unbekannter Parameter: %~1   Erlaubt: neu, pdf
  goto fehler
)
shift
goto parameter

:start
if not defined NEU goto bauen
echo.
echo ACHTUNG: Alle vorhandenen Kartendateien werden neu geschrieben.
echo Auch die von Hand gemachten, z. B. Mara Voss. Eigene Aenderungen gehen verloren.
set OK=n
set /p OK=Wirklich ueberschreiben? j/n [n]: 
if /i not "%OK%"=="j" exit /b 0
set OPT=%OPT% --neu

:bauen
if "%DEEPSEEK_API_KEY%"=="" echo Hinweis: DEEPSEEK_API_KEY fehlt, die Karten bekommen Standardsaetze.
python tools\karten\neue_karte.py %OPT%
if errorlevel 1 goto fehler
python tools\baue.py
if errorlevel 1 goto fehler

echo.
echo Fertig. Ansehen: docs\charaktere.html. Veroeffentlichen: publish_web.bat
pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht gebaut. Bitte die Ausgabe an Claude schicken.
pause
exit /b 1

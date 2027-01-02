@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Hoerbuch-Spieler starten - Open or Burn
rem Startet den Spieler lokal im Browser. Baut und veroeffentlicht nichts.
echo Spieler startet auf http://localhost:8765/hoerbuch.html
echo Fenster offen lassen, Strg+C beendet den Server.
start http://localhost:8765/hoerbuch.html
python -m http.server 8765 --directory docs
pause

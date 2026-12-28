@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Hoerbuch-Spieler - Der warme Container
echo Spieler startet auf http://localhost:8765/hoerbuch.html
echo Fenster offen lassen, Strg+C beendet den Server.
start http://localhost:8765/hoerbuch.html
python -m http.server 8765 --directory docs
pause

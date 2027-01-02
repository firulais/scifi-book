@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Neue Spielkarte - Open or Burn
rem Erzeugt die Textdatei einer Spielkarte und baut die Webkarte.
rem Veroeffentlicht nichts. Zum Veroeffentlichen danach publish_web.bat starten.

call tools\bat\vorbereiten.bat pakete
if errorlevel 1 goto fehler

set NAME=
echo.
echo Name der Figur, z. B. Esteban Ibarra. "liste" zeigt alle, "alle" macht alle fehlenden.
set /p NAME=Figur: 
if "%NAME%"=="" goto fehler
if /i "%NAME%"=="liste" (
  python tools\karten\neue_karte.py --liste
  pause
  exit /b 0
)
if "%DEEPSEEK_API_KEY%"=="" echo Hinweis: DEEPSEEK_API_KEY fehlt, die Karte bekommt Standardsaetze.
set PDF=n
set /p PDF=Auch PDF bauen (je Karte etwa 2 MB)? j/n [n]: 
set OPT=--bauen
if /i "%PDF%"=="j" set OPT=--bauen --pdf
if /i "%NAME%"=="alle" (
  python tools\karten\neue_karte.py --alle %OPT%
) else (
  python tools\karten\neue_karte.py "%NAME%" %OPT%
)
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

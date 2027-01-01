@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Neue Spielkarte - Open or Burn
rem Erzeugt die Textdatei einer Spielkarte und baut die Webkarte.
rem Veroeffentlicht nichts. Zum Veroeffentlichen danach publish_all.bat starten.

where python >nul 2>nul
if errorlevel 1 (
  echo Python nicht gefunden.
  echo Installieren: winget install Python.Python.3.12
  echo Danach Fenster schliessen und neue_karte.bat neu starten.
  goto fehler
)

git pull --rebase --autostash
if errorlevel 1 goto fehler
git diff --name-only --diff-filter=U | findstr . >nul
if not errorlevel 1 (
  echo Konflikt nach dem Pull:
  git diff --name-only --diff-filter=U
  goto fehler
)

python -c "import PIL, markdown, pypdf, playwright, fontTools, tzdata" 2>nul || python -m pip install pillow markdown pypdf playwright fonttools tzdata
if errorlevel 1 goto fehler
rem Browser fuer die PDFs. Ist er schon da, passiert nichts.
python -m playwright install chromium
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
echo Fertig. Ansehen: docs\charaktere.html. Veroeffentlichen: publish_all.bat
pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht gebaut. Bitte die Ausgabe an Claude schicken.
pause
exit /b 1

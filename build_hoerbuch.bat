@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Hoerbuch bauen - Open or Burn

rem Aufruf ohne Argument: Menue. Mit Argument direkt, z. B. build_hoerbuch.bat phase1
rem Argumente: check probe phase1 phase2 alles assemble player ambient geaendert [--band band1|band2|band3|shasvastii|band4|band4-aleph|band5|band5-aleph] [--abschnitte 1,2,7] [--force]
rem Stimmen: Band 1 Thorsten, Band 2 Ramona, Band 3 Karlsson, Shasvastii Kerstin,
rem Band 4/5 PanO Eva_K und ALEPH Pavoque nur Vorschlag (HB45-01/02, Hoerprobe).

where python >nul 2>nul
if errorlevel 1 (
  echo Python nicht gefunden.
  echo Installieren: winget install Python.Python.3.12
  echo Danach Fenster schliessen und build_hoerbuch.bat neu starten.
  pause
  exit /b 1
)

where ffmpeg >nul 2>nul
if errorlevel 1 (
  echo ffmpeg nicht gefunden.
  set /p FF=Jetzt per winget installieren? [J/N]
  if /i "%FF%"=="J" (
    winget install Gyan.FFmpeg
    echo Bitte Fenster schliessen und build_hoerbuch.bat neu starten.
    pause
    exit /b 0
  ) else (
    echo Ohne ffmpeg geht der Build nicht. Abbruch.
    pause
    exit /b 1
  )
)

if not exist ".venv-hoerbuch\Scripts\python.exe" (
  echo Erstelle Python-Umgebung .venv-hoerbuch ...
  python -m venv .venv-hoerbuch
  .venv-hoerbuch\Scripts\python.exe -m pip install --upgrade pip
  .venv-hoerbuch\Scripts\python.exe -m pip install -r tools\hoerbuch\requirements.txt
)

set PY=.venv-hoerbuch\Scripts\python.exe
set SKRIPT=tools\hoerbuch\baue_hoerbuch.py

if "%~1"=="" goto menu
%PY% %SKRIPT% %*
if errorlevel 1 exit /b 1
exit /b 0

:menu
echo.
echo ============================================
echo  Build - Open or Burn, Band 1
echo ============================================
echo  1  Pruefen (Manuskript, Haupttrack, Zahlen)
echo  2  Stimmproben erzeugen (Abschnitt 1: Google, Edge, Piper)
echo  3  Phase 1: Haupttrack produzieren (100 Abschnitte)
echo  4  Phase 2: Rest produzieren (180 Abschnitte)
echo  5  Alles produzieren (280 Abschnitte)
echo  6  Nur zusammensetzen und Spieler bauen
echo  7  Nur Spieler-Seite bauen (docs\hoerbuch.html)
echo  8  Release-Paket erstellen (build_release.bat)
echo  9  Ambient-Musik je Akt erzeugen
echo  0  Ende
echo.
set /p WAHL=Auswahl:
if "%WAHL%"=="1" %PY% %SKRIPT% check
if "%WAHL%"=="2" %PY% %SKRIPT% probe
if "%WAHL%"=="3" %PY% %SKRIPT% phase1
if "%WAHL%"=="4" %PY% %SKRIPT% phase2
if "%WAHL%"=="5" %PY% %SKRIPT% alles
if "%WAHL%"=="6" %PY% %SKRIPT% assemble
if "%WAHL%"=="7" %PY% %SKRIPT% player
if "%WAHL%"=="8" call build_release.bat /nopause
if "%WAHL%"=="9" %PY% %SKRIPT% ambient
if "%WAHL%"=="0" exit /b 0
echo.
pause
goto menu

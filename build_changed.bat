@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Hoerbuecher build_changed - Neuvertonung hinten, dann Band 4/5 Phase 1
rem WARTEND (2026-12-29): erst starten, wenn alle Korrekturen Band 1-3
rem eingearbeitet sind, Text-Freeze Band 4/5 steht und die Stimmen
rem Band 4/5 nach Hoerproben Abschnitt 1 entschieden sind (HB45-01/02).
rem Liste: tools\hoerbuch\build_changed.json (149 + 400 Abschnitte).
rem Vor Start Liste aus dann aktuellen Commits erneut pruefen.
echo WARTEND: build_changed vertont 149 geaenderte Abschnitte Band 1-3
echo und danach Phase 1 Haupttrack Band 4/5 (4 Tracks, je 100).
echo Das laeuft viele Stunden. Nur starten, wenn Text-Freeze steht.
set /p GO=Weiter? [J/N] 
if /i not "%GO%"=="J" exit /b 0
echo %date% %time% Start build_changed
git pull --rebase --autostash
if errorlevel 1 echo WARNUNG: pull fehlgeschlagen, baue mit lokalem Stand weiter.
call build.bat check --band band1 --stimme de_DE-thorsten-medium
call build.bat check --band shasvastii --stimme de_DE-kerstin-low
call build.bat check --band band2 --stimme de_DE-ramona-low
call build.bat check --band band3 --stimme de_DE-karlsson-low
call build.bat check --band band4 --stimme de_DE-eva_k-x_low
call build.bat check --band band4-aleph --stimme de_DE-pavoque-low
call build.bat check --band band5 --stimme de_DE-eva_k-x_low
call build.bat check --band band5-aleph --stimme de_DE-pavoque-low
echo %date% %time% Schritt 1 band1 geaendert 67 Abschnitte
call build.bat geaendert --band band1 --stimme de_DE-thorsten-medium --abschnitte 1,2,7,12,13,14,18,19,22,24,25,29,30,31,32,36,37,42,43,48,49,54,57,59,62,63,65,69,75,76,77,81,85,87,90,91,93,94,99,100,104,105,109,110,111,112,115,117,132,138,141,143,145,156,163,171,175,199,205,217,227,243,261,267,273,276,280
if errorlevel 1 echo FEHLER band1, weiter mit naechstem Track.
echo %date% %time% Schritt 1 shasvastii geaendert 54 Abschnitte
call build.bat geaendert --band shasvastii --stimme de_DE-kerstin-low --abschnitte 1,7,8,13,14,19,20,25,31,37,38,43,44,49,57,58,63,69,75,81,82,87,93,105,106,111,112,113,119,120,125,132,137,138,143,144,149,155,156,162,167,168,169,205,217,223,225,226,231,237,243,250,255,273
if errorlevel 1 echo FEHLER shasvastii, weiter mit naechstem Track.
echo %date% %time% Schritt 1 band2 geaendert 9 Abschnitte
call build.bat geaendert --band band2 --stimme de_DE-ramona-low --abschnitte 1,2,7,13,19,167,243,255,267
if errorlevel 1 echo FEHLER band2, weiter mit naechstem Track.
echo %date% %time% Schritt 1 band3 geaendert 19 Abschnitte
call build.bat geaendert --band band3 --stimme de_DE-karlsson-low --abschnitte 1,2,7,19,25,26,57,69,81,87,99,105,169,175,181,187,188,205,206
if errorlevel 1 echo FEHLER band3, weiter mit naechstem Track.
echo %date% %time% Schritt 2 band4 phase1 100 Abschnitte
call build.bat phase1 --band band4 --stimme de_DE-eva_k-x_low
if errorlevel 1 echo FEHLER band4, weiter mit naechstem Track.
echo %date% %time% Schritt 2 band4-aleph phase1 100 Abschnitte
call build.bat phase1 --band band4-aleph --stimme de_DE-pavoque-low
if errorlevel 1 echo FEHLER band4-aleph, weiter mit naechstem Track.
echo %date% %time% Schritt 2 band5 phase1 100 Abschnitte
call build.bat phase1 --band band5 --stimme de_DE-eva_k-x_low
if errorlevel 1 echo FEHLER band5, weiter mit naechstem Track.
echo %date% %time% Schritt 2 band5-aleph phase1 100 Abschnitte
call build.bat phase1 --band band5-aleph --stimme de_DE-pavoque-low
if errorlevel 1 echo FEHLER band5-aleph, weiter mit naechstem Track.
echo %date% %time% Commit und Push
git add docs/assets/audio docs/hoerbuch.html docs/hoerbuch2.html docs/hoerbuch3.html docs/hoerbuch-shasvastii.html docs/hoerbuch4.html docs/hoerbuch4-aleph.html docs/hoerbuch5.html docs/hoerbuch5-aleph.html
git diff --cached --quiet
if errorlevel 1 (
  git commit -m "Hoerbuecher Neuvertonung Band 1-3, Phase 1 Band 4/5"
  git pull --rebase --autostash
  git push
) else (
  echo Nichts Neues zu committen.
)
echo %date% %time% Fertig build_changed
endlocal

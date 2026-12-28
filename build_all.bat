@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Hoerbuecher alle - ueber Nacht
rem Band 1 Rest (Phase 2, 180) + Band 2/3/Shasvastii Phase 1 (je 100)
rem Stimmen je Band: Band 1 Thorsten, Band 2 Ramona, Band 3 Karlsson, Shasvastii Kerstin.
rem Schon vertonte Abschnitte werden uebersprungen, Abbruch/Wiederstart ok.
echo %date% %time% Start build_all
git pull --rebase --autostash
if errorlevel 1 echo WARNUNG: pull fehlgeschlagen, baue mit lokalem Stand weiter.
call build.bat check --band band1 --stimme de_DE-thorsten-medium
call build.bat check --band band2 --stimme de_DE-ramona-low
call build.bat check --band band3 --stimme de_DE-karlsson-low
call build.bat check --band shasvastii --stimme de_DE-kerstin-low
echo %date% %time% Band 1 Phase 2 Rest
call build.bat phase2 --band band1 --stimme de_DE-thorsten-medium
if errorlevel 1 echo FEHLER Band 1 Phase 2, weiter mit Band 2.
echo %date% %time% Band 2 Phase 1
call build.bat phase1 --band band2 --stimme de_DE-ramona-low
if errorlevel 1 echo FEHLER Band 2, weiter mit Band 3.
echo %date% %time% Band 3 Phase 1
call build.bat phase1 --band band3 --stimme de_DE-karlsson-low
if errorlevel 1 echo FEHLER Band 3, weiter mit Shasvastii.
echo %date% %time% Shasvastii Phase 1
call build.bat phase1 --band shasvastii --stimme de_DE-kerstin-low
if errorlevel 1 echo FEHLER Shasvastii.
echo %date% %time% Commit und Push
git add docs/assets/audio docs/hoerbuch.html docs/hoerbuch2.html docs/hoerbuch3.html docs/hoerbuch-shasvastii.html
git diff --cached --quiet
if errorlevel 1 (
  git commit -m "Hoerbuecher Band 1 Rest, Band 2, Band 3, Shasvastii Stimmen je Band"
  git pull --rebase --autostash
  git push
) else (
  echo Nichts Neues zu committen.
)
echo %date% %time% Fertig build_all
endlocal

@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Bauen und veroeffentlichen - Open or Burn
rem Baut mit build_web.bat, committet docs\ und bilder\ und pusht.
rem Der Push veroeffentlicht die Seite ueber GitHub Pages.

call build_web.bat /nopause
if errorlevel 1 goto fehler

git add docs bilder charakterbuch/karten
if errorlevel 1 goto fehler
git diff --cached --quiet
if errorlevel 1 (
  git commit -m "Web neu gebaut"
  if errorlevel 1 goto fehler
) else (
  echo Nichts Neues zu committen.
)
git pull --rebase --autostash
if errorlevel 1 goto fehler
git push
if errorlevel 1 goto fehler

echo.
echo Fertig. In etwa 10 Minuten online: https://firulais.github.io/scifi-book/
pause
exit /b 0

:fehler
echo.
echo FEHLER: nicht veroeffentlicht. Bitte die Ausgabe an Claude schicken.
pause
exit /b 1

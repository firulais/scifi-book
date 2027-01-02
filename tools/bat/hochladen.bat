@echo off
rem Gemeinsames Ende aller publish-Dateien. Nicht selbst starten.
rem Committet docs, bilder und die Kartentexte und pusht. Der Push veroeffentlicht.

git add docs bilder charakterbuch/karten
if errorlevel 1 exit /b 1
git diff --cached --quiet
if not errorlevel 1 (
  echo Nichts Neues zu committen.
) else (
  git commit -m "Web neu gebaut"
  if errorlevel 1 exit /b 1
)
git pull --rebase --autostash
if errorlevel 1 exit /b 1
git push
if errorlevel 1 exit /b 1
exit /b 0

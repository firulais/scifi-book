@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Release-Paket bauen - Open or Burn

rem Erstellt lokal ein Release-Paket unter release\ als ZIP.
rem Kein Upload, keine Veroeffentlichung.
rem Aufruf: build_release.bat [Version], z. B. build_release.bat v0.1.0

set NOPAUSE=
if /i "%~1"=="/nopause" (set NOPAUSE=1& shift)
set VERSION=%~1
if "%VERSION%"=="" (
  for /f %%i in ('powershell -NoProfile -Command "Get-Date -Format yyyy-MM-dd"') do set VERSION=%%i
)

set ZIEL=release\open-or-burn-%VERSION%
if exist "%ZIEL%" (
  echo Ordner %ZIEL% existiert schon. Abbruch, nichts ueberschrieben.
  if not defined NOPAUSE pause
  exit /b 1
)
mkdir "%ZIEL%"

echo Sammle Release-Dateien nach %ZIEL% ...

rem HTML-Seite mit Spieler, Bildern, Karten
if exist docs (
  xcopy docs "%ZIEL%\docs" /E /I /Q /Y >nul
  echo  docs\ mit HTML-Seiten und Spieler
)

rem Lineare Hoerbuch-Dateien und Tracks, falls produziert
if exist hoerbuch\linear (
  xcopy hoerbuch\linear "%ZIEL%\hoerbuch\linear" /E /I /Q /Y >nul
  echo  hoerbuch\linear\ mit Akt-Dateien und M4B
)
if exist hoerbuch\spielbar (
  xcopy hoerbuch\spielbar "%ZIEL%\hoerbuch\spielbar" /E /I /Q /Y >nul
  echo  hoerbuch\spielbar\ mit Tracks
)

rem Anleitung und Konzept
copy /Y README-HOERBUCH.md "%ZIEL%\" >nul
copy /Y KONZEPT-HOERBUCH.md "%ZIEL%\" >nul
if exist README.md copy /Y README.md "%ZIEL%\" >nul

rem Release-Notizen
powershell -NoProfile -Command ^
  "$d='%ZIEL%'; $dateien=Get-ChildItem $d -Recurse -File;" ^
  "$zeilen=@('Open or Burn, Band 1','Version: %VERSION%'," ^
  "'Autor: unclesrouge','Gratis Fan-Artikel, inoffiziell, nicht-kommerziell',''," ^
  "'Dateien: ' + $dateien.Count);" ^
  "$zeilen | Set-Content -Encoding UTF8 (Join-Path $d 'RELEASE-NOTIZEN.txt')"

rem Pruefsummen SHA-256
powershell -NoProfile -Command ^
  "$d='%ZIEL%'; Get-ChildItem $d -Recurse -File | ForEach-Object {" ^
  "  $h=(Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower();" ^
  "  $rel=$_.FullName.Substring((Resolve-Path $d).Path.Length+1);" ^
  "  \"$h  $rel\" } | Set-Content -Encoding UTF8 (Join-Path $d 'SHA256SUMS.txt')"

rem ZIP packen
set ZIP=release\open-or-burn-%VERSION%.zip
powershell -NoProfile -Command ^
  "Compress-Archive -Path '%ZIEL%\*' -DestinationPath '%ZIP%' -Force"

echo.
echo Release fertig:
echo  Ordner: %ZIEL%
echo  ZIP:    %ZIP%
echo  Pruefsummen: %ZIEL%\SHA256SUMS.txt
echo Kein Upload erfolgt. GitHub-Release bei Bedarf selbst anlegen.
if not defined NOPAUSE pause

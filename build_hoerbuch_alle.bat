@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Alle Hoerbuecher bauen - Open or Burn
rem Baut alle Hoerbuecher Band 1-5, Nachtlauf. Baut nur.
rem Sichert jedes Hoerbuch als Commit, laedt aber nur mit /hochladen hoch.
rem ALLES, alle Tracks (unclesrouge 2026-12-29): Band 1 PanO + Shasvastii,
rem Band 2, Band 3, Band 4 PanO + ALEPH, Band 5 PanO + ALEPH.
rem Reihenfolge, damit ueber Nacht zuerst das Wichtigste fertig ist:
rem  Schritt 1: Neuvertonung geaenderter Abschnitte Band 1-3 (149).
rem  Schritt 2: Phase 1 Haupttrack Band 4/5, 4 Tracks je 100.
rem  Schritt 3: Phase 2 Rest Shasvastii/Band 2/Band 3, je 180.
rem  Schritt 4: Phase 2 Rest Band 4/5, 4 Tracks je 180.
rem Danach sind alle 8 Tracks komplett (je 280 Abschnitte).
rem Stimmen: Band 1 Thorsten, Shasvastii Kerstin, Band 2 Ramona,
rem Band 3 Karlsson, Band 4/5 PanO Eva_K, ALEPH Pavoque (Vorschlag
rem KONZEPT-HOERBUCH-BAND4-5.md HB45-01/02, keine Hoerprobe gehoert).
rem Schon vertonte Abschnitte werden uebersprungen, Abbruch/Wiederstart ok.
rem Nach jedem Track Commit + Push, Fortschritt geht nicht verloren.
rem Dauer ehrlich: ca. 1800 Abschnitte, weit mehr als eine Nacht
rem (Nachtlauf 2026-12-28: 480 Abschnitte in ca. 6-7 Std.).
rem Einfach laufen lassen und bei Bedarf am naechsten Abend neu starten;
rem Schritt 1 wird dann ueber die Markierungsdatei uebersprungen.
set HOCH=
if /i "%~1"=="/hochladen" set HOCH=1
if exist publish-fehler.txt del publish-fehler.txt
echo %date% %time% Start build_hoerbuch_alle Band 1-5 alle Tracks
git pull --rebase --autostash
if errorlevel 1 echo WARNUNG: pull fehlgeschlagen, baue mit lokalem Stand weiter.
call build_hoerbuch.bat check --band band1 --stimme de_DE-thorsten-medium
call build_hoerbuch.bat check --band shasvastii --stimme de_DE-kerstin-low
call build_hoerbuch.bat check --band band2 --stimme de_DE-ramona-low
call build_hoerbuch.bat check --band band3 --stimme de_DE-karlsson-low
call build_hoerbuch.bat check --band band4 --stimme de_DE-eva_k-x_low
call build_hoerbuch.bat check --band band4-aleph --stimme de_DE-pavoque-low
call build_hoerbuch.bat check --band band5 --stimme de_DE-eva_k-x_low
call build_hoerbuch.bat check --band band5-aleph --stimme de_DE-pavoque-low

if exist ".build-all-schritt1-fertig.txt" goto schritt2
echo %date% %time% Schritt 1 Neuvertonung Band 1-3, 149 Abschnitte
set SCHRITT1_FEHLER=
echo %date% %time% Schritt 1 band1 geaendert 67 Abschnitte
call build_hoerbuch.bat geaendert --band band1 --stimme de_DE-thorsten-medium --abschnitte 1,2,7,12,13,14,18,19,22,24,25,29,30,31,32,36,37,42,43,48,49,54,57,59,62,63,65,69,75,76,77,81,85,87,90,91,93,94,99,100,104,105,109,110,111,112,115,117,132,138,141,143,145,156,163,171,175,199,205,217,227,243,261,267,273,276,280
if errorlevel 1 (call :fehler "band1 geaendert, weiter." & set SCHRITT1_FEHLER=1)
call :sichern "Hoerbuch Neuvertonung band1 geaenderte Abschnitte"
echo %date% %time% Schritt 1 shasvastii geaendert 54 Abschnitte
call build_hoerbuch.bat geaendert --band shasvastii --stimme de_DE-kerstin-low --abschnitte 1,7,8,13,14,19,20,25,31,37,38,43,44,49,57,58,63,69,75,81,82,87,93,105,106,111,112,113,119,120,125,132,137,138,143,144,149,155,156,162,167,168,169,205,217,223,225,226,231,237,243,250,255,273
if errorlevel 1 (call :fehler "shasvastii geaendert, weiter." & set SCHRITT1_FEHLER=1)
call :sichern "Hoerbuch Neuvertonung shasvastii geaenderte Abschnitte"
echo %date% %time% Schritt 1 band2 geaendert 9 Abschnitte
call build_hoerbuch.bat geaendert --band band2 --stimme de_DE-ramona-low --abschnitte 1,2,7,13,19,167,243,255,267
if errorlevel 1 (call :fehler "band2 geaendert, weiter." & set SCHRITT1_FEHLER=1)
call :sichern "Hoerbuch Neuvertonung band2 geaenderte Abschnitte"
echo %date% %time% Schritt 1 band3 geaendert 19 Abschnitte
call build_hoerbuch.bat geaendert --band band3 --stimme de_DE-karlsson-low --abschnitte 1,2,7,19,25,26,57,69,81,87,99,105,169,175,181,187,188,205,206
if errorlevel 1 (call :fehler "band3 geaendert, weiter." & set SCHRITT1_FEHLER=1)
call :sichern "Hoerbuch Neuvertonung band3 geaenderte Abschnitte"
if not defined SCHRITT1_FEHLER echo fertig > ".build-all-schritt1-fertig.txt"
goto schritt2_start
:schritt2
echo %date% %time% Schritt 1 schon fertig, uebersprungen. Zum Wiederholen .build-all-schritt1-fertig.txt loeschen.
:schritt2_start
echo %date% %time% Schritt 2 Phase 1 Haupttrack Band 4/5
echo %date% %time% Band 4 PanO phase1
call build_hoerbuch.bat phase1 --band band4 --stimme de_DE-eva_k-x_low
if errorlevel 1 call :fehler "band4 phase1, weiter mit naechstem Track."
call :sichern "Hoerbuch Band 4 PanO phase1"
echo %date% %time% Band 4 ALEPH phase1
call build_hoerbuch.bat phase1 --band band4-aleph --stimme de_DE-pavoque-low
if errorlevel 1 call :fehler "band4-aleph phase1, weiter mit naechstem Track."
call :sichern "Hoerbuch Band 4 ALEPH phase1"
echo %date% %time% Band 5 PanO phase1
call build_hoerbuch.bat phase1 --band band5 --stimme de_DE-eva_k-x_low
if errorlevel 1 call :fehler "band5 phase1, weiter mit naechstem Track."
call :sichern "Hoerbuch Band 5 PanO phase1"
echo %date% %time% Band 5 ALEPH phase1
call build_hoerbuch.bat phase1 --band band5-aleph --stimme de_DE-pavoque-low
if errorlevel 1 call :fehler "band5-aleph phase1, weiter mit naechstem Track."
call :sichern "Hoerbuch Band 5 ALEPH phase1"
echo %date% %time% Schritt 3 Phase 2 Rest Shasvastii/Band 2/Band 3
echo %date% %time% Band 1 Shasvastii phase2
call build_hoerbuch.bat phase2 --band shasvastii --stimme de_DE-kerstin-low
if errorlevel 1 call :fehler "shasvastii phase2, weiter mit naechstem Track."
call :sichern "Hoerbuch Band 1 Shasvastii phase2"
echo %date% %time% Band 2 phase2
call build_hoerbuch.bat phase2 --band band2 --stimme de_DE-ramona-low
if errorlevel 1 call :fehler "band2 phase2, weiter mit naechstem Track."
call :sichern "Hoerbuch Band 2 phase2"
echo %date% %time% Band 3 phase2
call build_hoerbuch.bat phase2 --band band3 --stimme de_DE-karlsson-low
if errorlevel 1 call :fehler "band3 phase2, weiter mit naechstem Track."
call :sichern "Hoerbuch Band 3 phase2"
echo %date% %time% Schritt 4 Phase 2 Rest Band 4/5
echo %date% %time% Band 4 PanO phase2
call build_hoerbuch.bat phase2 --band band4 --stimme de_DE-eva_k-x_low
if errorlevel 1 call :fehler "band4 phase2, weiter mit naechstem Track."
call :sichern "Hoerbuch Band 4 PanO phase2"
echo %date% %time% Band 4 ALEPH phase2
call build_hoerbuch.bat phase2 --band band4-aleph --stimme de_DE-pavoque-low
if errorlevel 1 call :fehler "band4-aleph phase2, weiter mit naechstem Track."
call :sichern "Hoerbuch Band 4 ALEPH phase2"
echo %date% %time% Band 5 PanO phase2
call build_hoerbuch.bat phase2 --band band5 --stimme de_DE-eva_k-x_low
if errorlevel 1 call :fehler "band5 phase2, weiter mit naechstem Track."
call :sichern "Hoerbuch Band 5 PanO phase2"
echo %date% %time% Band 5 ALEPH phase2
call build_hoerbuch.bat phase2 --band band5-aleph --stimme de_DE-pavoque-low
if errorlevel 1 call :fehler "band5-aleph phase2, weiter mit naechstem Track."
call :sichern "Hoerbuch Band 5 ALEPH phase2"
echo %date% %time% Fertig build_hoerbuch_alle Band 1-5 alle Tracks
if exist publish-fehler.txt (
  echo Fertig mit Fehlern, siehe publish-fehler.txt
  exit /b 0
)
echo Fertig ohne Fehler.
endlocal
exit /b 0

:fehler
echo FEHLER %~1
>>publish-fehler.txt echo %date% %time% %~1
exit /b 0

:sichern
git add docs/assets/audio docs/hoerbuch.html docs/hoerbuch2.html docs/hoerbuch3.html docs/hoerbuch-shasvastii.html docs/hoerbuch4.html docs/hoerbuch4-aleph.html docs/hoerbuch5.html docs/hoerbuch5-aleph.html
git diff --cached --quiet
if not errorlevel 1 (
  echo Nichts Neues zu committen.
  exit /b 0
)
git commit -m "%~1"
if errorlevel 1 call :fehler "Commit %~1"
if not defined HOCH exit /b 0
git pull --rebase --autostash
git push
if errorlevel 1 call :fehler "Hochladen %~1"
exit /b 0

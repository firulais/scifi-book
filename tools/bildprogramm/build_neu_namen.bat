@echo off
chcp 65001 >nul
cd /d "%~dp0"
python -c "import PIL" 2>nul || python -m pip install pillow
if "%DEEPSEEK_API_KEY%"=="" echo FEHLER: DEEPSEEK_API_KEY fehlt.& pause& exit /b 1
python neu_namen.py nachher
git pull --rebase --autostash
if errorlevel 1 goto fehler
pushd ..\..
python tools\baue.py
popd
if errorlevel 1 goto fehler
echo.
echo 186 Stimmungsbilder mit falschen Personen neu erzeugen, ca. 2400 Buzz.
echo Zuerst 3 Probebilder (ca. 40 Buzz).
set ECHT=n
set /p ECHT=Starten? j/n [n]: 
if /i not "%ECHT%"=="j" exit /b
python neu_namen.py vorher
if errorlevel 1 goto fehler
python worker.py --satz alle --liste neu-namen.json --probe 1 --echt --muse2 --max-buzz 60
echo.
set WEITER=n
echo Bitte die 3 Bilder ansehen (Pfade stehen oben).
set /p WEITER=Alle uebrigen erzeugen? j/n [n]: 
if /i "%WEITER%"=="j" python worker.py --satz alle --liste neu-namen.json --echt --nacht --muse2 --max-buzz 2600
python neu_namen.py nachher
echo.
echo Fertig. Veroeffentlichen mit publish_all.bat im Hauptordner.
pause
exit /b 0
:fehler
echo FEHLER: bitte die Ausgabe an Claude schicken.
pause
exit /b 1

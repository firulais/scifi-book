@echo off
chcp 65001 >nul
cd /d "%~dp0"
python -c "import PIL" 2>nul || python -m pip install pillow
if "%DEEPSEEK_API_KEY%"=="" echo ACHTUNG: DEEPSEEK_API_KEY fehlt, Band 4/5 braucht ihn.
echo.
python worker.py --satz alle | findstr /C:"PROBELAUF"
echo.
echo ALLE offenen Bilder mit Muse 2 erzeugen, reihum aus allen Saetzen. Kostet bis zu 10000 Buzz (rund 10 Dollar).
set ECHT=n
set /p ECHT=Starten? j/n [n]: 
if /i not "%ECHT%"=="j" exit /b
python worker.py --satz alle --echt --nacht --muse2 --max-buzz 10000
pause

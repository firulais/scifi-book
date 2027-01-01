@echo off
chcp 65001 >nul
cd /d "%~dp0"
python -c "import PIL" 2>nul || python -m pip install pillow
echo.
python ausweis.py
echo.
set ECHT=n
set /p ECHT=3 Probebilder ECHT erzeugen (kostet Buzz)? j/n [n]: 
if /i "%ECHT%"=="j" python ausweis.py --echt --probe 3 --max-buzz 60
echo.
echo Probebilder in bilder\spielkarten ansehen.
set ALLE=n
set /p ALLE=Alle weiteren erzeugen? j/n [n]: 
if /i "%ALLE%"=="j" python ausweis.py --echt --max-buzz 3000
pause

@echo off
chcp 65001 >nul
cd /d "%~dp0"
python -c "import PIL" 2>nul || python -m pip install pillow
echo.
echo Saetze: g3  b4-pano  b4-aleph  b5-pano  b5-aleph
set SATZ=g3
set /p SATZ=Satz [g3]: 
echo.
python worker.py --satz %SATZ% --probe 3
echo.
set ECHT=n
set /p ECHT=3 Bilder ECHT erzeugen (kostet Buzz)? j/n [n]: 
if /i "%ECHT%"=="j" python worker.py --satz %SATZ% --probe 3 --echt --max-buzz 60
echo.
echo Alle weiteren: python worker.py --satz %SATZ% --echt --max-buzz 500
pause

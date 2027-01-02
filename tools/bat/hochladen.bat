@echo off
rem Gemeinsames Ende aller publish-Dateien. Nicht selbst starten.
rem Die Arbeit macht tools\publish.py. Der Push veroeffentlicht.

python -X utf8 tools\publish.py %*
exit /b %errorlevel%

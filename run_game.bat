@echo off
cd /d "%~dp0"
"venv\Scripts\python.exe" -m src.start_game %1
pause

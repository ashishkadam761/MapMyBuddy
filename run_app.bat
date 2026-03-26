@echo off
REM Open a new command window, keep it open, and run Flask app
cmd /k "call venv\Scripts\activate && py app.py"
pause
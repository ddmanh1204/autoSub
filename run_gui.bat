@echo off
REM Windows batch script to run the GUI application

setlocal enabledelayedexpansion

REM Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo Note: Virtual environment not found
    echo To create one, run: python -m venv venv
)

REM Run the GUI application
python gui_app.py
pause

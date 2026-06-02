@echo off
REM AutoSub GUI Launcher for Windows
REM This script activates the virtual environment and launches the GUI application

if not exist "venv\Scripts\activate.bat" (
    echo Error: Virtual environment not found!
    echo Please create a virtual environment first:
    echo   python -m venv venv
    echo   venv\Scripts\activate
    echo   pip install -e .
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Launch GUI
python -m autosub

pause

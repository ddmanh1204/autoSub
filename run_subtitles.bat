@echo off
REM Windows batch script to run subtitle generator
REM Place your video file in the same directory and run this script

setlocal enabledelayedexpansion

REM Check if video file is provided as argument
if "%1"=="" (
    echo Usage: run_subtitles.bat video.mp4 [options]
    echo.
    echo Examples:
    echo   run_subtitles.bat myvideo.mp4
    echo   run_subtitles.bat myvideo.mp4 --language en --model-size small
    echo.
    exit /b 1
)

REM Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo Note: Virtual environment not found
    echo To create one, run: python -m venv venv
)

REM Run the subtitle generator
python generate_subtitles.py %*

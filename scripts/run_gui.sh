#!/bin/bash
# AutoSub GUI Launcher for macOS/Linux
# This script activates the virtual environment and launches the GUI application

if [ ! -f "venv/bin/activate" ]; then
    echo "Error: Virtual environment not found!"
    echo "Please create a virtual environment first:"
    echo "  python3 -m venv venv"
    echo "  source venv/bin/activate"
    echo "  pip install -e ."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Launch GUI
python -m autosub

# Keep window open on error
if [ $? -ne 0 ]; then
    echo "An error occurred. Press Enter to exit."
    read
fi

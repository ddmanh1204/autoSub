#!/bin/bash
# macOS/Linux shell script to run the GUI application

# Activate virtual environment if it exists
if [ -f "venv/bin/activate" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
else
    echo "Note: Virtual environment not found"
    echo "To create one, run: python3 -m venv venv"
fi

# Run the GUI application
python3 gui_app.py

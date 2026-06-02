#!/bin/bash
# macOS/Linux shell script to run subtitle generator
# Usage: ./run_subtitles.sh video.mp4 [options]

# Check if video file is provided
if [ $# -eq 0 ]; then
    echo "Usage: ./run_subtitles.sh video.mp4 [options]"
    echo ""
    echo "Examples:"
    echo "  ./run_subtitles.sh myvideo.mp4"
    echo "  ./run_subtitles.sh myvideo.mp4 --language en --model-size small"
    echo ""
    exit 1
fi

# Activate virtual environment if it exists
if [ -f "venv/bin/activate" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
else
    echo "Note: Virtual environment not found"
    echo "To create one, run: python3 -m venv venv"
fi

# Run the subtitle generator
python3 generate_subtitles.py "$@"

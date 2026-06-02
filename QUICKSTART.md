# Quick Start Guide

## 1. Install Python 3.8+
If you don't have Python installed, download it from https://www.python.org/

## 2. Install FFmpeg
FFmpeg is required to extract audio from videos.

### Windows
- Download from: https://ffmpeg.org/download.html
- Or use Chocolatey: `choco install ffmpeg`
- Add to PATH if not automatic

### macOS
```bash
brew install ffmpeg
```

### Linux (Ubuntu/Debian)
```bash
sudo apt-get install ffmpeg
```

## 3. Setup Python Environment

```bash
# Navigate to the project directory
cd /path/to/autoSub

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

## 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

## 5. (Optional) Install GPU Support
If you have an NVIDIA GPU:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## 6. Run the Script

```bash
# Basic usage
python generate_subtitles.py your_video.mp4

# With options
python generate_subtitles.py your_video.mp4 --language en --model-size base
```

## Common Commands

```bash
# Vietnamese video (default)
python generate_subtitles.py video.mp4

# English video
python generate_subtitles.py video.mp4 --language en

# Fast processing (tiny model)
python generate_subtitles.py video.mp4 --model-size tiny

# Accurate processing (larger model, may be slow)
python generate_subtitles.py video.mp4 --model-size small --device cuda

# Show all options
python generate_subtitles.py --help
```

## What to Expect

1. **First run**: Model downloads (~500MB-3GB depending on model size)
2. **Processing**: Video is transcribed in real-time or faster
3. **Output**: SRT file is created in the same directory as your video

## Example Output

Video: `interview.mp4` → Subtitles: `interview.srt`

The SRT file will contain:
```
1
00:00:00,500 --> 00:00:02,000
Your subtitle text here

2
00:00:02,500 --> 00:00:05,000
Next subtitle
```

## Troubleshooting

**"No module named 'faster_whisper'"**
→ Run: `pip install -r requirements.txt`

**"FFmpeg not found"**
→ Install FFmpeg (see step 2 above)

**Out of memory**
→ Use smaller model: `--model-size tiny`

**Slow processing**
→ Install GPU support OR use smaller model

---

For more details, see README.md

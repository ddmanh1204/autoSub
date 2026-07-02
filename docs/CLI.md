# CLI Reference

Command-line interface for AutoSub subtitle generator.

## Basic Usage

```bash
python -m autosub cli <video_file> [options]
```

## Commands

### GUI Mode (Default)
```bash
python -m autosub
# or
python -m autosub gui
```

### CLI Mode
```bash
python -m autosub cli <video_file> [options]
```

## Options

### Positional Arguments

| Argument | Description | Required |
|----------|-------------|----------|
| `video` | Path to the video file | Yes |

### Optional Arguments

#### `-o, --output`
Specify output path for the SRT file.

```bash
python -m autosub cli video.mp4 --output subtitles.srt
python -m autosub cli video.mp4 -o subtitles.srt
```

**Default**: Same directory as video with .srt extension

#### `-l, --language`
Specify language for transcription or auto-detect.

```bash
# English
python -m autosub cli video.mp4 --language en

# Vietnamese
python -m autosub cli video.mp4 -l vi

# Auto-detect
python -m autosub cli video.mp4 --language auto
```

**Default**: `vi` (Vietnamese)  
**Supported**: ISO 639-1 language codes (e.g., en, es, fr, de, ja, zh, etc.)

#### `-m, --model-size`
Select Whisper model size.

```bash
python -m autosub cli video.mp4 --model-size small
python -m autosub cli video.mp4 -m large
```

**Options**: tiny, base, small, medium, large  
**Default**: `base`

| Size | RAM | Speed | Accuracy |
|------|-----|-------|----------|
| tiny | 1GB | ⚡⚡⚡ Fast | Low |
| base | 1GB | ⚡⚡ Medium | Good |
| small | 2GB | ⚡ Slower | Better |
| medium | 5GB | 🐌 Slow | Very Good |
| large | 10GB | 🐌🐌 Very Slow | Excellent |

#### `-d, --device`
Specify computation device.

```bash
# Use CPU
python -m autosub cli video.mp4 --device cpu

# Use GPU (CUDA)
python -m autosub cli video.mp4 -d cuda
```

**Options**: cpu, cuda  
**Default**: Auto-detected

#### `-b, --beam-size`
Set beam size for decoding accuracy vs speed tradeoff.

```bash
python -m autosub cli video.mp4 --beam-size 10
python -m autosub cli video.mp4 -b 5
```

**Default**: 5  
**Range**: 1-20  
- Lower values (1-5): Faster processing
- Higher values (10-20): More accurate transcription

#### `--compute-type`
Specify compute precision.

```bash
python -m autosub cli video.mp4 --compute-type float16
python -m autosub cli video.mp4 --compute-type int8
```

**Options**: auto, float32, float16, int8  
**Default**: auto

| Type | Memory | Speed | Precision |
|------|--------|-------|-----------|
| float32 | High | Slower | Best |
| float16 | Medium | Balanced | Good |
| int8 | Low | Faster | Acceptable |
| auto | Auto | Auto | Balanced |

#### `--max-words-per-line`
Limit the number of words per subtitle entry for better readability.

```bash
python -m autosub cli video.mp4 --max-words-per-line 10
python -m autosub cli video.mp4 --max-words-per-line 0  # No limit (default)
```

**Default**: 0 (no limit)  
**Recommended**: 8-12 words per subtitle for optimal readability

This is useful for:
- Mobile subtitles (smaller screens)
- Accessibility (easier to read)
- Professional captioning standards

## Examples

### Basic Transcription
```bash
# English video, auto-detect GPU if available
python -m autosub cli video.mp4

# Vietnamese video (default language)
python -m autosub cli my_video.mkv

# French video
python -m autosub cli french_video.mp4 --language fr
```

### Batch Processing
```bash
# Loop through all MP4 files
for video in *.mp4; do
    python -m autosub cli "$video"
done
```

### Performance Optimization
```bash
# Fast processing (small model, CPU)
python -m autosub cli large_video.mp4 --model-size tiny --device cpu

# Accurate transcription (large model, GPU)
python -m autosub cli video.mp4 --model-size large --device cuda --beam-size 15

# Balanced approach
python -m autosub cli video.mp4 --model-size base --compute-type float16
```

### Custom Output
```bash
# Save to specific directory
python -m autosub cli video.mp4 --output /path/to/subtitles.srt

# Save with custom name
python -m autosub cli my_video.mkv --output my_video_en.srt
```

### Language Detection
```bash
# Auto-detect language
python -m autosub cli unknown_language.mp4 --language auto

# Override language detection
python -m autosub cli spanish_video.mp4 --language es --model-size small
```

### Readability and Formatting
```bash
# Limit words per subtitle for mobile subtitles
python -m autosub cli video.mp4 --max-words-per-line 10

# Professional captioning with readable format
python -m autosub cli video.mp4 --language en --max-words-per-line 8 --model-size base

# Combine with other options
python -m autosub cli video.mp4 \
  --language en \
  --model-size small \
  --max-words-per-line 12 \
  --output subtitles/en_readable.srt
```

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Error (invalid file, unsupported format, etc.) |
| 130 | User cancelled operation (Ctrl+C) |

## Tips & Tricks

### Check Help
```bash
python -m autosub cli --help
python -m autosub cli -h
```

### Verbose Output
By default, the CLI shows progress information. Processing output includes:
- Configuration summary
- Model loading progress
- Detected language and confidence
- Total segments and duration

### Handling Long Videos
```bash
# For very long videos, use smaller model to save RAM
python -m autosub cli very_long_video.mkv --model-size base --device cpu

# Use smaller compute type for reduced memory
python -m autosub cli movie.mp4 --compute-type int8
```

### Testing Before Full Processing
```bash
# Process a short test segment first
# (Note: currently processes entire video)
# Test with tiny model to verify setup
python -m autosub cli test_video.mp4 --model-size tiny --device cpu
```

## Environment Variables

### FFmpeg Path
If FFmpeg is not in PATH:

**Windows**:
```cmd
set PATH=%PATH%;C:\path\to\ffmpeg\bin
python -m autosub cli video.mp4
```

**Linux/macOS**:
```bash
export PATH=$PATH:/path/to/ffmpeg/bin
python -m autosub cli video.mp4
```

## Troubleshooting

### "FFmpeg not found"
```bash
# Windows
choco install ffmpeg
# or download from ffmpeg.org

# macOS
brew install ffmpeg

# Linux
sudo apt-get install ffmpeg
```

### "CUDA not available"
```bash
# Install CUDA-enabled PyTorch
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Then use:
python -m autosub cli video.mp4 --device cuda
```

### Out of Memory Error
```bash
# Use smaller model
python -m autosub cli video.mp4 --model-size tiny

# Use int8 compute type
python -m autosub cli video.mp4 --compute-type int8

# Force CPU usage
python -m autosub cli video.mp4 --device cpu
```

### Poor Transcription Quality
```bash
# Try larger model
python -m autosub cli video.mp4 --model-size medium

# Increase beam size
python -m autosub cli video.mp4 --beam-size 10

# Check language setting
python -m autosub cli video.mp4 --language auto
```

## Scripting

### Bash Script for Batch Processing
```bash
#!/bin/bash

# Process all MP4 files in directory
for video in *.mp4; do
    echo "Processing: $video"
    python -m autosub cli "$video" --model-size base
    
    if [ $? -eq 0 ]; then
        echo "✓ Success: $video"
    else
        echo "✗ Failed: $video"
    fi
done
```

### Python Script
```python
import subprocess
import sys
from pathlib import Path

video_dir = Path("videos")

for video in video_dir.glob("*.mp4"):
    print(f"Processing: {video.name}")
    
    result = subprocess.run([
        sys.executable, "-m", "autosub", "cli",
        str(video),
        "--model-size", "base",
        "--language", "en"
    ])
    
    if result.returncode == 0:
        print(f"✓ {video.name}")
    else:
        print(f"✗ {video.name}")
```

---

For API reference, see [API.md](API.md)  
For general usage, see [README.md](README.md)  
For installation, see [INSTALLATION.md](INSTALLATION.md)

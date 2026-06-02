# Automatic Subtitle Generator

A Python script to automatically generate subtitle files (.srt) from video files (.mp4, .mkv, etc.) using OpenAI's Whisper model via the faster-whisper library. **Runs entirely offline on your local machine.**

## Features

✅ **Offline Processing**: No cloud API calls required  
✅ **Fast Transcription**: Uses faster-whisper for optimized performance  
✅ **GPU Support**: Automatically detects and uses CUDA if available  
✅ **Language Detection**: Auto-detect or manually specify language  
✅ **Multiple Video Formats**: Supports .mp4, .mkv, .avi, .mov, .flv, .wmv  
✅ **Standard SRT Format**: Generates properly formatted subtitle files  
✅ **Command-Line Interface**: Easy to use with flexible options  

## Requirements

- **Python 3.8+**
- **FFmpeg**: Required for audio extraction from videos
  - **Windows**: Download from https://ffmpeg.org/download.html or use: `choco install ffmpeg`
  - **macOS**: `brew install ffmpeg`
  - **Linux**: `sudo apt-get install ffmpeg` (Ubuntu/Debian)

## Installation

### 1. Clone or download this repository

```bash
cd /path/to/autoSub
```

### 2. Create a virtual environment (recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

**Optional**: If you have an NVIDIA GPU and want to use CUDA acceleration, also install:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## Usage

### Basic Usage

Generate subtitles with default settings (base model, Vietnamese language):

```bash
python generate_subtitles.py video.mp4
```

This creates `video.srt` in the same directory as `video.mp4`.

### Advanced Options

#### Specify Language

```bash
# English
python generate_subtitles.py video.mp4 --language en

# Spanish
python generate_subtitles.py video.mp4 --language es

# Auto-detect language
python generate_subtitles.py video.mp4 --language auto
```

#### Use Different Model Size

Larger models are more accurate but slower:

```bash
# Tiny (fastest, least accurate)
python generate_subtitles.py video.mp4 --model-size tiny

# Base (default, good balance)
python generate_subtitles.py video.mp4 --model-size base

# Small
python generate_subtitles.py video.mp4 --model-size small

# Medium
python generate_subtitles.py video.mp4 --model-size medium

# Large (slowest, most accurate)
python generate_subtitles.py video.mp4 --model-size large
```

#### Force CPU or GPU

```bash
# Force CPU usage
python generate_subtitles.py video.mp4 --device cpu

# Use GPU (auto-detected by default if available)
python generate_subtitles.py video.mp4 --device cuda
```

#### Custom Output Path

```bash
python generate_subtitles.py video.mp4 --output ./subtitles/video.srt
```

#### Adjust Beam Size

Higher beam size = more accurate but slower:

```bash
python generate_subtitles.py video.mp4 --beam-size 10
```

#### Complete Example

```bash
python generate_subtitles.py input.mp4 \
    --language en \
    --model-size small \
    --device cuda \
    --output output.srt \
    --beam-size 7
```

### Help

```bash
python generate_subtitles.py --help
```

## Model Sizes

| Model | Parameters | English-only model | Multilingual model | Required RAM |
|-------|------------|--------------------|--------------------|--------------|
| tiny  | 39 M       | 139 MB             | 274 MB             | ~1 GB        |
| base  | 74 M       | 289 MB             | 498 MB             | ~1 GB        |
| small | 244 M      | 969 MB             | 1.5 GB             | ~2 GB        |
| medium| 769 M      | 3.1 GB             | 3.9 GB             | ~5 GB        |
| large | 1.5 B      | 2.9 GB             | 2.9 GB             | ~10 GB       |

## Supported Languages

The script supports all languages supported by Whisper. Common language codes:

- `en` - English
- `es` - Spanish
- `fr` - French
- `de` - German
- `it` - Italian
- `pt` - Portuguese
- `vi` - Vietnamese (default)
- `ja` - Japanese
- `zh` - Chinese
- `ko` - Korean

For a complete list, see: https://github.com/openai/whisper/blob/main/whisper/tokenizer.py

## Performance Tips

### Faster Processing

1. **Use a smaller model**: `--model-size tiny` or `--model-size base`
2. **Use GPU**: Install CUDA support and use `--device cuda`
3. **Lower beam size**: `--beam-size 1` (less accurate but faster)

### Better Accuracy

1. **Use a larger model**: `--model-size large`
2. **Increase beam size**: `--beam-size 10`
3. **Specify correct language** (auto-detection is good but manual is more reliable)

## Example Outputs

### Input
- Video file: `interview.mp4`
- Duration: 5 minutes

### Output (interview.srt)
```
1
00:00:00,500 --> 00:00:02,000
Welcome to our podcast.

2
00:00:02,500 --> 00:00:05,000
Today we're discussing AI technology.

3
00:00:05,500 --> 00:00:08,000
Let's start with the basics.

...
```

## Troubleshooting

### "FFmpeg not found"
Make sure FFmpeg is installed and added to your PATH. Verify with:
```bash
ffmpeg -version
```

### "CUDA not available"
If you want GPU support, ensure you have:
- NVIDIA GPU
- NVIDIA drivers installed
- CUDA 11.8+ installed
- PyTorch with CUDA support installed

### "No speech detected"
- Check audio quality of the video
- Verify the correct language is specified
- Try a larger model: `--model-size medium`

### Slow performance
- Try a smaller model: `--model-size tiny`
- Use GPU if available: `--device cuda`
- Reduce beam size: `--beam-size 1`

## System Requirements

### Minimum
- 2GB RAM
- CPU: Modern processor
- Storage: ~2-3GB for model files (cached after first run)

### Recommended for GPU
- 4GB+ VRAM for NVIDIA GPU
- CUDA Compute Capability 3.0+

### Disk Space
Model files are cached in `~/.cache/huggingface/`:
- tiny: ~300 MB
- base: ~600 MB
- small: ~2 GB
- medium: ~5 GB
- large: ~3 GB

## How It Works

1. **Load Video**: Opens the video file and extracts audio
2. **Initialize Model**: Loads the specified Whisper model
3. **Transcribe**: Converts speech to text with timing information
4. **Format**: Converts timestamps to SRT format
5. **Save**: Writes subtitle file with same name as video

## License

This script uses OpenAI's Whisper model. See their license for details.

## Contributing

Feel free to submit issues and enhancement requests!

## Support

For issues with:
- **faster-whisper**: https://github.com/guillaumekln/faster-whisper
- **Whisper**: https://github.com/openai/whisper
- **FFmpeg**: https://ffmpeg.org/

---

**Happy subtitle generating! 🎬**

# AutoSub - Automatic Subtitle Generator

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A professional Python application to automatically generate subtitle files (.srt) from video files (.mp4, .mkv, etc.) using OpenAI's Whisper model via the faster-whisper library. **Runs entirely offline on your local machine.**

## Features

- ✅ **Offline Processing**: No cloud API calls or internet connection required
- ✅ **Fast Transcription**: Uses faster-whisper for optimized CPU performance
- ✅ **GPU Support**: Automatically detects and uses CUDA if available
- ✅ **Language Detection**: Auto-detect or manually specify language
- ✅ **Multiple Video Formats**: Supports .mp4, .mkv, .avi, .mov, .flv, .wmv
- ✅ **Standard SRT Format**: Generates properly formatted subtitle files
- ✅ **Dual Interface**: Both GUI and command-line interfaces
- ✅ **Cross-Platform**: Works on Windows, macOS, and Linux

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

### 3. Install the package

```bash
# Install from source with development dependencies
pip install -e .

# Or install from PyPI (when published)
pip install autosub
```

## Quick Start

### GUI Mode (Recommended for most users)

Simply run:

```bash
python -m autosub
```

Or use the packaged launcher after installation:

```bash
autosub-gui
```

The GUI will open with a user-friendly interface to:
1. Select your video file
2. Choose output folder and filename
3. Generate subtitles

### CLI Mode (For batch processing)

```bash
# Basic usage (auto-detect language)
python -m autosub cli video.mp4

# Specify language and model size
python -m autosub cli video.mp4 --language en --model-size small

# Force CPU usage
python -m autosub cli video.mp4 --device cpu

# Custom output path
python -m autosub cli video.mp4 --output subtitles.srt
```

Or use the packaged launcher after installation:

```bash
autosub-cli video.mp4 [options]
```

## Usage Examples

### CLI Examples

```bash
# Generate subtitles for Vietnamese video (auto-detect)
python -m autosub cli my_video.mp4

# Generate English subtitles with small model (faster)
python -m autosub cli english_video.mkv --language en --model-size small

# Use base model with CPU (more accurate)
python -m autosub cli video.mp4 --model-size base --device cpu

# Generate with custom output path
python -m autosub cli video.mp4 --output subtitles/my_video.srt

# Use larger model for better accuracy (slower)
python -m autosub cli video.mp4 --model-size large --beam-size 10
```

### Python API

```python
from autosub import transcribe_video

# Generate subtitles with default settings
output_path = transcribe_video("video.mp4")

# Custom settings
output_path = transcribe_video(
    video_path="video.mp4",
    output_srt_path="custom_output.srt",
    model_size="base",
    language="en",
    device="cpu",
    verbose=True
)
```

## Configuration Options

### CLI Arguments

| Argument | Short | Description | Default |
|----------|-------|-------------|---------|
| `--output` | `-o` | Output path for SRT file | Same as video name |
| `--language` | `-l` | Language code (e.g., 'en', 'vi', 'es') or 'auto' | 'vi' |
| `--model-size` | `-m` | Model size: tiny, base, small, medium, large | 'base' |
| `--device` | `-d` | Device: 'cpu' or 'cuda' | Auto-detected |
| `--beam-size` | `-b` | Beam size (higher = more accurate but slower) | 5 |
| `--compute-type` | - | Compute type: auto, float32, float16, int8 | 'auto' |
| `--max-words-per-line` | - | Maximum words per subtitle entry, 0 means unlimited | 0 |

### Model Sizes

| Size | RAM | Speed | Accuracy |
|------|-----|-------|----------|
| tiny | 1GB | Very Fast | Low |
| base | 1GB | Fast | Good |
| small | 2GB | Medium | Better |
| medium | 5GB | Slow | Very Good |
| large | 10GB | Very Slow | Excellent |

## Troubleshooting

### "FFmpeg not found"
- **Windows**: Download from https://ffmpeg.org/download.html and add to PATH
- **macOS**: Run `brew install ffmpeg`
- **Linux**: Run `sudo apt-get install ffmpeg`

### "No module named 'faster_whisper'"
```bash
pip install faster-whisper
```

### "CUDA not available" / Want GPU acceleration
```bash
# Install CUDA-enabled PyTorch
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Then run with --device cuda
python -m autosub cli video.mp4 --device cuda
```

### "ModuleNotFoundError" / Import errors
Ensure you're in the virtual environment:
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Poor transcription quality
- Try a larger model: `--model-size medium` or `--model-size large`
- Ensure good audio quality in the video
- Specify correct language: `--language en`
- Increase beam size: `--beam-size 10`

## Project Structure

```
autosub/
├── src/autosub/              # Main package
│   ├── core/                 # Core transcription logic
│   │   └── transcriber.py    # Speech-to-text module
│   ├── gui/                  # GUI application
│   │   ├── application.py    # Main window
│   │   └── dialogs.py        # Dialog components
│   └── cli/                  # CLI interface
│       └── cli.py            # Command-line module
├── tests/                    # Unit tests
├── docs/                     # Documentation
├── scripts/                  # Utility scripts
├── pyproject.toml            # Modern Python packaging
├── setup.py                  # Legacy packaging support
├── requirements.txt          # Dependencies list
└── README.md                 # This file
```

## Development

### Setup Development Environment

```bash
pip install -e ".[dev]"
```

### Run Tests

```bash
pytest tests/
pytest tests/ --cov=src/autosub --cov-report=html
```

### Code Quality

```bash
# Format code
black src/

# Check style
flake8 src/

# Type checking
mypy src/
```

## Performance Tips

1. **First Run**: The first transcription will be slow as the model downloads (~140MB for base model)
2. **GPU Usage**: If available, GPU can provide 5-10x speedup
3. **Model Selection**: 
   - Use `tiny` or `base` for speed
   - Use `medium` or `large` for accuracy
4. **Beam Size**: Higher values improve accuracy but slow down processing
5. **Compute Type**: `float16` offers good balance between speed and accuracy

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Credits

- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) - Fast Whisper implementation
- [OpenAI Whisper](https://github.com/openai/whisper) - Speech-to-text model
- [customtkinter](https://github.com/TomSchimansky/CustomTkinter) - Modern GUI framework

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues, questions, or suggestions, please visit the [GitHub Issues](https://github.com/mando/autosub/issues) page.

---

**Made with ❤️ for content creators and developers**

# AutoSub - Professional Subtitle Generator

A production-ready Python application for automatic subtitle generation from video files using offline speech-to-text processing.

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/mando/autosub.git
cd autosub

# Create virtual environment
python -m venv venv

# Activate it
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Install package
pip install -e .
```

### Usage

**GUI Mode** (Recommended for most users):
```bash
python -m autosub
```

**CLI Mode** (For batch processing):
```bash
python -m autosub cli video.mp4 --language en
```

## 📚 Documentation

- **[README.md](docs/README.md)** - Full documentation and features
- **[Installation Guide](docs/INSTALLATION.md)** - Detailed setup instructions  
- **[API Reference](docs/API.md)** - Python API documentation
- **[CLI Reference](docs/CLI.md)** - Command-line usage guide
- **[Architecture](docs/ARCHITECTURE.md)** - System design and structure

## 📁 Project Structure

```
autosub/
├── src/autosub/              # Main package (installable)
│   ├── core/                 # Core transcription logic
│   ├── gui/                  # GUI application
│   └── cli/                  # Command-line interface
├── tests/                    # Unit tests
├── docs/                     # Documentation
├── scripts/                  # Launcher scripts
├── pyproject.toml            # Modern packaging
├── setup.py                  # Legacy packaging
└── requirements.txt          # Dependencies
```

## ✨ Features

✅ **Offline Processing** - No cloud API, runs on local machine  
✅ **Fast Transcription** - Uses optimized faster-whisper library  
✅ **GPU Support** - Automatically detects CUDA for 5-10x speedup  
✅ **Language Detection** - Auto-detect or manually specify language  
✅ **Multiple Formats** - Supports MP4, MKV, AVI, MOV, FLV, WMV  
✅ **GUI & CLI** - User-friendly interface and batch processing  
✅ **Cross-Platform** - Works on Windows, macOS, Linux  

## 🔧 Requirements

- **Python 3.8+**
- **FFmpeg** (for audio extraction)

## 📊 Performance

| Model | RAM | Speed | Accuracy |
|-------|-----|-------|----------|
| tiny | 1GB | ⚡⚡⚡ | Low |
| base | 1GB | ⚡⚡ | Good |
| small | 2GB | ⚡ | Better |
| medium | 5GB | 🐌 | Very Good |
| large | 10GB | 🐌🐌 | Excellent |

## 🎯 Use Cases

- **Content Creators**: Generate subtitles for YouTube videos
- **Educators**: Create captions for educational videos
- **Translators**: Generate subtitle tracks for localization
- **Developers**: Integrate subtitle generation into applications
- **Batch Processing**: Process multiple videos automatically

## 💡 Examples

### GUI Application
Simply run `python -m autosub` and use the intuitive interface to:
1. Select video file
2. Choose output location
3. Click Generate

### CLI for Batch Processing
```bash
# Process a single video
python -m autosub cli video.mp4

# With options
python -m autosub cli video.mkv --language en --model-size small

# Batch process
for video in *.mp4; do
    python -m autosub cli "$video"
done
```

### Python API
```python
from autosub import transcribe_video

output_path = transcribe_video(
    "video.mp4",
    language="en",
    model_size="base"
)
print(f"Subtitles saved to: {output_path}")
```

## 🏗️ Architecture

**Core Module** (`autosub.core`)
- Pure transcription logic
- Independent of UI
- Easy to integrate

**GUI Module** (`autosub.gui`)
- customtkinter-based interface
- Threading for responsive UI
- Modal dialogs for user feedback

**CLI Module** (`autosub.cli`)
- argparse-based command-line
- Batch processing support
- Exit codes for scripting

## 🧪 Testing

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=src/autosub --cov-report=html
```

## 📦 Installation Methods

### Method 1: Development Installation (Recommended)
```bash
pip install -e .
```

### Method 2: Standard Installation
```bash
pip install .
```

### Method 3: From Requirements
```bash
pip install -r requirements.txt
```

### Method 4: From PyPI (When Published)
```bash
pip install autosub
```

## 🔗 Entry Points

After installation, you can use:

```bash
# Run GUI
python -m autosub
autosub-gui

# Run CLI
python -m autosub cli video.mp4
autosub-cli video.mp4

# Run as module
python -m autosub
```

## 🚨 Troubleshooting

### FFmpeg not found
```bash
# Windows: Download from ffmpeg.org or use Chocolatey
choco install ffmpeg

# macOS
brew install ffmpeg

# Linux
sudo apt-get install ffmpeg
```

### Virtual environment issues
```bash
# Create new environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Module not found
```bash
# Ensure in correct directory and venv activated
pip install -e .
```

## 📝 License

MIT License - See [LICENSE](LICENSE) file for details

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📞 Support

- **Documentation**: See [docs/README.md](docs/README.md)
- **Issues**: [GitHub Issues](https://github.com/mando/autosub/issues)
- **Q&A**: [GitHub Discussions](https://github.com/mando/autosub/discussions)

## 🎬 Made for Content Creators

AutoSub makes subtitle generation painless, allowing creators to focus on content.

**Questions?** Check the [documentation](docs/README.md) or open an issue!

---

**Version 1.0.0** | **MIT License** | **Open Source**

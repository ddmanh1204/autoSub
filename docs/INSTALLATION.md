# Installation and Setup Guide

## Prerequisites

Before installing AutoSub, ensure you have:
- **Python 3.8 or higher**
- **FFmpeg** installed and in your system PATH
- **pip** (comes with Python)

## Step-by-Step Installation

### 1. Install FFmpeg

**Windows:**
- Download from https://ffmpeg.org/download.html
- Or use Chocolatey: `choco install ffmpeg`
- Verify: Open Command Prompt and run `ffmpeg -version`

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

### 2. Clone/Download AutoSub

```bash
git clone https://github.com/mando/autosub.git
cd autosub
```

### 3. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install AutoSub

**Development Installation (Recommended):**
```bash
pip install -e .
```

**Standard Installation:**
```bash
pip install .
```

**Or from requirements.txt:**
```bash
pip install -r requirements.txt
```

### 5. Verify Installation

Test the installation:

```bash
# Test CLI
python -m autosub cli --help

# Test GUI
python -m autosub
```

## Optional: GPU Support

To enable GPU acceleration (NVIDIA CUDA):

```bash
# Install CUDA-enabled PyTorch
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Verify GPU support
python -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

## Running AutoSub

### GUI Mode
```bash
python -m autosub
# Or
python -m autosub gui
```

### CLI Mode
```bash
python -m autosub cli video.mp4
```

## Development Setup

To set up a development environment:

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/

# Check code quality
black src/
flake8 src/
mypy src/
```

## Troubleshooting

### Python not found
- Ensure Python is installed and added to PATH
- Use `python3` instead of `python` on macOS/Linux

### FFmpeg not found
```bash
# Test FFmpeg
ffmpeg -version

# If not found, reinstall and ensure it's in PATH
```

### Module import errors
- Verify virtual environment is activated
- Run `pip install -e .` again

### GUI window won't open
- Ensure `customtkinter` is installed: `pip install customtkinter`
- Check Python version: `python --version`

### CUDA/GPU issues
- Check PyTorch installation: `python -c "import torch; print(torch.cuda.is_available())"`
- Reinstall with correct CUDA version from https://pytorch.org

## Next Steps

1. **Read the main README**: See [README.md](README.md) for features and usage
2. **Try the CLI**: `python -m autosub cli --help`
3. **Use the GUI**: `python -m autosub`
4. **Check examples**: See example files in `src/autosub/`

## Getting Help

- Check the [README](README.md) for common issues
- Review GitHub [Issues](https://github.com/mando/autosub/issues)
- Check [existing discussions](https://github.com/mando/autosub/discussions)

---

**Happy subtitle generating! 🎬**

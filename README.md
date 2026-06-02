# AutoSub — Offline Subtitle Generator

AutoSub is a polished Python application that generates subtitle files (`.srt`) from video files (`.mp4`, `.mkv`, etc.) using the faster-whisper library. It runs entirely offline and supports both a modern GUI and a flexible command-line interface.

## Key Features

- ✅ **Offline transcription**: No cloud APIs required
- ✅ **Whisper-based speech recognition** via `faster-whisper`
- ✅ **GPU-aware**: Uses CUDA automatically when available
- ✅ **Language detection**: Auto-detect or specify language manually
- ✅ **Multiple video formats**: `.mp4`, `.mkv`, `.avi`, `.mov`, `.flv`, `.wmv`
- ✅ **SRT output**: Standard `.srt` subtitle formatting
- ✅ **Dual interface**: GUI and CLI both supported

## Requirements

- **Python 3.8+**
- **FFmpeg** installed and available on `PATH`
  - Windows: install from https://ffmpeg.org/download.html or `choco install ffmpeg`
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt-get install ffmpeg`

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/mando/autosub.git
cd autosub
```

### 2. Create a virtual environment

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
pip install -e .
```

### Optional GPU dependencies

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## Usage

### GUI mode (recommended)

```bash
python -m autosub
```

### CLI mode

```bash
python -m autosub cli <video_file> [options]
```

### Example CLI command

```bash
python -m autosub cli input.mp4 \
  --language en \
  --model-size base \
  --device cpu \
  --output subtitles/output.srt \
  --beam-size 5
```

## CLI Options

- `--output`, `-o` — custom output SRT path
- `--language`, `-l` — language code or `auto`
- `--model-size`, `-m` — `tiny`, `base`, `small`, `medium`, `large`
- `--device`, `-d` — `cpu` or `cuda`
- `--beam-size`, `-b` — beam size for decoding
- `--compute-type` — `auto`, `float32`, `float16`, `int8`

## Python API

```python
from autosub.core import transcribe_video

output_path = transcribe_video(
    video_path="input.mp4",
    output_srt_path="output.srt",
    model_size="base",
    language="en",
    device="cpu",
    beam_size=5,
    verbose=True,
)
print(f"Subtitles saved to: {output_path}")
```

## Recommended workflow

1. Use GUI for single videos: `python -m autosub`
2. Use CLI for batch processing: `python -m autosub cli <video>`
3. Use `--language auto` for detection or specify your target language
4. Use `--model-size small` or `base` for a good speed/accuracy tradeoff

## Troubleshooting

### FFmpeg not found

Verify FFmpeg is installed and accessible:

```bash
ffmpeg -version
```

### CUDA not available

If you want GPU acceleration, install CUDA-enabled PyTorch and run with `--device cuda`.

### No speech detected

- Check your video audio quality
- Try a larger model like `medium` or `large`
- Specify the language explicitly instead of `auto`

### Slow performance

- Use `--model-size tiny` or `base`
- Use `--device cuda` if available
- Reduce `--beam-size` to `1` or `3`

## Project structure

```
src/autosub/
├── core/       # Transcription engine
├── gui/        # GUI application
├── cli/        # Command-line interface
└── __init__.py # Package entry points
```

## Additional documentation

- `docs/README.md` — detailed user guide
- `docs/INSTALLATION.md` — installation instructions
- `docs/ARCHITECTURE.md` — architecture overview
- `docs/API.md` — API reference
- `docs/CLI.md` — CLI reference

## License

MIT License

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

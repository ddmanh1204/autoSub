# AutoSub

AutoSub generates `.srt` subtitle files from video files using
`faster-whisper`. It runs locally, supports a CustomTkinter GUI, and also
provides a CLI for scripted or batch transcription.

## Features

- Offline transcription with `faster-whisper`
- GUI and CLI entry points backed by the same core engine
- CUDA auto-detection when `torch` is installed
- Language auto-detection or explicit language selection
- SRT output for `.mp4`, `.mkv`, `.avi`, `.mov`, `.flv`, and `.wmv`
- Optional splitting into shorter subtitle entries with `--max-words-per-line`

## Requirements

- Python 3.8+
- FFmpeg available on `PATH`

## Install

```bash
python -m venv venv
venv\Scripts\activate
pip install -e .
```

On macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e .
```

Optional GPU support:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## Use

Launch the GUI:

```bash
python -m autosub
```

Run the CLI:

```bash
python -m autosub cli video.mp4 --language en --model-size base
```

Useful CLI options:

```bash
python -m autosub cli video.mp4 --language auto
python -m autosub cli video.mp4 --output subtitles.srt
python -m autosub cli video.mp4 --device cpu
python -m autosub cli video.mp4 --max-words-per-line 10
```

## Python API

```python
from autosub.core import transcribe_video

output_path = transcribe_video(
    video_path="video.mp4",
    output_srt_path="video.srt",
    model_size="base",
    language="en",
    device="cpu",
    max_words_per_line=10,
)
```

## Project Layout

```text
src/autosub/
├── core/       # transcription and SRT generation
├── gui/        # CustomTkinter interface
├── cli/        # argparse command-line interface
└── __main__.py # python -m autosub entry point
```

Additional docs live in `docs/`.

## Build For Windows

To create a one-file Windows app:

```powershell
.\scripts\build_windows.ps1
```

The output is `dist\AutoSub.exe`. Copy that file to the other Windows device.
See `docs/WINDOWS_BUILD.md` for details.

If PowerShell blocks the script because it is not signed:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\build_windows.ps1
```

## Build For macOS

Build the macOS version on a Mac. PyInstaller builds are OS-specific, so the
Windows `.exe` cannot run on macOS.

```bash
cd autoSub
chmod +x scripts/build_app.sh
./scripts/build_app.sh
```

The output is:

```text
dist/AutoSub
```

Run it with:

```bash
./dist/AutoSub
```

Install FFmpeg on the Mac before transcribing videos:

```bash
brew install ffmpeg
```

## Development

```bash
pip install -e ".[dev]"
pytest
black src tests
```

## License

MIT

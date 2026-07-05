# Windows Build

Use this when you want to copy AutoSub to another Windows computer as an app
single executable.

## Build

From the repo root:

```powershell
.\scripts\build_windows.ps1
```

The build output is:

```text
dist\AutoSub.exe
```

Copy `dist\AutoSub.exe` to the other Windows device.

This is a PyInstaller one-file build. It may start a little slower than the
folder build because it extracts bundled files to a temporary directory when it
launches.

## Requirements On The Other Device

- Windows 10/11
- FFmpeg installed and available on `PATH`
- Internet access on first transcription, unless the Whisper model is already
  cached

The app downloads/caches Whisper models through `faster-whisper` on first use.

## Python Wheel

If the other device has Python installed and you only want a Python package:

```powershell
python -m pip install build
python -m build
```

Then copy the `.whl` from `dist` and install it on the other device:

```powershell
python -m pip install autosub-1.0.0-py3-none-any.whl
autosub-gui
```

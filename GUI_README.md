# ManDo Lazy App - GUI Version

A modern desktop application for automatic subtitle generation with a clean, intuitive interface built with customtkinter and faster-whisper.

## Features

✅ **Modern GUI Interface** - Built with customtkinter for a sleek, native look  
✅ **Auto-fill Functionality** - Automatically extracts folder and filename from selected video  
✅ **Non-blocking Processing** - Transcription runs in background thread, GUI stays responsive  
✅ **Real-time Feedback** - Processing, success, and failure dialogs with clear status  
✅ **File Integration** - Open generated SRT files directly from the success dialog  
✅ **Error Handling** - Informative error messages when things go wrong  

## Installation

### 1. Install Dependencies

```bash
# Activate virtual environment first
source venv/Scripts/activate  # or: .\venv\Scripts\activate (Windows)

# Install all dependencies including customtkinter
pip install -r requirements.txt
```

### 2. Install FFmpeg

FFmpeg is required to extract audio from videos.

**Windows:**
```bash
choco install ffmpeg
# or download from https://ffmpeg.org/download.html
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt-get install ffmpeg
```

## Usage

### Run the GUI Application

```bash
python gui_app.py
```

Or on macOS/Linux:
```bash
python3 gui_app.py
```

### How to Use

1. **Select Source Video**
   - Click "Browse" next to "Source video:"
   - Choose your .mp4 or .mkv video file
   - The app automatically fills "Output folder" and "File name"

2. **Adjust Settings (Optional)**
   - Change the output folder if desired
   - Change the subtitle filename if desired

3. **Generate Subtitles**
   - Click "Generate" button
   - A processing dialog appears while transcription runs
   - The window stays responsive during processing

4. **Result**
   - **Success**: Opens a dialog with options to view the file or close
   - **Error**: Shows an error dialog with details

## User Interface

### Main Window
- Clean form layout with input fields
- "ManDo Lazy App 1" branding at bottom left
- Cancel and Generate buttons

### Processing Dialog
- Shows "Generating srt file ..." message
- Animated progress bar
- Cancel button to stop processing

### Success Dialog
- "SUCCESSFULLY!" message in green
- "Open srt file" button to view the generated subtitle
- "Close" button

### Failure Dialog
- "FAILED!" message in red
- Error details displayed
- "Close" button

## Command-Line Alternative

If you prefer to use the command-line version:

```bash
python generate_subtitles.py video.mp4
python generate_subtitles.py video.mp4 --language en --model-size small
```

See [README.md](README.md) for full command-line documentation.

## Architecture

The application follows clean object-oriented design:

```
MainWindow
├── setup_ui()           # Main form layout
├── browse_video()       # File selection with auto-fill
├── browse_folder()      # Folder selection
├── start_generation()   # Validation and processing
└── on_transcription_complete()  # Handle results

ProcessingDialog
├── run_transcription()  # Background thread
└── cancel_processing()  # User cancellation

SuccessDialog
├── open_file()         # Launch default editor

FailureDialog
└── Display error info
```

## Troubleshooting

**"No module named 'customtkinter'"**
```bash
pip install customtkinter>=5.0.0
```

**"FFmpeg not found"**
- Verify FFmpeg is installed: `ffmpeg -version`
- Make sure it's in your PATH

**Application freezes**
- This shouldn't happen - transcription runs in background
- Check terminal output for errors

**Can't open SRT file**
- Windows: Make sure a text editor is set as default for .srt files
- macOS/Linux: Install a text editor (nano, gedit, etc.)

## Performance

- **First run**: Model downloads (~500MB-3GB)
- **Processing speed**: Depends on video length and CPU/GPU
- **Memory usage**: ~1GB minimum, more for larger models

## Model Information

Uses the **base** model from faster-whisper:
- Good balance of accuracy and speed
- ~74M parameters
- ~500MB disk space

Supports all languages that Whisper supports.

## License

Uses OpenAI's Whisper model. See their license for details.

---

**Created for easy subtitle generation - No API keys, no internet required!**

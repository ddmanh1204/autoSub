# Architecture Overview

AutoSub is structured as a professional Python package with clear separation of concerns.

## Project Structure

```
autosub/
├── src/autosub/                   # Main package (installable)
│   ├── __init__.py               # Package initialization
│   ├── __main__.py               # Entry point for "python -m autosub"
│   │
│   ├── core/                     # Core transcription logic (non-UI)
│   │   ├── __init__.py
│   │   └── transcriber.py        # Main transcription module
│   │       ├── format_timestamp()
│   │       ├── detect_device()
│   │       ├── validate_video_file()
│   │       ├── extract_audio_frame()
│   │       └── transcribe_video()  # Main API
│   │
│   ├── gui/                      # GUI application (customtkinter)
│   │   ├── __init__.py
│   │   ├── application.py        # MainWindow class
│   │   │   ├── MainWindow(CTk)
│   │   │   ├── setup_ui()
│   │   │   ├── create_file_input()
│   │   │   ├── create_folder_input()
│   │   │   ├── create_text_input()
│   │   │   ├── browse_video()
│   │   │   ├── browse_folder()
│   │   │   ├── start_generation()
│   │   │   └── on_transcription_complete()
│   │   │
│   │   └── dialogs.py            # Dialog windows
│   │       ├── ProcessingDialog   # Shows during transcription
│   │       ├── SuccessDialog      # Shows on success
│   │       └── FailureDialog      # Shows on error
│   │
│   └── cli/                      # Command-line interface
│       ├── __init__.py
│       └── cli.py                # CLI module
│           └── main()            # CLI entry point
│
├── tests/                        # Unit tests (pytest)
│   ├── __init__.py
│   ├── test_transcriber.py
│   ├── test_gui.py
│   └── test_cli.py
│
├── docs/                         # Documentation
│   ├── README.md                 # Main documentation
│   ├── INSTALLATION.md           # Setup guide
│   ├── ARCHITECTURE.md           # This file
│   ├── API.md                    # API documentation
│   └── CLI.md                    # CLI reference
│
├── scripts/                      # Utility scripts
│   ├── run_gui.sh / run_gui.bat
│   └── run_cli.sh / run_cli.bat
│
├── pyproject.toml               # Modern packaging configuration
├── setup.py                     # Legacy packaging (backward compatibility)
├── MANIFEST.in                  # Package data specification
├── .gitignore                   # Git ignore rules
├── requirements.txt             # Dependencies list
└── requirements-gpu.txt         # Optional GPU dependencies
```

## Module Architecture

### 1. Core Module (`autosub.core`)

**Responsibility**: Transcription logic, video processing

**Key Components**:
- **transcriber.py**: Main transcription module
  - `format_timestamp()`: Convert seconds to SRT format
  - `detect_device()`: Auto-detect CUDA availability
  - `validate_video_file()`: Validate input files
  - `extract_audio_frame()`: Check for audio stream
  - `transcribe_video()`: Main API function

**Dependencies**:
- faster-whisper (offline speech-to-text)
- opencv-python (video processing)
- numpy (numerical operations)

**No dependencies on**: GUI, CLI

### 2. GUI Module (`autosub.gui`)

**Responsibility**: User interface for interactive use

**Key Components**:
- **application.py**: Main window
  - `MainWindow(ctk.CTk)`: Main application window
  - Input fields for video, output folder, filename
  - Auto-fill functionality
  - Validation and file dialogs

- **dialogs.py**: Modal dialogs
  - `ProcessingDialog`: Shows during transcription (with threading)
  - `SuccessDialog`: Shows on successful completion
  - `FailureDialog`: Shows on error

**Design Patterns**:
- **Threading**: Background transcription prevents UI freezing
- **Callbacks**: Async completion handling
- **Modal dialogs**: User feedback without main window blocking
- **Event binding**: File dialog handlers

**Dependencies**:
- customtkinter (modern GUI)
- tkinter (standard library)
- autosub.core.transcriber

### 3. CLI Module (`autosub.cli`)

**Responsibility**: Command-line interface for batch processing

**Key Components**:
- **cli.py**: CLI entry point
  - `main()`: argparse-based CLI
  - Argument parsing for all options
  - Calls `transcribe_video()` from core

**Dependencies**:
- argparse (standard library)
- autosub.core.transcriber

## Data Flow

### GUI Mode
```
User selects video
    ↓
MainWindow.browse_video() → filedialog
    ↓
MainWindow.start_generation() → validation
    ↓
ProcessingDialog.run_transcription() (background thread)
    ↓
transcriber.transcribe_video() [core module]
    ↓
faster-whisper processes video
    ↓
SRT file generated
    ↓
ProcessingDialog.on_complete() callback
    ↓
SuccessDialog or FailureDialog
```

### CLI Mode
```
User runs: python -m autosub cli video.mp4 [options]
    ↓
cli.main() parses arguments
    ↓
cli.main() calls transcriber.transcribe_video()
    ↓
transcriber processes video
    ↓
SRT file generated
    ↓
Exit with status code
```

## Threading Model

- **GUI Mode**: 
  - Main thread: UI rendering, event handling
  - Worker thread: Transcription (daemon thread)
  - Communication: `after()` callback mechanism

- **CLI Mode**: 
  - Single thread: Blocking transcription

## Design Decisions

### 1. Modular Architecture
- **Core** module is completely independent of UI
- CLI and GUI are separate concerns
- Easy to add new interfaces (web API, etc.)

### 2. Modern Packaging
- Uses `pyproject.toml` for modern Python packaging
- `setup.py` for backward compatibility
- Entry points allow easy command installation

### 3. Threading in GUI
- Background transcription prevents UI freezing
- Automatic dialog cleanup ensures smooth transitions
- Thread-safe callbacks with `after()` method

### 4. Error Handling
- Validation at each step
- Clear error messages to users
- Proper exception propagation

## Dependencies

### Core Dependencies
```
faster-whisper>=1.0.2    # Speech-to-text
opencv-python>=4.8.0    # Video processing
numpy>=2.0.0            # Numerical operations
customtkinter>=5.0.0    # GUI (only for GUI mode)
```

### System Dependencies
- FFmpeg (required for audio extraction)

### Optional Dependencies
```
torch>=2.0              # GPU acceleration
pytest>=7.0             # Testing
black>=23.0             # Code formatting
mypy>=1.0               # Type checking
```

## Extensibility

### Adding a New Interface
1. Create new module in `src/autosub/`
2. Import `transcribe_video` from core
3. Implement interface using core functionality
4. Add entry point in `pyproject.toml`

### Example: Adding Web API
```python
# src/autosub/api/server.py
from autosub.core import transcribe_video
# Implement Flask/FastAPI endpoints
```

## Performance Considerations

1. **Model Loading**: ~2-5 seconds first run
2. **Video Processing**: Depends on video length and model size
3. **Memory**: 1-10GB depending on model
4. **GPU**: 5-10x faster if CUDA available

## Testing Strategy

- **Unit tests**: Core module functionality
- **Integration tests**: GUI components
- **CLI tests**: Command-line parsing and execution

## Version Management

- Version stored in: `src/autosub/__init__.py`
- Published to `pyproject.toml` and `setup.py`
- Follows semantic versioning

---

**For API documentation**, see [API.md](API.md)
**For CLI reference**, see [CLI.md](CLI.md)

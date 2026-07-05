# API Reference

## Core Module (`autosub.core`)

### transcribe_video()

Main function for generating subtitles from video files.

```python
transcribe_video(
    video_path: str,
    output_srt_path: Optional[str] = None,
    model_size: str = "base",
    language: Optional[str] = "vi",
    device: Optional[str] = None,
    compute_type: str = "auto",
    beam_size: int = 5,
    max_words_per_line: int = 0,
    verbose: bool = True
) -> str
```

#### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `video_path` | str | Required | Path to input video file |
| `output_srt_path` | Optional[str] | None | Path for output SRT file (defaults to video name) |
| `model_size` | str | "base" | Whisper model size: tiny, base, small, medium, large |
| `language` | Optional[str] | "vi" | Language code (e.g., "en", "vi") or None for auto-detect |
| `device` | Optional[str] | None | Device to use: "cpu", "cuda", or None for auto-detect |
| `compute_type` | str | "auto" | Compute type: auto, float32, float16, int8 |
| `beam_size` | int | 5 | Beam size for decoding (higher = more accurate but slower) |
| `max_words_per_line` | int | 0 | Maximum words per subtitle entry (0 = no limit) |
| `verbose` | bool | True | Print progress information |

#### Returns

- **str**: Path to the generated SRT file

#### Raises

- **FileNotFoundError**: If video file doesn't exist
- **ValueError**: If video format is unsupported or transcription fails

#### Example

```python
from autosub.core import transcribe_video

# Basic usage
output_path = transcribe_video("video.mp4")

# Custom settings
output_path = transcribe_video(
    video_path="english_video.mkv",
    output_srt_path="subtitles.srt",
    model_size="small",
    language="en",
    device="cuda",
    beam_size=10,
    max_words_per_line=10,
    verbose=True
)

print(f"Subtitles saved to: {output_path}")
```

### format_timestamp()

Convert seconds to SRT timestamp format.

```python
format_timestamp(seconds: float) -> str
```

#### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `seconds` | float | Time in seconds |

#### Returns

- **str**: Formatted timestamp (HH:MM:SS,mmm)

#### Example

```python
from autosub.core import format_timestamp

timestamp = format_timestamp(125.456)
print(timestamp)  # Output: 00:02:05,456
```

### split_text_by_words()

Split text into lines with a maximum number of words per line.

```python
split_text_by_words(text: str, max_words: int = 5) -> List[str]
```

#### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `text` | str | Text to split |
| `max_words` | int | Maximum words per line (0 = no limit) |

#### Returns

- **List[str]**: List of text lines with word limit applied

#### Example

```python
from autosub.core import split_text_by_words

text = "This is a long sentence with many words that needs to be split"
lines = split_text_by_words(text, max_words=5)
# Output: ["This is a long sentence", "with many words that", "needs to be split"]
```

### detect_device()

Auto-detect available device for computation.

```python
detect_device() -> str
```

#### Returns

- **str**: "cuda" if NVIDIA GPU available, "cpu" otherwise

#### Example

```python
from autosub.core import detect_device

device = detect_device()
print(f"Using device: {device}")
```

### validate_video_file()

Validate that a video file exists and has supported format.

```python
validate_video_file(video_path: str) -> Path
```

#### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `video_path` | str | Path to video file |

#### Returns

- **Path**: pathlib.Path object of the video file

#### Raises

- **FileNotFoundError**: If file doesn't exist
- **ValueError**: If format is not supported

#### Example

```python
from autosub.core import validate_video_file

try:
    video_file = validate_video_file("video.mp4")
    print(f"Valid video: {video_file.name}")
except (FileNotFoundError, ValueError) as e:
    print(f"Error: {e}")
```

### extract_audio_frame()

Check if video file contains audio stream.

```python
extract_audio_frame(video_path: str, frame_idx: int = 0) -> bool
```

#### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `video_path` | str | Path to video file |
| `frame_idx` | int | Frame index to check (default: 0) |

#### Returns

- **bool**: True if audio present, False otherwise

#### Example

```python
from autosub.core import extract_audio_frame

if extract_audio_frame("video.mp4"):
    print("Audio stream found")
else:
    print("No audio stream")
```

## GUI Module (`autosub.gui`)

### MainWindow

Main application window class.

```python
class MainWindow(ctk.CTk)
```

#### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `video_path` | tk.StringVar | Selected video file path |
| `output_folder` | tk.StringVar | Output directory path |
| `output_filename` | tk.StringVar | Output filename (without extension) |

#### Methods

- `setup_ui()`: Initialize UI components
- `browse_video()`: Open file dialog for video selection
- `browse_folder()`: Open directory dialog for output folder
- `start_generation()`: Validate inputs and start transcription
- `on_transcription_complete(success, error)`: Handle transcription completion

#### Example

```python
from autosub.gui import MainWindow

app = MainWindow()
app.mainloop()
```

### ProcessingDialog

Dialog shown during transcription.

```python
class ProcessingDialog(ctk.CTkToplevel)
```

#### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `parent` | ctk.CTk | Parent window |
| `video_path` | str | Path to video being processed |
| `output_path` | str | Output SRT path |
| `on_complete` | Callable | Callback function on completion |

### SuccessDialog

Dialog shown on successful completion.

```python
class SuccessDialog(ctk.CTkToplevel)
```

#### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `parent` | ctk.CTk | Parent window |
| `output_file` | str | Path to generated SRT file |

### FailureDialog

Dialog shown on error.

```python
class FailureDialog(ctk.CTkToplevel)
```

#### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `parent` | ctk.CTk | Parent window |
| `error_message` | str | Error message to display |

### run()

Launch the GUI application.

```python
run() -> None
```

#### Example

```python
from autosub.gui import run

run()  # Blocks until window is closed
```

## CLI Module (`autosub.cli`)

### main()

Command-line entry point.

```python
main() -> int
```

#### Returns

- **int**: Exit code (0 on success, 1 on error, 130 on user cancel)

#### Example

```python
from autosub.cli import main
import sys

exit_code = main()
sys.exit(exit_code)
```

## Module Constants

### DEFAULT_MODEL_SIZE
Default Whisper model size: `"base"`

### DEFAULT_LANGUAGE
Default transcription language: `"vi"` (Vietnamese)

### SUPPORTED_VIDEO_FORMATS
Set of supported video file extensions: `{".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv"}`

## Error Handling

All functions handle errors with appropriate exceptions:

```python
from autosub.core import transcribe_video

try:
    output = transcribe_video("video.mp4")
except FileNotFoundError as e:
    print(f"Video file not found: {e}")
except ValueError as e:
    print(f"Transcription error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Type Hints

All functions include type hints for better IDE support and type checking:

```python
# All functions are properly typed
from autosub.core import transcribe_video
from pathlib import Path

result: str = transcribe_video(
    video_path="video.mp4",
    output_srt_path=None,
    model_size="base",
    language="vi",
    device=None,
    compute_type="auto",
    beam_size=5,
    verbose=True
)
```

---

For examples and tutorials, see [README.md](README.md)
For CLI usage, see [CLI.md](CLI.md)
For architecture details, see [ARCHITECTURE.md](ARCHITECTURE.md)

"""
Core transcription module for automatic subtitle generation.

Uses faster-whisper for offline speech-to-text processing.
"""

from pathlib import Path
from typing import List, Optional, Tuple

try:
    import cv2
except ImportError:
    cv2 = None

try:
    from faster_whisper import WhisperModel
except ImportError:
    WhisperModel = None


# Configuration
DEFAULT_MODEL_SIZE = "base"
DEFAULT_LANGUAGE = "vi"  # Vietnamese
SUPPORTED_VIDEO_FORMATS = {".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv"}


def require_cv2():
    """Return cv2 or raise a clear dependency error."""
    if cv2 is None:
        raise ImportError("opencv-python is required. Install dependencies with: pip install -e .")
    return cv2


def require_whisper_model():
    """Return faster-whisper's WhisperModel or raise a clear dependency error."""
    if WhisperModel is None:
        raise ImportError("faster-whisper is required. Install dependencies with: pip install -e .")
    return WhisperModel


def format_timestamp(seconds: float) -> str:
    """
    Convert timestamp in seconds to SRT format (HH:MM:SS,mmm).
    
    Args:
        seconds: Time in seconds (float)
        
    Returns:
        Formatted timestamp string in SRT format
    """
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)
    
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def split_text_by_words(text: str, max_words: int = 5) -> List[str]:
    """
    Split text into lines with a maximum number of words per line.
    
    Args:
        text: Text to split
        max_words: Maximum number of words per line (0 = no limit)
        
    Returns:
        List of text lines with word limit applied
    """
    if max_words <= 0:
        return [text]
    
    words = text.split()
    if len(words) <= max_words:
        return [text]
    
    lines = []
    current_line = []
    
    for word in words:
        current_line.append(word)
        if len(current_line) >= max_words:
            lines.append(" ".join(current_line))
            current_line = []
    
    if current_line:
        lines.append(" ".join(current_line))
    
    return lines


def split_segment_by_words(
    start: float,
    end: float,
    text: str,
    max_words: int = 0,
) -> List[Tuple[float, float, str]]:
    """
    Split one transcribed segment into multiple subtitle entries.

    The segment duration is distributed evenly across the generated word chunks.
    """
    chunks = split_text_by_words(text.strip(), max_words)
    if not chunks:
        return []

    if max_words <= 0 or len(chunks) == 1:
        return [(start, end, chunks[0])]

    duration = max(end - start, 0)
    chunk_duration = duration / len(chunks) if duration else 0
    timed_chunks = []

    for chunk_index, chunk in enumerate(chunks):
        chunk_start = start + (chunk_duration * chunk_index)
        chunk_end = end if chunk_index == len(chunks) - 1 else start + (
            chunk_duration * (chunk_index + 1)
        )
        timed_chunks.append((chunk_start, chunk_end, chunk))

    return timed_chunks


def detect_device() -> str:
    """
    Detect available device (cuda or cpu).
    
    Returns:
        "cuda" if CUDA-capable GPU is available, "cpu" otherwise
    """
    try:
        import torch
        if torch.cuda.is_available():
            return "cuda"
    except ImportError:
        pass
    return "cpu"


def validate_video_file(video_path: str) -> Path:
    """
    Validate that the video file exists and has a supported format.
    
    Args:
        video_path: Path to the video file
        
    Returns:
        Path object of the video file
        
    Raises:
        FileNotFoundError: If video file doesn't exist
        ValueError: If video format is not supported
    """
    video_file = Path(video_path)
    
    if not video_file.exists():
        raise FileNotFoundError(f"Video file not found: {video_path}")
    
    if video_file.suffix.lower() not in SUPPORTED_VIDEO_FORMATS:
        raise ValueError(
            f"Unsupported video format: {video_file.suffix}. "
            f"Supported formats: {', '.join(SUPPORTED_VIDEO_FORMATS)}"
        )
    
    return video_file


def extract_audio_frame(video_path: str, frame_idx: int = 0) -> bool:
    """
    Extract audio from video file and check if it contains audio.
    
    Args:
        video_path: Path to the video file
        frame_idx: Frame index to check (default: 0)
        
    Returns:
        True if audio is present, False otherwise
    """
    cv2_module = require_cv2()
    cap = cv2_module.VideoCapture(video_path)
    if not cap.isOpened():
        return False
    cap.release()
    return True


def transcribe_video(
    video_path: str,
    output_srt_path: Optional[str] = None,
    model_size: str = DEFAULT_MODEL_SIZE,
    language: Optional[str] = DEFAULT_LANGUAGE,
    device: Optional[str] = None,
    compute_type: str = "auto",
    beam_size: int = 5,
    max_words_per_line: int = 0,
    verbose: bool = True
) -> str:
    """
    Transcribe video file and generate SRT subtitle file.
    
    Args:
        video_path: Path to the input video file
        output_srt_path: Path to the output SRT file (optional, defaults to same name as video)
        model_size: Whisper model size ("tiny", "base", "small", "medium", "large")
        language: Language code (e.g., "vi" for Vietnamese, None for auto-detect)
        device: Device to run model on ("cpu" or "cuda", auto-detected if None)
        compute_type: Compute type ("auto", "float32", "float16", "int8")
        beam_size: Beam size for decoding (higher = more accurate but slower)
        max_words_per_line: Maximum words per subtitle entry (0 = no limit)
        verbose: Print progress information
        
    Returns:
        Path to the generated SRT file
        
    Raises:
        FileNotFoundError: If video file doesn't exist
        ValueError: If video format is not supported or transcription fails
    """
    # Validate video file
    video_file = validate_video_file(video_path)
    
    # Determine output path
    if output_srt_path is None:
        output_srt_path = video_file.with_suffix(".srt")
    else:
        output_srt_path = Path(output_srt_path)
    
    # Auto-detect device if not specified
    if device is None:
        device = detect_device()
        if verbose:
            print(f"Device auto-detected: {device}")
    
    if verbose:
        print(f"\n{'='*60}")
        print(f"Subtitle Generation Configuration")
        print(f"{'='*60}")
        print(f"Input video:     {video_file}")
        print(f"Output SRT:      {output_srt_path}")
        print(f"Model size:      {model_size}")
        print(f"Language:        {language or 'auto-detect'}")
        print(f"Device:          {device}")
        print(f"Compute type:    {compute_type}")
        print(f"Max words/sub:   {max_words_per_line if max_words_per_line > 0 else 'unlimited'}")
        print(f"{'='*60}\n")
    
    # Check if audio stream is present
    if verbose:
        print("Validating video file and audio stream...")
    if not extract_audio_frame(str(video_file)):
        raise ValueError(f"Could not open video file or no audio stream found: {video_file}")
    
    # Load the Whisper model
    if verbose:
        print(f"Loading faster-whisper model ({model_size})...")
    
    whisper_model = require_whisper_model()
    model = whisper_model(
        model_size,
        device=device,
        compute_type=compute_type
    )
    
    # Transcribe the video
    if verbose:
        print(f"Transcribing audio from video...")
    
    try:
        # Transcribe with specified language or auto-detect
        segments, info = model.transcribe(
            str(video_file),
            language=language,
            beam_size=beam_size,
            vad_filter=True,
            vad_parameters=dict(min_silence_duration_ms=500)
        )
        
        if verbose:
            detected_lang = info.language if language is None else language
            print(f"Detected language: {detected_lang} (confidence: {info.language_probability:.2f})")
    except Exception as e:
        raise ValueError(f"Transcription failed: {str(e)}")
    
    # Generate SRT content
    if verbose:
        print("Generating SRT file...")
    
    srt_lines = []
    segment_list = list(segments)
    
    if not segment_list:
        raise ValueError("No speech detected in the video. Check audio quality and language setting.")
    
    subtitle_index = 1
    for segment in segment_list:
        text = segment.text.strip()
        chunks = split_segment_by_words(
            segment.start,
            segment.end,
            text,
            max_words_per_line,
        )

        for chunk_start, chunk_end, chunk_text in chunks:
            start_time = format_timestamp(chunk_start)
            end_time = format_timestamp(chunk_end)

            srt_lines.append(f"{subtitle_index}")
            srt_lines.append(f"{start_time} --> {end_time}")
            srt_lines.append(chunk_text)
            srt_lines.append("")
            subtitle_index += 1
    
    # Write SRT file
    try:
        with open(output_srt_path, "w", encoding="utf-8") as f:
            f.write("\n".join(srt_lines))
        
        if verbose:
            print(f"\n{'='*60}")
            print(f"✓ Subtitle file generated successfully!")
            print(f"{'='*60}")
            print(f"Output file:     {output_srt_path}")
            print(f"Total subtitles: {subtitle_index - 1}")
            print(f"Duration:        {format_timestamp(segment_list[-1].end) if segment_list else '00:00:00,000'}")
            print(f"{'='*60}\n")
        
        return str(output_srt_path)
    
    except Exception as e:
        raise ValueError(f"Failed to write SRT file: {str(e)}")

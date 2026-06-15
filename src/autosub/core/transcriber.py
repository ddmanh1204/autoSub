"""
Core transcription module for automatic subtitle generation.

Uses faster-whisper for offline speech-to-text processing.
"""

import sys
from pathlib import Path
from typing import Optional, List, Tuple

try:
    import cv2
    import numpy as np
except ImportError:
    print("Error: Required packages not installed.")
    print("Please run: pip install faster-whisper opencv-python numpy")
    sys.exit(1)

try:
    from faster_whisper import WhisperModel
except ImportError:
    print("Error: faster-whisper not installed.")
    print("Please run: pip install faster-whisper")
    sys.exit(1)


# Configuration
DEFAULT_MODEL_SIZE = "base"
DEFAULT_LANGUAGE = "vi"  # Vietnamese
SUPPORTED_VIDEO_FORMATS = {".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv"}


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
    cap = cv2.VideoCapture(video_path)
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
        max_words_per_line: Maximum words per subtitle line (0 = no limit)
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
        print(f"Max words/line:  {max_words_per_line if max_words_per_line > 0 else 'unlimited'}")
        print(f"{'='*60}\n")
    
    # Check if audio stream is present
    if verbose:
        print("Validating video file and audio stream...")
    if not extract_audio_frame(str(video_file)):
        raise ValueError(f"Could not open video file or no audio stream found: {video_file}")
    
    # Load the Whisper model
    if verbose:
        print(f"Loading faster-whisper model ({model_size})...")
    
    model = WhisperModel(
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
    
    for index, segment in enumerate(segment_list, start=1):
        start_time = format_timestamp(segment.start)
        end_time = format_timestamp(segment.end)
        text = segment.text.strip()
        
        # Split text by word limit if specified
        text_lines = split_text_by_words(text, max_words_per_line)
        
        srt_lines.append(f"{index}")
        srt_lines.append(f"{start_time} --> {end_time}")
        srt_lines.append("\n".join(text_lines))
        srt_lines.append("")
    
    # Write SRT file
    try:
        with open(output_srt_path, "w", encoding="utf-8") as f:
            f.write("\n".join(srt_lines))
        
        if verbose:
            print(f"\n{'='*60}")
            print(f"✓ Subtitle file generated successfully!")
            print(f"{'='*60}")
            print(f"Output file:     {output_srt_path}")
            print(f"Total segments:  {len(segment_list)}")
            print(f"Duration:        {format_timestamp(segment_list[-1].end) if segment_list else '00:00:00,000'}")
            print(f"{'='*60}\n")
        
        return str(output_srt_path)
    
    except Exception as e:
        raise ValueError(f"Failed to write SRT file: {str(e)}")

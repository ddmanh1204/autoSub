"""
Core transcription module initialization.
"""

from .transcriber import (
    format_timestamp,
    split_text_by_words,
    split_segment_by_words,
    detect_device,
    validate_video_file,
    extract_audio_frame,
    transcribe_video,
    DEFAULT_MODEL_SIZE,
    DEFAULT_LANGUAGE,
    SUPPORTED_VIDEO_FORMATS,
)

__all__ = [
    "format_timestamp",
    "split_text_by_words",
    "split_segment_by_words",
    "detect_device",
    "validate_video_file",
    "extract_audio_frame",
    "transcribe_video",
    "DEFAULT_MODEL_SIZE",
    "DEFAULT_LANGUAGE",
    "SUPPORTED_VIDEO_FORMATS",
]

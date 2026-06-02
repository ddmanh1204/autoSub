"""
Core transcription module initialization.
"""

from .transcriber import (
    format_timestamp,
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
    "detect_device",
    "validate_video_file",
    "extract_audio_frame",
    "transcribe_video",
    "DEFAULT_MODEL_SIZE",
    "DEFAULT_LANGUAGE",
    "SUPPORTED_VIDEO_FORMATS",
]

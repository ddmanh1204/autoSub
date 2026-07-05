"""
AutoSub - Automatic subtitle generator for videos.

Uses faster-whisper for offline speech-to-text processing.
"""

__version__ = "1.0.0"
__author__ = "ManDo"
__description__ = "Automatic subtitle generator from video files"

from .core import (
    transcribe_video,
    DEFAULT_MODEL_SIZE,
    DEFAULT_LANGUAGE,
    SUPPORTED_VIDEO_FORMATS,
)

__all__ = [
    "transcribe_video",
    "DEFAULT_MODEL_SIZE",
    "DEFAULT_LANGUAGE",
    "SUPPORTED_VIDEO_FORMATS",
    "__version__",
    "__author__",
    "__description__",
]

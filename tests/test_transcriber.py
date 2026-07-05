"""
Unit tests for core transcriber module.
"""

import pytest
from pathlib import Path
from autosub.core.transcriber import (
    format_timestamp,
    split_text_by_words,
    split_segment_by_words,
    detect_device,
    DEFAULT_MODEL_SIZE,
    DEFAULT_LANGUAGE,
    SUPPORTED_VIDEO_FORMATS,
)


class TestFormatTimestamp:
    """Test timestamp formatting functionality."""
    
    def test_basic_timestamp(self):
        """Test basic timestamp conversion."""
        result = format_timestamp(0.0)
        assert result == "00:00:00,000"
    
    def test_seconds_only(self):
        """Test timestamp with only seconds."""
        result = format_timestamp(5.0)
        assert result == "00:00:05,000"
    
    def test_minutes_and_seconds(self):
        """Test timestamp with minutes and seconds."""
        result = format_timestamp(65.5)
        assert result == "00:01:05,500"
    
    def test_hours_minutes_seconds(self):
        """Test full timestamp with hours."""
        result = format_timestamp(3665.123)
        assert result == "01:01:05,123"
    
    def test_large_timestamp(self):
        """Test large timestamp values."""
        result = format_timestamp(36000.999)  # 10 hours
        assert result == "10:00:00,999"


class TestSplitTextByWords:
    """Test subtitle text line splitting."""

    def test_no_limit_returns_original_text(self):
        result = split_text_by_words("one two three", max_words=0)
        assert result == ["one two three"]

    def test_short_text_returns_single_line(self):
        result = split_text_by_words("one two three", max_words=5)
        assert result == ["one two three"]

    def test_long_text_is_split_by_word_count(self):
        result = split_text_by_words("one two three four five", max_words=2)
        assert result == ["one two", "three four", "five"]


class TestSplitSegmentByWords:
    """Test splitting one transcription segment into multiple SRT entries."""

    def test_no_limit_keeps_original_segment(self):
        result = split_segment_by_words(0.0, 3.0, "one two three", max_words=0)
        assert result == [(0.0, 3.0, "one two three")]

    def test_split_segment_distributes_time_across_chunks(self):
        result = split_segment_by_words(0.0, 6.0, "one two three four five", max_words=2)
        assert result == [
            (0.0, 2.0, "one two"),
            (2.0, 4.0, "three four"),
            (4.0, 6.0, "five"),
        ]


class TestDetectDevice:
    """Test device detection functionality."""
    
    def test_detect_device_returns_string(self):
        """Test that detect_device returns a string."""
        result = detect_device()
        assert isinstance(result, str)
    
    def test_detect_device_valid_value(self):
        """Test that detect_device returns valid device name."""
        result = detect_device()
        assert result in ("cpu", "cuda")


class TestConstants:
    """Test module constants."""
    
    def test_default_model_size(self):
        """Test default model size constant."""
        assert DEFAULT_MODEL_SIZE == "base"
    
    def test_default_language(self):
        """Test default language constant."""
        assert DEFAULT_LANGUAGE == "vi"
    
    def test_supported_formats(self):
        """Test supported video formats."""
        assert ".mp4" in SUPPORTED_VIDEO_FORMATS
        assert ".mkv" in SUPPORTED_VIDEO_FORMATS
        assert len(SUPPORTED_VIDEO_FORMATS) > 0


class TestValidateVideoFile:
    """Test video file validation."""
    
    def test_nonexistent_file(self):
        """Test with nonexistent file."""
        from autosub.core.transcriber import validate_video_file
        
        with pytest.raises(FileNotFoundError):
            validate_video_file("nonexistent_video.mp4")
    
    def test_unsupported_format(self, tmp_path):
        """Test with unsupported file format."""
        from autosub.core.transcriber import validate_video_file
        
        # Create a dummy file with unsupported extension
        fake_file = tmp_path / "video.unsupported"
        fake_file.touch()
        
        with pytest.raises(ValueError, match="Unsupported video format"):
            validate_video_file(str(fake_file))
    
    def test_valid_file(self, tmp_path):
        """Test with valid file."""
        from autosub.core.transcriber import validate_video_file
        
        # Create a dummy MP4 file
        video_file = tmp_path / "video.mp4"
        video_file.touch()
        
        result = validate_video_file(str(video_file))
        assert isinstance(result, Path)
        assert result.name == "video.mp4"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

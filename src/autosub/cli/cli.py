"""
Command-line interface for AutoSub subtitle generator.

Provides CLI for batch subtitle generation from videos.
"""

import sys
import argparse
from pathlib import Path

from ..core.transcriber import transcribe_video, DEFAULT_MODEL_SIZE, DEFAULT_LANGUAGE


def main():
    """
    Command-line interface for subtitle generation.
    """
    parser = argparse.ArgumentParser(
        description="Generate subtitle files from videos using faster-whisper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage (auto-detect language, use GPU if available)
  python -m autosub.cli video.mp4
  
  # Specify language and model size
  python -m autosub.cli video.mp4 --language en --model-size small
  
  # Force CPU usage
  python -m autosub.cli video.mp4 --device cpu
  
  # Custom output path
  python -m autosub.cli video.mp4 --output subs.srt
        """
    )
    
    parser.add_argument(
        "video",
        help="Path to the video file"
    )
    parser.add_argument(
        "-o", "--output",
        help="Output path for the SRT file (default: same directory as video with .srt extension)"
    )
    parser.add_argument(
        "-m", "--model-size",
        default=DEFAULT_MODEL_SIZE,
        choices=["tiny", "base", "small", "medium", "large"],
        help=f"Whisper model size (default: {DEFAULT_MODEL_SIZE})"
    )
    parser.add_argument(
        "-l", "--language",
        default=DEFAULT_LANGUAGE,
        help=f"Language code (e.g., 'en', 'vi', 'es') or 'auto' to auto-detect (default: {DEFAULT_LANGUAGE})"
    )
    parser.add_argument(
        "-d", "--device",
        choices=["cpu", "cuda"],
        help="Device to use ('cpu' or 'cuda'). Auto-detected if not specified"
    )
    parser.add_argument(
        "-b", "--beam-size",
        type=int,
        default=5,
        help="Beam size for decoding (default: 5, higher is more accurate but slower)"
    )
    parser.add_argument(
        "--compute-type",
        default="auto",
        choices=["auto", "float32", "float16", "int8"],
        help="Compute type (default: auto)"
    )
    parser.add_argument(
        "--max-words-per-line",
        type=int,
        default=0,
        help="Maximum words per subtitle entry (0 = no limit, default: 0)"
    )
    
    args = parser.parse_args()
    
    # Handle auto-detect language
    language = None if args.language.lower() == "auto" else args.language
    
    try:
        output_path = transcribe_video(
            video_path=args.video,
            output_srt_path=args.output,
            model_size=args.model_size,
            language=language,
            device=args.device,
            compute_type=args.compute_type,
            beam_size=args.beam_size,
            max_words_per_line=args.max_words_per_line,
            verbose=True
        )
        
        print(f"Subtitles saved to: {output_path}")
        return 0
    
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except ImportError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nOperation cancelled by user", file=sys.stderr)
        return 130
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

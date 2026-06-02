#!/usr/bin/env python3
"""
Example usage of the subtitle generator.
Shows different ways to use the transcribe_video function.
"""

from generate_subtitles import transcribe_video

if __name__ == "__main__":
    # Example 1: Basic usage - auto-detect everything
    # transcribe_video("path/to/video.mp4")
    
    # Example 2: Specify language (Vietnamese)
    # transcribe_video(
    #     "path/to/video.mp4",
    #     language="vi"
    # )
    
    # Example 3: Use a specific model size for speed
    # transcribe_video(
    #     "path/to/video.mp4",
    #     model_size="tiny",  # Fastest
    #     language="en"
    # )
    
    # Example 4: Use GPU and a larger model for better accuracy
    # transcribe_video(
    #     "path/to/video.mp4",
    #     model_size="small",
    #     device="cuda",
    #     language="en",
    #     beam_size=10
    # )
    
    # Example 5: Custom output path
    # transcribe_video(
    #     "path/to/video.mp4",
    #     output_srt_path="path/to/custom_subtitles.srt",
    #     language="vi"
    # )
    
    # Example 6: Auto-detect language
    # transcribe_video(
    #     "path/to/video.mp4",
    #     language=None  # None means auto-detect
    # )
    
    print("Examples are commented out above.")
    print("Uncomment any example and update the video path to use it.")
    print("\nOr use the command-line interface:")
    print("  python generate_subtitles.py video.mp4")

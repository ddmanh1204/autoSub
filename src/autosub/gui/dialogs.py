"""
Dialog windows for the AutoSub GUI application.

Includes Processing, Success, and Failure dialogs for subtitle generation workflow.
"""

import os
import sys
import threading
import subprocess
from pathlib import Path
from typing import Callable, Optional

import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk

from ..core.transcriber import transcribe_video


class ProcessingDialog(ctk.CTkToplevel):
    """
    Processing dialog shown during subtitle generation.
    Runs transcription in a separate thread to prevent GUI freezing.
    """
    
    def __init__(
        self,
        parent,
        video_path: str,
        output_path: str,
        on_complete: Callable,
        max_words_per_line: int = 0,
        language: Optional[str] = None,
    ):
        super().__init__(parent)
        self.title("Processing")
        self.geometry("400x200")
        self.resizable(False, False)
        self.grab_set()
        self.configure(fg_color="#F3F3F3")
        
        self.video_path = video_path
        self.output_path = output_path
        self.on_complete = on_complete
        self.max_words_per_line = max_words_per_line
        self.language = language
        self.is_cancelled = False
        self.transcription_thread = None
        
        # Center window
        self.transient(parent)
        
        # Main frame
        main_frame = ctk.CTkFrame(self, fg_color="#F3F3F3")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Status label
        self.status_label = ctk.CTkLabel(
            main_frame,
            text="Generating srt file ...",
            font=("Arial", 14),
            text_color="#000000"
        )
        self.status_label.pack(pady=(0, 20))
        
        # Progress bar (indeterminate)
        self.progress_var = ctk.DoubleVar()
        self.progress_bar = ctk.CTkProgressBar(
            main_frame,
            variable=self.progress_var,
            mode="indeterminate"
        )
        self.progress_bar.pack(fill="x", pady=(0, 20))
        self.progress_bar.start()
        
        # Cancel button
        self.cancel_button = ctk.CTkButton(
            main_frame,
            text="Cancel",
            command=self.cancel_processing,
            fg_color="#999999",
            text_color="#FFFFFF",
            hover_color="#777777"
        )
        self.cancel_button.pack(pady=10)
        
        # Start transcription in separate thread
        self.transcription_thread = threading.Thread(
            target=self.run_transcription,
            daemon=True
        )
        self.transcription_thread.start()
    
    def run_transcription(self):
        """Run the transcription process in a separate thread."""
        try:
            transcribe_video(
                video_path=self.video_path,
                output_srt_path=self.output_path,
                model_size="base",
                language=self.language,
                device=None,    # Auto-detect device (GPU if available)
                max_words_per_line=self.max_words_per_line,
                verbose=False
            )
            
            if not self.is_cancelled:
                self.after(100, lambda: self.on_complete(True, None))
                self.after(150, self.destroy)
        
        except Exception as e:
            if not self.is_cancelled:
                self.after(100, lambda: self.on_complete(False, str(e)))
                self.after(150, self.destroy)
    
    def cancel_processing(self):
        """Cancel the processing."""
        self.is_cancelled = True
        self.destroy()


class SuccessDialog(ctk.CTkToplevel):
    """Success dialog shown when subtitle generation completes successfully."""
    
    def __init__(self, parent, output_file: str):
        super().__init__(parent)
        self.title("Success")
        self.geometry("450x300")
        self.resizable(False, False)
        self.grab_set()
        self.configure(fg_color="#F3F3F3")
        
        self.output_file = output_file
        
        # Center window
        self.transient(parent)
        
        # Main frame
        main_frame = ctk.CTkFrame(self, fg_color="#F3F3F3")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Success label
        success_label = ctk.CTkLabel(
            main_frame,
            text="Generating srt file successfully!",
            font=("Arial", 14),
            text_color="#000000"
        )
        success_label.pack(pady=(0, 20))
        
        # Status text
        status_text = ctk.CTkLabel(
            main_frame,
            text="SUCCESSFULLY!",
            font=("Arial", 32, "bold"),
            text_color="#00DD00"
        )
        status_text.pack(pady=(20, 40))
        
        # Buttons frame
        buttons_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        buttons_frame.pack(fill="x", pady=(20, 0))
        
        # Open file button
        open_button = ctk.CTkButton(
            buttons_frame,
            text="Open srt file",
            command=self.open_file,
            width=150,
            fg_color="#2196F3",
            text_color="#FFFFFF",
            hover_color="#1976D2"
        )
        open_button.pack(side="left", padx=(0, 10))
        
        # Close button
        close_button = ctk.CTkButton(
            buttons_frame,
            text="Close",
            command=self.destroy,
            width=150,
            fg_color="#999999",
            text_color="#FFFFFF",
            hover_color="#777777"
        )
        close_button.pack(side="left", padx=(10, 0))
    
    def open_file(self):
        """Open the SRT file with default text editor."""
        try:
            if sys.platform == "win32":
                os.startfile(self.output_file)
            elif sys.platform == "darwin":
                subprocess.run(["open", self.output_file])
            else:
                subprocess.run(["xdg-open", self.output_file])
        except Exception as e:
            messagebox.showerror("Error", f"Could not open file: {e}")


class FailureDialog(ctk.CTkToplevel):
    """Failure dialog shown when subtitle generation fails."""
    
    def __init__(self, parent, error_message: str = ""):
        super().__init__(parent)
        self.title("Error")
        self.geometry("450x300")
        self.resizable(False, False)
        self.grab_set()
        self.configure(fg_color="#F3F3F3")
        
        self.error_message = error_message
        
        # Center window
        self.transient(parent)
        
        # Main frame
        main_frame = ctk.CTkFrame(self, fg_color="#F3F3F3")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Error label
        error_label = ctk.CTkLabel(
            main_frame,
            text="Generating srt file failed!",
            font=("Arial", 14),
            text_color="#000000"
        )
        error_label.pack(pady=(0, 20))
        
        # Status text
        status_text = ctk.CTkLabel(
            main_frame,
            text="FAILED!",
            font=("Arial", 32, "bold"),
            text_color="#FF3333"
        )
        status_text.pack(pady=(20, 20))
        
        # Error message
        if error_message:
            error_detail = ctk.CTkLabel(
                main_frame,
                text=f"Error: {error_message}",
                font=("Arial", 10),
                text_color="#333333",
                wraplength=400
            )
            error_detail.pack(pady=(0, 20))
        
        # Close button
        close_button = ctk.CTkButton(
            main_frame,
            text="Close",
            command=self.destroy,
            width=150,
            fg_color="#999999",
            text_color="#FFFFFF",
            hover_color="#777777"
        )
        close_button.pack(pady=(20, 0))

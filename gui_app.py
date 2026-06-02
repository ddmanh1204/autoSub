#!/usr/bin/env python3
"""
ManDo Lazy App - GUI Application for automatic subtitle generation
Uses customtkinter for modern GUI and faster-whisper for speech-to-text
"""

import os
import sys
import threading
import subprocess
from pathlib import Path
from typing import Optional, Callable
import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk

# Import the transcribe function from our existing script
try:
    from generate_subtitles import transcribe_video, DEFAULT_MODEL_SIZE
except ImportError:
    print("Error: Could not import from generate_subtitles.py")
    sys.exit(1)


# Configure customtkinter theme
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class ProcessingDialog(ctk.CTkToplevel):
    """
    Processing dialog shown during subtitle generation.
    Runs transcription in a separate thread to prevent GUI freezing.
    """
    
    def __init__(self, parent, video_path: str, output_path: str, on_complete: Callable):
        super().__init__(parent)
        self.title("Processing")
        self.geometry("400x200")
        self.resizable(False, False)
        self.grab_set()
        self.configure(fg_color="#F3F3F3")
        
        self.video_path = video_path
        self.output_path = output_path
        self.on_complete = on_complete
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
                language=None,  # Auto-detect language
                device=None,    # Auto-detect device (GPU if available)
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


class MainWindow(ctk.CTk):
    """Main application window for subtitle generation."""
    
    def __init__(self):
        super().__init__()
        
        self.title("ManDo Lazy App 1")
        self.geometry("900x450")
        self.resizable(False, False)
        
        # Set background color
        self.configure(fg_color="#F3F3F3")
        
        # Store selected file paths
        self.video_path = tk.StringVar()
        self.output_folder = tk.StringVar()
        self.output_filename = tk.StringVar()
        
        # Setup UI
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the main user interface."""
        # Main container
        container = ctk.CTkFrame(self, fg_color="#F3F3F3")
        container.pack(fill="both", expand=True, padx=30, pady=20)
        
        # Top content frame for input fields
        top_frame = ctk.CTkFrame(container, fg_color="transparent")
        top_frame.pack(fill="x", side="top")
        
        # Source video section
        self.create_file_input(
            top_frame,
            label="Source video:",
            variable=self.video_path,
            button_text="Browse",
            on_button_click=self.browse_video,
            file_types=[("Video Files", "*.mp4 *.mkv"), ("All Files", "*.*")]
        )
        
        # Output folder section
        self.create_folder_input(
            top_frame,
            label="Output folder:",
            variable=self.output_folder,
            button_text="Browse",
            on_button_click=self.browse_folder
        )
        
        # File name section
        self.create_text_input(
            top_frame,
            label="File name:",
            variable=self.output_filename
        )
        
        # Spacer
        spacer = ctk.CTkFrame(container, fg_color="transparent", height=80)
        spacer.pack(fill="both", expand=True)
        
        # Bottom section - brand and buttons
        bottom_frame = ctk.CTkFrame(container, fg_color="transparent")
        bottom_frame.pack(fill="x", side="bottom")
        
        # Left side - Brand and description
        left_frame = ctk.CTkFrame(bottom_frame, fg_color="transparent")
        left_frame.pack(side="left", anchor="w")
        
        # Brand label
        brand_label = ctk.CTkLabel(
            left_frame,
            text="ManDo Lazy App 1",
            font=("Arial", 16, "bold"),
            text_color="#CCCCCC"
        )
        brand_label.pack(anchor="w", pady=(0, 5))
        
        # Description label
        description_label = ctk.CTkLabel(
            left_frame,
            text="Generate a subtitle file for your video.",
            font=("Arial", 12),
            text_color="#000000"
        )
        description_label.pack(anchor="w")
        
        # Right side - Buttons
        right_frame = ctk.CTkFrame(bottom_frame, fg_color="transparent")
        right_frame.pack(side="right", anchor="e", fill="x", expand=True)
        
        # Cancel button
        cancel_button = ctk.CTkButton(
            right_frame,
            text="Cancel",
            command=self.quit,
            width=100,
            fg_color="#CCCCCC",
            text_color="#000000",
            hover_color="#BBBBBB"
        )
        cancel_button.pack(side="right", padx=(15, 0))
        
        # Generate button
        generate_button = ctk.CTkButton(
            right_frame,
            text="Generate",
            command=self.start_generation,
            width=100,
            fg_color="#CCCCCC",
            text_color="#000000",
            hover_color="#BBBBBB"
        )
        generate_button.pack(side="right")
    
    def create_file_input(self, parent, label: str, variable: tk.StringVar,
                         button_text: str, on_button_click: Callable,
                         file_types: list):
        """Create a file input field with label and browse button."""
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", pady=12)
        
        # Label
        label_widget = ctk.CTkLabel(
            frame,
            text=label,
            font=("Arial", 12),
            width=130,
            anchor="w",
            text_color="#000000"
        )
        label_widget.pack(side="left", padx=(0, 15))
        
        # Entry field
        entry = ctk.CTkEntry(
            frame,
            textvariable=variable,
            width=350,
            border_color="#CCCCCC",
            fg_color="#FFFFFF",
            text_color="#000000"
        )
        entry.pack(side="left", padx=(0, 15), fill="x", expand=True)
        
        # Browse button
        browse_btn = ctk.CTkButton(
            frame,
            text=button_text,
            command=on_button_click,
            width=100,
            fg_color="#CCCCCC",
            text_color="#000000",
            hover_color="#BBBBBB"
        )
        browse_btn.pack(side="left")
    
    def create_folder_input(self, parent, label: str, variable: tk.StringVar,
                           button_text: str, on_button_click: Callable):
        """Create a folder input field with label and browse button."""
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", pady=12)
        
        # Label
        label_widget = ctk.CTkLabel(
            frame,
            text=label,
            font=("Arial", 12),
            width=130,
            anchor="w",
            text_color="#000000"
        )
        label_widget.pack(side="left", padx=(0, 15))
        
        # Entry field
        entry = ctk.CTkEntry(
            frame,
            textvariable=variable,
            width=350,
            border_color="#CCCCCC",
            fg_color="#FFFFFF",
            text_color="#000000"
        )
        entry.pack(side="left", padx=(0, 15), fill="x", expand=True)
        
        # Browse button
        browse_btn = ctk.CTkButton(
            frame,
            text=button_text,
            command=on_button_click,
            width=100,
            fg_color="#CCCCCC",
            text_color="#000000",
            hover_color="#BBBBBB"
        )
        browse_btn.pack(side="left")
    
    def create_text_input(self, parent, label: str, variable: tk.StringVar):
        """Create a text input field with label."""
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", pady=12)
        
        # Label
        label_widget = ctk.CTkLabel(
            frame,
            text=label,
            font=("Arial", 12),
            width=130,
            anchor="w",
            text_color="#000000"
        )
        label_widget.pack(side="left", padx=(0, 15))
        
        # Entry field
        entry = ctk.CTkEntry(
            frame,
            textvariable=variable,
            width=350,
            border_color="#CCCCCC",
            fg_color="#FFFFFF",
            text_color="#000000"
        )
        entry.pack(side="left", padx=(0, 15), fill="x", expand=True)
    
    def browse_video(self):
        """Open file dialog to select video file."""
        file_path = filedialog.askopenfilename(
            title="Select Video File",
            filetypes=[("Video Files", "*.mp4 *.mkv"), ("All Files", "*.*")]
        )
        
        if file_path:
            self.video_path.set(file_path)
            
            # Auto-fill output folder
            video_dir = str(Path(file_path).parent)
            self.output_folder.set(video_dir)
            
            # Auto-fill filename (without extension)
            video_name = Path(file_path).stem
            self.output_filename.set(video_name)
    
    def browse_folder(self):
        """Open folder dialog to select output directory."""
        folder_path = filedialog.askdirectory(title="Select Output Folder")
        
        if folder_path:
            self.output_folder.set(folder_path)
    
    def start_generation(self):
        """Validate inputs and start subtitle generation."""
        # Validate inputs
        if not self.video_path.get():
            messagebox.showerror("Error", "Please select a source video file.")
            return
        
        if not self.output_folder.get():
            messagebox.showerror("Error", "Please select an output folder.")
            return
        
        if not self.output_filename.get():
            messagebox.showerror("Error", "Please enter an output filename.")
            return
        
        # Construct full output path
        output_path = str(
            Path(self.output_folder.get()) / f"{self.output_filename.get()}.srt"
        )
        
        # Show processing dialog and start transcription
        processing_dialog = ProcessingDialog(
            self,
            self.video_path.get(),
            output_path,
            self.on_transcription_complete
        )
    
    def on_transcription_complete(self, success: bool, error_message: Optional[str]):
        """Handle transcription completion."""
        if success:
            output_path = str(
                Path(self.output_folder.get()) / f"{self.output_filename.get()}.srt"
            )
            SuccessDialog(self, output_path)
        else:
            FailureDialog(self, error_message or "Unknown error occurred")


def main():
    """Run the application."""
    app = MainWindow()
    app.mainloop()


if __name__ == "__main__":
    main()

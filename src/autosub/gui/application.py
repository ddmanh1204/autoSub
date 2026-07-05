"""
Main GUI application window for AutoSub subtitle generator.

Provides user interface for selecting videos and generating subtitles.
"""

from pathlib import Path
from typing import Callable, Optional

import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk

from .dialogs import ProcessingDialog, SuccessDialog, FailureDialog


# Configure customtkinter theme
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


LANGUAGE_OPTIONS = {
    "Auto detect": None,
    "Vietnamese": "vi",
    "English": "en",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
}


class MainWindow(ctk.CTk):
    """Main application window for subtitle generation."""
    
    def __init__(self):
        super().__init__()
        
        self.title("AutoSub - Subtitle Generator")
        self.geometry("900x500")
        self.resizable(False, False)
        
        # Set background color
        self.configure(fg_color="#F3F3F3")
        
        # Store selected file paths
        self.video_path = tk.StringVar()
        self.output_folder = tk.StringVar()
        self.output_filename = tk.StringVar()
        self.max_words_per_line = tk.StringVar(value="0")
        self.language = tk.StringVar(value="Auto detect")
        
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
        
        # Max words per subtitle section
        self.create_text_input(
            top_frame,
            label="Max words/sub:",
            variable=self.max_words_per_line
        )

        # Language section
        self.create_dropdown_input(
            top_frame,
            label="Language:",
            variable=self.language,
            values=list(LANGUAGE_OPTIONS.keys())
        )
        
        # Spacer
        spacer = ctk.CTkFrame(container, fg_color="transparent", height=50)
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
            text="ManDo's Lazy App 1",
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

    def create_dropdown_input(self, parent, label: str, variable: tk.StringVar, values: list):
        """Create a dropdown input field with label."""
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", pady=12)

        label_widget = ctk.CTkLabel(
            frame,
            text=label,
            font=("Arial", 12),
            width=130,
            anchor="w",
            text_color="#000000"
        )
        label_widget.pack(side="left", padx=(0, 15))

        dropdown = ctk.CTkOptionMenu(
            frame,
            variable=variable,
            values=values,
            width=350,
            fg_color="#FFFFFF",
            button_color="#CCCCCC",
            button_hover_color="#BBBBBB",
            text_color="#000000",
            dropdown_fg_color="#FFFFFF",
            dropdown_text_color="#000000",
            dropdown_hover_color="#EEEEEE"
        )
        dropdown.pack(side="left", padx=(0, 15), fill="x", expand=True)
    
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
        
        # Get max words per subtitle value
        try:
            max_words = int(self.max_words_per_line.get()) or 0
        except ValueError:
            max_words = 0

        language = LANGUAGE_OPTIONS.get(self.language.get())
        
        # Show processing dialog and start transcription
        processing_dialog = ProcessingDialog(
            self,
            self.video_path.get(),
            output_path,
            self.on_transcription_complete,
            max_words_per_line=max_words,
            language=language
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


def run():
    """Run the GUI application."""
    app = MainWindow()
    app.mainloop()


if __name__ == "__main__":
    run()

#!/usr/bin/env python
"""
Setup configuration for AutoSub package.
This file is maintained for backward compatibility with older Python tools.
For modern installations, use pyproject.toml with pip.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the long description from README
readme_file = Path(__file__).parent / "docs" / "README.md"
long_description = ""
if readme_file.exists():
    long_description = readme_file.read_text(encoding="utf-8")

setup(
    name="autosub",
    version="1.0.0",
    description="Automatic subtitle generator from video files using faster-whisper",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="ManDo",
    author_email="contact@mandoapp.com",
    url="https://github.com/mando/autosub",
    project_urls={
        "Documentation": "https://github.com/mando/autosub",
        "Source Code": "https://github.com/mando/autosub.git",
        "Issue Tracker": "https://github.com/mando/autosub/issues",
    },
    license="MIT",
    python_requires=">=3.8",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "faster-whisper>=1.0.2",
        "opencv-python>=4.8.0",
        "customtkinter>=5.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=4.0",
            "black>=23.0",
            "flake8>=6.0",
            "mypy>=1.0",
        ],
        "gpu": [
            "torch>=2.0",
        ],
        "build": [
            "build>=1.0",
            "pyinstaller>=6.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "autosub=autosub.__main__:main",
            "autosub-gui=autosub.gui:run",
            "autosub-cli=autosub.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: X11 Applications",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Natural Language :: English",
        "Natural Language :: Vietnamese",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Topic :: Multimedia :: Sound/Audio :: Speech",
        "Topic :: Multimedia :: Video",
    ],
    keywords="subtitle generator whisper video transcription offline",
    include_package_data=True,
    zip_safe=False,
)

#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$REPO_ROOT"

if command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_BIN="python"
else
    echo "Error: Python is not installed or not available on PATH." >&2
    exit 1
fi

if [[ ! -d "venv" ]]; then
    "$PYTHON_BIN" -m venv venv
fi

if [[ -x "venv/bin/python" ]]; then
    VENV_PYTHON="venv/bin/python"
elif [[ -x "venv/Scripts/python.exe" ]]; then
    VENV_PYTHON="venv/Scripts/python.exe"
else
    echo "Error: Could not find venv Python executable." >&2
    exit 1
fi

"$VENV_PYTHON" -m pip install --upgrade pip
"$VENV_PYTHON" -m pip install -e ".[build]"
"$VENV_PYTHON" -m PyInstaller --clean --noconfirm autosub.spec

echo
case "$(uname -s)" in
    Darwin)
        echo "Build complete: dist/AutoSub"
        echo "Run it with: ./dist/AutoSub"
        echo "FFmpeg must still be installed and available on PATH."
        ;;
    Linux)
        echo "Build complete: dist/AutoSub"
        echo "Run it with: ./dist/AutoSub"
        echo "FFmpeg must still be installed and available on PATH."
        ;;
    MINGW*|MSYS*|CYGWIN*)
        echo "Build complete: dist/AutoSub.exe"
        echo "Copy dist/AutoSub.exe to another Windows device."
        echo "FFmpeg must still be installed and available on PATH."
        ;;
    *)
        echo "Build complete. Check the dist/ folder."
        echo "FFmpeg must still be installed and available on PATH."
        ;;
esac

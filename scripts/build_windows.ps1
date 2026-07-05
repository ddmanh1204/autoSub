$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot

if (-not (Test-Path ".\venv\Scripts\python.exe")) {
    py -m venv venv
}

.\venv\Scripts\python.exe -m pip install --upgrade pip
.\venv\Scripts\python.exe -m pip install -e ".[build]"
.\venv\Scripts\python.exe -m PyInstaller --clean --noconfirm autosub.spec

Write-Host ""
Write-Host "Build complete: dist\AutoSub\AutoSub.exe"
Write-Host "Copy the whole dist\AutoSub folder to another Windows device."
Write-Host "FFmpeg must still be installed and available on PATH on that device."

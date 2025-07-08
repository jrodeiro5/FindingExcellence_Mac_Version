#!/bin/bash

# FindingExcellence Mac Installer Script
# This script sets up the environment and builds the Mac application bundle

echo "===== FindingExcellence Mac Installer ====="
echo

# Set default Python path - modify this to point to your Python 3.13 installation
# Common locations:
# - Homebrew: /usr/local/bin/python3 or /opt/homebrew/bin/python3
# - Python.org installer: /usr/local/bin/python3
# - System Python: /usr/bin/python3
# - pyenv: ~/.pyenv/shims/python3

PYTHON_PATH="/usr/local/bin/python3"

# Allow user to override Python path
if [ ! -z "$1" ]; then
    PYTHON_PATH="$1"
    echo "Using Python path from argument: $PYTHON_PATH"
fi

# Check if Python exists at the specified path
if ! command -v "$PYTHON_PATH" &> /dev/null; then
    echo "Python not found at: $PYTHON_PATH"
    echo
    echo "Please install Python 3.13+ or modify the PYTHON_PATH variable in this script."
    echo "Common installation methods:"
    echo "  1. Download from python.org"
    echo "  2. Install via Homebrew: brew install python@3.13"
    echo "  3. Install via pyenv: pyenv install 3.13.0"
    echo
    exit 1
fi

# Check Python version
PYTHON_VERSION=$($PYTHON_PATH -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "Found Python version: $PYTHON_VERSION"

# Check if version is adequate
if [ "$(echo "$PYTHON_VERSION < 3.8" | bc -l)" -eq 1 ]; then
    echo "Error: Python 3.8+ required. Found version $PYTHON_VERSION"
    exit 1
fi

if [ "$(echo "$PYTHON_VERSION < 3.13" | bc -l)" -eq 1 ]; then
    echo "Warning: Python 3.13+ recommended for best compatibility. Found version $PYTHON_VERSION"
fi

echo "Checking for pip..."
$PYTHON_PATH -m pip --version > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "pip not found. Installing pip..."
    $PYTHON_PATH -m ensurepip --upgrade
    if [ $? -ne 0 ]; then
        echo "Failed to install pip. Please install pip manually."
        exit 1
    fi
fi

echo "Installing required packages..."
$PYTHON_PATH -m pip install -r build_resources/requirements.txt --upgrade
if [ $? -ne 0 ]; then
    echo "Failed to install required packages. Please check your Python installation."
    exit 1
fi

echo "Checking for required system tools..."
# Check for iconutil (should be available on all Mac systems)
if ! command -v iconutil &> /dev/null; then
    echo "Warning: iconutil not found. Icon conversion may not work."
    echo "Please install Xcode Command Line Tools: xcode-select --install"
fi

# Check for optional tools
if ! command -v rsvg-convert &> /dev/null; then
    echo "Note: rsvg-convert not found. SVG icon conversion will be skipped."
    echo "Install with: brew install librsvg"
fi

echo
echo "Running build script..."
export PYTHON_PATH="$PYTHON_PATH"
cd build_resources
chmod +x build.sh
./build.sh

if [ $? -eq 0 ]; then
    echo
    echo "✅ Installation completed successfully!"
    echo
    echo "The FindingExcellence application has been built and is available in:"
    echo "  - dist/FindingExcellence.app (Application bundle)"
    echo "  - build_resources/output/FindingExcellence.app (Build output)"
    echo
    echo "You can now:"
    echo "  1. Double-click FindingExcellence.app to run the application"
    echo "  2. Drag FindingExcellence.app to your Applications folder"
    echo "  3. Create a shortcut on your desktop or dock"
    echo
    echo "To run from terminal:"
    echo "  open dist/FindingExcellence.app"
    echo
    echo "To run the Python script directly:"
    echo "  $PYTHON_PATH main.py"
else
    echo
    echo "❌ Build failed. Please check the error messages above."
    echo "Common solutions:"
    echo "  1. Ensure all dependencies are installed"
    echo "  2. Check that Python path is correct"
    echo "  3. Install Xcode Command Line Tools if needed"
    echo "  4. Check build log: build_resources/build.log"
    exit 1
fi

# FindingExcellence Mac Version - Complete Setup Guide

## Table of Contents
- [Quick Start](#quick-start)
- [System Requirements](#system-requirements)
- [Installation Methods](#installation-methods)
- [Building from Source](#building-from-source)
- [Features](#features)
- [Usage](#usage)
- [Development](#development)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## Quick Start

### Method 1: One-Command Setup
```bash
# Clone or download the project, then run:
chmod +x dev-setup.sh && ./dev-setup.sh
python3 main.py
```

### Method 2: Manual Setup
```bash
# Install dependencies
pip3 install -r build_resources/requirements.txt

# Run the application
python3 main.py
```

### Method 3: Build Native Mac App
```bash
# Full build process
chmod +x install_executable.sh && ./install_executable.sh

# The app will be available in dist/FindingExcellence.app
```

## System Requirements

### macOS Version
- **macOS 10.14 (Mojave)** or later
- **macOS 12 (Monterey)** or later recommended

### Hardware
- **Apple Silicon (M1/M2/M3)**: ✅ Native support
- **Intel Mac**: ✅ Fully supported
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 50MB for app, additional space for search results

### Python
- **Python 3.8+** required
- **Python 3.13** recommended and tested
- **Installation options**:
  - Download from [python.org](https://python.org)
  - Install via Homebrew: `brew install python@3.13`
  - Install via pyenv: `pyenv install 3.13.0`

## Installation Methods

### Option 1: Python Script (Development)
Perfect for development and testing:
```bash
# Clone the repository
git clone <repository-url>
cd FindingExcellence_Mac_Version

# Install dependencies
pip3 install -r build_resources/requirements.txt

# Run the application
python3 main.py
```

### Option 2: Native Mac Application
Creates a standalone .app bundle:
```bash
# Set Python path in install_executable.sh (if needed)
nano install_executable.sh
# Edit: PYTHON_PATH="/usr/local/bin/python3"

# Run the installer
chmod +x install_executable.sh
./install_executable.sh

# Run the app
open dist/FindingExcellence.app
```

### Option 3: Using Make
For developers who prefer make:
```bash
# Setup and install
make install

# Run the application
make run

# Build the native app
make build

# See all options
make help
```

### Option 4: Using py2app (Alternative)
```bash
# Install py2app
pip3 install py2app

# Build with py2app
python3 setup_py2app.py py2app

# The app will be in dist/FindingExcellence.app
```

## Features

### Core Functionality
- **File Search**: Search Excel files by filename in Documents, Downloads, and Desktop
- **Content Search**: Search within Excel file contents for specific keywords
- **Multiple Formats**: Support for .xls, .xlsx, and .xlsm files
- **Export Results**: Export search results to CSV or text files
- **Date Filtering**: Filter files by modification date range

### Mac-Specific Features
- **Native UI**: Mac-style interface with proper fonts and styling
- **Finder Integration**: "Reveal in Finder" context menu
- **Keyboard Shortcuts**: Full Command key support (⌘+F, ⌘+A, etc.)
- **Application Bundle**: Proper .app bundle with icon and metadata
- **Retina Support**: High-resolution display support
- **Path Handling**: Proper handling of Mac paths with tilde (~) expansion
- **System Integration**: Works with Mac's file indexing and metadata

### Advanced Features
- **Multi-threaded Search**: Efficient searching with progress indication
- **Real-time Filtering**: Quick filter search results as you type
- **Column Sorting**: Sort results by filename, path, or date
- **Batch Operations**: Select multiple files for content search
- **Error Handling**: Graceful handling of corrupted or locked files

## Usage

### Basic Search
1. Launch the application
2. Enter keywords in the search field
3. Select search options (case sensitive, date range)
4. Click "Search by Filename"
5. View results in the table

### Content Search
1. First perform a filename search
2. Select files from the results
3. Enter content keywords in the "Content Search" panel
4. Click "Search Selected File Contents"
5. View detailed results in the popup window

### Export Results
1. Perform a search
2. Select the files you want to export (or select all)
3. Right-click and choose "Export Results"
4. Choose format (CSV or TXT) and location
5. Click "Save"

### Keyboard Shortcuts (Mac)
- **⌘+F**: Focus search field
- **⌘+Enter**: Start search
- **⌘+A**: Select all results
- **⌘+C**: Copy selected results
- **⌘+O**: Open selected file
- **⌘+R**: Reveal in Finder
- **⌘+E**: Export results
- **⌘+N**: New search (clear current)
- **⌘+W**: Close window
- **⌘+Q**: Quit application
- **F1**: Show keyboard shortcuts

## Building from Source

### Prerequisites
```bash
# Install Xcode Command Line Tools
xcode-select --install

# Install Python 3.13
brew install python@3.13

# Install optional tools for icon conversion
brew install librsvg imagemagick
```

### Build Process
```bash
# Clone the repository
git clone <repository-url>
cd FindingExcellence_Mac_Version

# Method 1: Automatic build
chmod +x install_executable.sh
./install_executable.sh

# Method 2: Manual build
pip3 install -r build_resources/requirements.txt
cd build_resources
chmod +x build.sh
./build.sh

# Method 3: Using Make
make build
```

### Build Output
- **Application Bundle**: `dist/FindingExcellence.app`
- **Disk Image**: `FindingExcellence-Mac-v1.0.0.dmg` (if hdiutil available)
- **Build Logs**: `build_resources/build.log`

### Distribution
```bash
# Create distribution package
make package

# The package will be in dist-package/
```

## Development

### Setting Up Development Environment
```bash
# Quick setup
chmod +x dev-setup.sh && ./dev-setup.sh

# Manual setup
python3 -m venv venv
source venv/bin/activate
pip install -r build_resources/requirements.txt
```

### Project Structure
```
FindingExcellence_Mac_Version/
├── main.py                 # Application entry point
├── core/                   # Core functionality
│   ├── __init__.py
│   ├── config_manager.py   # Configuration management
│   ├── content_search.py   # Content searching logic
│   ├── excel_processor.py  # Excel file processing
│   └── file_search.py      # File searching logic
├── ui/                     # User interface
│   ├── __init__.py
│   ├── content_search_panel.py
│   ├── dialogs.py
│   ├── keyboard_shortcuts.py
│   ├── main_window.py      # Main application window
│   ├── results_panel.py
│   └── search_panel.py
├── utils/                  # Utility functions
│   ├── __init__.py
│   ├── export.py           # Export functionality
│   └── logging_setup.py    # Logging configuration
├── build_resources/        # Build configuration
│   ├── build.sh           # Build script
│   ├── FindingExcellence.spec
│   ├── Info.plist         # App bundle metadata
│   ├── requirements.txt
│   └── icons/
├── resources/             # Application resources
│   └── app_icon.svg
├── README.md
├── LICENSE
├── Makefile
├── setup.py
└── dev-setup.sh
```

### Development Commands
```bash
# Run in development mode
make dev

# Run tests
make test

# Check system requirements
make check

# Clean build artifacts
make clean

# Show project structure
make tree
```

### Code Style
- Follow PEP 8 Python style guidelines
- Use docstrings for all functions and classes
- Add type hints where appropriate
- Keep functions focused and modular
- Use meaningful variable names

## Troubleshooting

### Common Issues

#### Python Not Found
```bash
# Check Python installation
python3 --version

# Install Python via Homebrew
brew install python@3.13

# Or download from python.org
```

#### Permission Errors
```bash
# Fix script permissions
chmod +x install_executable.sh
chmod +x build_resources/build.sh
chmod +x dev-setup.sh
```

#### Missing Dependencies
```bash
# Reinstall dependencies
pip3 install -r build_resources/requirements.txt --force-reinstall

# Check for conflicts
pip3 check
```

#### Build Failures
```bash
# Check build log
cat build_resources/build.log

# Clean and rebuild
make clean
make build
```

#### Tkinter Issues
```bash
# Install tkinter support
brew install python-tk

# Or reinstall Python with tkinter
brew reinstall python@3.13
```

#### Icon Conversion Issues
```bash
# Install icon tools
brew install librsvg imagemagick

# Manually convert icon
rsvg-convert -w 512 -h 512 resources/app_icon.svg -o resources/app_icon.png
```

### Performance Issues
- **Large number of files**: Use date range filtering
- **Slow search**: Check disk permissions and available space
- **Memory usage**: Close other applications during large searches

### File Access Issues
- **Permission denied**: Check folder permissions in System Preferences
- **Files not found**: Verify search paths are correct
- **Slow file access**: Check if files are on network drives

## Contributing

### Getting Started
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly on macOS
5. Submit a pull request

### Development Guidelines
- Test on multiple macOS versions if possible
- Follow Mac UI guidelines
- Ensure keyboard shortcuts work properly
- Test with various Excel file types
- Update documentation for new features

### Testing
```bash
# Run basic tests
make test

# Test the application
python3 main.py

# Test the built app
open dist/FindingExcellence.app
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

- **Issues**: Report bugs and request features on GitHub
- **Documentation**: Check this README and inline code comments
- **Community**: Join discussions on GitHub Discussions

---

**Made with ❤️ for Mac users who work with Excel files**

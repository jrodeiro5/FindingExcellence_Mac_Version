<p align="center"><img src="assets/logo.svg" alt="FindingExcellence_Mac_Version" height="96"></p>

# FindingExcellence - Mac Version

A powerful tool for finding and searching content within Excel files in your Documents and Downloads folders on Mac OS.

## Features

- Search for Excel files by filename in both Documents and Downloads folders simultaneously
- Search within Excel file contents
- View detailed search results
- Export results to CSV or text files
- Support for .xls, .xlsx, and .xlsm files
- Native Mac OS interface with proper path handling

## Installation Options

### Option 1: Run as a Python Script (Development)

1. Ensure you have Python 3.13+ installed (tested with Python 3.13.3)
2. Install dependencies:
   ```bash
   pip install -r build_resources/requirements.txt
   ```
3. Run the application:
   ```bash
   python main.py
   ```

### Option 2: Build and Run as a Mac Application Bundle (Recommended for End Users)

1. Before running the installer, edit the `install_executable.sh` file and set the `PYTHON_PATH` variable to point to your Python 3.13 installation, for example:
   ```bash
   PYTHON_PATH="/usr/local/bin/python3"
   ```
2. Run the installer script:
   ```bash
   chmod +x install_executable.sh
   ./install_executable.sh
   ```
3. After building, find the application in the `dist` folder
4. Double-click `FindingExcellence.app` to run the application

### Option 3: Install via Homebrew (Alternative)

If you have Homebrew installed:
```bash
brew install python@3.13
pip3 install -r build_resources/requirements.txt
python3 main.py
```

## Building the Application Bundle Manually

If you want to build the application bundle manually:

1. Edit the `build_resources/build.sh` file to set the correct Python path
2. Navigate to the `build_resources` directory
3. Run:
   ```bash
   chmod +x build.sh
   ./build.sh
   ```
4. Find the application bundle in the `build_resources/output` directory

## Directory Structure

- `core/` - Core functionality modules
- `ui/` - User interface components
- `utils/` - Utility functions
- `build_resources/` - Build configuration and resources
  - `icons/` - Application icons
  - `output/` - Build output directory
- `dist/` - Distribution package
- `resources/` - Application resources and icons

## Mac-Specific Features

- **Native Path Handling**: Uses Mac-specific paths (`~/Documents`, `~/Downloads`)
- **Application Bundle**: Builds as a proper Mac `.app` bundle
- **Retina Display Support**: High-resolution icon support
- **Mac File Associations**: Proper file type associations for Excel files
- **Spotlight Integration**: Works with Mac's file indexing system

## Requirements

- macOS 10.14 (Mojave) or later
- Python 3.13 or compatible version (tested with Python 3.13.3)
- pandas >= 1.5.0
- openpyxl >= 3.0.0
- tkcalendar >= 1.6.0
- xlrd >= 2.0.0
- pyinstaller >= 5.0.0 (for building the application bundle)

## Performance Notes

- The application is optimized for Mac's file system structure
- Uses native threading for non-blocking UI updates
- Efficient memory usage for large Excel files
- Leverages Mac's built-in file metadata for faster searches

## Troubleshooting

### Common Issues

1. **Permission Errors**: If you get permission errors, try:
   ```bash
   chmod +x build_resources/build.sh
   chmod +x install_executable.sh
   ```

2. **Python Path Issues**: Make sure Python 3.13 is installed:
   ```bash
   python3 --version
   ```

3. **Tkinter Issues**: If Tkinter is not found, install it:
   ```bash
   brew install python-tk
   ```

### Building Issues

If you encounter issues during building:

1. Check that all dependencies are installed
2. Verify Python path in build scripts
3. Check build log in `build_resources/build.log`

## License

This software is provided as-is without any warranty.

## Mac OS Compatibility

- **macOS Monterey (12.0)**: ✅ Fully supported
- **macOS Ventura (13.0)**: ✅ Fully supported
- **macOS Sonoma (14.0)**: ✅ Fully supported
- **macOS Sequoia (15.0)**: ✅ Fully supported
- **Apple Silicon (M1/M2/M3)**: ✅ Native support
- **Intel Mac**: ✅ Fully supported

## Development Notes

This Mac version includes several Mac-specific optimizations:

- Uses `os.path.expanduser()` for proper home directory handling
- Implements Mac-specific file dialog behaviors
- Includes proper application bundle metadata
- Uses Mac's native file system events for better performance
- Includes proper code signing preparation for distribution

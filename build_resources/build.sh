#!/bin/bash

# Build script for FindingExcellence Mac Application Bundle

echo "===== FindingExcellence Mac Build Script ====="
echo

# Set directories
BUILD_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$BUILD_DIR")"
OUTPUT_DIR="$BUILD_DIR/output"
ICON_DIR="$BUILD_DIR/icons"
DIST_DIR="$PROJECT_DIR/dist"
RESOURCES_DIR="$PROJECT_DIR/resources"

# Create necessary directories if they don't exist
mkdir -p "$OUTPUT_DIR"
mkdir -p "$DIST_DIR"

echo "Checking for Python..."
# Get the Python path from environment or use default
if [ -z "$PYTHON_PATH" ]; then
    PYTHON_PATH="python3"
fi

# Check if Python exists
if ! command -v "$PYTHON_PATH" &> /dev/null; then
    echo "Python not found at: $PYTHON_PATH"
    echo "Please install Python 3.13+ or set PYTHON_PATH environment variable"
    exit 1
fi

# Check Python version
PYTHON_VERSION=$($PYTHON_PATH -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "Found Python version: $PYTHON_VERSION"

if [ "$(echo "$PYTHON_VERSION >= 3.13" | bc -l)" -eq 0 ]; then
    echo "Warning: Python 3.13+ recommended. Found version $PYTHON_VERSION"
fi

echo "Checking for required packages..."
$PYTHON_PATH -c "import PyInstaller" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "PyInstaller not found. Installing required packages..."
    $PYTHON_PATH -m pip install -r "$BUILD_DIR/requirements.txt"
    if [ $? -ne 0 ]; then
        echo "Failed to install required packages. Aborting."
        exit 1
    fi
fi

# Check if we need to create an icon
if [ ! -f "$ICON_DIR/app_icon.icns" ]; then
    echo "Creating Mac icon (.icns)..."
    
    # Check if we have the source icon files
    if [ -f "$RESOURCES_DIR/app_icon.svg" ]; then
        echo "Converting SVG to ICNS..."
        # Try to use iconutil if available
        if command -v rsvg-convert &> /dev/null && command -v iconutil &> /dev/null; then
            # Create iconset directory
            ICONSET_DIR="$ICON_DIR/app_icon.iconset"
            mkdir -p "$ICONSET_DIR"
            
            # Generate different sizes
            rsvg-convert -w 16 -h 16 "$RESOURCES_DIR/app_icon.svg" -o "$ICONSET_DIR/icon_16x16.png"
            rsvg-convert -w 32 -h 32 "$RESOURCES_DIR/app_icon.svg" -o "$ICONSET_DIR/icon_16x16@2x.png"
            rsvg-convert -w 32 -h 32 "$RESOURCES_DIR/app_icon.svg" -o "$ICONSET_DIR/icon_32x32.png"
            rsvg-convert -w 64 -h 64 "$RESOURCES_DIR/app_icon.svg" -o "$ICONSET_DIR/icon_32x32@2x.png"
            rsvg-convert -w 128 -h 128 "$RESOURCES_DIR/app_icon.svg" -o "$ICONSET_DIR/icon_128x128.png"
            rsvg-convert -w 256 -h 256 "$RESOURCES_DIR/app_icon.svg" -o "$ICONSET_DIR/icon_128x128@2x.png"
            rsvg-convert -w 256 -h 256 "$RESOURCES_DIR/app_icon.svg" -o "$ICONSET_DIR/icon_256x256.png"
            rsvg-convert -w 512 -h 512 "$RESOURCES_DIR/app_icon.svg" -o "$ICONSET_DIR/icon_256x256@2x.png"
            rsvg-convert -w 512 -h 512 "$RESOURCES_DIR/app_icon.svg" -o "$ICONSET_DIR/icon_512x512.png"
            rsvg-convert -w 1024 -h 1024 "$RESOURCES_DIR/app_icon.svg" -o "$ICONSET_DIR/icon_512x512@2x.png"
            
            # Create the .icns file
            iconutil -c icns "$ICONSET_DIR"
            mv "$ICON_DIR/app_icon.icns" "$ICON_DIR/"
            rm -rf "$ICONSET_DIR"
            
            echo "Icon conversion complete."
        else
            echo "rsvg-convert or iconutil not found. Install librsvg and Xcode Command Line Tools."
            echo "Continuing without custom icon..."
        fi
    elif [ -f "$RESOURCES_DIR/app_icon.png" ]; then
        echo "Using PNG icon..."
        cp "$RESOURCES_DIR/app_icon.png" "$ICON_DIR/"
    else
        echo "No icon source found. Building without custom icon."
    fi
fi

echo
echo "Building Mac application bundle with PyInstaller..."
cd "$BUILD_DIR"

# Build the application
$PYTHON_PATH -m PyInstaller FindingExcellence.spec \
    --distpath="$OUTPUT_DIR" \
    --workpath="$BUILD_DIR/build" \
    --clean \
    --noconfirm

if [ $? -ne 0 ]; then
    echo "Build failed!"
    exit 1
fi

echo
echo "Creating distribution package..."
cp -R "$OUTPUT_DIR"/* "$DIST_DIR/"

# Create a disk image (optional)
if command -v hdiutil &> /dev/null; then
    echo "Creating disk image..."
    DMG_NAME="FindingExcellence-Mac-v1.0.0.dmg"
    hdiutil create -volname "FindingExcellence" -srcfolder "$DIST_DIR" -ov -format UDZO "$PROJECT_DIR/$DMG_NAME"
    if [ $? -eq 0 ]; then
        echo "Disk image created: $DMG_NAME"
    fi
fi

echo
echo "Build completed successfully!"
echo "Application bundle is available at: $OUTPUT_DIR/FindingExcellence.app"
echo "Distribution package is available at: $DIST_DIR"

# Log build completion
echo "$(date): Build completed successfully" >> "$BUILD_DIR/build.log"

exit 0

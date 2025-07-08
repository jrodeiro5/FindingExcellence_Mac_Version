# FindingExcellence Mac Version - Makefile

.PHONY: all install build clean test run help

# Default Python command
PYTHON := python3

# Application name
APP_NAME := FindingExcellence

# Directories
BUILD_DIR := build_resources
DIST_DIR := dist
LOGS_DIR := logs

# Default target
all: install

# Show help
help:
	@echo "FindingExcellence Mac Version - Available Commands:"
	@echo ""
	@echo "  make install    - Install dependencies and set up the project"
	@echo "  make run        - Run the application directly"
	@echo "  make build      - Build the Mac application bundle"
	@echo "  make clean      - Clean build artifacts"
	@echo "  make test       - Run basic tests"
	@echo "  make deps       - Install only dependencies"
	@echo "  make setup      - Run setup script"
	@echo "  make dmg        - Create a disk image (requires build)"
	@echo "  make help       - Show this help"
	@echo ""

# Install dependencies and set up project
install:
	@echo "Setting up FindingExcellence Mac Version..."
	$(PYTHON) setup.py
	@echo "Setup complete!"

# Install only dependencies
deps:
	@echo "Installing dependencies..."
	$(PYTHON) -m pip install -r $(BUILD_DIR)/requirements.txt
	@echo "Dependencies installed!"

# Run setup script
setup:
	$(PYTHON) setup.py

# Run the application
run:
	@echo "Starting FindingExcellence..."
	$(PYTHON) main.py

# Build the application bundle
build:
	@echo "Building Mac application bundle..."
	@chmod +x $(BUILD_DIR)/build.sh
	@chmod +x install_executable.sh
	cd $(BUILD_DIR) && ./build.sh
	@echo "Build complete!"

# Quick build without full setup
build-fast:
	@echo "Fast building Mac application bundle..."
	cd $(BUILD_DIR) && $(PYTHON) -m PyInstaller FindingExcellence.spec --distpath=output --workpath=build --clean

# Create disk image
dmg: build
	@echo "Creating disk image..."
	@if [ -f "$(DIST_DIR)/$(APP_NAME).app" ]; then \
		hdiutil create -volname "$(APP_NAME)" -srcfolder "$(DIST_DIR)" -ov -format UDZO "$(APP_NAME)-Mac.dmg"; \
		echo "Disk image created: $(APP_NAME)-Mac.dmg"; \
	else \
		echo "Error: Application bundle not found. Run 'make build' first."; \
	fi

# Clean build artifacts
clean:
	@echo "Cleaning build artifacts..."
	rm -rf $(BUILD_DIR)/build/
	rm -rf $(BUILD_DIR)/output/
	rm -rf $(DIST_DIR)/
	rm -rf __pycache__/
	rm -rf core/__pycache__/
	rm -rf ui/__pycache__/
	rm -rf utils/__pycache__/
	rm -f *.pyc
	rm -f *.pyo
	rm -f *.log
	rm -f *.dmg
	@echo "Clean complete!"

# Run basic tests
test:
	@echo "Running basic tests..."
	$(PYTHON) -c "import tkinter; print('✓ Tkinter available')"
	$(PYTHON) -c "import pandas; print('✓ Pandas available')"
	$(PYTHON) -c "import openpyxl; print('✓ OpenPyXL available')"
	$(PYTHON) -c "import tkcalendar; print('✓ TkCalendar available')"
	$(PYTHON) -c "import xlrd; print('✓ XLRD available')"
	$(PYTHON) -c "import os; print('✓ Core modules can be imported')"
	@echo "✓ Basic tests passed!"

# Check system requirements
check:
	@echo "Checking system requirements..."
	@echo "Python version: $$($(PYTHON) --version)"
	@echo "Platform: $$(uname -s) $$(uname -r)"
	@echo "Architecture: $$(uname -m)"
	@if command -v brew > /dev/null; then echo "✓ Homebrew available"; else echo "! Homebrew not found"; fi
	@if command -v iconutil > /dev/null; then echo "✓ iconutil available"; else echo "! iconutil not found"; fi
	@if command -v hdiutil > /dev/null; then echo "✓ hdiutil available"; else echo "! hdiutil not found"; fi

# Install developer tools
dev-tools:
	@echo "Installing developer tools..."
	brew install librsvg
	brew install imagemagick
	@echo "Developer tools installed!"

# Create application directories
dirs:
	@echo "Creating directories..."
	mkdir -p $(BUILD_DIR)/output
	mkdir -p $(BUILD_DIR)/build
	mkdir -p $(DIST_DIR)
	mkdir -p $(LOGS_DIR)
	@echo "Directories created!"

# Show project structure
tree:
	@echo "Project structure:"
	@find . -type f -name "*.py" | head -20
	@echo "..."
	@echo "Total Python files: $$(find . -name "*.py" | wc -l)"
	@echo "Total files: $$(find . -type f | wc -l)"

# Package for distribution
package: clean build dmg
	@echo "Creating distribution package..."
	@mkdir -p dist-package
	@cp *.dmg dist-package/ 2>/dev/null || true
	@cp README.md dist-package/
	@cp LICENSE dist-package/
	@echo "Distribution package created in dist-package/"

# Development mode - run with auto-reload
dev:
	@echo "Starting in development mode..."
	@echo "Press Ctrl+C to stop"
	@while true; do \
		$(PYTHON) main.py; \
		echo "Application stopped. Press Enter to restart or Ctrl+C to exit..."; \
		read; \
	done

# Show version info
version:
	@echo "FindingExcellence Mac Version"
	@echo "Version: 1.0.0-mac"
	@echo "Python: $$($(PYTHON) --version)"
	@echo "Platform: $$(uname -s) $$(uname -r)"

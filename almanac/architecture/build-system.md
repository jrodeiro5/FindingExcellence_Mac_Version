---
title: Build System
topics: [architecture, build]
sources:
  - id: build_sh
    type: file
    path: build_resources/build.sh
  - id: requirements_txt
    type: file
    path: build_resources/requirements.txt
  - id: setup_py
    type: file
    path: setup.py
  - id: Makefile
    type: file
    path: Makefile
---


# Build System

The application uses PyInstaller to bundle into a Mac `.app` bundle, with
additional tools for creating disk images and distribution packages.

## Build Process

The `build_resources/build.sh` [@build_sh] script in [@build_sh] automates the entire build process:

1. **Environment check** — Verifies Python 3.13+ is available
2. **Dependency installation** — Installs required packages from `requirements.txt`
3. **Icon generation** — Converts SVG to `.icns` format using `rsvg-convert` and `iconutil`
4. **PyInstaller build** — Creates the application bundle using `FindingExcellence.spec`
5. **Distribution** — Copies the bundle to the `dist/` directory
6. **Disk image** — Creates a `.dmg` file using `hdiutil` (optional)

## PyInstaller Configuration

The `FindingExcellence.spec` file configures PyInstaller with:

- Application entry point: `main.py` (see [Application Entry](../architecture/application-entry))
- Hidden imports for core modules
- Data files and resources
- Mac-specific bundle settings

## Requirements

The `build_resources/requirements.txt` [@requirements_txt] file in [@requirements_txt] specifies dependencies:

- `pandas>=1.5.0` — Excel file processing
- `openpyxl>=3.0.0` — Excel file reading
- `tkcalendar>=1.6.0` — Calendar widget for date selection
- `xlrd>=2.0.0` — Legacy `.xls` file support
- `pyinstaller>=5.0.0` — Application bundling
- `py2app>=0.28.0` — Alternative bundling tool (optional)

## Makefile Targets

The `Makefile` `[@Makefile]` [@Makefile] in [@Makefile] provides convenient build targets:

- `make install` — Install dependencies and set up the project
- `make run` — Run the application directly
- `make build` — Build the Mac application bundle
- `make clean` — Clean build artifacts
- `make test` — Run basic tests
- `make dmg` — Create a disk image (requires build)
- `make package` — Create a distribution package

## Distribution

The build process creates:

- `dist/FindingExcellence.app` — The application bundle
- `FindingExcellence-Mac-v1.0.0.dmg` — Disk image (if `hdiutil` is available)
- `dist-package/` — Distribution package with README and LICENSE

## Key Files

- `build_resources/build.sh` [@build_sh] — Main build script
- `build_resources/FindingExcellence.spec` — PyInstaller configuration
- `build_resources/requirements.txt` [@requirements_txt] — Python dependencies
- `setup.py` [@setup_py] — Alternative setup script
- `Makefile` `[@Makefile]` [@Makefile] — Build automation


---
title: Build System
topics: [architecture]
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
  - id: setup_py2app_py
    type: file
    path: setup_py2app.py
  - id: install_executable_sh
    type: file
    path: install_executable.sh
  - id: dev_setup_sh
    type: file
    path: dev-setup.sh
  - id: gitignore
    type: file
    path: .gitignore
  - id: test_installation_py
    type: file
    path: test_installation.py
---


# Build System

The application uses PyInstaller to bundle into a Mac `.app` bundle, with
additional tools for creating disk images and distribution packages.

## Build Process

The `build_resources/build.sh` [@build_sh] script automates the entire build process:

1. **Environment check** — Verifies Python is available and warns if it is
   below 3.13 (the warning does not stop the build)
2. **Dependency installation** — Installs required packages from `requirements.txt` if PyInstaller is missing
3. **Icon generation** — Converts SVG to `.icns` format using `rsvg-convert` and `iconutil`
4. **PyInstaller build** — Creates the application bundle using `FindingExcellence.spec`
5. **Distribution** — Copies the bundle to the `dist/` directory
6. **Disk image** — Creates a `.dmg` file using `hdiutil` (optional)

> `build.sh` invokes `PyInstaller FindingExcellence.spec`, but that spec file is
> not committed to the repository — `build_resources/` currently contains only
> `Info.plist`, `build.sh`, and `requirements.txt`. `.gitignore` ignores `*.spec`
> [@gitignore], so the spec is intentionally untracked, absent from git history,
> and its contents are not recoverable from committed evidence. The spec is expected to follow standard
> PyInstaller fields — an application entry point (`main.py`, see
> [Application Entry](../architecture/application-entry)), hidden imports for
> core modules, data files and resources, and Mac-specific bundle settings — but
> those specifics are not verifiable from the repository.

## Alternative py2app Build

`setup_py2app.py` [@setup_py2app_py] provides a second bundling path using
py2app — the `py2app>=0.28.0` dependency listed in [Requirements](#requirements).
It builds a `.app` bundle around `main.py` with the `resources/` data files,
mirroring the structure PyInstaller produces. It is optional: `build.sh` uses
PyInstaller, not this script.

## Installer and Dev Setup

Two scripts sit in front of the build:

- `install_executable.sh` [@install_executable_sh] — the recommended end-user
  install path (see the repo README). It checks the Python path (overridable via
  the first argument), installs `requirements.txt`, checks for `iconutil` and
  `rsvg-convert`, then invokes `build_resources/build.sh` with the resolved
  `PYTHON_PATH`.
- `dev-setup.sh` [@dev_setup_sh] — a quick development setup: creates a `venv/`,
  installs `requirements.txt` into it, sets script permissions, and creates the
  output directories.

## Requirements

The `build_resources/requirements.txt` [@requirements_txt] file specifies dependencies:

- `pandas>=1.5.0` — Excel file processing
- `openpyxl>=3.0.0` — Excel file reading
- `tkcalendar>=1.6.0` — Calendar widget for date selection
- `xlrd>=2.0.0` — Legacy `.xls` file support
- `pyinstaller>=5.0.0` — Application bundling
- `py2app>=0.28.0` — Alternative bundling tool (optional)

## Makefile Targets

The `Makefile` [@Makefile] provides convenient build targets:

- `make install` — Install dependencies and set up the project (also the default target)
- `make deps` — Install only dependencies
- `make setup` — Run the setup script
- `make run` — Run the application directly
- `make dev` — Run with auto-reload (restarts on exit)
- `make build` — Build the Mac application bundle
- `make build-fast` — Quick PyInstaller build without full setup
- `make clean` — Clean build artifacts
- `make test` — Run basic tests
- `make dmg` — Create a disk image (requires build)
- `make package` — Create a distribution package (`clean` + `build` + `dmg`, then bundles README/LICENSE into `dist-package/`)
- `make check` — Check system requirements
- `make dev-tools` — Install developer tools (`librsvg`, `imagemagick` via Homebrew)
- `make dirs` — Create build output directories
- `make tree` — Show project structure
- `make version` — Show version info
- `make help` — Show the target list

## Verification

Two verification paths exist and check different things. `make test` runs inline
import checks (tkinter, pandas, openpyxl, tkcalendar, xlrd) — a quick sanity
check that the dependencies import. `test_installation.py` [@test_installation_py]
is a standalone runner (~300 lines) that goes further: it checks the Python
version, macOS platform, Tkinter availability, required packages, core/UI/utils
module imports, presence of required files, Mac-specific path handling, the
configuration system, the Excel processor's supported extensions, and basic UI
creation. It is the deeper end-to-end check. Neither path builds the bundle —
they verify the install, not the artifact.

## Distribution

The build process creates:

- `dist/FindingExcellence.app` — The application bundle
- `FindingExcellence-Mac-v1.0.0.dmg` — Disk image created by `build.sh` (if
  `hdiutil` is available)
- `dist-package/` — Distribution package with README and LICENSE (via
  `make package`)

Note that `make dmg` is a separate target that creates
`FindingExcellence-Mac.dmg` (without the version suffix) from `dist/`, while
`build.sh` creates `FindingExcellence-Mac-v1.0.0.dmg` from the same bundle.

## Key Files

- `build_resources/build.sh` [@build_sh] — Main build script
- `build_resources/FindingExcellence.spec` — PyInstaller spec referenced by `build.sh` (not committed to the repository)
- `build_resources/requirements.txt` [@requirements_txt] — Python dependencies
- `setup.py` [@setup_py] — Alternative setup script
- `Makefile` [@Makefile] — Build automation
- `install_executable.sh` [@install_executable_sh] — End-user installer (checks Python, installs deps, invokes `build.sh`)
- `dev-setup.sh` [@dev_setup_sh] — Quick development setup (venv, deps, permissions, directories)
- `test_installation.py` [@test_installation_py] — Standalone verification runner (imports, file structure, Mac features, config, UI)

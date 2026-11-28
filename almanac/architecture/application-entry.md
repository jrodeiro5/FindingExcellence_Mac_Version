---
title: Application Entry
topics: [architecture, application]
sources:
  - id: main_py
    type: file
    path: main.py
  - id: ui_main_window_py
    type: file
    path: ui/main_window.py
  - id: logging_setup_py
    type: file
    path: utils/logging_setup.py
---


# Application Entry

The application entry point in `main.py` [@main_py] handles environment initialization,
logging setup, and Tkinter window creation with Mac-specific attributes.

## Initialization Flow

The `main()` function in [@main_py] executes in this order:

1. `setup_mac_environment()` configures platform-specific behavior
2. `setup_logging()` initializes the application logger
3. Tkinter root window is created with Mac-specific styling
4. `ExcelFinderApp` is instantiated with the root window (see [UI Architecture](../architecture/ui-architecture))
5. Mac-style menu bar is constructed
6. Main event loop starts

## Mac Environment Setup

The `setup_mac_environment()` function handles platform-specific initialization (see [Mac Integration](../architecture/mac-integration)):

- Sets `TK_SILENCE_DEPRECATION=1` to suppress Tkinter deprecation warnings
- When running as a frozen bundle (`sys.frozen`), changes the working directory
  to the application bundle directory

## Logging

`setup_logging()` runs second in the initialization flow and writes logs to a
Mac-specific location ([logging_setup.py](../../utils/logging_setup.py)) [@logging_setup_py]:

```
~/Library/Application Support/FindingExcellence/Logs/finding_excellence.log
```

On non-Mac platforms it falls back to the current working directory. The logger
writes to both the file and the console. The log file location differs from the
configuration file ([Configuration](../architecture/configuration)), which lives
at `~/Library/Application Support/FindingExcellence/finding_excellence_config.json`.

## Window Configuration

The main window is configured with Mac-specific attributes:

- Retina display scaling via `tk.call('tk', 'scaling', 2.0)`
- Native Mac window style using `::tk::unsupported::MacWindowStyle`
- Minimum window size of 800x600
- Centered on screen based on screen dimensions

`main.py` sets Retina scaling to `2.0` early, but later resets it to `1.0`. The
code labels this step "Enable full screen support", though it only changes
scaling, not fullscreen state. `ExcelFinderApp.setup_mac_specific()` in
`ui/main_window.py` resets scaling to `1.0` as well, so the effective Retina
scaling of the running window is `1.0`.

## Menu Bar

On macOS, a native-style menu bar is created with:

- **FindingExcellence menu**: About dialog and Quit (Cmd+Q)
- **File menu**: New Search (Cmd+N) and Export Results (Cmd+E)
- **Edit menu**: Copy (Cmd+C) and Select All (Cmd+A)
- **View menu**: Refresh (Cmd+R)

Keyboard shortcuts are bound to both the menu commands and direct key bindings.

## Error Handling

The application wraps initialization in try/except blocks as defined in [@main_py]:

- Initialization errors show a dialog with the error message and a log file path
- Fatal errors display a message box with the error and a note to check the log
- All errors are logged with full tracebacks

The initialization-error dialog prints `os.path.abspath('finding_excellence.log')`,
the CWD-relative log path — not the actual Mac log location
(`~/Library/Application Support/FindingExcellence/Logs/finding_excellence.log`,
see [Logging](#logging)). The dialog's path is therefore misleading on macOS.

## Key Files

- `main.py` [@main_py] — Application entry point, environment setup, window creation
- `ui/main_window.py` [@ui_main_window_py] — `ExcelFinderApp` class, the main application window

---
title: Mac Integration
topics: [architecture, mac]
sources:
  - id: build_resources_info_plist
    type: file
    path: build_resources/Info.plist
  - id: main_py
    type: file
    path: main.py
  - id: ui_main_window_py
    type: file
    path: ui/main_window.py
  - id: ui_dialogs_py
    type: file
    path: ui/dialogs.py
  - id: ui_results_panel_py
    type: file
    path: ui/results_panel.py
  - id: ui_keyboard_shortcuts_py
    type: file
    path: ui/keyboard_shortcuts.py
---


# Mac Integration

The application integrates with macOS through native window styling, Info.plist
metadata, Finder integration, and platform-specific path handling.

## Info.plist Configuration

The `build_resources/Info.plist` [@build_resources_info_plist] file in [@build_resources_info_plist] defines the application bundle metadata:

- **Bundle ID**: `com.findingexcellence.app`
- **Version**: 1.0.0
- **Minimum system version**: 10.14.0 (Mojave)
- **Category**: `public.app-category.productivity`
- **High resolution capable**: Yes
- **Document types**: `.xls`, `.xlsx`, `.xlsm` (as "Microsoft Excel Document")

### URL Scheme

The app registers a custom URL scheme `findingexcellence` in
`CFBundleURLSchemes`, so it can be invoked via `findingexcellence://` URIs for
potential future integration with other applications. The registered scheme
string is `findingexcellence` (not the full `://` URI).

### Exported Type Declaration

The app defines an exported type `com.findingexcellence.results` with the
`.fexc` file extension for search result exports.

### Folder Usage Descriptions

The Info.plist includes usage descriptions for:

- Desktop folder
- Documents folder
- Downloads folder
- Removable volumes

These appear in macOS permission dialogs when the app first accesses these
folders.

## Native Window Styling

The application uses Tkinter's Mac-specific window attributes as implemented in [@main_py] and [@ui_main_window_py], tying together launch-time setup (see [Application Entry](../architecture/application-entry)) and UI-layer styling (see [UI Architecture](../architecture/ui-architecture)):

- `::tk::unsupported::MacWindowStyle` with `documentProc` style for main
  window and dialog windows
- `moveableModal` style for calendar dialogs
- Retina display scaling via `tk.call('tk', 'scaling', ...)`

## Finder Integration

The running application (`ExcelFinderApp` in `ui/main_window.py`) integrates with Finder through:

- **Reveal in Finder**: Uses `open -R <path>` to highlight files in Finder
- **Open File**: Uses `open <path>` to open files with their default application

A **Get Info** menu item that opens the Finder information window via AppleScript
(`osascript`) exists in `ui/results_panel.py` [@ui_results_panel_py]. `ResultsPanel`
is one of the panel classes that is defined and re-exported in `ui/__init__.py`
but never instantiated by `ExcelFinderApp`, so Get Info is not active in the
running application.

## Path Handling

The application handles Mac-specific paths:

- Expands `~` to the user's home directory
- Uses `os.path.expanduser()` for path resolution
- Displays paths with `~` prefix in the UI (replaces home directory with `~`)

## Keyboard Shortcuts

The running application binds the Command key in two places:

- `ExcelFinderApp` (`ui/main_window.py`): Cmd+Q (quit), Cmd+W (close window),
  Cmd+N (new search), Cmd+F (focus the search field — bound but a no-op; see
  [UI Architecture](../architecture/ui-architecture))
- `main.py` (menu bar and direct bindings): Cmd+Q (quit), Cmd+N (new search),
  Cmd+E (export results), Cmd+C (copy), Cmd+A (select all), Cmd+R (refresh)

Cmd+M (minimize) and F1 (keyboard-shortcuts help) exist only in
`KeyboardShortcutsManager` (`ui/keyboard_shortcuts.py`), another class that is
defined but never wired into `ExcelFinderApp`. Those shortcuts are not active in
the running application.

## Key Files

- `build_resources/Info.plist` [@build_resources_info_plist] — Application bundle metadata
- `main.py` [@main_py] — Application entry point, environment setup, window creation
- `ui/main_window.py` [@ui_main_window_py] — Mac-specific window attributes and Finder integration
- `ui/dialogs.py` [@ui_dialogs_py] — Mac-specific dialog styling
- `ui/results_panel.py` [@ui_results_panel_py] — Get Info via AppleScript (defined, not wired in)
- `ui/keyboard_shortcuts.py` [@ui_keyboard_shortcuts_py] — `KeyboardShortcutsManager` (Cmd+M, F1; defined, not wired in)

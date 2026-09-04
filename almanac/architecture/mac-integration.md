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

The application integrates with Finder through mechanisms defined in [@ui_dialogs_py]:

- **Reveal in Finder**: Uses `open -R <path>` to highlight files in Finder
- **Get Info**: Uses AppleScript to open the Finder Get Info window
- **Open File**: Uses `open <path>` to open files with their default application

## Path Handling

The application handles Mac-specific paths:

- Expands `~` to the user's home directory
- Uses `os.path.expanduser()` for path resolution
- Displays paths with `~` prefix in the UI (replaces home directory with `~`)

## Keyboard Shortcuts

The application implements Mac-specific keyboard shortcuts:

- Command key bindings for all major actions
- Native Mac window management (Cmd+W to close, Cmd+Q to quit, Cmd+M to minimize)
- F1 key shows keyboard shortcuts help

## Key Files

- `build_resources/Info.plist` [@build_resources_info_plist] — Application bundle metadata
- `main.py` [@main_py] — Environment setup and window initialization
- `ui/main_window.py` [@ui_main_window_py] — Mac-specific window attributes and Finder integration
- `ui/dialogs.py` [@ui_dialogs_py] — Mac-specific dialog styling


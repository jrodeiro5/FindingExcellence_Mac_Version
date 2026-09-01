---
title: UI Architecture
topics: [architecture, ui]
sources:
  - id: ui_main_window_py
    type: file
    path: ui/main_window.py
  - id: ui_search_panel_py
    type: file
    path: ui/search_panel.py
  - id: ui_results_panel_py
    type: file
    path: ui/results_panel.py
  - id: ui_content_search_panel_py
    type: file
    path: ui/content_search_panel.py
  - id: ui_dialogs_py
    type: file
    path: ui/dialogs.py
  - id: ui_keyboard_shortcuts_py
    type: file
    path: ui/keyboard_shortcuts.py
  - id: ui_init_py
    type: file
    path: ui/__init__.py
---


# UI Architecture

The interface is built inline inside the `ExcelFinderApp` main window in
`ui/main_window.py` [@ui_main_window_py]: a search frame, a results Treeview, a
status bar, and a context menu. Three standalone panel classes — `SearchPanel`,
`ResultsPanel`, and `ContentSearchPanel` — exist in the `ui/` package and
communicate through callback dictionaries, but the running application does not
instantiate or wire them in. This page explains how `ExcelFinderApp` composes
the UI and where the panel classes fit (see [Application Entry](../architecture/application-entry))
for where the window is created.

## Inline UI Construction

`ExcelFinderApp.__init__` in [@ui_main_window_py] creates a `ConfigManager`, then
calls `setup_ui()`, `load_window_config()`, and `setup_mac_specific()`. The
`setup_ui()` method composes the whole interface directly rather than composing
panel objects:

- a "Search Configuration" frame with a search-paths entry (with a browse
  button), a keywords entry, a case-sensitive checkbox, and a Search button
- a "Results" frame holding a `ttk.Treeview` (columns name/path/modified) with
  scrollbars and a status bar
- a results context menu (Open File, Reveal in Finder, Copy Path, Export
  Results)

`display_results()` inserts `(filename, display_path, modified)` tuples into the
Treeview, converting absolute paths to a `~`-prefixed form on macOS. Window
closing goes through `on_closing()`, which calls `save_window_config()` —
persisting `window_geometry` and `case_sensitive` — before destroying the root.

## The Panel Classes (Defined but Not Wired In)

`ui/search_panel.py` [@ui_search_panel_py], `ui/results_panel.py` [@ui_results_panel_py],
and `ui/content_search_panel.py` [@ui_content_search_panel_py] define
`SearchPanel`, `ResultsPanel`, and `ContentSearchPanel`. Each constructor takes
a `callbacks` dictionary and drives behavior through named keys such as
`on_filename_search`, `on_content_search`, `on_result_selection_change`, and
`on_export_filename_results`. The classes are re-exported from `ui/__init__.py`
[@ui_init_py], but `ExcelFinderApp` never instantiates them. The only remaining
references are guarded no-ops in `keyboard_shortcuts.py` [@ui_keyboard_shortcuts_py]
(for example `hasattr(self.app, 'search_panel')`), which read attributes that
`ExcelFinderApp` does not expose.

## ExcelFinderApp

`ExcelFinderApp` in [@ui_main_window_py] is the main window. It composes the UI
inline (see [Mac Integration](../architecture/mac-integration) for platform
styling), initializes `ConfigManager` for persistent settings (see
[Configuration](../architecture/configuration)), and manages window closing via
`on_closing()` (which persists `window_geometry` and `case_sensitive`). There is
no fullscreen handling in the code.

## Mac-Specific UI Features

The UI layer implements several Mac-specific behaviors (see [Mac Integration](../architecture/mac-integration)):

- **Native fonts**: SF Pro Display, SF Pro Text, SF Mono on macOS
- **Window styling**: Native Mac window style via Tkinter calls
- **Keyboard shortcuts**: Command key bindings (Cmd+F, Cmd+N, Cmd+E, etc.)
- **Context menus**: Right-click (Button-2) support with Finder integration
- **Placeholder text**: Interactive placeholder text in input fields
- **Retina display**: High-resolution rendering support

## Dialog System

The application uses two dialog types as defined in [@ui_dialogs_py]:

- `CalendarDialog` — Modal date selection using tkcalendar
- `ContentResultsDialog` — Modal results display with export capability

Both dialogs use Mac-specific window styling and keyboard shortcuts.

## Key Files

- `ui/main_window.py` [@ui_main_window_py] — `ExcelFinderApp` class; builds the UI inline
- `ui/search_panel.py` [@ui_search_panel_py] — `SearchPanel` class (defined, not wired in)
- `ui/results_panel.py` [@ui_results_panel_py] — `ResultsPanel` class (defined, not wired in)
- `ui/content_search_panel.py` [@ui_content_search_panel_py] — `ContentSearchPanel` class (defined, not wired in)
- `ui/dialogs.py` [@ui_dialogs_py] — `CalendarDialog` and `ContentResultsDialog` classes
- `ui/keyboard_shortcuts.py` [@ui_keyboard_shortcuts_py] — `KeyboardShortcutsManager` (references the panels only through `hasattr` guards)
- `ui/__init__.py` [@ui_init_py] — re-exports the three panel classes

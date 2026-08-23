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
---


# UI Architecture

The user interface is composed of three main panels that communicate through
callback dictionaries. The `ExcelFinderApp` class orchestrates the UI components.

## Panel Structure

The application uses a three-panel layout as defined in [@ui_search_panel_py], [@ui_results_panel_py], and [@ui_content_search_panel_py]:

1. **SearchPanel** — Handles user input for search criteria (keywords, paths,
   date ranges, filters)
2. **ResultsPanel** — Displays search results in a Treeview with sorting,
   filtering, and context menus; results can be exported (see [Export](../architecture/export))
3. **ContentSearchPanel** — Enables content search within selected files (see [Search Engine](../architecture/search-engine))

## Communication Pattern

Panels communicate through callback dictionaries passed during initialization:

```python
SearchPanel(parent, config_manager, callbacks)
```

Each panel receives callbacks for its specific actions:

- `SearchPanel` → `on_filename_search`, `on_cancel_search`
- `ResultsPanel` → `on_result_selection_change`, `on_export_filename_results`
- `ContentSearchPanel` → `on_content_search`

## ExcelFinderApp

The `ExcelFinderApp` class in [@ui_main_window_py] serves as the main application
window and orchestrates all panels:

- Initializes `ConfigManager` for persistent settings (see [Configuration](../architecture/configuration))
- Creates and manages the three panels
- Handles window lifecycle (close, minimize, fullscreen)
- Manages Mac-specific window attributes and keyboard shortcuts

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

- `ui/main_window.py` [@ui_main_window_py] — `ExcelFinderApp` class (main window)
- `ui/search_panel.py` [@ui_search_panel_py] — `SearchPanel` class (search input)
- `ui/results_panel.py` [@ui_results_panel_py] — `ResultsPanel` class (results display)
- `ui/content_search_panel.py` [@ui_content_search_panel_py] — `ContentSearchPanel` class (content search)
- `ui/dialogs.py` [@ui_dialogs_py] — `CalendarDialog` and `ContentResultsDialog` classes
- `ui/keyboard_shortcuts.py` [@ui_keyboard_shortcuts_py] — `KeyboardShortcutsManager` class


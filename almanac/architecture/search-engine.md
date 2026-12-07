---
title: Search Engine
topics: [architecture, search]
sources:
  - id: core_file_search_py
    type: file
    path: core/file_search.py
  - id: core_content_search_py
    type: file
    path: core/content_search.py
  - id: core_excel_processor_py
    type: file
    path: core/excel_processor.py
  - id: ui_content_search_panel_py
    type: file
    path: ui/content_search_panel.py
---


# Search Engine

The search engine consists of three core modules that handle filename matching
and in-file content searching.

## FileSearch

The `FileSearch` class in [@core_file_search_py] handles filename-based searching with Mac-specific
optimizations.

### Default Search Paths

`FileSearch.get_default_search_paths()` [@core_file_search_py] returns, on macOS:

- `~/Documents`
- `~/Downloads`
- `~/Desktop`
- `~/OneDrive`
- `~/Dropbox`
- `~/Google Drive`

The list is not filtered by existence at return time; `search_by_filename()`
drops paths that do not exist (with a warning) before walking. Note that the
running application never calls this method: the UI seeds the search-paths
entry from `ConfigManager.get_search_paths()`, which returns the configured
`default_search_paths` or, when unset, only `~/Documents`, `~/Downloads`, and
`~/Desktop` (see [Configuration](../architecture/configuration)). The six-path
list is `FileSearch`'s own fallback, not the app's default.

### Search Algorithm

The `search_by_filename()` method:

1. Expands user paths (e.g., `~` → home directory)
2. Walks directories recursively using `os.walk()`
3. Filters out excluded directories — on macOS every dot-directory is dropped
   (`dirs[:] = [d for d in dirs if not d.startswith('.') ...]`), plus
   `.git`, `.svn`, `node_modules`, `.vscode`, and `.idea`; Mac system names
   (`.DS_Store`, `__MACOSX`, `.Trash`, `.fseventsd`, `.Spotlight-V100`,
   `.VolumeIcon.icns`, `.com.apple.timemachine.donotpresent`, `.AppleDouble`,
   `.LSOverride`, `Icon\r`, `._*`) are also dropped as directories
4. Skips Mac system files (`.DS_Store`, `._*`)
5. Matches filenames against provided keywords (case-sensitive option)
6. Filters by date range if specified
7. Returns tuples of (filename, full_path, modified_time)

### Cancellation

Search operations support cancellation via a `threading.Event`. The search
checks the cancel event periodically during directory and file walking.

## ContentSearch

The `ContentSearch` class in [@core_content_search_py] handles content-based searching within Excel files
using `concurrent.futures.ThreadPoolExecutor`.

### Worker Thread Configuration

- macOS: `max(2, min(8, os.cpu_count()))` workers
- Other platforms: `max(1, os.cpu_count() // 2)` workers

### Search Algorithm

The `search_files_contents()` method:

1. Submits file processing tasks to the thread pool
2. Processes completed futures as they finish
3. For each file, calls `ExcelProcessor.search_content()`
4. Returns a dictionary mapping file paths to their search results

### Cancellation

The executor can be cancelled by setting the cancel event, which cancels
pending futures (Python 3.9+).

## ExcelProcessor

The `ExcelProcessor` class in [@core_excel_processor_py] handles reading and analyzing Excel files.

### Supported Formats

- `.xls` (via xlrd)
- `.xlsx` (via openpyxl)
- `.xlsm` (via openpyxl)

### Reading Strategy

The `diagnose_excel_file()` method implements a fallback chain, but the chain
depends on the extension:

- **`.xls`** — single strategy: pandas with the `xlrd` engine
  (`pd.read_excel(file_path, engine='xlrd', sheet_name=None)`). If it fails,
  the file is reported as an error with no further fallback.
- **`.xlsx`/`.xlsm`** — a three-step chain:
  1. **pandas + openpyxl** — Primary method
  2. **Direct openpyxl** — Fallback with `read_only=True, data_only=True, strict=False`
  3. **Text-based fallback** — Last resort for corrupted files, reads raw bytes
     and wraps in a mock structure

### Content Search

Content search is not invoked by the running application: `ExcelFinderApp` only
calls `FileSearch.search_by_filename()`. `ContentSearch` is reachable only
through the core modules directly — the defined-but-unwired
`ContentSearchPanel` (see [UI Architecture](../architecture/ui-architecture))
never calls it either; it only fires an `on_content_search` callback
[@ui_content_search_panel_py] that no live caller handles. The
`search_content()` method:

1. Opens the file using `diagnose_excel_file()`
2. Iterates through all cells in all sheets
3. Checks each cell value against the provided keywords
4. Returns a list of matches with file path, keyword, sheet, cell reference,
   and value

### Mac-Specific Handling

- Skips resource fork files (`._*`)
- Uses Mac-specific path handling for display

## Key Files

- `core/file_search.py` [@core_file_search_py] — `FileSearch` class
- `core/content_search.py` [@core_content_search_py] — `ContentSearch` class
- `core/excel_processor.py` [@core_excel_processor_py] — `ExcelProcessor` class


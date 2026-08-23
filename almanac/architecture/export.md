---
title: Export
topics: [architecture, export]
sources:
  - id: utils_export_py
    type: file
    path: utils/export.py
---


# Export

The application exports search results to CSV or text files through the
`ExportManager` class.

## Export Methods

The `ExportManager` class in [@utils_export_py] provides two export methods:

### Filename Results Export

`export_filename_results()` exports filename search results to CSV:

- Creates the output directory if it doesn't exist
- Writes a CSV with columns: File Name, Full Path, Modified Date
- Handles both raw tuples and treeview items
- Converts paths to display format on macOS (replaces home directory with `~`)

### Content Results Export

`export_content_results()` exports content search results to CSV or text:

- **CSV format**: Columns are File Path, Keyword, Sheet, Cell, Value Snippet
- **Text format**: Human-readable format with file headers and findings
- Truncates long values to 200 characters
- Handles error entries (files that couldn't be processed)

## Default Export Path

On macOS, the default export directory is `~/Downloads`. On other platforms,
it's the current working directory. Export is invoked from the results panel in
[UI Architecture](../architecture/ui-architecture).

## Key Files

- `utils/export.py` [@utils_export_py] — `ExportManager` class


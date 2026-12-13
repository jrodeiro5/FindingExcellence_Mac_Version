---
title: Configuration
topics: [architecture, persistence]
sources:
  - id: core_config_manager_py
    type: file
    path: core/config_manager.py
---


# Configuration

The application stores user preferences and search history in a JSON file
located in the macOS Application Support directory.

## Storage Location

On macOS, configuration is stored at:

```
~/Library/Application Support/FindingExcellence/finding_excellence_config.json
```

On other platforms, it falls back to the current working directory.

## Configuration Manager

The `ConfigManager` class in [@core_config_manager_py] handles all configuration operations:

- **Loading**: Reads existing config or creates default config
- **Saving**: Persists changes to disk
- **Access**: Provides get/set/update methods for individual keys

## Default Configuration

The default configuration includes:

- `window_geometry`: "1000x750"
- `last_search_keywords`: []
- `recent_searches`: [] (up to 10)
- `export_format`: "csv"
- `case_sensitive`: False
- `max_workers`: 4
- `log_level`: "INFO"
- `default_search_paths`: [Documents, Downloads, Desktop] — set only on macOS;
  non-Mac default configs omit the key entirely

## Search Paths

The `get_search_paths()` method returns the configured search paths, with
Mac-specific defaults if none are configured:

- `~/Documents`
- `~/Downloads`
- `~/Desktop`

## Recent Searches

The `add_recent_search()` method maintains a list of the 10 most recent
search terms, with the most recent at the front. It is never called by the
running application — the UI neither records nor reads recent searches.

## What the Running App Actually Reads

Only three of the default keys are read by the running application:

- `window_geometry` and `case_sensitive` — loaded and saved by
  `ExcelFinderApp.load_window_config()` / `save_window_config()`
- `default_search_paths` — read by `get_search_paths()`, which seeds the
  search-paths entry (see [UI Architecture](../architecture/ui-architecture))
  and is consumed by the [Search Engine](../architecture/search-engine)

The rest of the defaults are never read: `last_search_keywords`,
`recent_searches` (and `add_recent_search()`), `export_format`, `max_workers`
(`ContentSearch` computes its own worker count), and `log_level` (`setup_logging()`
hardcodes `logging.INFO`).

## Key Files

- `core/config_manager.py` [@core_config_manager_py] — `ConfigManager` class


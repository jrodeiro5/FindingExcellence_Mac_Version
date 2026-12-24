---
title: CodeAlmanac Wiki
topics: [wiki]
sources: []
---

# CodeAlmanac Wiki

This wiki records the durable knowledge about this repository that the code
cannot say on its own: architectural decisions, cross-file flows, invariants,
dead-code traps, and Mac-specific gotchas. It is maintained alongside the code;
when the two disagree, the code wins.

The application is a Mac-native Tkinter desktop app that searches Excel files
by filename and content. The architecture pages explain the system in reading
order — see the [Architecture Hub](architecture) for the full map and
connection graph.

## Architecture Pages

- [Application Entry](architecture/application-entry) — `main.py`: environment
  setup, logging, window creation, menu bar.
- [UI Architecture](architecture/ui-architecture) — `ExcelFinderApp` composes
  the UI inline; the three panel classes are defined but not wired in.
- [Search Engine](architecture/search-engine) — `FileSearch`, `ContentSearch`,
  and `ExcelProcessor` coordinate filename and content search.
- [Configuration](architecture/configuration) — `ConfigManager` persists settings
  in `~/Library/Application Support/FindingExcellence/`.
- [Mac Integration](architecture/mac-integration) — Platform detection, native
  window styling, Info.plist metadata, Finder integration.
- [Export](architecture/export) — Results export to CSV or text formats.
- [Build System](architecture/build-system) — PyInstaller bundling, disk images,
  and distribution.

## Conventions

- Pages are Markdown files under `almanac/`, organized by folder (`architecture/`).
- Topic assignments live in `topics.yaml`.
- File evidence goes in `sources:` frontmatter with `type: file`; inline links
  connect wiki pages.
- File and folder source paths must end with `/` when they refer to a directory.

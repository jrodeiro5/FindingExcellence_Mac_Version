---
title: CodeAlmanac Wiki
topics: [wiki]
sources: []
---

# CodeAlmanac Wiki

This is the living wiki for this repository. It records the durable knowledge
the code cannot say: decisions, flows, invariants, incidents, gotchas, and
project context that future agents should not rediscover from scratch.

## Notability Bar

Write a page when it preserves non-obvious knowledge that will help a future
agent work safely in this codebase.

Good pages explain:

- a decision that took research or trial-and-error
- a cross-file flow
- an invariant or gotcha not visible from one file
- an external dependency as this repo uses it
- a product or operational constraint that shapes future work

Do not write pages that restate nearby code.

## Topic Taxonomy

Topics live in `topics.yaml`. Pages are Markdown files directly under
`almanac/`, including nested folders.

## Links

Use normal Markdown links between pages. Put file evidence in `sources:`.

## Architecture

The application is a Mac-native Tkinter desktop app that searches Excel files
by filename and content. See the [Architecture Hub](architecture) for reading
order and how the pages below connect. The architecture pages explain the
system:

- [Architecture Hub](architecture) — Reading order and how the pages below connect.
- [Application Entry](architecture/application-entry) — How `main.py` initializes
  the application, handles Mac-specific environment setup, and launches the UI.
- [UI Architecture](architecture/ui-architecture) — How `ExcelFinderApp` composes
  the UI inline, and where the three defined-but-unwired panel classes fit.
- [Search Engine](architecture/search-engine) — How `FileSearch`, `ContentSearch`,
  and `ExcelProcessor` coordinate to find files and search their contents.
- [Mac Integration](architecture/mac-integration) — Platform detection, native
  window styling, Info.plist metadata, and Finder integration.
- [Build System](architecture/build-system) — How the application bundles into a
  `.app` via PyInstaller, builds disk images, and distributes.
- [Configuration](architecture/configuration) — How `ConfigManager` stores settings
  in `~/Library/Application Support/FindingExcellence/`.
- [Export](architecture/export) — How search results export to CSV or text formats.

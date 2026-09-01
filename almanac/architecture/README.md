---
title: Architecture Hub
topics: [architecture]
sources: []
---

# Architecture Hub

Reading order for the macOS app's architecture. Each page covers one system
area; this page explains how the areas connect and in what order to read them.

The app runs as one process. `main.py` configures the environment and launches
the UI ([Application Entry](application-entry)); the UI composes three panels
that drive a search ([UI Architecture](ui-architecture)); the panels call the
core search modules ([Search Engine](search-engine)) and read their default
search paths from [Configuration](configuration). Platform concerns — window
styling, Info.plist metadata, Finder, and path handling — are covered by
[Mac Integration](mac-integration). Results leave through [Export](export), and
the whole app is bundled and distributed by the [Build System](build-system).

## Suggested Reading Order

1. [Application Entry](application-entry) — where the process starts and the
   window is created.
2. [UI Architecture](ui-architecture) — how the three panels communicate and
   drive a search.
3. [Search Engine](search-engine) — how filename and content search run.
4. [Configuration](configuration) — where settings and default search paths
   persist.
5. [Mac Integration](mac-integration) — the platform layer under launch, UI,
   and build.
6. [Export](export) — how results leave the app.
7. [Build System](build-system) — how the app is bundled into a `.app` and
   distributed.

## How the Pages Connect

- **Application Entry** instantiates the `ExcelFinderApp` window described in
  **UI Architecture** and performs the environment setup that **Mac
  Integration** details.
- **UI Architecture** calls the **Search Engine** and **Configuration**, and
  passes results to **Export**.
- **Search Engine** obtains its default search paths from **Configuration**.
- **Mac Integration** is referenced by Application Entry, UI Architecture, and
  the **Build System** (Info.plist).
- **Build System** bundles the modules described across the other pages.

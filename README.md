# Project Catalog

Eleven illustrated project pages from November 2026, covering web apps, PDFs, and Codex skills. GitHub Pages serves the full catalog from one static index. Each image opens at full size and has a matching text feature list on the site.

Open `index.html` to browse a local copy. No server or build step is needed for the published files.

## Source

- `source/entries.json` contains the catalog copy and artwork subjects.
- `source/build.py` regenerates the index. With Pillow and the original ImageGen illustrations, it also exports the artwork as WebP.
- `pages/` contains the finished images. The illustrations were generated with built-in ImageGen. Each image contains only the generated artwork. Feature lists are selectable text in the catalog.

The shared ImageGen brief and subject list are recorded in [source/prompts.md](source/prompts.md).

# November Work Catalog

Eleven illustrated project pages from November 2026, covering web apps, PDFs, and Codex skills. GitHub Pages serves the full catalog from one static index. Each image opens at full size and has a matching text feature list on the site.

Open `index.html` to browse a local copy. No server or build step is needed for the published files.

## Source

- `source/entries.json` contains the catalog copy and artwork subjects.
- `source/build.py` regenerates the index. With Pillow, Georgia and Arial fonts, and the original illustrations, it also typesets the page images.
- `pages/` contains the finished images. The illustrations were generated with built-in ImageGen. The feature copy was then typeset into each image.

The shared ImageGen brief and subject list are recorded in [source/prompts.md](source/prompts.md).

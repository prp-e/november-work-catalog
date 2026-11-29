"""Build the static index and gallery images from the catalog copy and artwork."""
import argparse
import html
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ENTRIES = json.loads((ROOT / "source/entries.json").read_text())
GROUPS = {"Web apps": "web-apps", "PDFs": "pdfs", "Skills": "skills"}
ESC = html.escape


def save_artwork(ident, original):
    with Image.open(original) as generated:
        artwork = generated.convert("RGB")
        artwork.thumbnail((1200, 800), Image.Resampling.LANCZOS)
        artwork.save(ROOT / "pages" / f"{ident}.webp", quality=88, method=6)


def card(entry):
    ident, title = (ESC(entry[key]) for key in ("id", "title"))
    feature_list = "\n".join(f"              <li>{ESC(item)}</li>" for item in entry["features"])
    image = f"pages/{ident}.webp"
    actions = f'<a href="{image}" download>Download image</a>'
    if entry.get("link"):
        actions += f' <a href="{ESC(entry["link"])}">{ESC(entry["label"])}</a>'
    artifact = f'          <p>Artifact <code>{ESC(entry["artifact"])}</code></p>\n' if entry.get("artifact") else ""
    loading = ' loading="lazy"' if ident != ENTRIES[0]["id"] else ""
    return f"""        <article id="{ident}">
          <figure>
            <a href="{image}" aria-label="Open full-size catalog image for {title}">
              <img src="{image}" width="1200" height="800"{loading} alt="Illustration for {title}">
            </a>
          </figure>
          <h3>{title}</h3>
          <p>{ESC(entry["summary"])}</p>
          <details>
            <summary>Read features</summary>
            <ul>
{feature_list}
            </ul>
          </details>
{artifact}          <div class="actions">{actions}</div>
        </article>"""


def make_index():
    navigation = "\n".join(f'        <li><a href="#{ident}">{group}</a></li>' for group, ident in GROUPS.items())
    sections = []
    for group, ident in GROUPS.items():
        cards = "\n".join(card(entry) for entry in ENTRIES if entry["group"] == group)
        sections.append(f"""    <section id="{ident}" aria-labelledby="{ident}-title">
      <h2 id="{ident}-title">{group}</h2>
      <div class="grid">
{cards}
      </div>
    </section>""")
    body = "\n".join(sections)
    (ROOT / "index.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="An illustrated catalog of web apps, PDF projects, and Codex skills.">
  <title>Project Catalog</title>
  <link rel="stylesheet" href="style.css">
</head>
<body id="top">
  <header>
    <h1>Project Catalog</h1>
    <p>Browse browser apps, PDFs, and Codex skills.</p>
  </header>
  <nav aria-label="Catalog sections">
    <ul>
{navigation}
    </ul>
  </nav>
  <main>
{body}
  </main>
  <footer><a href="#top">Back to top</a></footer>
</body>
</html>
""", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--art-dir", type=Path, help="Directory of generated PNGs named by entry ID")
    args = parser.parse_args()
    make_index()
    if args.art_dir:
        for entry in ENTRIES:
            save_artwork(entry["id"], args.art_dir / f'{entry["id"]}.png')

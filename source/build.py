"""Build the static index and illustrated pages from the catalog copy and artwork."""
import argparse
import html
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
ENTRIES = json.loads((ROOT / "source/entries.json").read_text())
GROUPS = {"Web apps": "web-apps", "PDFs": "pdfs", "Skills": "skills"}
ESC = html.escape


def draw_wrapped(draw, text, position, width, font, fill, line_spacing):
    x, y = position
    line = ""
    for word in text.split():
        candidate = f"{line} {word}".strip()
        if line and draw.textlength(candidate, font=font) > width:
            draw.text((x, y), line, font=font, fill=fill, anchor="lt")
            y += line_spacing
            line = word
        else:
            line = candidate
    if line:
        draw.text((x, y), line, font=font, fill=fill, anchor="lt")
        y += line_spacing
    return y


def make_page(entry, art, fonts):
    canvas = Image.new("RGB", (1200, 1500), "#101726")
    draw = ImageDraw.Draw(canvas)
    cream, muted, gold, rule = "#f4efdf", "#c9d1e3", "#e5bf82", "#414a5d"
    serif, sans, bold = (fonts / name for name in ("Georgia.ttf", "Arial.ttf", "Arial Bold.ttf"))
    small = ImageFont.truetype(str(bold), 25)
    title = ImageFont.truetype(str(serif), 72)
    while draw.textlength(entry["title"], font=title) > 1060:
        title = ImageFont.truetype(str(serif), title.size - 2)
    body = ImageFont.truetype(str(sans), 33)
    feature = ImageFont.truetype(str(sans), 32)
    draw.text((70, 53), f'NOVEMBER 2026  /  {entry["group"].upper()}', font=small, fill=gold, anchor="lt")
    draw.line((70, 104, 1130, 104), fill=rule, width=2)
    draw.text((70, 140), entry["title"], font=title, fill=cream, anchor="lt")
    end = draw_wrapped(draw, entry["summary"], (72, 239), 1020, body, muted, 43)
    assert end <= 330, entry["id"]
    with Image.open(art) as generated:
        visual = ImageOps.fit(generated.convert("RGB"), (1060, 615), Image.Resampling.LANCZOS)
        canvas.paste(visual, (70, 340))
    draw.rectangle((69, 339, 1130, 955), outline=rule, width=2)
    draw.text((72, 1006), "FEATURES", font=small, fill=gold, anchor="lt")
    y = 1060
    for item in entry["features"]:
        draw.ellipse((74, y + 10, 83, y + 19), fill=gold)
        y = draw_wrapped(draw, item, (105, y), 1005, feature, cream, 40) + 19
    assert y <= 1410, entry["id"]
    draw.line((70, 1417, 1130, 1417), fill=rule, width=2)
    draw.text((72, 1443), "NOVEMBER WORK CATALOG", font=small, fill=muted, anchor="lt")
    canvas.save(ROOT / "pages" / f'{entry["id"]}.jpg', quality=91, optimize=True)


def card(entry):
    ident, title = (ESC(entry[key]) for key in ("id", "title"))
    feature_list = "\n".join(f"              <li>{ESC(item)}</li>" for item in entry["features"])
    image = f"pages/{ident}.jpg"
    actions = f'<a href="{image}" download>Download image</a>'
    if entry.get("link"):
        actions += f' <a href="{ESC(entry["link"])}">{ESC(entry["label"])}</a>'
    artifact = f'          <p>Artifact <code>{ESC(entry["artifact"])}</code></p>\n' if entry.get("artifact") else ""
    loading = ' loading="lazy"' if ident != ENTRIES[0]["id"] else ""
    return f"""        <article id="{ident}">
          <figure>
            <a href="{image}" aria-label="Open full-size catalog image for {title}">
              <img src="{image}" width="1200" height="1500"{loading} alt="{title} illustrated catalog page">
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
  <meta name="description" content="An illustrated catalog of 12 web apps, PDF projects, and Codex skills from November 2026.">
  <title>November Work Catalog</title>
  <link rel="stylesheet" href="style.css">
</head>
<body id="top">
  <header>
    <p>November 2026</p>
    <h1>Work catalog</h1>
    <p>Twelve illustrated entries covering the browser apps, PDFs, and Codex skills from our November work.</p>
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
    parser.add_argument("--fonts", type=Path, default=Path("/System/Library/Fonts/Supplemental"))
    args = parser.parse_args()
    make_index()
    if args.art_dir:
        for entry in ENTRIES:
            make_page(entry, args.art_dir / f'{entry["id"]}.png', args.fonts)

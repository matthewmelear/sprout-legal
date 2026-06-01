#!/usr/bin/env python3
"""Render Sketchy legal docs from upstream markdown to styled HTML.

Reads the source-of-truth markdown from ../sketchy/legal/ and writes the
HTML siblings into sketchy/. Re-run after any edit upstream.
"""

import html
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
SKETCHY_LEGAL = ROOT.parent / "sketchy" / "legal"

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{title}.">
  <link rel="stylesheet" href="{css_href}">
</head>
<body>
  <header class="site">
    <a href="{home_href}">Sprout Legal</a> &middot; Sketchy
  </header>
  <main>
{body}
    <footer class="site">
      Matthew Melear &middot;
      <a href="mailto:legal@sprout-development.com">legal@sprout-development.com</a>
    </footer>
  </main>
</body>
</html>
"""

INDEX = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sprout Legal</title>
  <meta name="description" content="Legal docs for the Sprout apps.">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main>
    <h1>Sprout Legal</h1>
    <p class="updated">Legal docs for the Sprout apps.</p>
    <h2>Sketchy</h2>
    <ul>
      <li><a href="sketchy/privacy.html">Privacy Policy</a></li>
      <li><a href="sketchy/terms.html">Terms of Service</a></li>
    </ul>
    <footer class="site">
      Matthew Melear &middot;
      <a href="mailto:legal@sprout-development.com">legal@sprout-development.com</a>
    </footer>
  </main>
</body>
</html>
"""


def render(md_path: Path, html_path: Path, css_href: str, home_href: str) -> None:
    text = md_path.read_text(encoding="utf-8")
    body_html = markdown.markdown(text, extensions=["extra", "sane_lists"])
    # Promote the first paragraph that looks like "_Last updated: ..._" to .updated.
    body_html = re.sub(
        r"<p><em>(Last updated:[^<]+)</em></p>",
        r'<p class="updated">\1</p>',
        body_html,
        count=1,
    )
    title_match = re.search(r"^# (.+)$", text, re.MULTILINE)
    title = html.escape(title_match.group(1)) if title_match else "Sketchy"
    html_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.write_text(
        PAGE.format(title=title, body=body_html, css_href=css_href, home_href=home_href),
        encoding="utf-8",
    )


def main() -> None:
    sketchy_out = ROOT / "sketchy"
    render(
        SKETCHY_LEGAL / "privacy.md",
        sketchy_out / "privacy.html",
        css_href="../style.css",
        home_href="../index.html",
    )
    render(
        SKETCHY_LEGAL / "terms.md",
        sketchy_out / "terms.html",
        css_href="../style.css",
        home_href="../index.html",
    )
    (ROOT / "index.html").write_text(INDEX, encoding="utf-8")
    print("rendered:")
    for p in (ROOT / "index.html", sketchy_out / "privacy.html", sketchy_out / "terms.html"):
        print(f"  {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

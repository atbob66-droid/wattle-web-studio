#!/usr/bin/env python3
"""Serve Google Fonts from the site itself (faster first paint, no third party).

Usage: python3 scripts/selfhost_fonts.py leads/<slug>/site

Finds the fonts.googleapis.com stylesheet <link> in the pages, downloads its
CSS with a modern browser UA, keeps only the latin faces, saves the
.woff2 files to site/fonts/, writes site/fonts.css (font-display: swap), and
replaces the Google <link>/<preconnect> tags in every page with
<link rel="stylesheet" href="fonts.css"> plus a <link rel="preload"> for the
first font file (the main heading/body face). Safe to run again.
"""
import html
import re
import sys
import urllib.request
from pathlib import Path

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
LINK_RE = re.compile(r'<link[^>]+href="(https://fonts\.googleapis\.com/css2?\?[^"]+)"[^>]*>\s*', re.I)
PRECONNECT_RE = re.compile(r'<link[^>]+rel="preconnect"[^>]+fonts\.(googleapis|gstatic)\.com[^>]*>\s*', re.I)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    site = Path(sys.argv[1])
    pages = sorted(site.rglob("*.html"))
    urls = []
    for p in pages:
        for u in LINK_RE.findall(p.read_text("utf-8")):
            u = html.unescape(u)
            if u not in urls:
                urls.append(u)
    if not urls:
        print("no Google Fonts link found (already self-hosted?)")
        return
    fonts = site / "fonts"
    fonts.mkdir(exist_ok=True)
    out_css, first_file = [], None
    for u in urls:
        css = get(u).decode("utf-8")
        for block in re.findall(r"(/\* ([\w-]+) \*/\s*@font-face\s*\{[^}]+\})", css):
            text, subset = block
            if subset != "latin":
                continue
            src = re.search(r"url\((https://fonts\.gstatic\.com/[^)]+\.woff2)\)", text)
            fam = re.search(r"font-family:\s*'([^']+)'", text).group(1)
            style = re.search(r"font-style:\s*(\w+)", text).group(1)
            weight = re.search(r"font-weight:\s*([\d ]+)", text).group(1).strip().replace(" ", "-")
            name = f"{re.sub(r'[^a-z0-9]+', '-', fam.lower())}-{weight}-{style}-{subset}.woff2"
            dest = fonts / name
            if not dest.exists():
                dest.write_bytes(get(src.group(1)))
            if subset == "latin" and first_file is None:
                first_file = name
            text = text.replace(src.group(1), f"fonts/{name}")
            text = re.sub(r"font-display:\s*\w+", "font-display: swap", text)
            if "font-display" not in text:
                text = text.replace("{", "{\n  font-display: swap;", 1)
            out_css.append(text.strip())
    (site / "fonts.css").write_text("\n".join(out_css) + "\n", "utf-8")
    tag = '<link rel="stylesheet" href="fonts.css">\n'
    if first_file:
        tag = (f'<link rel="preload" href="fonts/{first_file}" as="font" type="font/woff2" crossorigin>\n'
               + tag)
    for p in pages:
        t = p.read_text("utf-8")
        t = PRECONNECT_RE.sub("", t)
        t, n = LINK_RE.subn("", t, count=0)
        if n and 'href="fonts.css"' not in t:
            t = re.sub(r"(<link[^>]+href=\"styles\.css\"[^>]*>)", tag + r"\1", t, count=1) \
                if 'href="styles.css"' in t else t.replace("</head>", tag + "</head>", 1)
        p.write_text(t, "utf-8")
    size = sum(f.stat().st_size for f in fonts.iterdir())
    print(f"self-hosted {len(out_css)} font faces ({size/1024:.0f} KB) from {len(urls)} Google Fonts link(s)")


if __name__ == "__main__":
    main()

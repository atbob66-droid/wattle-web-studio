#!/usr/bin/env python3
"""Check a built site folder for problems before it counts as finished.

Usage: python3 scripts/check_site.py leads/<slug>/site [--preview]
Exit code 0 = clean, 1 = problems listed.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

PLACEHOLDERS = re.compile(
    r"lorem ipsum|dolor sit amet|\bTODO\b|\bTBD\b|\bFIXME\b|placeholder text|your business name|"
    r"\[(?:business|phone|email|address|insert)[^\]]*\]|example\.com|555[- ]?\d{4}|xxx[- ]?xxx",
    re.I,
)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self._in_title = False
        self.h1 = 0
        self.desc = None
        self.links = []
        self.imgs = []
        self.forms = []
        self.og = set()
        self.jsonld = False
        self.viewport = False
        self.lang = None
        self._script_type = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "title":
            self._in_title = True
        if tag == "h1":
            self.h1 += 1
        if tag == "meta":
            if (a.get("name") or "").lower() == "description":
                self.desc = a.get("content", "")
            if (a.get("name") or "").lower() == "viewport":
                self.viewport = True
            if (a.get("property") or "").startswith("og:"):
                self.og.add(a["property"])
        if tag in ("a", "link") and a.get("href"):
            self.links.append((tag, a.get("href"), a.get("rel")))
        if tag in ("img", "source", "script") and (a.get("src") or a.get("srcset")):
            self.imgs.append((tag, (a.get("src") or a.get("srcset").split()[0]), a.get("alt")))
        if tag == "script" and (a.get("type") or "") == "application/ld+json":
            self.jsonld = True
        if tag == "form":
            self.forms.append(a)

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def local_target(root, page, href):
    u = urlparse(href)
    if u.scheme or href.startswith(("//", "#", "mailto:", "tel:", "sms:", "javascript:", "data:")):
        return None
    path = unquote(u.path)
    if not path:
        return None
    target = (root / path.lstrip("/")) if path.startswith("/") else (page.parent / path)
    if str(path).endswith("/"):
        target = target / "index.html"
    return target


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    root = Path(sys.argv[1]).resolve()
    preview = "--preview" in sys.argv
    problems = []
    pages = sorted(root.rglob("*.html"))
    titles = {}
    for req in ["index.html", "404.html", "styles.css"] + ([] if preview else ["thanks.html", "sitemap.xml", "robots.txt"]):
        if not (root / req).exists():
            problems.append(f"missing {req}")
    if not any((root / f).exists() for f in ("favicon.png", "favicon.ico", "favicon.svg")):
        problems.append("missing favicon (favicon.png/ico/svg)")
    has_netlify_form = False
    for p in pages:
        rel = p.relative_to(root).as_posix()
        text = p.read_text("utf-8", errors="replace")
        pg = Page()
        pg.feed(text)
        visible = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", text, flags=re.S | re.I)
        m = PLACEHOLDERS.search(visible)
        if m:
            problems.append(f"{rel}: placeholder-looking text '{m.group(0)}'")
        if rel in ("404.html", "thanks.html"):
            pass
        if not pg.title.strip():
            problems.append(f"{rel}: no <title>")
        else:
            titles.setdefault(pg.title.strip(), []).append(rel)
        if not pg.desc:
            problems.append(f"{rel}: no meta description")
        if pg.h1 != 1:
            problems.append(f"{rel}: has {pg.h1} <h1> (needs exactly 1)")
        if not pg.viewport:
            problems.append(f"{rel}: no viewport meta")
        if not (pg.lang or "").lower().startswith("en"):
            problems.append(f"{rel}: <html lang> should be en-AU")
        if rel not in ("404.html", "thanks.html"):
            for og in ("og:title", "og:description", "og:type", "og:image"):
                if og not in pg.og:
                    problems.append(f"{rel}: missing {og}")
        for tag, href, rel_attr in pg.links:
            t = local_target(root, p, href)
            if t is not None and not t.exists():
                problems.append(f"{rel}: broken link {href}")
        for tag, src, alt in pg.imgs:
            t = local_target(root, p, src)
            if t is not None and not t.exists():
                problems.append(f"{rel}: missing file {src}")
            if tag == "img" and alt is None:
                problems.append(f"{rel}: <img src={src}> has no alt attribute")
        for f in pg.forms:
            if "data-netlify" in f:
                has_netlify_form = True
                if f.get("action") != "/thanks.html":
                    problems.append(f"{rel}: Netlify form action should be /thanks.html")
                if f.get("netlify-honeypot") != "bot-field":
                    problems.append(f"{rel}: form needs netlify-honeypot=\"bot-field\"")
                if 'name="bot-field"' not in text:
                    problems.append(f"{rel}: honeypot input name=\"bot-field\" missing")
                if 'name="form-name"' not in text:
                    problems.append(f"{rel}: hidden form-name input missing")
        if rel == "index.html" and not pg.jsonld:
            problems.append("index.html: no LocalBusiness JSON-LD")
        if re.search(r'href="tel:', text) is None and re.search(r"\b0[2-478]\s?\d{4}\s?\d{4}\b|\b04\d{2}\s?\d{3}\s?\d{3}\b", visible):
            problems.append(f"{rel}: phone number shown without a tel: link")
    for t, rels in titles.items():
        if len(rels) > 1:
            problems.append(f"duplicate <title> '{t}' on {', '.join(rels)}")
    if not preview and not has_netlify_form:
        problems.append("no Netlify contact form (data-netlify=\"true\") found")
    if problems:
        print("PROBLEMS:")
        for x in problems:
            print("  - " + x)
        sys.exit(1)
    print(f"OK: {len(pages)} pages, no problems found")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Make leads/<slug>/preview/ from leads/<slug>/site/.

Usage: python3 scripts/make_preview.py leads/<slug> "<Business name>"

Adds the banner and noindex to every page, writes a blocking robots.txt,
drops sitemap.xml, and switches the contact form off.
"""
import html
import re
import shutil
import sys
from pathlib import Path

BANNER_CSS = (
    "<style id=\"wws-preview-css\">.wws-preview-banner{position:relative;z-index:9999;"
    "background:#1f2937;color:#fff;font:600 14px/1.4 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;"
    "text-align:center;padding:8px 12px;margin:0}.wws-preview-banner a{color:#fde68a}"
    ".wws-form-off{background:#fef3c7;color:#78350f;border-radius:6px;padding:10px 12px;"
    "font-weight:600;margin:0 0 12px}</style>"
)
NOINDEX = '<meta name="robots" content="noindex, nofollow">'


def banner(business):
    b = html.escape(business)
    return (
        f'<div class="wws-preview-banner" role="note">Free preview built by Wattle Web Studio for {b}. '
        "This isn't their official website yet.</div>"
    )


def disable_forms(doc):
    def fix_form(m):
        form = m.group(0)
        open_tag = re.match(r"<form\b[^>]*>", form, re.I).group(0)
        new_open = re.sub(r"\s(data-netlify|netlify-honeypot|netlify|data-netlify-recaptcha)(=\"[^\"]*\"|='[^']*'|=\S+)?", "", open_tag, flags=re.I)
        new_open = re.sub(r"\saction=(\"[^\"]*\"|'[^']*'|\S+)", "", new_open, flags=re.I)
        new_open = new_open[:-1] + ' action="#" onsubmit="return false;" aria-disabled="true">'
        body = form[len(open_tag):]
        # disable fields
        body = re.sub(r"<(input|textarea|select)\b(?![^>]*\bdisabled\b)", r"<\1 disabled", body, flags=re.I)
        # button text
        body = re.sub(r"(<button\b[^>]*>)(.*?)(</button>)",
                      lambda b: re.sub(r"<button\b", "<button disabled", b.group(1), count=1, flags=re.I)
                      + "This form starts working when the site goes live" + b.group(3),
                      body, flags=re.I | re.S)
        body = re.sub(r"<input\b([^>]*\btype=[\"']submit[\"'][^>]*)>",
                      lambda i: re.sub(r"\svalue=(\"[^\"]*\"|'[^']*')", "", "<input" + i.group(1))
                      + ' value="This form starts working when the site goes live">', body, flags=re.I)
        note = ('<p class="wws-form-off">This is a preview: the form starts working when the site goes live. '
                'Until then, please use the phone number or email on this page.</p>')
        return new_open + note + body

    return re.sub(r"<form\b.*?</form>", fix_form, doc, flags=re.I | re.S)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    lead, business = Path(sys.argv[1]), sys.argv[2]
    site, preview = lead / "site", lead / "preview"
    if not site.is_dir():
        sys.exit(f"{site} not found")
    if preview.exists():
        shutil.rmtree(preview)
    shutil.copytree(site, preview)
    (preview / "sitemap.xml").unlink(missing_ok=True)
    (preview / "robots.txt").write_text("User-agent: *\nDisallow: /\n", "utf-8")
    for p in preview.rglob("*.html"):
        doc = p.read_text("utf-8")
        doc = re.sub(r'<meta\s+name=["\']robots["\'][^>]*>\s*', "", doc, flags=re.I)
        doc = re.sub(r"(<head\b[^>]*>)", r"\1\n  " + NOINDEX, doc, count=1, flags=re.I)
        doc = doc.replace("</head>", "  " + BANNER_CSS + "\n</head>", 1)
        doc = re.sub(r"(<body\b[^>]*>)", lambda m: m.group(1) + "\n" + banner(business), doc, count=1, flags=re.I)
        doc = disable_forms(doc)
        p.write_text(doc, "utf-8")
    print(f"preview written to {preview}")


if __name__ == "__main__":
    main()

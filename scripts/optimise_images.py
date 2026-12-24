#!/usr/bin/env python3
"""Make a site's photos fast: WebP, sensible sizes, srcset, no layout shift.

Usage: python3 scripts/optimise_images.py leads/<slug>/site

For every .jpg/.jpeg/.png in site/images/ and its subfolders (except favicons / apple-touch-icon):
  * writes <name>.webp (max 1600px wide, quality 80) and <name>-800.webp
    (800px wide) when the original is wider than 900px
  * removes the original if every page now uses the .webp (keeps it otherwise,
    and always keeps PNGs used by og:image / JSON-LD, which need jpg/png)
Then in every .html page each <img src="images/<name>.<ext>">:
  * src -> the .webp, plus srcset="<name>-800.webp 800w, <name>.webp <W>w"
    and sizes="(max-width: 900px) 100vw, 900px" (unless the tag already has
    srcset/sizes)
  * width/height attributes added from the image (stops layout jumping)
  * loading="lazy" + decoding="async" on every image except the first one on
    the page, which gets fetchpriority="high" (it's usually the hero)
CSS background-image urls (styles.css and inline style=) point at the .webp too.
Safe to run again: already-converted images are skipped.
"""
import re
import sys
from pathlib import Path

from PIL import Image, ImageOps

MAX_W, SMALL_W, Q = 1600, 800, 80
SKIP = re.compile(r"(favicon|apple-touch-icon|og-image|logo.*\.svg)", re.I)


def convert(img_path: Path):
    """Return (webp_name, width, height, small_name_or_None)."""
    out = img_path.with_suffix(".webp")
    small = img_path.with_name(img_path.stem + "-800.webp")
    with Image.open(img_path) as im:
        im = ImageOps.exif_transpose(im)
        has_alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
        im = im.convert("RGBA" if has_alpha else "RGB")
        if im.width > MAX_W:
            im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
        if not out.exists():
            im.save(out, "WEBP", quality=Q, method=6)
        w, h = im.size
        small_name = None
        if w > 900:
            if not small.exists():
                s = im.resize((SMALL_W, round(h * SMALL_W / w)), Image.LANCZOS)
                s.save(small, "WEBP", quality=Q, method=6)
            small_name = small.name
    return out.name, w, h, small_name


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    site = Path(sys.argv[1])
    imgdir = site / "images"
    if not imgdir.is_dir():
        sys.exit(f"{imgdir} not found")
    pages = sorted(site.rglob("*.html"))
    texts = {p: p.read_text("utf-8") for p in pages}
    css = site / "styles.css"
    css_text = css.read_text("utf-8") if css.exists() else ""

    info = {}  # original name -> (webp, w, h, small)
    before = after = 0
    def rel(f):
        return f.relative_to(imgdir).as_posix()

    for f in sorted(imgdir.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in (".jpg", ".jpeg", ".png") or SKIP.search(f.name):
            continue
        before += f.stat().st_size
        webp, w, h, small = convert(f)
        d = rel(f.parent) + "/" if f.parent != imgdir else ""
        info[rel(f)] = (d + webp, w, h, (d + small) if small else None)

    # Already-converted webps (second run): get their sizes for width/height.
    for f in sorted(imgdir.rglob("*.webp")):
        if f.stem.endswith("-800"):
            continue
        with Image.open(f) as im:
            small = f.with_name(f.stem + "-800.webp")
            info.setdefault(rel(f), (rel(f), im.width, im.height, rel(small) if small.exists() else None))

    def rewrite_img(m, first):
        tag = m.group(0)
        src = re.search(r'\bsrc="(?:\./)?images/([^"]+)"', tag)
        if not src or src.group(1) not in info:
            return tag
        webp, w, h, small = info[src.group(1)]
        tag = tag.replace(src.group(0), f'src="images/{webp}"')
        if small and "srcset=" not in tag:
            tag = tag.replace("<img", f'<img srcset="images/{small} 800w, images/{webp} {w}w"'
                                      f' sizes="(max-width: 900px) 100vw, 900px"', 1)
        if "width=" not in tag:
            tag = tag.replace("<img", f'<img width="{w}" height="{h}"', 1)
        if 'fetchpriority="high"' in tag:
            # Hero chosen by hand: respect it, whatever its size.
            first[0] = False
            tag = re.sub(r'\sloading="lazy"', "", tag)
        elif first[0] and w >= 600:
            first[0] = False
            tag = re.sub(r'\sloading="lazy"', "", tag)
            if "fetchpriority" not in tag:
                tag = tag.replace("<img", '<img fetchpriority="high"', 1)
        else:
            if "loading=" not in tag:
                tag = tag.replace("<img", '<img loading="lazy"', 1)
        if "decoding=" not in tag:
            tag = tag.replace("<img", '<img decoding="async"', 1)
        return tag

    for p, t in texts.items():
        body_start = t.find("<body")
        head, body = t[:body_start], t[body_start:]
        first = [True]
        body = re.sub(r"<img\b[^>]*>", lambda m: rewrite_img(m, first), body)
        # Links / data attributes to full-size photos (gallery lightboxes) -> .webp too.
        for orig, (webp, *_r) in info.items():
            if orig != webp:
                body = re.sub(r'((?:href|data-[\w-]+)="(?:\./)?images/)' + re.escape(orig) + '"',
                              lambda m, w=webp: m.group(1) + w + '"', body)
                body = re.sub(r"(url\(\s*['\"]?(?:\./)?images/)" + re.escape(orig) + r"(?=['\"]?\s*\))",
                              lambda m, w=webp: m.group(1) + w, body)
        texts[p] = head + body

    for orig, (webp, *_rest) in info.items():
        if orig == webp:
            continue
        css_text = re.sub(r"images/" + re.escape(orig) + r"(?=[\"')])", "images/" + webp, css_text)

    for p, t in texts.items():
        p.write_text(t, "utf-8")
    if css.exists():
        css.write_text(css_text, "utf-8")

    # Remove originals nobody references any more (meta tags / JSON-LD keep theirs).
    alltext = "\n".join(texts.values()) + css_text
    removed = 0
    for orig, (webp, *_r) in info.items():
        f = imgdir / orig
        if orig != webp and f.exists() and not re.search(re.escape(orig.split("/")[-1]), alltext):
            f.unlink()
            removed += 1
    after = sum(f.stat().st_size for f in imgdir.rglob("*") if f.is_file())
    print(f"images: {len(info)} optimised, {removed} originals removed; "
          f"images folder now {after/1e6:.1f} MB (photos were {before/1e6:.1f} MB)")


if __name__ == "__main__":
    main()

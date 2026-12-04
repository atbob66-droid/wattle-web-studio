#!/usr/bin/env python3
"""Put a lead's preview online at https://<slug>-preview.netlify.app.

Usage: python3 scripts/deploy_preview.py leads/<slug> [--check-only]

Refuses to upload unless:
  * every .html page has the Wattle preview banner and <meta name="robots" content="noindex, nofollow">
  * no live Netlify form remains (no data-netlify / netlify / netlify-honeypot attributes)
  * robots.txt exists and blocks everything (User-agent: * / Disallow: /)
  * the folder is under 50 MB
Then: creates the site if needed, deploys a zip (forward-slash paths) with
POST /sites/{id}/deploys, polls until ready, makes the site public with
PATCH /sites/{id} {"sso_login_context": "non_production"}, checks the live URL,
and appends "preview: <url>" to design.md.
The token comes from NETLIFY_TOKEN and is never printed.
"""
import io
import os
import re
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from netlify_api import NetlifyError, die, get_site_by_name, request  # noqa: E402

BANNER_TEXT = "Free preview built by Wattle Web Studio for"
MAX_BYTES = 50 * 1024 * 1024
NOINDEX_RE = re.compile(
    r'<meta\s+name=["\']robots["\']\s+content=["\']noindex,\s*nofollow["\']', re.I
)
LIVE_FORM_RE = re.compile(r"<form\b[^>]*\b(data-netlify|netlify-honeypot|netlify)\b", re.I)
ANY_NETLIFY_ATTR_RE = re.compile(r"\bdata-netlify\s*=|\bnetlify-honeypot\s*=", re.I)


def check_preview(preview: Path):
    problems = []
    if not preview.is_dir():
        return [f"{preview} does not exist (run scripts/make_preview.py first)"]
    pages = sorted(preview.rglob("*.html"))
    if not pages:
        problems.append("no .html pages found")
    for p in pages:
        html = p.read_text("utf-8", errors="replace")
        rel = p.relative_to(preview).as_posix()
        if BANNER_TEXT not in html:
            problems.append(f"{rel}: missing the preview banner")
        if not NOINDEX_RE.search(html):
            problems.append(f"{rel}: missing <meta name=\"robots\" content=\"noindex, nofollow\">")
        if LIVE_FORM_RE.search(html) or ANY_NETLIFY_ATTR_RE.search(html):
            problems.append(f"{rel}: a live Netlify form remains")
    robots = preview / "robots.txt"
    if not robots.exists():
        problems.append("robots.txt missing")
    else:
        txt = robots.read_text("utf-8", errors="replace")
        lines = [l.split("#")[0].strip().lower() for l in txt.splitlines()]
        if "user-agent: *" not in lines or "disallow: /" not in lines:
            problems.append("robots.txt does not block everything (needs 'User-agent: *' and 'Disallow: /')")
        if any(l.startswith("allow:") for l in lines):
            problems.append("robots.txt contains an Allow: line")
    if (preview / "sitemap.xml").exists():
        problems.append("sitemap.xml should not be in the preview")
    total = sum(f.stat().st_size for f in preview.rglob("*") if f.is_file())
    if total >= MAX_BYTES:
        problems.append(f"folder is {total/1e6:.1f} MB (limit 50 MB)")
    return problems


def build_zip(preview: Path) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(preview.rglob("*")):
            if f.is_file() and not f.name.startswith(".") and f.name != "Thumbs.db":
                # Forward slashes only: backslash paths break every image on Netlify.
                arc = f.relative_to(preview).as_posix().replace("\\", "/")
                z.write(f, arc)
    return buf.getvalue()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check_only = "--check-only" in sys.argv
    if len(args) != 1:
        die(__doc__)
    lead = Path(args[0]).resolve()
    slug = lead.name
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,49}", slug):
        die(f"bad slug '{slug}' (lowercase letters, digits, hyphens; max 50 chars)")
    preview = lead / "preview"
    design = lead / "design.md"
    if not design.exists():
        die("design.md missing: the site is not finished, so no preview goes online.")

    problems = check_preview(preview)
    if problems:
        die("refusing to upload:\n  - " + "\n  - ".join(problems))
    print(f"checks passed for {slug}")
    if check_only:
        return

    name = f"{slug}-preview"
    url = f"https://{name}.netlify.app"
    try:
        site = get_site_by_name(name)
        if site is None:
            status, site = request("POST", "/sites", {"name": name})
            if status not in (200, 201):
                die(f"could not create site {name}: HTTP {status} {site}")
            print(f"created site {name}")
        else:
            print(f"reusing site {name}")
        site_id = site["id"]

        data = build_zip(preview)
        print(f"uploading {len(data)/1e6:.2f} MB zip")
        status, dep = request("POST", f"/sites/{site_id}/deploys", data,
                              content_type="application/zip", timeout=600)
        if status not in (200, 201):
            die(f"deploy upload failed: HTTP {status} {dep}")
        dep_id = dep["id"]
        state = dep.get("state")
        deadline = time.time() + 600
        while state not in ("ready", "error") and time.time() < deadline:
            time.sleep(4)
            status, dep = request("GET", f"/deploys/{dep_id}")
            state = dep.get("state") if isinstance(dep, dict) else None
            print(f"  deploy state: {state}")
        if state != "ready":
            die(f"deploy did not become ready (state={state}): {dep.get('error_message') if isinstance(dep, dict) else dep}")

        # Team default is "team login required" (visitors get 401). Make it public.
        status, resp = request("PATCH", f"/sites/{site_id}", {"sso_login_context": "non_production"})
        if status != 200:
            die(f"could not make the site public: HTTP {status} {resp}")
    except NetlifyError as e:
        die(str(e), 2)

    # Verify the live preview as a visitor would see it.
    ok = False
    for _ in range(10):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
                body = r.read().decode("utf-8", "replace")
                if r.status == 200 and BANNER_TEXT in body:
                    ok = True
                    break
        except Exception as e:  # noqa: BLE001
            print(f"  waiting for {url}: {e}")
        time.sleep(5)
    if not ok:
        die(f"deployed, but {url} did not return 200 with the banner")

    text = design.read_text("utf-8")
    if not re.search(r"^preview:\s*\S+", text, re.M):
        if not text.endswith("\n"):
            text += "\n"
        text += f"\npreview: {url}\n"
        design.write_text(text, "utf-8")
    print(f"LIVE: {url}")


if __name__ == "__main__":
    main()

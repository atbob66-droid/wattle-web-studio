#!/usr/bin/env python3
"""Put a lead's preview online at https://<slug>--wattle-previews.netlify.app.

Usage: python3 scripts/deploy_preview.py leads/<slug> [--check-only]

Refuses to upload unless:
  * every .html page has the Wattle preview banner and <meta name="robots" content="noindex, nofollow">
  * no live Netlify form remains (no data-netlify / netlify / netlify-honeypot attributes)
  * robots.txt exists and blocks everything (User-agent: * / Disallow: /)
  * the folder is under 50 MB
Then uploads the folder as a *branch deploy* (draft, branch=<slug>) on the one
shared site "wattle-previews". Netlify charges 0 credits for these (a normal
production deploy costs 15). Makes sure visitors don't need a Netlify login
(PATCH sso_login false), polls until ready, checks the live URL, and appends
"preview: <url>" to design.md (only if it has no preview line yet).
Older leads whose design.md already says preview: https://<slug>-preview.netlify.app
are updated in place on that site instead (production deploy, 15 credits), so
links already sent keep working.
The token comes from NETLIFY_TOKEN and is never printed.
"""
import hashlib
import re
import urllib.parse
import sys
import time
import urllib.request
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


PREVIEW_SITE = "wattle-previews"


def alias_for(slug: str) -> str:
    """Branch alias: DNS label '<alias>--wattle-previews' must stay <= 63 chars."""
    a = re.sub(r"-{2,}", "-", slug)[: 63 - len("--" + PREVIEW_SITE)].strip("-")
    return a


def preview_url(slug: str) -> str:
    return f"https://{alias_for(slug)}--{PREVIEW_SITE}.netlify.app"


def collect_files(preview: Path):
    files, by_sha = {}, {}
    for f in sorted(preview.rglob("*")):
        if f.is_file() and not f.name.startswith(".") and f.name != "Thumbs.db":
            path = "/" + f.relative_to(preview).as_posix().replace("\\", "/")
            sha = hashlib.sha1(f.read_bytes()).hexdigest()
            files[path] = sha
            by_sha.setdefault(sha, f)
    return files, by_sha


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

    alias = alias_for(slug)
    url = preview_url(slug)
    existing = re.search(r"^preview:\s*(\S+)", design.read_text("utf-8"), re.M)
    legacy = existing and re.fullmatch(r"https://([a-z0-9-]+-preview)\.netlify\.app/?", existing.group(1))
    try:
        files, by_sha = collect_files(preview)
        if legacy:
            # Older lead: its pitch links to its own <slug>-preview site, so update
            # that site in place (a production deploy: 15 Netlify credits).
            url = f"https://{legacy.group(1)}.netlify.app"
            site = get_site_by_name(legacy.group(1))
            if site is None:
                die(f"{url} no longer exists (preview removed?) — not re-creating it")
            print(f"updating older preview {url} in place ({len(files)} files; production deploy, 15 credits)")
            status, dep = request("POST", f"/sites/{site['id']}/deploys", {"files": files, "async": False})
            if status not in (200, 201):
                die(f"deploy failed: HTTP {status} {dep}")
        else:
            site = get_site_by_name(PREVIEW_SITE)
            if site is None:
                status, site = request("POST", "/sites", {"name": PREVIEW_SITE})
                if status not in (200, 201):
                    die(f"could not create site {PREVIEW_SITE}: HTTP {status} {site}")
                print(f"created site {PREVIEW_SITE}")
            if site.get("sso_login") is not False:
                # Team default is "team login required" (visitors get 401). Make previews public.
                status, resp = request("PATCH", f"/sites/{site['id']}", {"sso_login": False})
                if status != 200:
                    die(f"could not make previews public: HTTP {status} {resp}")
            print(f"uploading {len(files)} files as branch deploy '{alias}' (0 credits)")
            status, dep = request("POST", f"/sites/{site['id']}/deploys",
                                  {"files": files, "draft": True, "branch": alias, "async": False})
            if status not in (200, 201):
                die(f"deploy failed: HTTP {status} {dep}")
            if dep.get("context") == "production":
                die("Netlify made this a production deploy (would cost credits); stopping")
        dep_id = dep["id"]
        for sha in dep.get("required", []):
            f = by_sha[sha]
            rel = urllib.parse.quote(f.relative_to(preview).as_posix())
            st, resp = request("PUT", f"/deploys/{dep_id}/files/{rel}", f.read_bytes(),
                               content_type="application/octet-stream", timeout=300)
            if st != 200:
                die(f"upload of {rel} failed: HTTP {st} {resp}")
        state = None
        deadline = time.time() + 600
        while state not in ("ready", "error") and time.time() < deadline:
            status, dep = request("GET", f"/deploys/{dep_id}")
            state = dep.get("state") if isinstance(dep, dict) else None
            print(f"  deploy state: {state}")
            if state not in ("ready", "error"):
                time.sleep(4)
        if state != "ready":
            die(f"deploy did not become ready (state={state}): {dep.get('error_message') if isinstance(dep, dict) else dep}")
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

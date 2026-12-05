#!/usr/bin/env python3
"""Lighthouse check of a built site, the way Google scores it on a phone.

Usage: python3 scripts/quality.py leads/<slug>/site [page.html ...]

Serves the folder locally, runs Lighthouse (mobile, simulated 4G) on every
page (or the pages given), and prints the four scores per page plus the
audits that failed. Targets: Performance >= 90, Accessibility 100,
Best practices 100, SEO 100. Run it on site/ (the preview's noindex lowers SEO
on purpose). The first run installs Lighthouse with npm (~30 s).
Exit code 1 if any page misses a target.
"""
import functools
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

TARGET = {"performance": 90, "accessibility": 100, "best-practices": 100, "seo": 100}
CHROME = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
LH_DIR = Path(tempfile.gettempdir()) / "wattle-lighthouse"


def chrome_path():
    if os.path.exists(CHROME):
        return CHROME
    for p in sorted(Path("/opt/pw-browsers").glob("chromium-*/chrome-linux*/chrome")):
        return str(p)
    return shutil.which("chromium") or shutil.which("google-chrome") or ""


def lighthouse_bin():
    b = LH_DIR / "node_modules" / ".bin" / "lighthouse"
    if not b.exists():
        LH_DIR.mkdir(parents=True, exist_ok=True)
        print("installing lighthouse (one-off)...", flush=True)
        subprocess.run(["npm", "i", "--silent", "--prefix", str(LH_DIR), "lighthouse@12"], check=True)
    return str(b)


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    site = Path(args[0]).resolve()
    pages = args[1:] or sorted(p.relative_to(site).as_posix() for p in site.glob("*.html")
                               if p.name not in ("thanks.html", "404.html"))
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a, **k):
            pass
    handler = functools.partial(Quiet, directory=str(site))
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        lh = lighthouse_bin()
        env = dict(os.environ, CHROME_PATH=chrome_path())
        failed = False
        with tempfile.TemporaryDirectory() as tmp:
            for page in pages:
                out = Path(tmp) / "r.json"
                url = f"http://127.0.0.1:{port}/{'' if page == 'index.html' else page}"
                r = subprocess.run([lh, url, "--quiet", "--output=json", f"--output-path={out}",
                                    "--only-categories=performance,accessibility,best-practices,seo",
                                    "--chrome-flags=--headless=new --no-sandbox"],
                                   env=env, capture_output=True, text=True, timeout=240)
                if r.returncode != 0 or not out.exists():
                    print(f"{page}: lighthouse failed: {r.stderr[-300:]}")
                    failed = True
                    continue
                d = json.loads(out.read_text())
                scores = {k: round((v["score"] or 0) * 100) for k, v in d["categories"].items()}
                miss = [k for k, t in TARGET.items() if scores.get(k, 0) < t]
                failed |= bool(miss)
                lcp = d["audits"]["largest-contentful-paint"].get("displayValue", "")
                kb = d["audits"]["total-byte-weight"].get("numericValue", 0) / 1024
                print(f"{'OK  ' if not miss else 'FIX '}{page}: " +
                      "  ".join(f"{k} {v}" for k, v in scores.items()) + f"  | LCP {lcp}, {kb:.0f} KB")
                for cat in miss:
                    for ref in d["categories"][cat]["auditRefs"]:
                        a = d["audits"].get(ref["id"], {})
                        if ref.get("weight", 0) > 0 and a.get("score") is not None and a["score"] < 0.9:
                            print(f"      - [{cat}] {a.get('title')}: {a.get('displayValue', '')}")
        httpd.shutdown()
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

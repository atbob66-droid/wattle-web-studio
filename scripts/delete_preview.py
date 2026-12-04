#!/usr/bin/env python3
"""Delete a lead's preview site. Only ever deletes '<slug>-preview' sites.

Usage: python3 scripts/delete_preview.py <slug>
Refuses: anything not ending in -preview, the studio's own site, and the
previews of businesses contacted from Robert's old address.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from netlify_api import NetlifyError, die, get_site_by_name, request  # noqa: E402

PROTECTED = {
    "wattlewebstudio",
    "go-north-rv-horsham-preview",
    "franzini-motors-kerang-preview",
    "kooringal-pest-control-wagga-preview",
    "rods-auto-electrics-emerald-preview",
}


def main():
    if len(sys.argv) != 2:
        die(__doc__)
    slug = sys.argv[1].strip().rstrip("/").split("/")[-1]
    if slug.endswith("-preview"):
        slug = slug[: -len("-preview")]
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,49}", slug):
        die(f"bad slug '{slug}'")
    name = f"{slug}-preview"
    if name in PROTECTED or not name.endswith("-preview"):
        die(f"refusing: {name} is protected")
    try:
        site = get_site_by_name(name)
        if site is None:
            print(f"{name} does not exist (already removed)")
            return
        if site.get("name") != name:
            die("site name mismatch, refusing")
        status, resp = request("DELETE", f"/sites/{site['id']}")
        if status not in (200, 204):
            die(f"delete failed: HTTP {status} {resp}")
    except NetlifyError as e:
        die(str(e), 2)
    print(f"deleted {name}.netlify.app")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Take a lead's preview offline.

Usage: python3 scripts/delete_preview.py <slug>
New previews: deletes the lead's branch deploys (branch = its alias) on the
shared "wattle-previews" site; never the site itself.
Older previews: deletes the lead's own '<slug>-preview' site.
Refuses: anything not ending in -preview, the studio's own site, and the
previews of businesses contacted from Robert's old address.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from netlify_api import NetlifyError, die, get_site_by_name, request  # noqa: E402
from deploy_preview import PREVIEW_SITE, alias_for  # noqa: E402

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
        removed = 0
        shared = get_site_by_name(PREVIEW_SITE)
        if shared is not None:
            alias = alias_for(slug)
            st, deps = request("GET", f"/sites/{shared['id']}/deploys?branch={alias}&per_page=100")
            if st != 200:
                die(f"listing deploys failed: HTTP {st} {deps}")
            for d in deps:
                if d.get("branch") != alias or d.get("context") == "production":
                    continue
                st, resp = request("DELETE", f"/sites/{shared['id']}/deploys/{d['id']}")
                if st not in (200, 204):
                    die(f"deleting deploy {d['id']} failed: HTTP {st} {resp}")
                removed += 1
            if removed:
                print(f"deleted {removed} deploy(s): https://{alias}--{PREVIEW_SITE}.netlify.app")
        site = get_site_by_name(name)
        if site is None:
            if not removed:
                print(f"no preview found for {slug} (already removed)")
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

"""Tiny Netlify API helper (stdlib only). Never prints the token."""
import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.netlify.com/api/v1"


class NetlifyError(Exception):
    pass


def _token():
    tok = os.environ.get("NETLIFY_TOKEN", "").strip()
    if not tok:
        # Allows a network secret injected by the cloud proxy instead of an env var.
        return "proxy-injected"
    return tok


def request(method, path, body=None, content_type="application/json", timeout=120):
    url = path if path.startswith("http") else API + path
    data = None
    headers = {"Authorization": "Bearer " + _token(), "User-Agent": "wattle-preview-deployer"}
    if body is not None:
        if isinstance(body, (bytes, bytearray)):
            data = bytes(body)
        else:
            data = json.dumps(body).encode()
        headers["Content-Type"] = content_type
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            return r.status, (json.loads(raw) if raw and raw[:1] in (b"{", b"[") else raw)
    except urllib.error.HTTPError as e:
        raw = e.read()
        try:
            payload = json.loads(raw)
        except Exception:
            payload = raw[:300].decode("utf-8", "replace")
        if e.code == 401:
            raise NetlifyError(
                "Netlify rejected the token (401). Is NETLIFY_TOKEN set correctly in the "
                "cloud environment's settings?"
            )
        return e.code, payload


def get_site_by_name(name):
    """Return the site dict for <name>.netlify.app if this account owns it, else None."""
    status, data = request("GET", f"/sites/{name}.netlify.app")
    if status == 200 and isinstance(data, dict) and data.get("name") == name:
        return data
    if status in (404, 403):
        return None
    if status == 200:
        return None
    raise NetlifyError(f"Looking up site {name} failed: HTTP {status} {data}")


def die(msg, code=1):
    print("ERROR: " + msg, file=sys.stderr)
    sys.exit(code)

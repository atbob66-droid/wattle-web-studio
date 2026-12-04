#!/usr/bin/env python3
"""Check SPF, DKIM (Google selector) and DMARC for a domain via DNS-over-HTTPS.

Usage: python3 scripts/dns_check.py wattlewebstudio.com
Prints PASS/MISSING per record and, for anything missing, the exact steps.
"""
import json
import sys
import urllib.request

PROVIDERS = ["https://dns.google/resolve?name={}&type=TXT",
             "https://cloudflare-dns.com/dns-query?name={}&type=TXT"]


def txt(name):
    for url in PROVIDERS:
        try:
            req = urllib.request.Request(url.format(name), headers={"accept": "application/dns-json"})
            with urllib.request.urlopen(req, timeout=20) as r:
                data = json.load(r)
            return ["".join(part.strip('"') for part in a["data"].split('" "')) for a in data.get("Answer", []) if a.get("type") == 16]
        except Exception as e:  # noqa: BLE001
            err = e
    raise SystemExit(f"DNS lookup failed for {name}: {err}")


def main():
    domain = sys.argv[1] if len(sys.argv) > 1 else "wattlewebstudio.com"
    spf = [t for t in txt(domain) if t.lower().startswith("v=spf1")]
    dkim = [t for t in txt(f"google._domainkey.{domain}") if "v=DKIM1" in t or "p=" in t]
    dmarc = [t for t in txt(f"_dmarc.{domain}") if t.lower().startswith("v=dmarc1")]
    ok_spf = bool(spf) and "_spf.google.com" in spf[0]
    print(f"SPF:   {'PASS' if ok_spf else 'MISSING/INCOMPLETE'}  {spf[0] if spf else ''}")
    print(f"DKIM:  {'PASS' if dkim else 'MISSING'}  (google._domainkey)")
    print(f"DMARC: {'PASS' if dmarc else 'MISSING'}  {dmarc[0] if dmarc else ''}")
    steps = []
    if not dkim:
        steps.append(
            "DKIM: Google Admin console (admin.google.com) → Apps → Google Workspace → Gmail → "
            "Authenticate email → select wattlewebstudio.com → Generate new record (2048-bit, prefix 'google') → "
            "copy the TXT record → add it at Cloudflare (DNS → Add record → Type TXT, Name 'google._domainkey', "
            "Content = the long value) → back in Google Admin press 'Start authentication'.")
    if not ok_spf:
        if spf:
            steps.append(f"SPF: edit the existing TXT record on '@' at Cloudflare so it includes Google: "
                         f"add 'include:_spf.google.com' before the final '~all' (currently: {spf[0]}). Only one SPF record allowed.")
        else:
            steps.append("SPF: Cloudflare → DNS → Add record → Type TXT, Name '@', Content 'v=spf1 include:_spf.google.com ~all'.")
    if not dmarc:
        steps.append("DMARC: Cloudflare → DNS → Add record → Type TXT, Name '_dmarc', Content "
                     "'v=DMARC1; p=none; rua=mailto:robert@wattlewebstudio.com; adkim=s; aspf=s' "
                     "(start with p=none; move to p=quarantine after a few clean weeks).")
    if steps:
        print("\nSTEPS FOR ROBERT:")
        for s in steps:
            print(" - " + s)
        sys.exit(1)
    print("\nAll three records are in place.")


if __name__ == "__main__":
    main()

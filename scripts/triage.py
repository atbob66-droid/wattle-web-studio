#!/usr/bin/env python3
"""Wren's bulk sweep: Yellow Pages listings -> ranked shortlist of dated sites
that publish an email on their own pages.

Usage:
  python3 scripts/triage.py --pick 30            # 30 new trade+town pairs (favours trades that produced leads)
  python3 scripts/triage.py signwriters:dubbo-nsw upholsterers:wagga-wagga-nsw
  options: --pages N (YP result pages per pair, default 2)  --top N (default 15)
           --no-website (also list YP businesses that show no website at all)

What it does for every listing with a website:
  * skips domains already in leads/, contacted.csv, do-not-contact.txt, the
    skip list in studio.md, or checked in the last 60 days (triage-seen.csv)
  * fetches the homepage (+ up to 2 contact/about pages) with a browser UA
  * scores how dated it looks: no viewport meta, old copyright year, http only,
    table/font/center layout, Flash, old jQuery, FrontPage/Dreamweaver/old CMS,
    Weebly; modern builders (Squarespace, Duda, Wix, Webflow, Shopify,
    Elementor, GoDaddy builder) are dropped
  * drops sites with no email on their own pages (Spam Act: we need one)
  * flags "no unsolicited email" statements
It prints a ranked shortlist with YP hours / years in business (trading hints),
appends it to triage-shortlist.md (status: to check), and appends every checked domain to triage-seen.csv, plus one line per pair to
triage-pairs.csv (pair, date, listings, sites checked, shortlisted).
This is only a filter: every shortlisted business still needs Wren's full
studio.md §8 checks before it becomes a lead. Nothing here contacts anyone.
"""
import concurrent.futures as cf
import csv
import datetime as dt
import html
import random
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
SEEN = ROOT / "triage-seen.csv"
PAIRS = ROOT / "triage-pairs.csv"
SHORTLIST = ROOT / "triage-shortlist.md"
TODAY = dt.date.today()

# Yellow Pages category slugs. Older trades first: they have produced the leads.
TRADES = [
    "signwriters", "upholsterers", "picture-framers", "saddlery",
    "butchers", "bakeries", "small-engine-repairs", "lawn-mowers",
    "steel-fabricators", "agricultural-machinery", "caravan-repairs",
    "tyre-retailers", "locksmiths", "joinery", "cabinet-makers", "fencing-contractors",
    "carpet-cleaning", "pest-control", "glaziers", "engravers", "marine-mechanics",
    "auto-electricians", "panel-beaters", "motor-mechanics",
    "pet-grooming", "florists", "furniture-restoration", "blacksmiths",
    "trophies", "screen-printers", "sewing-machine-repairs", "shoe-repairs",
    "clock-repairs", "concrete-contractors", "landscape-gardeners",
    "plumbers-gasfitters", "electricians-electrical-contractors", "painters-decorators",
    "builders-building-contractors", "hairdressers",
]
# Mostly towns of ~5,000-40,000 people, every state and territory.
TOWNS = [
    "mudgee-nsw", "parkes-nsw", "cowra-nsw", "young-nsw", "inverell-nsw", "moree-nsw",
    "gunnedah-nsw", "narrabri-nsw", "forbes-nsw", "griffith-nsw", "leeton-nsw",
    "deniliquin-nsw", "goulburn-nsw", "bathurst-nsw", "orange-nsw", "lithgow-nsw",
    "kempsey-nsw", "taree-nsw", "grafton-nsw", "casino-nsw", "armidale-nsw",
    "tamworth-nsw", "dubbo-nsw", "broken-hill-nsw", "cooma-nsw", "bega-nsw", "nowra-nsw",
    "ulladulla-nsw", "muswellbrook-nsw", "singleton-nsw", "cessnock-nsw", "yass-nsw",
    "queanbeyan-nsw", "albury-nsw", "wagga-wagga-nsw", "glen-innes-nsw",
    "hamilton-vic", "portland-vic", "colac-vic", "ararat-vic", "stawell-vic",
    "horsham-vic", "swan-hill-vic", "echuca-vic", "kyabram-vic", "shepparton-vic",
    "benalla-vic", "wangaratta-vic", "wodonga-vic", "sale-vic", "bairnsdale-vic",
    "leongatha-vic", "wonthaggi-vic", "warragul-vic", "maryborough-vic",
    "castlemaine-vic", "kyneton-vic", "seymour-vic", "mildura-vic", "warrnambool-vic",
    "gympie-qld", "maryborough-qld", "bundaberg-qld", "gladstone-qld", "emerald-qld",
    "mackay-qld", "bowen-qld", "ayr-qld", "ingham-qld", "innisfail-qld", "atherton-qld",
    "mareeba-qld", "charters-towers-qld", "dalby-qld", "kingaroy-qld", "warwick-qld",
    "stanthorpe-qld", "roma-qld", "biloela-qld", "mount-isa-qld", "goondiwindi-qld",
    "busselton-wa", "margaret-river-wa", "collie-wa", "albany-wa", "esperance-wa",
    "geraldton-wa", "northam-wa", "narrogin-wa", "katanning-wa", "kalgoorlie-wa",
    "carnarvon-wa", "broome-wa", "port-hedland-wa", "karratha-wa", "manjimup-wa",
    "mount-gambier-sa", "naracoorte-sa", "murray-bridge-sa", "victor-harbor-sa",
    "port-lincoln-sa", "whyalla-sa", "port-pirie-sa", "port-augusta-sa", "berri-sa",
    "renmark-sa", "kadina-sa", "mount-barker-sa", "gawler-sa", "millicent-sa",
    "devonport-tas", "burnie-tas", "ulverstone-tas", "launceston-tas", "george-town-tas",
    "scottsdale-tas", "smithton-tas", "huonville-tas", "kingston-tas", "sorell-tas",
    "alice-springs-nt", "katherine-nt", "palmerston-nt", "tennant-creek-nt",
    "fyshwick-act", "mitchell-act", "belconnen-act", "tuggeranong-act",
]

SOCIAL = re.compile(r"(facebook|instagram|yellowpages|truelocal|hipages|oneflare|"
                    r"linkedin|google\.|youtube|twitter|x\.com|tiktok|localsearch|"
                    r"thryv|yellow\.com\.au|sensis)", re.I)
MODERN = [
    ("squarespace", r"static1\.squarespace\.com|squarespace-cdn"),
    ("duda", r"multiscreensite|dmwebsite|irp\.cdn-website\.com|lirp\.cdn-website"),
    ("wix", r"static\.wixstatic\.com|wix-thunderbolt|_wixCssImports|parastorage"),
    ("webflow", r"webflow\.(js|com)|data-wf-page"),
    ("shopify", r"cdn\.shopify\.com"),
    ("elementor", r"elementor-kit|/elementor/"),
    ("godaddy builder", r"img1\.wsimg\.com|websites\.godaddy"),
    ("wordpress block theme", r"wp-block-template-part|wp-site-blocks"),
    ("framer", r"framerusercontent"),
]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
BAD_EMAIL = re.compile(r"(example\.|sentry|wixpress|godaddy|domain\.com|yourdomain|"
                       r"\.(png|jpg|jpeg|gif|webp|svg)$|@2x|email@|name@|user@)", re.I)
NO_SOLICIT = re.compile(r"(no (unsolicited|spam|marketing|commercial)|do not (send|email) "
                        r"(us )?(unsolicited|marketing|spam)|not wish to receive)", re.I)


def fetch(url, timeout=15, limit=900_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-AU,en"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read(limit)
        return r.geturl(), r.status, raw.decode(r.headers.get_content_charset() or "utf-8", "replace")


def domain_of(url):
    host = urllib.parse.urlsplit(url if "//" in url else "http://" + url).hostname or ""
    return host.lower().removeprefix("www.")


# ---------- known / skipped domains ----------

def known_domains():
    text = []
    for p in (ROOT / "leads").glob("*/lead.md"):
        text.append(p.read_text("utf-8", "replace"))
    for name in ("contacted.csv", "do-not-contact.txt", "studio.md", "near-misses.md"):
        p = ROOT / name
        if p.exists():
            text.append(p.read_text("utf-8", "replace"))
    blob = "\n".join(text).lower()
    doms = set(re.findall(r"(?:https?://)?(?:www\.)?([a-z0-9-]+(?:\.[a-z0-9-]+)+\.(?:au|com|net|org|biz|info))", blob))
    doms |= {e.split("@")[1] for e in re.findall(r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}", blob)}
    seen = set()
    if SEEN.exists():
        for row in csv.reader(SEEN.open()):
            if len(row) >= 2:
                try:
                    if (TODAY - dt.date.fromisoformat(row[1])).days <= 60:
                        seen.add(row[0])
                except ValueError:
                    pass
    return doms, seen


# ---------- Yellow Pages ----------

def yp_listings(trade, town, pages):
    out = []
    for page in range(1, pages + 1):
        url = f"https://www.yellowpages.com.au/{town}/{trade}" + (f"?page={page}" if page > 1 else "")
        try:
            _, _, s = fetch(url, timeout=25, limit=3_000_000)
        except Exception:
            break
        cards = s.split('<div class="result" id="lid-')[1:]
        if not cards:
            break
        for c in cards:
            name = re.search(r'class="business-name"[^>]*>\s*<span>(.*?)</span>', c, re.S)
            site = re.search(r'class="srp-cta-link serpbpp-cta yp-website-cta" href="([^"]+)"', c)
            phone = re.search(r'class="phones phone primary">([^<]+)<', c)
            loc = re.search(r'class="locality">([^<]+)<', c)
            hours = re.findall(r'<span class="day">([^<]+)</span><span class="time">([^<]+)</span>', c)
            years = re.search(r'<strong>(\d+) Years?</strong>', c)
            bpp = re.search(r'class="business-name" href="([^"]+)"', c)
            out.append({
                "name": html.unescape(name.group(1)).strip() if name else "?",
                "site": html.unescape(site.group(1)) if site else "",
                "phone": phone.group(1).strip() if phone else "",
                "town": html.unescape(loc.group(1)).strip() if loc else town,
                "hours": "; ".join(f"{d} {t}" for d, t in hours),
                "years": years.group(1) if years else "",
                "yp": "https://www.yellowpages.com.au" + bpp.group(1) if bpp else "",
                "trade": trade,
            })
        if len(cards) < 20:
            break
    return out


# ---------- site scoring ----------

def emails_in(s, dom):
    found = set()
    for m in re.findall(r'data-cfemail="([0-9a-f]+)"', s):
        k = int(m[:2], 16)
        found.add("".join(chr(int(m[i:i + 2], 16) ^ k) for i in range(2, len(m), 2)))
    for m in re.findall(r'mailto:([^"\'?>\s]+)', s, re.I):
        found.add(urllib.parse.unquote(html.unescape(m)))
    text = html.unescape(re.sub(r"<[^>]+>", " ", s))
    found |= set(EMAIL_RE.findall(text))
    good = sorted({e.strip(".").lower() for e in found if EMAIL_RE.fullmatch(e.strip(".")) and not BAD_EMAIL.search(e)})
    # Prefer addresses on their own domain.
    good.sort(key=lambda e: (not e.endswith(dom), e))
    return good


def score_site(s, final_url):
    sig, score = [], 0
    low = s.lower()
    for label, pat in MODERN:
        if re.search(pat, s, re.I):
            return None, [f"modern: {label}"]
    if len(s) < 1500 or re.search(r"(domain (is )?for sale|parked free|this domain may be for sale|"
                                    r"account suspended|coming soon)", low):
        return None, ["dead/parked"]
    if not re.search(r'<meta[^>]+name=["\']viewport', s, re.I):
        score += 3; sig.append("no viewport (not mobile)")
    years = [int(y) for y in re.findall(r"(?:©|&copy;|copyright)\D{0,40}?((?:19|20)\d\d)(?!\d)", s, re.I)]
    years += [int(y) for y in re.findall(r"(?:19|20)\d\d\s*[-–]\s*((?:19|20)\d\d)", s) if 1995 < int(y) <= TODAY.year]
    if years:
        y = max(years)
        if y <= 2016: score += 3
        elif y <= 2019: score += 2
        elif y <= 2021: score += 1
        elif y >= TODAY.year - 1: score -= 1
        sig.append(f"© {y}")
    elif "new date().getfullyear" not in low:
        sig.append("no © year")
    if final_url.startswith("http://"):
        score += 1; sig.append("no https")
    if low.count("<table") >= 3:
        score += 1; sig.append("table layout")
    if "<font" in low or "<center" in low or "<frameset" in low or "<marquee" in low:
        score += 2; sig.append("font/center/frames")
    if ".swf" in low or "shockwave" in low:
        score += 2; sig.append("flash")
    m = re.search(r"jquery[.-]?(1\.\d+)", low)
    if m:
        score += 1; sig.append(f"jquery {m.group(1)}")
    g = re.search(r'<meta[^>]+name=["\']generator["\'][^>]+content=["\']([^"\']+)', s, re.I)
    if g:
        gen = g.group(1)
        if re.search(r"frontpage|dreamweaver|joomla! (1\.|2\.5)|wordpress [2-4]\.|homestead|iweb|serif|rapidweaver", gen, re.I):
            score += 2; sig.append(f"generator: {gen}")
        else:
            sig.append(f"gen: {gen}")
    if "wsite" in low or "weebly" in low:
        score += 1; sig.append("weebly")
    imgs = len(re.findall(r"<img\b", low))
    if imgs < 2:
        sig.append("few photos")
    return score, sig


def check(listing):
    url = listing["site"]
    dom = domain_of(url)
    r = dict(listing, domain=dom, score=None, signals=[], email="", email_page="", flag="")
    try:
        final, status, s = fetch(url)
    except Exception as e:  # noqa: BLE001
        r["signals"] = [f"unreachable: {type(e).__name__}"]
        return r
    if SOCIAL.search(domain_of(final)):
        r["signals"] = ["redirects to social/directory"]
        return r
    score, sig = score_site(s, final)
    r["signals"] = sig
    if score is None:
        return r
    r["score"], r["final"] = score, final
    pages = [(final, s)]
    links = re.findall(r'href=["\']([^"\'#]+)["\']', s, re.I)
    extra = [urllib.parse.urljoin(final, h) for h in links
             if re.search(r"contact|about|enquir", h, re.I) and domain_of(urllib.parse.urljoin(final, h)) == domain_of(final)]
    for u in list(dict.fromkeys(extra))[:2]:
        try:
            fu, _, fs = fetch(u, timeout=12)
            pages.append((fu, fs))
        except Exception:  # noqa: BLE001
            pass
    for pu, ps in pages:
        if NO_SOLICIT.search(html.unescape(re.sub(r"<[^>]+>", " ", ps))):
            r["flag"] = f"NO-UNSOLICITED statement on {pu}"
        em = emails_in(ps, dom)
        if em and not r["email"]:
            r["email"], r["email_page"] = em[0], pu
    return r


# ---------- pair picking ----------

def pairs_done():
    """Pairs already swept (with listings) in triage-pairs.csv or named as trade:town in wren-searches.md."""
    done = set()
    if PAIRS.exists():
        for row in csv.reader(PAIRS.open()):
            if len(row) >= 3 and ":" in row[0] and row[2].isdigit() and int(row[2]) > 0:
                done.add(tuple(row[0].split(":", 1)))
    ws = ROOT / "wren-searches.md"
    if ws.exists():
        t = ws.read_text("utf-8", "replace").lower()
        done |= {(tr, tw) for tr in TRADES for tw in TOWNS if f"{tr}:{tw}" in t}
    return done


def trade_yield():
    """Leads per pair by trade from triage-pairs.csv (shortlisted counts as a weak signal)."""
    stats = {}
    if PAIRS.exists():
        for row in csv.reader(PAIRS.open()):
            if len(row) >= 6 and ":" in row[0]:
                tr = row[0].split(":")[0]
                n, sl = stats.get(tr, (0, 0))
                stats[tr] = (n + 1, sl + int(row[5] or 0))
    return stats


def pick(n):
    done = pairs_done()
    stats = trade_yield()
    def weight(i, tr):
        base = 3.0 if i < 12 else (1.5 if i < 30 else 0.6)
        if tr in stats and stats[tr][0] >= 6:
            base *= 0.5 + 4 * stats[tr][1] / stats[tr][0]
        return base
    cands = [(tr, tw) for i, tr in enumerate(TRADES) for tw in TOWNS if (tr, tw) not in done]
    w = [weight(TRADES.index(tr), tr) for tr, _ in cands]
    chosen = []
    while cands and len(chosen) < n:
        i = random.choices(range(len(cands)), weights=w)[0]
        chosen.append(cands.pop(i)); w.pop(i)
    return chosen


def main():
    argv = sys.argv[1:]
    def opt(name, default):
        if name in argv:
            i = argv.index(name); v = argv[i + 1]; del argv[i:i + 2]; return int(v)
        return default
    pages, top, n = opt("--pages", 2), opt("--top", 15), opt("--pick", 0)
    nowebsite = "--no-website" in argv
    argv = [a for a in argv if not a.startswith("--")]
    pairs = [tuple(a.split(":", 1)) for a in argv if ":" in a]
    if n:
        pairs += pick(n)
    if not pairs:
        sys.exit(__doc__)
    known, seen = known_domains()
    print(f"sweeping {len(pairs)} pairs: " + ", ".join(f"{a}:{b}" for a, b in pairs))

    with cf.ThreadPoolExecutor(8) as ex:
        per_pair = list(ex.map(lambda p: yp_listings(p[0], p[1], pages), pairs))
    todo, no_site, batch_doms = [], [], set()
    pair_counts = {}
    for (tr, tw), ls in zip(pairs, per_pair):
        checked = 0
        for l in ls:
            if not l["site"]:
                no_site.append(l); continue
            d = domain_of(l["site"])
            if not d or SOCIAL.search(d) or d in known or d in seen or d in batch_doms:
                continue
            batch_doms.add(d); l["pair"] = f"{tr}:{tw}"; todo.append(l); checked += 1
        pair_counts[f"{tr}:{tw}"] = [len(ls), checked, 0]
    print(f"{sum(len(x) for x in per_pair)} listings, {len(todo)} new websites to check")
    empty = [k for k, v in pair_counts.items() if v[0] == 0]
    if empty:
        print("no YP listings (small town or wrong category slug; not marked done): " + ", ".join(empty))

    with cf.ThreadPoolExecutor(16) as ex:
        results = list(ex.map(check, todo))

    short = [r for r in results if r["score"] is not None and r["score"] >= 3 and r["email"]]
    short.sort(key=lambda r: (-r["score"], r["name"]))
    for r in short:
        pair_counts[r["pair"]][2] += 1
    with SEEN.open("a", newline="") as f:
        w = csv.writer(f)
        for r in results:
            verdict = ("shortlist" if r in short else
                       "no-email" if r["score"] is not None and not r["email"] else
                       "modern" if r["score"] is not None else ";".join(r["signals"])[:60])
            w.writerow([r["domain"], TODAY.isoformat(), r["score"] if r["score"] is not None else "", verdict, r["name"]])
    with PAIRS.open("a", newline="") as f:
        w = csv.writer(f)
        for k, (nl, nc, ns) in pair_counts.items():
            w.writerow([k, TODAY.isoformat(), nl, nc, "", ns])

    if short:
        if not SHORTLIST.exists():
            SHORTLIST.write_text("# Triage shortlist\n\nWritten by scripts/triage.py. Wren deep-checks each entry "
                                 "(studio.md §8) and changes its status line to `lead saved`, `near-miss` "
                                 "or `rejected: <reason>`.\n", "utf-8")
        with SHORTLIST.open("a", encoding="utf-8") as f:
            for r in short:
                f.write(f"\n### {r['name']} — {r['town']}\n"
                        f"- status: to check\n- dated score: {r['score']} ({', '.join(r['signals'])})\n"
                        f"- site: {r['final']}\n- email: {r['email']} (on {r['email_page']})\n"
                        f"- YP: {r['yp']} | phone {r['phone']} | years {r['years'] or '?'} | hours: {r['hours'] or 'none on YP'}\n"
                        f"- search: {r['pair']} | swept {TODAY.isoformat()}\n"
                        + (f"- !! {r['flag']}\n" if r['flag'] else ""))

    drops = {}
    for r in results:
        key = ("no email on site" if r["score"] is not None and not r["email"] else
               "looks modern (score<3)" if r["score"] is not None else
               (r["signals"][0].split(":")[0] if r["signals"] else "?"))
        if r not in short:
            drops[key] = drops.get(key, 0) + 1
    print("dropped: " + ", ".join(f"{k} {v}" for k, v in sorted(drops.items(), key=lambda x: -x[1])))
    print(f"\nSHORTLIST ({len(short)}; showing {min(top, len(short))}) — still needs full studio.md §8 checks\n")
    for r in short[:top]:
        print(f"[{r['score']}] {r['name']} — {r['town']} ({r['trade']})")
        print(f"    site: {r['final']}   email: {r['email']} (on {r['email_page']})")
        print(f"    signals: {', '.join(r['signals'])}")
        print(f"    YP: {r['yp']}  phone: {r['phone']}  years: {r['years'] or '?'}  hours: {r['hours'] or 'none on YP'}")
        if r["flag"]:
            print(f"    !! {r['flag']} — skip")
    if nowebsite:
        print(f"\nNO WEBSITE on YP ({len(no_site)}): candidates for the no-website check (studio.md §6/§8)")
        for l in no_site[:top]:
            print(f"    {l['name']} — {l['town']} ({l['trade']}) phone {l['phone']} hours: {l['hours'] or '-'} {l['yp']}")


if __name__ == "__main__":
    main()

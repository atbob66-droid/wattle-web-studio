#!/usr/bin/env python3
"""Build leads/plough-book-sales-mount-moriac/site/ from source/catalogue.json + page content.

Re-run after changing anything here. Images in site/images are left alone
(optimise_images.py rewrites the <img> tags it finds, so this script emits
plain <img> tags with width/height, and optimise_images.py upgrades them).
"""
import json, re, html
from pathlib import Path
from collections import OrderedDict

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DATA = json.loads((ROOT / "source" / "catalogue.json").read_text())
DOMAIN = "https://www.ploughbooksales.com.au/"
OLD = "http://www.ploughbooksales.com.au/"   # existing catalogue extras (detail pages, covers, info docs)
YEAR = 2026
UPDATED = "21 November 2026"
PHONE, PHONE_T = "03 5266 1262", "+61352661262"
FAX = "03 5266 2180"
EMAIL = "stephen@ploughbooksales.com.au"
e = html.escape


def slugify(s):
    s = s.lower().replace("&", "and").replace(".", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


SUBJECTS = DATA["subjects"]
for p in SUBJECTS:
    p["slug"] = slugify(p["title"])
    p["count"] = sum(len(s["items"]) for s in p["sections"])
BY_NUM = {p["num"]: p for p in SUBJECTS}
UNIQUE = len({(i.get("code") or i["title"]) for p in SUBJECTS for s in p["sections"] for i in s["items"]})

ICON = {
    "search": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    "phone": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
    "mail": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "arrow": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "box": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7.5 12 3l9 4.5v9L12 21l-9-4.5z"/><path d="m3 7.5 9 4.5 9-4.5M12 12v9"/></svg>',
    "list": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 6h.01M4 12h.01M4 18h.01"/></svg>',
    "pin": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.3-7-12a7 7 0 0 1 14 0c0 5.7-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>',
    "truck": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 16h13V7H2zM15 10h4l3 3v3h-7"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="18" cy="17.5" r="1.8"/></svg>',
    "ext": '<svg class="i i-s" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>',
    "plough": '<svg class="logo-mark" viewBox="0 0 64 40" aria-hidden="true"><path d="M3 30c10 0 16-4 22-12M10 31c9-1 15-5 21-12M17 32c9-1 14-4 20-11"/><path d="M28 9h22l8 6-8 3H34z"/><path d="M40 9V4h6M50 18l6 14H44"/></svg>',
}

NAV = [("index.html", "Home"), ("catalogue.html", "Catalogue"), ("whats-new.html", "What&rsquo;s new"),
       ("ordering.html", "How to order"), ("low-loader.html", "Low loader hire"), ("about.html", "About"),
       ("contact.html", "Contact")]


def head(path, title, desc, depth=0, og_img="images/og-image.jpg", extra=""):
    pre = "../" * depth
    url = DOMAIN + ("" if path == "index.html" else path)
    return f"""<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}{og_img}">
<meta name="theme-color" content="#1e2b23">
<link rel="icon" href="{pre}favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
<link rel="preload" href="{pre}fonts/zilla-slab-700-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}fonts/source-sans-3-400-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}styles.css">
{extra}</head>
"""


def header(active, depth=0):
    pre = "../" * depth
    items = "".join(
        f'<li><a href="{pre}{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="{pre}index.html">{ICON['plough']}<span class="brand-t"><span class="b1">Plough</span><span class="b2">Book Sales</span></span><span class="sr">, home</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{items}</ul></nav>
    <a class="btn btn-rust head-cta" href="{pre}contact.html#order">{ICON['box']}<span class="cta-l">Send an order</span><span class="cta-s">Order</span><span class="olist-n" data-count hidden></span></a>
  </div>
</header>
<main id="main">
"""


def footer(depth=0):
    pre = "../" * depth
    return f"""</main>
<footer class="site-foot">
  <div class="furrow" aria-hidden="true"></div>
  <div class="wrap foot-in">
    <div class="foot-brand">
      <p class="foot-name">{ICON['plough']}<span>Plough Book Sales</span></p>
      <p>Books, manuals, sales literature and decals for tractors, old engines, earthmoving, steam, models and the workshop. Mail order from Victoria since the website opened in 2001.</p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list">
        <li><a href="tel:{PHONE_T}">{ICON['phone']}{PHONE}</a></li>
        <li>{ICON['mail']}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ICON['pin']}P.O. Box 14, Belmont VIC 3216</li>
        <li class="muted">Fax {FAX}. Part-time business: if the phone rings out, please keep trying.</li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Catalogue</h2>
      <ul class="foot-list foot-links">
        <li><a href="{pre}catalogue.html">Search &amp; subjects</a></li>
        <li><a href="{pre}whats-new.html">What&rsquo;s new</a></li>
        <li><a href="{pre}remainders.html">Remainders</a></li>
        <li><a href="{pre}information.html">Information pages</a></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">More</h2>
      <ul class="foot-list foot-links">
        <li><a href="{pre}ordering.html">How to order &amp; postage</a></li>
        <li><a href="{pre}equipment.html">Equipment for sale</a></li>
        <li><a href="{pre}low-loader.html">Low loader hire</a></li>
        <li><a href="{pre}links.html">Links</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-base"><p>&copy; {YEAR} Plough Book Sales. Prices in Australian dollars and include GST.</p><p>Catalogue last updated {UPDATED}.</p></div>
</footer>
<a class="olist-fab" href="{pre}contact.html#order" data-fab hidden>{ICON['list']}<span>Order list</span><span class="olist-n" data-count></span></a>
<script src="{pre}script.js" defer></script>
</body>
</html>
"""


def page(path, title, desc, active, body, depth=0, extra=""):
    out = head(path, title, desc, depth, extra=extra) + header(active, depth) + body + footer(depth)
    f = SITE / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(out)


def price_of(it):
    if it.get("price"):
        return it["price"].replace("Price On Application", "POA")
    if "POA" in it.get("flags", []):
        return "POA"
    return ""


SEEN_IDS = set()


def item_li(it, depth=1, show_subjects=False):
    code = it.get("code", "")
    pr = price_of(it)
    meta = []
    flags = [f for f in it.get("flags", []) if f != "POA"]
    for f in flags:
        meta.append(f'<span class="tag tag-op">{e(f)}</span>')
    if it.get("stock"):
        meta.append(f'<span class="tag tag-in">{e(it["stock"])}</span>')
    if it.get("cover"):
        meta.append(f'<a class="xlink" href="{OLD}{e(it["cover"])}">cover photo</a>')
    if it.get("details"):
        meta.append(f'<a class="xlink" href="{OLD}{e(it["details"])}">more details</a>')
    if show_subjects and it.get("subjects"):
        pre = "../" * depth
        for num, lab in it["subjects"]:
            if num in BY_NUM:
                anchor = f"#{code}" if code else ""
                tgt = PART_OF.get((BY_NUM[num]["slug"], code or it["title"]), BY_NUM[num]["slug"])
                meta.append(f'<a class="xlink" href="{pre}catalogue/{tgt}.html{anchor}">{e(lab)}</a>')
    idattr = ""
    if code and code not in SEEN_IDS:
        SEEN_IDS.add(code); idattr = f' id="{code}"'
    codehtml = f'<span class="code">{code}</span>' if code else '<span class="code code-none">s/h</span>'
    t = e(it["title"])
    lab = f"{code} " if code else ""
    return (f'<li{idattr}>{codehtml}<span class="it"><span class="tt">{t}</span>'
            f'{"<span class=meta>" + " ".join(meta) + "</span>" if meta else ""}</span>'
            f'<span class="pr">{e(pr)}</span></li>')


# ---------------------------------------------------------------- catalogue subject pages
SEC_DESC = {
    "Book": "Books, new and in print.",
    "Instructions": "Operators manuals, parts books, workshop and service manuals, many as photocopies.",
    "Rare & Secondhand": "One-off secondhand and rare items. No code: quote the title when ordering.",
    "Sales Catalogue": "Original and reprinted sales brochures and literature.",
    "Transfer & Decals": "Transfers and decals for restoration. See the decal application notes on the Information page.",
    "Odds & Ends": "Odd items, usually just one copy.",
    "DVD": "DVDs and videos.",
    "Magazines": "Magazines and back issues.",
    "Plans": "Plans and drawings.",
}


def sec_kind(name, subject):
    k = name[len(subject):].strip() if name.startswith(subject) else name
    return k or name


PER_PAGE = 520


def subject_parts(p):
    """Split a subject into pages of at most PER_PAGE items, keeping section order."""
    parts, cur, n = [], [], 0
    for s in p["sections"]:
        kind = sec_kind(s["name"], p["title"])
        items = s["items"]
        start = 0
        while start < len(items):
            room = PER_PAGE - n
            if room <= 0 or (n and len(items) - start > room and room < 120):
                parts.append(cur); cur, n = [], 0; room = PER_PAGE
            take = items[start:start + room]
            cur.append((kind, take, start > 0, len(items)))
            n += len(take); start += len(take)
    if cur:
        parts.append(cur)
    return parts


def part_file(p, i):
    return f"{p['slug']}.html" if i == 0 else f"{p['slug']}-{i + 1}.html"


def subject_page(p):
    parts = subject_parts(p)
    p["parts"] = len(parts)
    where = {}
    for i, part in enumerate(parts):
        for kind, _, cont, _t in part:
            where.setdefault(kind, i)
    chips_all = []
    for s in p["sections"]:
        kind = sec_kind(s["name"], p["title"])
        chips_all.append((kind, len(s["items"]), where[kind]))
    idx = SUBJECTS.index(p)
    prev_p = SUBJECTS[idx - 1] if idx > 0 else None
    next_p = SUBJECTS[idx + 1] if idx + 1 < len(SUBJECTS) else None
    kinds = ", ".join(sec_kind(s["name"], p["title"]).lower() for s in p["sections"])
    for i, part in enumerate(parts):
        SEEN_IDS.clear()
        secs = []
        for kind, items, cont, total in part:
            sid = "s-" + slugify(kind) + ("-cont" if cont else "")
            lis = "\n".join(item_li(it) for it in items)
            d = SEC_DESC.get(kind, "")
            note = (f"continued: {total} items in all" if cont else
                    f'{total} {"item" if total == 1 else "items"}{". " + e(d) if d else ""}')
            secs.append(f"""<section class="cat-sec" id="{sid}" aria-labelledby="{sid}-h">
  <div class="cat-sec-head"><h2 id="{sid}-h">{e(kind)}{" (continued)" if cont else ""}</h2><p class="muted">{note}</p></div>
  <ul class="items">
{lis}
  </ul>
</section>""")
        chips = "".join(
            f'<li><a href="{"" if w == i else part_file(p, w)}#s-{slugify(k)}">{e(k)} <span>{c}</span></a></li>'
            for k, c, w in chips_all)
        pager = ""
        if len(parts) > 1:
            links = "".join(
                (f'<li><span aria-current="page">Part {j + 1}</span></li>' if j == i else
                 f'<li><a href="{part_file(p, j)}">Part {j + 1}</a></li>') for j in range(len(parts)))
            pager = f'<nav class="parts wrap" aria-label="{e(p["title"])} parts"><p>This subject is long, so it&rsquo;s split into {len(parts)} parts. The filter searches this part; <a href="../catalogue.html">search the catalogue</a> to look through everything.</p><ul>{links}</ul></nav>'
        pn = '<nav class="pn wrap" aria-label="Neighbouring subjects">'
        pn += f'<a href="{prev_p["slug"]}.html">&larr; {e(prev_p["title"])}</a>' if prev_p else "<span></span>"
        if i + 1 < len(parts):
            pn += f'<a href="{part_file(p, i + 1)}">{e(p["title"])} part {i + 2} &rarr;</a>'
        else:
            pn += f'<a href="{next_p["slug"]}.html">{e(next_p["title"])} &rarr;</a>' if next_p else "<span></span>"
        pn += "</nav>"
        ptxt = f" (part {i + 1} of {len(parts)})" if len(parts) > 1 else ""
        desc = f"{p['title']} books, manuals and literature from Plough Book Sales{ptxt}: {p['count']} items ({kinds}). Covers {p['keywords']}."
        if len(desc) > 300:
            desc = desc[:297].rsplit(" ", 1)[0] + "…"
        crumb_extra = f' <span aria-hidden="true">/</span> Part {i + 1}' if len(parts) > 1 else ""
        body = f"""<section class="cat-hero furrow-bg">
  <div class="wrap">
    <p class="crumb"><a href="../catalogue.html">Catalogue</a> <span aria-hidden="true">/</span> {e(p['title'])}{crumb_extra}</p>
    <h1>{e(p['title'])}{'<span class="h1-part"> part ' + str(i + 1) + ' of ' + str(len(parts)) + '</span>' if len(parts) > 1 else ''}</h1>
    {'<p class="cat-kw">Also covers: ' + e(', '.join(also_kw(p))) + '</p>' if also_kw(p) else ''}
    <p class="cat-facts"><span>{p['count']} items</span><span>Updated {e(p['updated'] or UPDATED)}</span></p>
  </div>
</section>
<div class="cat-tools">
  <div class="wrap cat-tools-in">
    <label class="filter"><span class="sr">Filter this {"part" if len(parts) > 1 else "subject"}</span>{ICON['search']}<input type="search" data-filter placeholder="Filter by model or word, e.g. {e(example_for(p))}" autocomplete="off"></label>
    <ul class="chips" aria-label="Sections">{chips}</ul>
  </div>
  <p class="wrap filter-msg" data-filter-msg aria-live="polite"></p>
</div>
{pager}
<div class="wrap cat-body">
{''.join(secs)}
<p class="cat-note">Quote the six-digit code when you order. Prices include GST; postage is added (free over $165 in Australia). <a href="../ordering.html">How to order</a></p>
</div>
{pn}
"""
        title = f"{p['title']} books & manuals{' (part ' + str(i + 1) + ')' if len(parts) > 1 else ''} | Plough Book Sales"
        page(f"catalogue/{part_file(p, i)}", title, desc, "catalogue.html", body, depth=1)


def also_kw(p):
    return [k for k in p['keywords'].split(', ') if k.strip() and k.strip() != p['title']]


def example_for(p):
    t = p["sections"][0]["items"][0]["title"] if p["sections"] and p["sections"][0]["items"] else "manual"
    w = [x for x in re.findall(r"[A-Za-z0-9-]{3,}", t) if not x.isdigit()]
    return {"IHC": "W-6", "Caterpillar": "D8", "Workshop": "lathe", "Models": "boiler", "Steam": "boiler",
            "Earthmoving & Construction": "dragline", "Engine": "Bamford", "Tractor": "Marshall",
            "Fordson": "Major", "John Deere": "Model D", "Ferguson & MF": "TE20", "Lister": "CS"}.get(p["title"], w[0] if w else "manual")


# ---------------------------------------------------------------- search index
PART_OF = {}


def build_index():
    for p in SUBJECTS:
        for i, part in enumerate(subject_parts(p)):
            for kind, items, c, t in part:
                for it in items:
                    PART_OF.setdefault((p['slug'], it.get('code') or it['title']), part_file(p, i)[:-5])
    rows, seen = [], {}
    for p in SUBJECTS:
        for s in p["sections"]:
            kind = sec_kind(s["name"], p["title"])
            for it in s["items"]:
                key = it.get("code") or it["title"]
                if key in seen:
                    r = rows[seen[key]]
                    ps = PART_OF.get((p["slug"], key), p["slug"])
                    if ps not in r[5]:
                        r[5].append(ps)
                    continue
                seen[key] = len(rows)
                rows.append([it.get("code", ""), it["title"], price_of(it), it.get("stock", ""),
                             kind, [PART_OF.get((p["slug"], key), p["slug"])]])
    names = {}
    for p in SUBJECTS:
        for i in range(len(subject_parts(p))):
            names[part_file(p, i)[:-5]] = p["title"]
    (SITE / "catalogue").mkdir(parents=True, exist_ok=True)
    (SITE / "catalogue" / "search.json").write_text(json.dumps({"s": names, "r": rows}, ensure_ascii=False, separators=(",", ":")))
    return len(rows)


# ---------------------------------------------------------------- shared bits
def subject_index(depth=0):
    pre = "../" * depth
    lis = "".join(
        f'<li><a href="{pre}catalogue/{p["slug"]}.html"><span class="si-t">{e(p["title"])}</span><span class="si-n">{p["count"]}</span></a></li>'
        for p in SUBJECTS)
    return f'<ul class="subj-index">{lis}</ul>'


def search_form(big=False, depth=0, autofocus=False):
    pre = "../" * depth
    return f"""<div class="search{' search-big' if big else ''}" role="search" data-search data-target="{pre}catalogue.html">
  <label for="q{'b' if big else ''}" class="sr">Search the catalogue</label>
  <span class="search-ico">{ICON['search']}</span>
  <input id="q{'b' if big else ''}" name="q" type="search" enterkeyhint="search" placeholder="e.g. Lanz Bulldog or D8" autocomplete="off">
  <a class="btn btn-rust" href="{pre}catalogue.html" data-search-go>Search</a>
</div>"""


SNAPS = [
    ("mclaren-traction-engine-on-low-loader", 448, 254, "A McLaren traction engine"),
    ("three-jelbart-tractors-on-low-loader", 640, 367, "Three old Jelbart tractors"),
    ("rumely-mcdonald-titan-tractors-on-low-loader", 600, 271, "Rumely, McDonald and Titan tractors"),
    ("steam-locomotive-loaded-on-low-loader", 600, 408, "A steam locomotive, loaded"),
]


def snap(name, w, h, cap, cls="snap"):
    return f'<figure class="{cls}"><img src="images/{name}.webp" width="{w}" height="{h}" alt="{e(cap)} on the back of Stephen&rsquo;s low loader" loading="lazy" decoding="async"><figcaption>{e(cap)}</figcaption></figure>'


# ---------------------------------------------------------------- pages
def build_home():
    SEEN_IDS.clear()
    new = DATA["whatsnew"]
    new_lis = "\n".join(item_li(it, depth=0, show_subjects=True) for it in new)
    top = sorted(SUBJECTS, key=lambda p: -p["count"])[:8]
    pop = "".join(f'<li><a href="catalogue/{p["slug"]}.html">{e(p["title"])}</a></li>' for p in top)
    jsonld = {
        "@context": "https://schema.org", "@type": "BookStore", "name": "Plough Book Sales",
        "description": "Small part-time mail-order business selling books, instruction manuals, sales literature, transfers and decals on tractors, old engines, earthmoving equipment, live scale model making, steam power and metal working.",
        "url": DOMAIN, "telephone": "+61 3 5266 1262", "faxNumber": "+61 3 5266 2180", "email": EMAIL,
        "image": DOMAIN + "images/og-image.jpg",
        "address": {"@type": "PostalAddress", "postOfficeBoxNumber": "14", "addressLocality": "Belmont",
                    "addressRegion": "VIC", "postalCode": "3216", "addressCountry": "AU"},
        "areaServed": "Australia", "paymentAccepted": "Visa, Mastercard, PayPal, Cheque, Money order, Direct deposit",
        "currenciesAccepted": "AUD",
    }
    body = f"""<section class="hero furrow-bg">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow">Mail-order books &middot; online since 2001</p>
      <h1>Books and manuals for tractors, old engines, earthmoving, steam and the workshop</h1>
      <p class="lead">A small part-time business with a big catalogue: books, instruction and parts manuals, sales literature, transfers and decals. Find what you need, then send us your order.</p>
      {search_form(big=True)}
      <p class="hero-call"><a href="tel:{PHONE_T}">{ICON['phone']}<span>Or phone <strong>{PHONE}</strong></span></a></p>
      <ul class="pop" aria-label="Popular subjects">{pop}</ul>
    </div>
    <aside class="ledger" aria-label="Catalogue at a glance">
      <p class="ledger-h">The catalogue</p>
      <dl>
        <div><dt>Items listed</dt><dd>{UNIQUE:,}</dd></div>
        <div><dt>Subjects</dt><dd>{len(SUBJECTS)}</dd></div>
        <div><dt>Last updated</dt><dd>{UPDATED}</dd></div>
        <div><dt>Postage in Australia</dt><dd>Free over $165</dd></div>
      </dl>
      <a class="ledger-call" href="tel:{PHONE_T}">{ICON['phone']}<span><strong>{PHONE}</strong><small>Part-time: please keep trying</small></span></a>
    </aside>
  </div>
</section>

<section class="sec band-kraft" aria-labelledby="new-h">
  <div class="wrap">
    <div class="sec-head row">
      <div><p class="eyebrow">Fresh in the catalogue</p><h2 id="new-h">What&rsquo;s new for October 2026</h2></div>
      <a class="more" href="whats-new.html">All new items {ICON['arrow']}</a>
    </div>
    <ul class="items items-card">
{new_lis}
    </ul>
  </div>
</section>

<section class="sec" aria-labelledby="subj-h">
  <div class="wrap">
    <div class="sec-head row">
      <div><p class="eyebrow">Browse</p><h2 id="subj-h">Every subject, from Allis Chalmers to the workshop</h2></div>
      <a class="more" href="catalogue.html">Search the catalogue {ICON['arrow']}</a>
    </div>
    <p class="sec-lead">Each subject is split into books, instructions, rare &amp; secondhand, sales literature and transfers &amp; decals. The number is how many items are listed.</p>
    {subject_index()}
  </div>
</section>

<section class="sec band-ink" aria-labelledby="how-h">
  <div class="wrap how">
    <div>
      <p class="eyebrow eyebrow-light">Ordering</p>
      <h2 id="how-h">How ordering works</h2>
      <ol class="steps">
        <li><strong>Find your items</strong><span>Note the six-digit code of each book or manual. Tap &ldquo;Add&rdquo; to keep a list as you browse.</span></li>
        <li><strong>Send your order</strong><span>Use the online order form, phone {PHONE}, or post it to P.O. Box 14, Belmont VIC 3216.</span></li>
        <li><strong>We confirm and post</strong><span>Payment is arranged separately (Visa, Mastercard, PayPal, cheque, money order or direct deposit). Mail orders are processed weekly.</span></li>
      </ol>
      <p class="how-cta"><a class="btn btn-rust btn-lg" href="contact.html#order">{ICON['box']}Send an order</a><a class="btn btn-ghost btn-lg" href="ordering.html">Postage &amp; details</a></p>
    </div>
    <div class="post-card">
      <p class="post-h">Postage &amp; handling in Australia</p>
      <table class="post-table">
        <caption class="sr">Postage and handling charges by order value</caption>
        <thead><tr><th scope="col">Order value</th><th scope="col">Postage</th></tr></thead>
        <tbody><tr><td>$0 &ndash; $20</td><td>$4.50</td></tr><tr><td>$20 &ndash; $60</td><td>$7.50</td></tr><tr><td>$60 &ndash; $165</td><td>$12.00</td></tr><tr><td>Over $165</td><td><strong>Free</strong></td></tr></tbody>
      </table>
      <p class="post-note">Overseas orders: postage at cost and no GST, so deduct 1/11th from the price.</p>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="about-h">
  <div class="wrap about-split">
    <div class="about-copy">
      <p class="eyebrow">About us</p>
      <h2 id="about-h">Small, part-time, and at the rallies</h2>
      <p>Plough Book Sales deals in books on tractors, old engines, earthmoving equipment, live scale model making, steam power and metal working. We don&rsquo;t have a shop, but you can make an appointment to call and inspect the books.</p>
      <p>You&rsquo;ll also find us with a stall at some of the vintage machinery rallies and modelling exhibitions around Victoria. Legitimate book retailers can ask about trade discounts.</p>
      <p><a class="more" href="about.html">More about us {ICON['arrow']}</a></p>
    </div>
    <div class="snaps">
      {''.join(snap(*s) for s in SNAPS)}
      <p class="snaps-note">Old machinery we&rsquo;ve carted on our low loader. <a href="low-loader.html">Low loader hire</a></p>
    </div>
  </div>
</section>
<script type="application/ld+json">{json.dumps(jsonld)}</script>
"""
    page("index.html", "Plough Book Sales | Tractor, Engine, Steam & Workshop Books",
         f"Mail-order books, manuals, sales literature and decals on tractors, old engines, earthmoving, steam, models and metal working. {UNIQUE:,} items in {len(SUBJECTS)} subjects. Free postage over $165.",
         "index.html", body)


def build_catalogue():
    body = f"""<section class="page-hero furrow-bg">
  <div class="wrap">
    <p class="eyebrow">The catalogue</p>
    <h1>Search {UNIQUE:,} books, manuals and decals</h1>
    <p class="lead">Search by maker, model, title or six-digit code. For model numbers, try with and without a hyphen (W-6 and W6).</p>
    {search_form(big=True)}
    <p class="muted small">Catalogue last updated {UPDATED}.</p>
  </div>
</section>
<section class="sec sec-tight" aria-labelledby="res-h" data-results-wrap hidden>
  <div class="wrap">
    <h2 id="res-h" class="res-h" data-results-h aria-live="polite">Results</h2>
    <ul class="items" data-results></ul>
    <p class="muted" data-results-more></p>
  </div>
</section>
<section class="sec" aria-labelledby="subj-h">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Browse</p><h2 id="subj-h">All {len(SUBJECTS)} subjects</h2></div>
    {subject_index()}
  </div>
</section>
<section class="sec band-kraft" aria-labelledby="also-h">
  <div class="wrap">
    <h2 id="also-h" class="h3">Also in the catalogue</h2>
    <ul class="also">
      <li><a href="whats-new.html"><strong>What&rsquo;s new</strong><span>The latest additions, updated monthly.</span></a></li>
      <li><a href="remainders.html"><strong>Remainders</strong><span>{len(DATA['remainders'])} items that won&rsquo;t be available once current stock is sold.</span></a></li>
      <li><a href="information.html"><strong>Information pages</strong><span>Decal notes, IHC W6 history, Kelly &amp; Lewis and Lanz Bulldog data.</span></a></li>
    </ul>
  </div>
</section>
"""
    page("catalogue.html", "Catalogue: search tractor, engine & steam books | Plough Book Sales",
         f"Search {UNIQUE:,} books, instruction manuals, parts books, sales literature and decals by maker, model, title or code, or browse all {len(SUBJECTS)} subjects.",
         "catalogue.html", body)


def build_whatsnew():
    SEEN_IDS.clear()
    lis = "\n".join(item_li(it, depth=0, show_subjects=True) for it in DATA["whatsnew"])
    body = f"""<section class="page-hero furrow-bg"><div class="wrap">
  <p class="eyebrow">Updated monthly</p>
  <h1>What&rsquo;s new</h1>
  <p class="lead">New books and literature added to the catalogue in October 2026.</p>
</div></section>
<section class="sec sec-tight"><div class="wrap">
  <ul class="items items-card">
{lis}
  </ul>
  <p class="cat-note">Earlier monthly lists (January 2022 to August 2026) are on the <a href="{OLD}whatsnew.htm">current catalogue site</a>. Everything listed in them is also in the <a href="catalogue.html">full catalogue</a>.</p>
</div></section>
"""
    page("whats-new.html", "What's new in the catalogue | Plough Book Sales",
         "The latest books and literature added to the Plough Book Sales catalogue: new titles on models, live steam, earthmoving and Australian farming history.",
         "whats-new.html", body)


def build_remainders():
    SEEN_IDS.clear()
    lis = "\n".join(item_li(it, depth=0, show_subjects=True) for it in DATA["remainders"])
    body = f"""<section class="page-hero furrow-bg"><div class="wrap">
  <p class="eyebrow">While stocks last</p>
  <h1>Remainders</h1>
  <p class="lead">{len(DATA['remainders'])} items that will no longer be available once current stock is sold out.</p>
</div></section>
<div class="cat-tools"><div class="wrap cat-tools-in">
  <label class="filter"><span class="sr">Filter remainders</span>{ICON['search']}<input type="search" data-filter placeholder="Filter remainders by word, e.g. Case" autocomplete="off"></label>
</div><p class="wrap filter-msg" data-filter-msg aria-live="polite"></p></div>
<div class="wrap cat-body"><section class="cat-sec" aria-label="Remainders list"><ul class="items">
{lis}
</ul></section></div>
"""
    page("remainders.html", "Remainders: last copies | Plough Book Sales",
         f"{len(DATA['remainders'])} tractor, engine and machinery manuals and books that won't be available once current stock is sold out. Many at reduced prices.",
         "catalogue.html", body)


def build_ordering():
    body = f"""<section class="page-hero furrow-bg"><div class="wrap">
  <p class="eyebrow">Ordering details</p>
  <h1>How to order</h1>
  <p class="lead">Quote the book codes, send us your order, and we&rsquo;ll arrange payment and post your books.</p>
  <p class="btns"><a class="btn btn-rust btn-lg" href="contact.html#order">{ICON['box']}Send an order online</a><a class="btn btn-line btn-lg" href="tel:{PHONE_T}">{ICON['phone']}{PHONE}</a></p>
</div></section>

<section class="sec sec-tight"><div class="wrap prose-grid">
  <nav class="toc" aria-label="On this page"><p class="toc-h">On this page</p><ul>
    <li><a href="#ways">Ways to order</a></li><li><a href="#payment">Payment</a></li><li><a href="#postage">Postage</a></li>
    <li><a href="#overseas">Overseas orders</a></li><li><a href="#delays">Delivery and back orders</a></li><li><a href="#prices">Prices and out of print books</a></li>
    <li><a href="#layout">Reading the catalogue</a></li><li><a href="#privacy">Privacy</a></li></ul></nav>
  <div class="prose">
    <h2 id="ways">Ways to order</h2>
    <p>Please quote the code numbers of the items you want, if possible.</p>
    <ul class="ticks">
      <li>Fill in our <a href="contact.html#order">online order form</a>. It sends your order details to us; payment is arranged separately.</li>
      <li>Phone your order through on <a href="tel:{PHONE_T}">{PHONE}</a> (international +61 3 5266 1262). You may have to try several times to get us on the phone.</li>
      <li>Post your order to Plough Book Sales, P.O. Box 14, Belmont VIC 3216. A <a href="{OLD}ordfrm.txt">printable text order form</a> is available.</li>
      <li>Fax: {FAX}.</li>
    </ul>
    <p>We normally process mail orders at the end of each week and post out books and notifications early the following week. Please allow several weeks to receive a reply.</p>
    <p class="callout">As we don&rsquo;t have a secure payment system, please don&rsquo;t send credit card details by email. Use the phone, fax or post.</p>

    <h2 id="payment">Payment</h2>
    <ul class="ticks">
      <li><strong>Visa or Mastercard</strong>: by phone or mail.</li>
      <li><strong>PayPal</strong>: email us your list of books at <a href="mailto:{EMAIL}">{EMAIL}</a> and we&rsquo;ll send you a PayPal invoice. Please tell us the PayPal email address you&rsquo;ll use.</li>
      <li><strong>Cheque or money order</strong>: by mail, payable to Plough Book Sales.</li>
      <li><strong>Direct deposit</strong>: please contact us for our banking details.</li>
    </ul>
    <p>We generally require payment with the order. Because we have to specially order in some books, we need a guarantee that the book will be sold when it arrives.</p>

    <h2 id="postage">Postage and handling in Australia</h2>
    <table class="post-table post-table-light">
      <caption class="sr">Postage and handling charges by order value</caption>
      <thead><tr><th scope="col">Order value</th><th scope="col">Postage in Australia</th></tr></thead>
      <tbody><tr><td>$0 &ndash; $20</td><td>$4.50</td></tr><tr><td>$20 &ndash; $60</td><td>$7.50</td></tr><tr><td>$60 &ndash; $165</td><td>$12.00</td></tr><tr><td>Over $165</td><td><strong>Free</strong></td></tr></tbody>
    </table>
    <p><strong>GST:</strong> all prices in the catalogue include 10% GST. GST doesn&rsquo;t apply to orders sent outside Australia.</p>

    <h2 id="overseas">Overseas orders</h2>
    <p>Postage is charged at cost for overseas customers: please write for a quote on postage, or check <a href="https://auspost.com.au/sending">Australia Post</a> for an estimate. Overseas customers can pay by credit card or PayPal. There&rsquo;s no GST on overseas orders, so deduct 1/11th from the price.</p>

    <h2 id="delays">Delivery and back orders</h2>
    <p>Because of the large range of books and small demand for some items, it isn&rsquo;t possible to keep every book in stock all the time. A back order normally takes about 12 weeks, but sometimes 6 months or more.</p>
    <p>You should always receive a note confirming we&rsquo;ve received your order. Mistakes occasionally happen (neither we nor Australia Post are perfect), so if your book doesn&rsquo;t arrive, please let us know. Please allow about 4 weeks for all correspondence: we reply to every letter, and if you haven&rsquo;t heard from us in 4 weeks, please get in touch.</p>

    <h2 id="prices">Prices and out of print books</h2>
    <p>Everything in the catalogue was available when it was compiled, but over time some books go out of print. If you order an out of print item, we&rsquo;ll issue a credit note or a refund if you ask for one. We reserve the right to change listed prices.</p>
    <p>Legitimate book retailers: we offer trade discounts on some items. Please enquire.</p>

    <h2 id="layout">Reading the catalogue</h2>
    <p>Each subject is split into sections for books, instructions, sales literature, and transfers and decals. Each line shows the book code, the title or description, the number of pages, the price and the stock level (if any are in stock).</p>
    <p>A paper version of the catalogue is available for $4.00 posted. We print it occasionally and send regular update sheets.</p>

    <h2 id="privacy">Privacy</h2>
    <p>All correspondence is kept confidential and we don&rsquo;t hand out customers&rsquo; details to anyone. From time to time we post updated catalogues to past customers; if you&rsquo;d rather not receive them, tell us and we&rsquo;ll take you off the list. We don&rsquo;t send spam.</p>
    <p>Credit card details are kept secure, never given to anyone else, and only used to pay for the books ordered at the time (unless otherwise arranged).</p>
  </div>
</div></section>
"""
    page("ordering.html", "How to order, payment & postage | Plough Book Sales",
         "How to order books from Plough Book Sales: online order form, phone or post. Visa, Mastercard, PayPal, cheque or direct deposit. Postage $4.50 to $12, free over $165.",
         "ordering.html", body)


INFO = [
    ("Transfers and decals", [
        ("info/decals.htm", "Application of decals and transfers", "Instructions for applying transfers and decals."),
        ("info/ihc.htm", "International M, LA and LB engine decals", "Recommendations for the correct decals for these engines.")]),
    ("International Harvester history", [
        ("info/ihcW6/ihc-W6.htm", "History of the Geelong International Harvester W6 and variants", "A timeline of these Australian-made tractors.")]),
    ("Old machinery", [
        ("info/old_pics/old-p.htm", "Historic photos of old machinery", "An assorted collection of old photos of interesting machines."),
        ("info/collect/collect.htm", "Old machinery collection", "Some of our own collection of old machinery.")]),
    ("Kelly & Lewis Bulldog tractor history", [
        ("info/kelly.htm", "Kelly & Lewis", "A brief company history until 1949, including Bulldog tractors."),
        ("info/kl_news.htm", "KL newspaper summary", "A summary of newspaper articles about KL tractors."),
        ("info/kl_hist.htm", "KL history", "History of KL Bulldog tractors by Craig Pink."),
        ("info/kl_pics.htm", "KL picture history", "A pictorial history of KL Bulldog tractors by Craig Pink.")]),
    ("Lanz Bulldog serial and production numbers", [
        ("info/lanz_s1.htm", "Schlepper und Motornummern der Abtlg.", "Tractor and engine numbers (in German)."),
        ("info/lanz_s2.htm", "Daten zur Bulldog-Entwicklung anlässlich des 200.000 Bulldog", "Bulldog development data (in German)."),
        ("info/lanz_s3.htm", "Denomination of Bulldogs in relation to serial numbers", ""),
        ("info/lanz_g.htm", "Bulldog tractor governor", "Notes on setting Lanz and KL Bulldog governors.")]),
]


def build_information():
    groups = []
    for g, docs in INFO:
        lis = "".join(f'<li><a href="{OLD}{h}"><strong>{e(t)}</strong>{"<span>" + e(d) + "</span>" if d else ""}</a></li>' for h, t, d in docs)
        groups.append(f'<section class="info-g"><h2>{e(g)}</h2><ul class="doc-list">{lis}</ul></section>')
    body = f"""<section class="page-hero furrow-bg"><div class="wrap">
  <p class="eyebrow">Free to read</p>
  <h1>Information pages</h1>
  <p class="lead">Technical data and history on machinery we know well, from decal notes to Lanz Bulldog serial numbers.</p>
</div></section>
<section class="sec sec-tight"><div class="wrap info-grid">
{''.join(groups)}
</div></section>
"""
    page("information.html", "Information: decals, IHC W6, KL & Lanz Bulldog | Plough Book Sales",
         "Free information pages: applying decals and transfers, Geelong International Harvester W6 history, Kelly & Lewis and Lanz Bulldog tractor history and serial numbers.",
         "catalogue.html", body)


def build_equipment():
    body = f"""<section class="page-hero furrow-bg"><div class="wrap">
  <p class="eyebrow">Not part of Plough Book Sales</p>
  <h1>Machinery and equipment for sale</h1>
  <p class="lead">Odd machinery and parts for sale, plus a few parts we&rsquo;re looking for. Please feel free to make an offer.</p>
</div></section>
<section class="sec sec-tight"><div class="wrap equip">
  <article class="equip-card">
    <h2>Roots blower</h2>
    <p>Make: Aerzener Maschinenfabrik. Type: 13-8. Power: 22-22 kW, 2360 rpm, 32 kPa outlet pressure, 34 m&sup3;/min. With attenuators and acoustic hood, on a frame, almost ready to run: it only needs an electric motor.</p>
    <p class="equip-price">$2,500 ono</p>
    <p class="equip-contact">Contact Greg: <a href="tel:{PHONE_T}">{PHONE}</a> or mobile <a href="tel:+61439661415">0439 661 415</a></p>
  </article>
  <article class="equip-card">
    <h2>Radiator</h2>
    <p>Please ask for details and photos.</p>
    <p class="equip-price">Make an offer</p>
    <p class="equip-contact">Contact Stephen: <a href="tel:{PHONE_T}">{PHONE}</a></p>
  </article>
  <article class="equip-card">
    <h2>Conveyor belt head and tail drums</h2>
    <p>Several have been rubber coated, but the coating is starting to peel off. Some are a little rusty but still appear to be sound. Sizes (width, diameter, shaft):</p>
    <ul class="ticks small"><li>3&prime;2&Prime; wide, 1&prime;4&Prime; diameter, 2&Prime; shaft</li><li>3&prime;4&Prime; wide, 1&prime;8&Prime; diameter, 2&frac12;&Prime; shaft</li><li>3&prime;3&Prime; wide, 1&prime;6&Prime; diameter, 2&frac12;&Prime; shaft</li><li>3&prime;2&Prime; wide, 1&prime;4&Prime; diameter, 2&frac12;&Prime; shaft</li></ul>
    <p class="equip-price">Make an offer</p>
    <p class="equip-contact">Contact Stephen: <a href="tel:{PHONE_T}">{PHONE}</a></p>
  </article>
  <article class="equip-card">
    <h2>Pressure gauges</h2>
    <ul class="ticks small">
      <li>Budenberg, max 100 kPa, made in Australia, 3.75&Prime; face: $30</li>
      <li>Budenberg, max 250 kPa, made in Australia, 3.75&Prime; face: $30</li>
      <li>ANA, max 25 psi, made in Australia, 3.75&Prime; face, brass housing: $30</li>
      <li>NIC, max 30 psi, made in Australia, 4&Prime; face: $30</li>
    </ul>
    <p class="equip-contact">Contact Stephen: <a href="tel:{PHONE_T}">{PHONE}</a></p>
  </article>
  <article class="equip-card">
    <h2>Electrical components <span class="muted">(bulk sales only)</span></h2>
    <table class="spec"><caption class="sr">Electrical components for sale</caption>
      <thead><tr><th scope="col">Item</th><th scope="col">Each</th><th scope="col">In stock</th></tr></thead>
      <tbody>
      <tr><td>1 kV .0056 &micro;F capacitors</td><td>$0.30</td><td>950</td></tr>
      <tr><td>Transistor TIP41</td><td>$1.10</td><td>109</td></tr>
      <tr><td>10 M&Omega; &frac12; W 500 V resistors</td><td>$0.03</td><td>1634</td></tr>
      <tr><td>Pot core formers Philips 4322-021-30400</td><td>$0.30</td><td>70</td></tr>
      <tr><td>Pot core halves Philips 36/22-3H1</td><td>$3.30</td><td>147</td></tr>
      <tr><td>Ceramic capacitors 0.01 &micro;F, 1 kV</td><td>$0.30</td><td>1400</td></tr>
      </tbody></table>
    <p class="equip-contact">Contact Stephen: <a href="tel:{PHONE_T}">{PHONE}</a></p>
  </article>
  <article class="equip-card equip-wanted">
    <h2>Parts wanted</h2>
    <ul class="ticks small"><li>IHC AWD6 generator</li><li>Oliver DDH PTO drive shaft, and Britstand logging winch mounting arms and associated parts</li></ul>
    <p class="equip-contact">Contact Stephen: <a href="tel:{PHONE_T}">{PHONE}</a></p>
  </article>
</div></section>
"""
    page("equipment.html", "Machinery & equipment for sale | Plough Book Sales",
         "Machinery and parts for sale near Geelong: Roots blower, conveyor drums, Budenberg pressure gauges, electrical components, plus IHC and Oliver parts wanted.",
         "", body)


GALLERY = [
    ("o-and-k-hydraulic-excavator-on-low-loader", 640, 260, "Moving an O&K hydraulic excavator"),
    ("loading-ruston-bucyrus-19rb-dragline", 640, 368, "The gooseneck folds down into a flat ramp: loading a Ruston Bucyrus 19RB dragline"),
    ("winching-25-tonne-excavator", 640, 185, "Winching up a 25 tonne excavator"),
    ("25-tonne-excavator-loaded", 640, 185, "The 25 tonne excavator, loaded"),
    ("ruston-bucyrus-19rb-dragline", 864, 491, "Ruston Bucyrus 19RB dragline"),
    ("kockums-kl250-dragline", 640, 194, "Kockums KL250 dragline"),
    ("jib-attaching-blade-caterpillar-d8", 600, 367, "Using a jib on the truck to attach the blade to a Caterpillar D8"),
    ("international-bulldozer", 640, 348, "International bulldozer"),
    ("vickers-bulldozer", 640, 337, "Vickers bulldozer"),
    ("tractor-crane", 640, 365, "Tractor crane"),
    ("new-holland-header", 640, 381, "New Holland header"),
    ("ploughs-cultivators-caterpillar-bulldog-chamberlain", 640, 187, "Farm machinery: ploughs, cultivators, a Caterpillar, a Bulldog and a Chamberlain"),
    ("wabco-lw18-dump-truck", 640, 227, "Wabco LW18 dump truck"),
    ("muir-hill-161-tractors", 477, 208, "Muir Hill 161 tractors"),
    ("ruston-bucyrus-22rb-face-shovel", 410, 193, "Ruston Bucyrus 22RB face shovel"),
    ("mclaren-traction-engine-on-low-loader", 448, 254, "McLaren traction engine"),
    ("unloading-ruston-hornsby-6vebx-engine", 640, 404, "Unloading a Ruston Hornsby 6VEBX diesel engine"),
    ("insley-blaw-knox-excavator", 600, 420, "Insley/Blaw Knox excavator"),
    ("three-jelbart-tractors-on-low-loader", 640, 367, "Three old Jelbart tractors"),
    ("rumely-mcdonald-titan-tractors-on-low-loader", 600, 271, "Rumely, McDonald and Titan tractors"),
    ("three-portable-steam-engines", 640, 214, "Three old portable steam engines"),
    ("1923-ruston-steam-shovel", 640, 294, "Unloading a 1923 Ruston steam shovel"),
    ("steam-loco-pushed-on-over-temporary-track", 600, 237, "Pushing a steam loco on over temporary track"),
    ("steam-locomotive-loaded-on-low-loader", 600, 408, "The loaded steam loco"),
    ("milling-machines", 640, 421, "Milling machines"),
]


def build_lowloader():
    figs = "".join(
        f'<figure class="snap"><img src="images/{n}.webp" width="{w}" height="{h}" alt="{e(c)}" loading="lazy" decoding="async"><figcaption>{e(c)}</figcaption></figure>'
        for n, w, h, c in GALLERY[1:])
    n0, w0, h0, c0 = GALLERY[0]
    body = f"""<section class="page-hero furrow-bg"><div class="wrap ll-hero">
  <div>
    <p class="eyebrow">Stephen Larcombe &middot; Geelong area</p>
    <h1>Low loader hire</h1>
    <p class="lead">Apart from running Plough Book Sales, Stephen carts machinery on a low loader: draglines, dozers, excavators, old tractors, steam engines and more.</p>
    <p class="btns"><a class="btn btn-rust btn-lg" href="tel:+61410661356">{ICON['phone']}0410 661 356</a><a class="btn btn-line btn-lg" href="contact.html">Ask for a quote</a></p>
  </div>
  <figure class="snap snap-hero"><img src="images/{n0}.webp" width="{w0}" height="{h0}" alt="{e(c0)} on the tri-axle low loader" fetchpriority="high" decoding="async"><figcaption>{e(c0)}</figcaption></figure>
</div></section>

<section class="sec sec-tight"><div class="wrap ll-split">
  <div>
    <h2>The truck and trailer</h2>
    <ul class="ticks">
      <li>Tri-axle Steco low loader with a tandem-drive UD prime mover</li>
      <li>Carrying capacity up to 30 tonnes</li>
      <li>Outriggers for wide loads</li>
      <li>Folding gooseneck trailer for easy loading: it folds down to a flat ramp, ideal in slippery conditions or for smooth tracked machinery</li>
      <li>Heavy duty winch for loading derelict machinery</li>
      <li>Based in the Geelong area</li>
    </ul>
  </div>
  <div class="spec-card">
    <h2 class="h3">Trailer dimensions</h2>
    <table class="spec"><caption class="sr">Low loader trailer dimensions</caption><tbody>
      <tr><th scope="row">Overall length</th><td>19.4 m (41 ft)</td></tr>
      <tr><th scope="row">Flat in the middle</th><td>5.74 m (18 ft 10 in), opening out to 6.25 m (20 ft 6 in)</td></tr>
      <tr><th scope="row">Lowest deck height</th><td>0.70 m: helps keep high loads below the power lines</td></tr>
      <tr><th scope="row">Gooseneck length</th><td>3 m (9 ft 11 in)</td></tr>
      <tr><th scope="row">Back deck length</th><td>3.30 m (10 ft 10 in)</td></tr>
      <tr><th scope="row">Width</th><td>2.44 m (8 ft); 3.05 m (10 ft) with outriggers out</td></tr>
    </tbody></table>
  </div>
</div></section>

<section class="sec band-kraft" aria-labelledby="jobs-h"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">From the photo album</p><h2 id="jobs-h">Some of the jobs we&rsquo;ve done</h2></div>
  <div class="album">{figs}</div>
</div></section>

<section class="sec sec-tight"><div class="wrap ll-contact">
  <h2>Contact Stephen for a quote</h2>
  <ul class="foot-list ll-list">
    <li><a href="tel:+61410661356">{ICON['phone']}Mobile 0410 661 356</a></li>
    <li><a href="tel:{PHONE_T}">{ICON['phone']}Phone {PHONE}</a></li>
    <li>{ICON['mail']}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
    <li>{ICON['pin']}415 Reservoir Rd, Pettavel VIC (post: P.O. Box 14, Belmont VIC 3216)</li>
  </ul>
</div></section>
"""
    page("low-loader.html", "Low loader hire, Geelong area | Stephen Larcombe",
         "Low loader machinery cartage around Geelong: tri-axle Steco low loader, up to 30 tonnes, folding gooseneck, outriggers and winch. Draglines, dozers, old tractors and steam engines.",
         "low-loader.html", body)


LINKS_SUP = [
    ("http://www.astragalpress.com", "Astragal Press", "Publishers of books on woodworking tools, coachbuilding and metal working, with reprints of many older text books. We handle all of their books."),
    ("http://www.lautard.com", "Guy Lautard", "Publisher of metal working projects and hints &amp; tips books, famous for the Bedside Reader series. We stock all of his publications."),
    ("http://www.jensales.com", "Jensales Company", "A very large range of photocopied tractor and earthmover manuals. We can order in most of their manuals."),
    ("http://www.shirebooks.co.uk", "Shire Publications", "Small, informative history books. We handle most of their publications."),
]
LINKS_OTHER = [
    ("http://www.abebooks.com", "AbeBooks", "A good way of searching for hard to find books."),
    ("http://www.bronsmotor.com", "Brons Motors", "The development of the Brons engine system and its uses around the world (pre-combustion chamber diesel; some A.H. McDonald engines used it)."),
    ("http://www.chamberlain9g.org.au/", "Chamberlain 9G Club of WA", "Club information, photo gallery and events."),
    ("http://www.donashton.co.uk/", "Don Ashton", "Don Ashton&rsquo;s steam locomotive valve gears (working scale model)."),
    ("http://www.motorsamling.dk", "Danish Motor Museum", "Website for a museum in Denmark."),
    ("http://www.lbch.de", "Lanz Bulldog Club Holstein", "Lanz Bulldog tractor club in Germany."),
    ("http://www.lanzregister.org.uk", "Lanz Bulldog Register", "Worldwide Lanz register maintained by Andy Watson."),
    ("http://www.hcea.net", "HCEA", "Historical Construction Equipment Association: a large range of earthmoving information."),
    ("http://www.steamploughclub.org.uk", "Steam Plough Club", "The Steam Plough Club (UK)."),
    ("https://www.lakegoldsmithsteamrally.org.au", "Lake Goldsmith Steam Preservation Society", "Victoria&rsquo;s largest steam and vintage machinery rally."),
]


def build_links():
    def ul(rows):
        return '<ul class="doc-list">' + "".join(
            f'<li><a href="{h}" rel="noopener"><strong>{t} {ICON["ext"]}</strong><span>{d}</span></a></li>' for h, t, d in rows) + "</ul>"
    body = f"""<section class="page-hero furrow-bg"><div class="wrap">
  <p class="eyebrow">Worth a look</p>
  <h1>Links</h1>
  <p class="lead">Some of our suppliers, and other websites of interest to machinery and steam enthusiasts.</p>
</div></section>
<section class="sec sec-tight"><div class="wrap info-grid">
  <section class="info-g"><h2>Some of our suppliers</h2>{ul(LINKS_SUP)}</section>
  <section class="info-g"><h2>Other sites of interest</h2>{ul(LINKS_OTHER)}</section>
</div></section>
"""
    page("links.html", "Links: suppliers, clubs & rallies | Plough Book Sales",
         "Useful links for machinery enthusiasts: our book suppliers, Lanz Bulldog clubs, the Steam Plough Club, HCEA and Victoria's Lake Goldsmith steam rally.",
         "", body)


def build_about():
    body = f"""<section class="page-hero furrow-bg"><div class="wrap">
  <p class="eyebrow">About us</p>
  <h1>A small business with a lot of books</h1>
  <p class="lead">Plough Book Sales is a small part-time business dealing in books on tractors, old engines, earthmoving equipment, live scale model making, steam power and metal working.</p>
</div></section>
<section class="sec sec-tight"><div class="wrap about-split">
  <div class="prose">
    <h2>No shop, but you&rsquo;re welcome to look</h2>
    <p>We don&rsquo;t have a shop, although you can make an appointment to call and inspect the books. Because the business is part-time, we can sometimes be hard to reach by phone. Please keep trying: you will get through.</p>
    <h2>At the rallies</h2>
    <p>We attend, and have stalls at, some of the vintage machinery rallies and modelling exhibitions throughout Victoria.</p>
    <h2>For book retailers</h2>
    <p>For legitimate book retailing businesses we offer trade discounts on some items. Please enquire.</p>
    <h2>The online catalogue</h2>
    <p>Our website first went online in October 2001, and we try to update the catalogue at least once a week. The &ldquo;last updated&rdquo; date shows when the content last changed: if no prices changed for a few weeks, the date stays the same.</p>
    <p>We reply to emails at least once a week. Our phone line is a long way from the exchange, so getting online is sometimes slow and there might be longer delays.</p>
    <p class="btns"><a class="btn btn-rust" href="catalogue.html">{ICON['search']}Search the catalogue</a><a class="btn btn-line" href="contact.html">Contact us</a></p>
  </div>
  <div class="snaps snaps-col">
    {''.join(snap(*s) for s in SNAPS[:3])}
    <p class="snaps-note">Stephen also carts old machinery on his low loader. <a href="low-loader.html">See the photo album</a></p>
  </div>
</div></section>
"""
    page("about.html", "About Plough Book Sales | Part-time mail-order bookseller",
         "About Plough Book Sales: a small part-time mail-order business for tractor, engine, earthmoving, steam, model and metal working books. Stalls at Victorian rallies.",
         "about.html", body)


def build_contact():
    body = f"""<section class="page-hero furrow-bg"><div class="wrap">
  <p class="eyebrow">Orders &amp; questions</p>
  <h1>Send an order or ask a question</h1>
  <p class="lead">This form sends your order details to us. Payment is arranged separately, so please don&rsquo;t put card details in it.</p>
</div></section>
<section class="sec sec-tight"><div class="wrap contact-grid">
  <form id="order" class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="contact">
    <p hidden><label>Don&rsquo;t fill this out: <input name="bot-field"></label></p>
    <fieldset>
      <legend>Your order</legend>
      <div class="field">
        <label for="items">Items wanted <span class="muted">(code, quantity, title)</span></label>
        <textarea id="items" name="items" rows="7" data-order-items placeholder="e.g. 017980  x1  Allis-Chalmers and Fiat-Allis Construction and Industrial Machines"></textarea>
        <p class="hint" data-order-hint>Tip: tap &ldquo;Add&rdquo; next to any item in the catalogue and it appears here.</p>
        <p class="olist-actions" data-order-actions hidden><button class="linkbtn" type="button" data-order-clear>Clear my order list</button></p>
      </div>
      <div class="field">
        <label for="payment">How would you like to pay?</label>
        <select id="payment" name="payment">
          <option>Visa or Mastercard (we&rsquo;ll phone you)</option>
          <option>PayPal invoice</option>
          <option>Cheque or money order</option>
          <option>Direct deposit</option>
          <option>Just a question, no order yet</option>
        </select>
      </div>
    </fieldset>
    <fieldset>
      <legend>Your details</legend>
      <div class="two">
        <div class="field"><label for="name">Name</label><input id="name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="company">Company <span class="muted">(if any)</span></label><input id="company" name="company" autocomplete="organization"></div>
        <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
      </div>
      <div class="field"><label for="address">Delivery address</label><input id="address" name="address" autocomplete="street-address"></div>
      <div class="three">
        <div class="field"><label for="town">Town or city</label><input id="town" name="town" autocomplete="address-level2"></div>
        <div class="field"><label for="state">State</label><input id="state" name="state" autocomplete="address-level1"></div>
        <div class="field"><label for="postcode">Postcode</label><input id="postcode" name="postcode" autocomplete="postal-code" inputmode="numeric"></div>
      </div>
      <div class="field"><label for="country">Country</label><input id="country" name="country" autocomplete="country-name" value="Australia"></div>
      <div class="field"><label for="message">Anything else? <span class="muted">(questions, back orders, PayPal address)</span></label><textarea id="message" name="message" rows="4"></textarea></div>
    </fieldset>
    <button class="btn btn-rust btn-lg" type="submit">{ICON['box']}Send my order</button>
    <p class="hint">We normally process orders at the end of each week and reply early the following week.</p>
  </form>
  <aside class="contact-card">
    <h2 class="h3">Other ways to reach us</h2>
    <ul class="foot-list">
      <li><a href="tel:{PHONE_T}">{ICON['phone']}{PHONE}</a></li>
      <li class="muted">International +61 3 5266 1262. Part-time business: if the phone rings out, please keep trying.</li>
      <li>{ICON['mail']}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li class="muted">We reply to emails at least once a week.</li>
      <li>{ICON['pin']}<span>Plough Book Sales<br>P.O. Box 14<br>Belmont VIC 3216<br>Australia</span></li>
      <li class="muted">Fax {FAX}</li>
    </ul>
    <p class="contact-note">No shop, but you&rsquo;re welcome to make an appointment to inspect the books.</p>
    <p class="contact-note">Low loader cartage: <a href="low-loader.html">see low loader hire</a>.</p>
  </aside>
</div></section>
"""
    page("contact.html", "Order form & contact | Plough Book Sales",
         "Send your book order online, or phone 03 5266 1262, email or post to P.O. Box 14, Belmont VIC 3216. Payment by card, PayPal, cheque or direct deposit.",
         "contact.html", body)


def build_thanks_404():
    body = f"""<section class="page-hero furrow-bg page-hero-tall"><div class="wrap narrow">
  <p class="eyebrow">Order received</p>
  <h1>Thanks, we&rsquo;ve got it</h1>
  <p class="lead">Your order details are on their way to us. We normally process orders at the end of each week and will be in touch early the following week to confirm and arrange payment.</p>
  <p class="btns"><a class="btn btn-rust" href="catalogue.html">Back to the catalogue</a><a class="btn btn-line" href="index.html">Home</a></p>
</div></section>
"""
    page("thanks.html", "Thanks for your order | Plough Book Sales", "Thanks for your order. We'll be in touch to confirm it and arrange payment.", "", body)
    body = f"""<section class="page-hero furrow-bg page-hero-tall"><div class="wrap narrow">
  <p class="eyebrow">Page not found</p>
  <h1>That page has gone out of print</h1>
  <p class="lead">The page you were after isn&rsquo;t here. Try searching the catalogue instead.</p>
  {search_form(big=True, depth=0)}
  <p class="btns"><a class="btn btn-line" href="/index.html">Home</a><a class="btn btn-line" href="/catalogue.html">All subjects</a></p>
</div></section>
"""
    out = head("404.html", "Page not found | Plough Book Sales", "Sorry, that page isn't here. Search the Plough Book Sales catalogue instead.")
    out = out.replace('href="favicon.png"', 'href="/favicon.png"').replace('href="apple-touch-icon.png"', 'href="/apple-touch-icon.png"').replace('href="styles.css"', 'href="/styles.css"')
    hdr = header("", 0)
    for h, _ in NAV:
        hdr = hdr.replace(f'href="{h}"', f'href="/{h}"')
    hdr = hdr.replace('href="contact.html#order"', 'href="/contact.html#order"')
    ft = footer(0)
    ft = re.sub(r'href="(?!/|https?:|tel:|mailto:|#)([^"]+)"', r'href="/\1"', ft).replace('src="script.js"', 'src="/script.js"')
    body = body.replace('data-target="catalogue.html"', 'data-target="/catalogue.html"').replace('href="catalogue.html" data-search-go', 'href="/catalogue.html" data-search-go')
    (SITE / "404.html").write_text(out + hdr + body + ft)


def build_meta():
    pages = ["index.html", "catalogue.html", "whats-new.html", "remainders.html", "ordering.html", "information.html",
             "equipment.html", "low-loader.html", "links.html", "about.html", "contact.html"] + [f"catalogue/{part_file(p, i)}" for p in SUBJECTS for i in range(p.get("parts", 1))]
    urls = "".join(f"<url><loc>{DOMAIN}{'' if p == 'index.html' else p}</loc></url>\n" for p in pages)
    (SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
    # keep old addresses (and Google rankings) working after launch
    red = ["/default.htm / 301", "/index.htm / 301", "/contents.htm /catalogue.html 301", "/whatsnew.htm /whats-new.html 301",
           "/deleted.htm /remainders.html 301", "/ordfrm.htm /contact.html 301", "/orders/* /contact.html 301",
           "/query.htm /catalogue.html 301", "/links.htm /links.html 301", "/misc.htm /equipment.html 301",
           "/low-load/low-load.htm /low-loader.html 301", "/info/info.htm /information.html 301"]
    red += [f"/{p['num']}.htm /catalogue/{p['slug']}.html 301" for p in SUBJECTS]
    (SITE / "_redirects").write_text("\n".join(red) + "\n")


if __name__ == "__main__":
    SITE.mkdir(exist_ok=True)
    n = build_index()
    for p in SUBJECTS:
        subject_page(p)
    build_home(); build_catalogue(); build_whatsnew(); build_remainders(); build_ordering(); build_information()
    build_equipment(); build_lowloader(); build_links(); build_about(); build_contact(); build_thanks_404(); build_meta()
    print("built", len(SUBJECTS), "subject pages;", n, "search rows; unique", UNIQUE)

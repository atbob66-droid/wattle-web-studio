#!/usr/bin/env python3
"""Generates leads/iras-australia-bayswater-north/site/*.html from data.py.
Run from this folder: python3 build.py"""
import html, json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from data import RANGES

OUT = os.path.join(os.path.dirname(__file__), "..", "site")
DOMAIN = "https://www.irasaustralia.com.au/"
PHONE, PHONE_TEL = "03 9720 7894", "0397207894"
FAX = "03 9761 5993"
EMAIL = "iras@irasaustralia.com.au"
ADDR1, ADDR2 = "Factory 1 / 10 Nicole Close", "Bayswater North VIC 3153"
MAPS = "https://www.google.com/maps/search/?api=1&query=Iras+Australia+1%2F10+Nicole+Close+Bayswater+North+VIC+3153"
YEAR = 2026
e = html.escape

ICON = {
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "file": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
 "pin": '<path d="M12 21s-7-6.1-7-11.5A7 7 0 0 1 19 9.5C19 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "scissors": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>',
 "gift": '<rect x="3" y="8" width="18" height="13" rx="1"/><path d="M3 12h18M12 8v13M12 8S10.5 3 8 3.5 6.5 8 12 8zm0 0s1.5-5 4-4.5S17.5 8 12 8z"/>',
 "store": '<path d="M3 9 4.5 4h15L21 9M3 9v11h18V9M3 9h18M9 20v-6h6v6"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
 "fax": '<path d="M6 9V3h12v6M6 18H4a1 1 0 0 1-1-1v-7a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v7a1 1 0 0 1-1 1h-2"/><rect x="6" y="14" width="12" height="7"/>',
 "family": '<circle cx="8" cy="7" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M2.5 20a5.5 5.5 0 0 1 11 0M13.5 20a4 4 0 0 1 8 0"/>',
}
def icon(n, cls=""):
    return f'<svg class="ic {cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'

LOGO = ('<svg class="logo" viewBox="0 0 140 90" role="img" aria-label="IRAS Australia">'
        '<ellipse cx="70" cy="45" rx="66" ry="40" fill="#fff" stroke="currentColor" stroke-width="2.6"/>'
        '<g fill="none" stroke-linecap="square" stroke-linejoin="miter">'
        '<path id="lg" d="M20 29v32M33 61V29h17a8 8 0 0 1 0 16H33m14 0 9 16M60 61l13-32 13 32m-20-11h14M117 32c-3-2-7-3-12-3-8 0-13 3-13 8s5 8 13 8 13 3 13 8-5 8-13 8c-6 0-11-1-15-4" stroke="currentColor" stroke-width="5.4"/>'
        '<use href="#lg" stroke="#fff" stroke-width="1.5"/></g></svg>')

NAV = [("index.html", "Home"), ("products.html", "Products"), ("ordering.html", "How to order"), ("contact.html", "Contact")]

def head(page, title, desc, extra=""):
    url = DOMAIN + ("" if page == "index.html" else page)
    return f'''<!doctype html>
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
<meta property="og:image" content="{DOMAIN}images/og-image.jpg">
<meta name="theme-color" content="#123f5e">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Figtree:wght@400;600&display=swap">
{extra}<link rel="stylesheet" href="styles.css">
</head>
'''

def header(active):
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == active else ""
        items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap head">
    <a class="brand" href="index.html">{LOGO}<span class="brand-text"><span class="brand-name">Iras Australia</span><span class="brand-sub">Gift wrapping importers &amp; converters</span></span></a>
    <nav class="site-nav" id="site-nav" aria-label="Main">
      <ul>{"".join(items)}</ul>
    </nav>
    <a class="btn btn-red head-call" href="tel:{PHONE_TEL}">{icon("phone")}<span>{PHONE}</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{icon("menu")}Menu</button>
  </div>
</header>
'''

def footer():
    rl = "".join(f'<li><a href="{r["slug"]}.html">{r["nav"]}</a></li>' for r in RANGES)
    return f'''<footer class="site-footer">
  <div class="ribbon-edge" aria-hidden="true"></div>
  <div class="wrap foot">
    <div class="foot-brand">
      <a class="brand brand-foot" href="index.html">{LOGO}<span class="brand-text"><span class="brand-name">Iras Australia Pty Ltd</span><span class="brand-sub">Importers &amp; converters · est. 1982</span></span></a>
      <p>A family owned company in Bayswater North, Victoria, specialising in gift wrappings.</p>
      <p class="abn">ABN 80 006 553 877</p>
    </div>
    <div>
      <h2 class="foot-h">Products</h2>
      <ul class="foot-links">{rl}</ul>
    </div>
    <div>
      <h2 class="foot-h">Visit or call</h2>
      <ul class="foot-contact">
        <li>{icon("pin")}<span>{ADDR1}<br>{ADDR2}</span></li>
        <li>{icon("phone")}<a href="tel:{PHONE_TEL}">{PHONE}</a></li>
        <li>{icon("fax")}<span>Fax {FAX}</span></li>
        <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{icon("clock")}<span>Mon–Thu 8.30am–4.30pm<br>Fri 8.00am–4.00pm</span></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>© {YEAR} Iras Australia Pty Ltd</p>
    <p><a href="ordering.html">How to order</a> · <a href="files/iras-order-form.pdf">Order form (PDF)</a> · <a href="contact.html">Contact</a></p>
  </div>
</footer>
<div class="call-bar"><a href="tel:{PHONE_TEL}">{icon("phone")}Call {PHONE}</a><a href="ordering.html">{icon("file")}Order</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''

def pimg(name, alt, sizes, lazy=True, cls=""):
    la = 'loading="lazy" ' if lazy else 'fetchpriority="high" '
    from PIL import Image
    w, h = Image.open(os.path.join(OUT, "images/products", name + ".webp")).size
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} {la}decoding="async" src="images/products/{name}.webp" '
            f'srcset="images/products/{name}-400.webp {Image.open(os.path.join(OUT, "images/products", name + "-400.webp")).size[0]}w, images/products/{name}.webp {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}">')

def find(name):
    for r in RANGES:
        for g, items in r["groups"]:
            for it in items:
                if it[1] == name:
                    return it
    raise KeyError(name)

def tag(code):
    return f'<span class="tag"><span class="tag-k">Code</span> {e(code)}</span>' if code else ""

def card(it, featured=False):
    src, name, code, title, fmt, specs, alt = it
    sp = "".join(f"<li>{e(s)}</li>" for s in specs)
    sizes = "(max-width: 359px) 92vw, (max-width: 899px) 46vw, 300px" if not featured else "(max-width: 899px) 92vw, 560px"
    return f'''<article class="prod{' prod-feature' if featured else ''}" id="{name}">
  <div class="prod-img">{pimg(name, alt, sizes)}</div>
  <div class="prod-body">
    {tag(code)}
    <h3>{e(title)}</h3>
    <p class="fmt">{e(fmt)}</p>
    {f'<ul class="specs">{sp}</ul>' if sp else ''}
  </div>
</article>'''

def range_chips(active):
    out = []
    for r in RANGES:
        cur = ' aria-current="page"' if r["slug"] == active else ""
        out.append(f'<li><a href="{r["slug"]}.html"{cur}>{r["nav"]}</a></li>')
    return f'<nav class="chips" aria-label="Product ranges"><div class="wrap"><ul>{"".join(out)}</ul></div></nav>'

def order_band():
    return f'''<section class="order-band">
  <div class="wrap order-grid">
    <div>
      <h2>Ready to order?</h2>
      <p>Note the code numbers and quantities, then send us the order form by email or fax, or simply call. We can also sheet, roll or split to the size you need.</p>
    </div>
    <div class="order-actions">
      <a class="btn btn-red" href="tel:{PHONE_TEL}">{icon("phone")}Call {PHONE}</a>
      <a class="btn btn-light" href="files/iras-order-form.pdf">{icon("file")}Order form (PDF)</a>
      <a class="btn btn-line-light" href="mailto:{EMAIL}">{icon("mail")}Email your order</a>
    </div>
  </div>
</section>'''

def write(fn, s):
    with open(os.path.join(OUT, fn), "w") as f:
        f.write(s)

# ---------------- range pages ----------------
for r in RANGES:
    total = sum(len(i) for g, i in r["groups"])
    cover = find(r["cover"])
    groups_html = []
    jump = ""
    if len(r["groups"]) > 1:
        jump = '<ul class="jump">' + "".join(f'<li><a href="#{g.lower().replace(" ", "-").replace(",", "")}">{e(g)}</a></li>' for g, i in r["groups"]) + "</ul>"
    for g, items in r["groups"]:
        gid = g.lower().replace(" ", "-").replace(",", "")
        cards = "\n".join(card(it) for it in items)
        groups_html.append(f'''<section class="prod-group" id="{gid}" aria-labelledby="{gid}-h">
  <div class="wrap">
    <div class="group-head"><h2 id="{gid}-h">{e(g)}</h2><span class="count">{len(items)} line{'s' if len(items)!=1 else ''}</span></div>
    <div class="prod-grid">
{cards}
    </div>
  </div>
</section>''')
    page = f'{r["slug"]}.html'
    body = f'''<main id="main">
<section class="page-hero">
  <div class="wrap page-hero-grid">
    <div>
      <p class="crumb"><a href="products.html">Products</a> <span aria-hidden="true">/</span> {e(r["nav"])}</p>
      <h1>{e(r["title"])}</h1>
      <p class="lede">{e(r["intro"])}</p>
      {jump}
    </div>
    <figure class="page-hero-img">{pimg(cover[1], cover[6], "(max-width: 899px) 92vw, 460px")}</figure>
  </div>
</section>
{range_chips(r["slug"])}
{"".join(groups_html)}
{order_band()}
</main>
'''
    from PIL import Image as _I
    _w = _I.open(os.path.join(OUT, "images/products", cover[1] + ".webp")).size[0]; _w4 = _I.open(os.path.join(OUT, "images/products", cover[1] + "-400.webp")).size[0]
    pre = f'<link rel="preload" as="image" href="images/products/{cover[1]}.webp" imagesrcset="images/products/{cover[1]}-400.webp {_w4}w, images/products/{cover[1]}.webp {_w}w" imagesizes="(max-width: 899px) 92vw, 460px" media="(min-width: 600px)" fetchpriority="high">\n'
    write(page, head(page, f'{r["title"]} | Iras Australia, Bayswater North', r["meta"], pre) + header("products.html") + body + footer())

# ---------------- products overview ----------------
tiles = []
for i, r in enumerate(RANGES):
    c = find(r["cover"])
    total = sum(len(it) for g, it in r["groups"])
    tiles.append(f'''<a class="range-row" href="{r["slug"]}.html">
  <span class="range-row-img">{pimg(c[1], c[6], "(max-width: 599px) 92vw, 280px")}</span>
  <span class="range-row-body">
    <span class="range-num">{i+1:02d}</span>
    <span class="range-name">{e(r["title"])}</span>
    <span class="range-intro">{e(r["intro"])}</span>
    <span class="range-more">See {total} line{'s' if total!=1 else ''} {icon("arrow")}</span>
  </span>
</a>''')
page = "products.html"
body = f'''<main id="main">
<section class="page-hero page-hero-plain">
  <div class="wrap">
    <p class="crumb">Products</p>
    <h1>Our product ranges</h1>
    <p class="lede">Seven ranges of gift wrapping and party lines, each with code numbers and sizes so you can order straight from the page. Can't see the size you need? We can sheet, roll or split to customer size requirements.</p>
  </div>
</section>
<section class="ranges-list">
  <div class="wrap">
{"".join(tiles)}
  </div>
</section>
{order_band()}
</main>
'''
write(page, head(page, "Products | Gift wrap, cello, foil & party lines | Iras Australia", "All Iras Australia product ranges: metallic foil, cello, gift wrapping paper, brown kraft and white paper, tissue paper, shredded filling and party lines.") + header(page) + body + footer())

# ---------------- home ----------------
mosaic = []
for i, r in enumerate(RANGES):
    if i == 6:
        mosaic.append(f'''<a class="tile tile-all" href="products.html">
  <span class="tile-all-k">All seven ranges</span>
  <span class="tile-all-h">Codes, sizes and pack quantities for every line</span>
  <span class="tile-all-more">See all products {icon("arrow")}</span>
</a>''')
    c = find(r["cover"])
    big = i in (0, 1)
    mosaic.append(f'''<a class="tile{' tile-big' if big else ''}" href="{r["slug"]}.html">
  {pimg(c[1], c[6], "(max-width: 599px) 92vw, (max-width: 899px) 45vw, " + ("560px" if big else "280px"))}
  <span class="tile-label"><span class="tile-name">{e(r["nav"])}</span><span class="tile-sum">{e(r["summary"])}</span></span>
</a>''')

ld = {
 "@context": "https://schema.org", "@type": "WholesaleStore", "name": "Iras Australia Pty Ltd",
 "description": "Family owned importers and converters of gift wrappings, established in 1982: cello, metallic foil, shredded filling, tissue paper, gift wrapping paper, brown kraft paper and party lines.",
 "url": DOMAIN, "logo": DOMAIN + "images/logo.png", "image": DOMAIN + "images/og-image.jpg",
 "telephone": "+61397207894", "faxNumber": "+61397615993", "email": EMAIL, "foundingDate": "1982",
 "taxID": "80 006 553 877",
 "address": {"@type": "PostalAddress", "streetAddress": "Factory 1, 10 Nicole Close", "addressLocality": "Bayswater North", "addressRegion": "VIC", "postalCode": "3153", "addressCountry": "AU"},
 "openingHoursSpecification": [
  {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "08:30", "closes": "16:30"},
  {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "08:00", "closes": "16:00"}]}

xmas = find("christmas-paper-counter-rolls"); easter = find("easter-cello-rolls"); clear = find("clear-cello-opp-counter-rolls")
page = "index.html"
extra = ('<link rel="preload" as="image" href="images/hero-metallic-foil-rolls.webp" imagesrcset="images/hero-metallic-foil-rolls-640.webp 640w, images/hero-metallic-foil-rolls.webp 1200w" imagesizes="(max-width: 899px) 92vw, 600px" fetchpriority="high">\n'
         f'<script type="application/ld+json">{json.dumps(ld)}</script>\n')
body = f'''<main id="main">
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="kicker">Importers &amp; converters · Bayswater North VIC</p>
      <h1>Gift wrappings, sheeted, rolled or split to&nbsp;your&nbsp;size</h1>
      <p class="lede">A family owned company established in 1982. We specialise in cello, metallic foil, shredded filling, tissue paper, gift wrapping paper and brown kraft paper, and you're welcome to visit our showroom.</p>
      <div class="hero-actions">
        <a class="btn btn-red" href="tel:{PHONE_TEL}">{icon("phone")}Call {PHONE}</a>
        <a class="btn btn-line" href="products.html">Browse the ranges {icon("arrow")}</a>
      </div>
      <p class="hero-small">{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <figure class="hero-photo">
      <img fetchpriority="high" decoding="async" src="images/hero-metallic-foil-rolls.webp" srcset="images/hero-metallic-foil-rolls-640.webp 640w, images/hero-metallic-foil-rolls.webp 1200w" sizes="(max-width: 899px) 92vw, 600px" width="1200" height="1032" alt="Metallic foil club rolls in purple, blue, green, silver and gold stacked on a sheet of silver foil">
      <span class="ribbon" aria-hidden="true"></span>
      <span class="hero-tag"><span class="eyelet" aria-hidden="true"></span><span class="ht-small">Family owned</span><span class="ht-big">Since 1982</span></span>
      <figcaption>Metallic foil club rolls, plain colours (HMC)</figcaption>
    </figure>
  </div>
</section>

<section class="facts" aria-label="At a glance">
  <div class="wrap facts-grid">
    <div class="fact">{icon("family")}<p><strong>Family owned</strong>Established in 1982</p></div>
    <div class="fact">{icon("scissors")}<p><strong>Cut to your size</strong>Sheet, roll or split</p></div>
    <div class="fact">{icon("store")}<p><strong>Showroom</strong>Visitors welcome</p></div>
    <div class="fact">{icon("file")}<p><strong>Easy ordering</strong>Phone, email or fax</p></div>
  </div>
</section>

<section class="ranges" aria-labelledby="ranges-h">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">Seven ranges</p>
      <h2 id="ranges-h">Everything for the wrapping counter</h2>
      <p>Every line has its code number and sizes on the page, so it's easy to order exactly what you need.</p>
    </div>
    <div class="mosaic">
{"".join(mosaic)}
    </div>
  </div>
</section>

<section class="cut kraft">
  <div class="wrap cut-grid">
    <figure class="cut-photo">{pimg(clear[1], clear[6], "(max-width: 899px) 92vw, 440px")}</figure>
    <div>
      <p class="kicker">Converters, not just importers</p>
      <h2>Sheeted, rolled or split to size</h2>
      <p>As well as importing, we convert: we can sheet, roll or split to customer size requirements. Clear cello, for example, comes on counter rolls from 25cm to 120cm wide, and in cut sheets such as:</p>
      <ul class="size-chips">
        <li>50 × 50cm</li><li>50 × 70cm</li><li>50 × 76cm</li><li>70 × 70cm</li><li>100 × 100cm</li><li>100 × 120cm</li><li>100 × 150cm</li><li>120 × 150cm</li>
      </ul>
      <p>Tell us the width, length or sheet size you're after when you call or order.</p>
      <a class="text-link" href="cello.html">See the cello range {icon("arrow")}</a>
    </div>
  </div>
</section>

<section class="seasons" aria-labelledby="seasons-h">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">Seasonal lines</p>
      <h2 id="seasons-h">Christmas and Easter, covered</h2>
    </div>
    <div class="season-grid">
      <a class="season" href="gift-wrapping.html#christmas-paper">
        {pimg(xmas[1], xmas[6], "(max-width: 699px) 92vw, 560px")}
        <span class="season-body"><span class="season-name">Christmas</span><span>Christmas paper from 300 metre counter rolls to packets of 10 folded sheets, plus Christmas metallic foil, printed cello and loot bags.</span></span>
      </a>
      <a class="season season-easter" href="cello.html#easter-cello">
        {pimg(easter[1], easter[6], "(max-width: 699px) 92vw, 560px")}
        <span class="season-body"><span class="season-name">Easter</span><span>Easter printed cello and Easter metallic foil in retail rolls, 50 metre rolls, flat sheets and folded packets.</span></span>
      </a>
    </div>
  </div>
</section>

<section class="how" aria-labelledby="how-h">
  <div class="wrap how-grid">
    <div>
      <p class="kicker">How to order</p>
      <h2 id="how-h">Three easy steps</h2>
      <ol class="steps">
        <li><span class="step-n">1</span><div><h3>Find your codes</h3><p>Browse the ranges and note the code number, size and quantity for each line.</p></div></li>
        <li><span class="step-n">2</span><div><h3>Fill in the order form</h3><p>Download the one-page order form (PDF) and add your business details and lines.</p></div></li>
        <li><span class="step-n">3</span><div><h3>Send it to us</h3><p>Email it to <a href="mailto:{EMAIL}">{EMAIL}</a>, fax it to {FAX}, or call {PHONE}.</p></div></li>
      </ol>
      <div class="how-actions">
        <a class="btn btn-blue" href="files/iras-order-form.pdf">{icon("file")}Download the order form</a>
        <a class="text-link" href="ordering.html">More about ordering {icon("arrow")}</a>
      </div>
    </div>
    <aside class="visit">
      <span class="eyelet" aria-hidden="true"></span>
      <h2 class="visit-h">Visit the showroom</h2>
      <p class="visit-addr">{icon("pin")}<span>{ADDR1}<br>{ADDR2}</span></p>
      <table class="hours">
        <caption>Opening hours</caption>
        <tr><th scope="row">Monday – Thursday</th><td>8.30am – 4.30pm</td></tr>
        <tr><th scope="row">Friday</th><td>8.00am – 4.00pm</td></tr>
      </table>
      <a class="btn btn-line" href="{MAPS}">{icon("pin")}Get directions</a>
    </aside>
  </div>
</section>
</main>
'''
write(page, head(page, "Iras Australia | Gift wrapping importers & converters, Bayswater North", "Family owned since 1982: cello, metallic foil, gift wrapping paper, brown kraft, tissue paper, shredded filling and party lines. Sheeted, rolled or split to size. Bayswater North, VIC.", extra) + header(page) + body + footer())

# ---------------- ordering ----------------
page = "ordering.html"
body = f'''<main id="main">
<section class="page-hero page-hero-plain">
  <div class="wrap">
    <p class="crumb">How to order</p>
    <h1>How to order</h1>
    <p class="lede">Order by phone, email or fax using the code numbers on our product pages. Our one-page order form makes it simple.</p>
  </div>
</section>
<section class="order-steps">
  <div class="wrap order-steps-grid">
    <ol class="steps steps-big">
      <li><span class="step-n">1</span><div><h2>Find your codes</h2><p>Every line on our <a href="products.html">product pages</a> has its code number, size and pack quantity (for example "HM 70/3C, retail rolls, 70cm × 3 metres, 50 rolls per carton").</p></div></li>
      <li><span class="step-n">2</span><div><h2>Fill in the order form</h2><p>The order form asks for the business name, ABN, address, contact name, phone and email, then the code number, description and quantity of each line you'd like.</p></div></li>
      <li><span class="step-n">3</span><div><h2>Send it to us</h2><p>Email the form to <a href="mailto:{EMAIL}">{EMAIL}</a> or fax it to {FAX}. Prefer to talk it through? Call <a href="tel:{PHONE_TEL}">{PHONE}</a> during opening hours.</p></div></li>
    </ol>
    <aside class="form-card">
      <span class="eyelet" aria-hidden="true"></span>
      {icon("file", "big")}
      <h2>Order form</h2>
      <p>One page, PDF. Print it or fill it in on screen.</p>
      <a class="btn btn-red" href="files/iras-order-form.pdf">{icon("file")}Download (PDF)</a>
      <a class="btn btn-line" href="mailto:{EMAIL}">{icon("mail")}Email your order</a>
    </aside>
  </div>
</section>
<section class="cut kraft">
  <div class="wrap narrow">
    <p class="kicker">Need a different size?</p>
    <h2>We sheet, roll or split to size</h2>
    <p>If the size you need isn't listed, ask us. As converters we can sheet, roll or split to customer size requirements. Just add the size you want to the description on your order, or call to discuss it.</p>
  </div>
</section>
<section class="visit-wide">
  <div class="wrap visit-grid">
    <div>
      <h2>Come and see the range</h2>
      <p>You're welcome to visit our showroom in Bayswater North to see the products in person.</p>
      <p class="visit-addr">{icon("pin")}<span>{ADDR1}<br>{ADDR2}</span></p>
      <a class="btn btn-line" href="{MAPS}">{icon("pin")}Get directions</a>
    </div>
    <table class="hours">
      <caption>Opening hours</caption>
      <tr><th scope="row">Monday – Thursday</th><td>8.30am – 4.30pm</td></tr>
      <tr><th scope="row">Friday</th><td>8.00am – 4.00pm</td></tr>
    </table>
  </div>
</section>
</main>
'''
write(page, head(page, "How to order | Iras Australia, Bayswater North", "Order Iras Australia gift wrapping by phone, email or fax: find the code numbers, fill in the one-page order form and send it. Custom sheet and roll sizes available.") + header(page) + body + footer())

# ---------------- contact ----------------
page = "contact.html"
body = f'''<main id="main">
<section class="page-hero page-hero-plain">
  <div class="wrap">
    <p class="crumb">Contact</p>
    <h1>Contact Iras Australia</h1>
    <p class="lede">Call, email or send us a message. For orders, the quickest way is the <a href="ordering.html">order form</a> or a phone call.</p>
  </div>
</section>
<section class="contact">
  <div class="wrap contact-grid">
    <div class="contact-details">
      <ul class="contact-list">
        <li>{icon("phone")}<div><span class="cl-k">Phone</span><a href="tel:{PHONE_TEL}">{PHONE}</a></div></li>
        <li>{icon("mail")}<div><span class="cl-k">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{icon("fax")}<div><span class="cl-k">Fax</span><span>{FAX}</span></div></li>
        <li>{icon("pin")}<div><span class="cl-k">Showroom</span><span>{ADDR1}<br>{ADDR2}</span><a class="text-link" href="{MAPS}">Get directions {icon("arrow")}</a></div></li>
      </ul>
      <table class="hours">
        <caption>Opening hours</caption>
        <tr><th scope="row">Monday – Thursday</th><td>8.30am – 4.30pm</td></tr>
        <tr><th scope="row">Friday</th><td>8.00am – 4.00pm</td></tr>
        </table>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <h2>Send a message</h2>
      <div class="field-row">
        <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="f-business">Business name</label><input id="f-business" name="business" autocomplete="organization"></div>
      </div>
      <div class="field-row">
        <div class="field"><label for="f-email">Email</label><input id="f-email" type="email" name="email" autocomplete="email" required></div>
        <div class="field"><label for="f-phone">Phone</label><input id="f-phone" type="tel" name="phone" autocomplete="tel"></div>
      </div>
      <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="6" required placeholder="Product codes, sizes and quantities, or your question"></textarea></div>
      <button class="btn btn-red" type="submit">Send message</button>
    </form>
  </div>
</section>
</main>
'''
write(page, head(page, "Contact | Iras Australia, Bayswater North VIC", "Contact Iras Australia: phone 03 9720 7894, email iras@irasaustralia.com.au, showroom at Factory 1 / 10 Nicole Close, Bayswater North. Open Monday to Friday.") + header(page) + body + footer())

# ---------------- thanks & 404 ----------------
for page, title, desc, h1, text in [
    ("thanks.html", "Thanks for your message | Iras Australia", "Thanks for contacting Iras Australia. We'll get back to you soon.", "Thanks, we've got your message", "We'll get back to you as soon as we can during opening hours. If it's urgent, please call us."),
    ("404.html", "Page not found | Iras Australia", "Sorry, that page couldn't be found on the Iras Australia website.", "Sorry, we couldn't find that page", "It may have moved when our website was updated. Try our product ranges below, or give us a call."),
]:
    body = f'''<main id="main">
<section class="page-hero page-hero-plain small-page">
  <div class="wrap narrow">
    <h1>{h1}</h1>
    <p class="lede">{text}</p>
    <div class="hero-actions">
      <a class="btn btn-red" href="tel:{PHONE_TEL}">{icon("phone")}Call {PHONE}</a>
      <a class="btn btn-line" href="products.html">Browse products {icon("arrow")}</a>
    </div>
  </div>
</section>
</main>
'''
    write(page, head(page, title, desc) + header("") + body + footer())

# sitemap, robots, redirects
pages = ["", "products.html"] + [r["slug"] + ".html" for r in RANGES] + ["ordering.html", "contact.html"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{DOMAIN}{p}</loc></url>\n" for p in pages) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
red = ["/index.php  /  301", "/contact_us.php  /contact.html  301", "/online_order.php  /ordering.html  301", "/images/Order%20Form.pdf  /files/iras-order-form.pdf  301"]
red += [f'/{r["old"]}  /{r["slug"]}.html  301' for r in RANGES if r["old"] != r["slug"] + ".html"]
write("_redirects", "\n".join(red) + "\n")
print("built")

#!/usr/bin/env python3
"""Builds leads/mcmahon-builders-traralgon-east/site/*.html from one place.
Run source/make.sh (builds, optimises images, self-hosts fonts)."""
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.mcmahonbuilders.com.au/"
NAME = "McMahon Builders"
PHONE, PHONE_T = "(03) 5174 6174", "tel:+61351746174"
MOBILE, MOBILE_T = "0408 011 097", "tel:+61408011097"
EMAIL = "enquiries@mcmahonbuilders.com.au"
ADDR1, ADDR2 = "23–31 Eastern Park, Eastern Road", "Traralgon VIC 3844"
MAPS = "https://www.google.com/maps/search/?api=1&query=McMahon+Builders+Eastern+Road+Traralgon+VIC+3844"
FACEBOOK = "https://www.facebook.com/McMahonBuildersPtyLtd"
YEAR = 2026
REGO = [("HIA member", "856 491"), ("Builder registration", "DB-U 21953"), ("Builder registration", "CB-L 33050")]


def ic(name):
    p = {
        "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
        "mobile": '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18.5h2"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
        "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
        "check": '<path d="m5 12 4.5 4.5L19 7"/>',
        "fb": '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v7h4v-7h3l1-4h-4V8z"/>',
        "bed": '<path d="M3 18V7M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="1.6"/>',
        "bath": '<path d="M4 12h16v3a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4zM6 12V6a2 2 0 0 1 4 0M7 19l-1 2M17 19l1 2"/>',
        "car": '<path d="M4 16v-4l2-5h12l2 5v4"/><path d="M4 12h16M4 16h16v2h-3v-2M7 16v2H4"/>',
        "area": '<path d="M4 4h16v16H4z"/><path d="M4 9h5V4M20 15h-5v5"/>',
        "block": '<path d="M3 7h18M3 17h18M6 4v6M18 4v6M6 14v6M18 14v6"/>',
    }[name]
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'


def roof(cls="roof"):
    """The red roof-line from their logo, redrawn."""
    return (f'<svg class="{cls}" viewBox="0 0 120 44" aria-hidden="true">'
            '<path d="M3 40 60 6l57 34"/><path d="M19 30.5V42"/></svg>')


def dim(label, cls=""):
    return f'<div class="dim {cls}" aria-hidden="true"><span>{label}</span></div>'


NAV = [("index.html", "Home"), ("new-homes.html", "New homes"), ("plans.html", "Plans"),
       ("extensions-renovations.html", "Extensions &amp; renovations"), ("gallery.html", "Gallery"),
       ("about.html", "About"), ("faq.html", "FAQ"), ("contact.html", "Contact")]


def head(page, title, desc, extra=""):
    url = DOMAIN + ("" if page == "index.html" else page)
    nav = "".join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else "") + f">{t}</a></li>" for h, t in NAV)
    return f"""<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}images/og-image.jpg">
<meta name="theme-color" content="#151515">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@500;600&amp;family=Libre+Franklin:wght@400;600&amp;display=swap">
<link rel="stylesheet" href="styles.css">{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap hdr">
    <a class="brand" href="index.html"><img src="images/mcmahon-builders-logo.png" alt="McMahon Builders — Design. Build. Live." width="480" height="185"></a>
    <nav class="nav" aria-label="Main">
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
      <ul id="site-nav">{nav}</ul>
    </nav>
    <a class="btn btn-red hdr-call" href="{PHONE_T}" aria-label="Call {PHONE}">{ic('phone')}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
"""


def foot(page):
    links = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    rego = "".join(f"<li>{a} <b>{b}</b></li>" for a, b in REGO)
    return f"""</main>
<footer class="site-footer">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="images/mcmahon-builders-logo.png" alt="McMahon Builders" width="480" height="185" loading="lazy">
      <p>Custom new homes, extensions and renovations. Based in Traralgon, building across Gippsland and the Latrobe Valley since 2004.</p>
      <ul class="rego">{rego}</ul>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list">
        <li>{ic('phone')}<a href="{PHONE_T}">{PHONE}</a></li>
        <li>{ic('mobile')}<a href="{MOBILE_T}">{MOBILE}</a></li>
        <li>{ic('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ic('pin')}<span>{ADDR1}<br>{ADDR2}</span></li>
        <li>{ic('fb')}<a href="{FACEBOOK}" rel="noopener">McMahon Builders on Facebook</a></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-links">{links}</ul>
    </div>
  </div>
  <div class="wrap foot-base"><p>© {YEAR} McMahon Builders. Qualified, registered &amp; insured.</p></div>
</footer>
<div class="callbar"><a href="{PHONE_T}">{ic('phone')}Call</a><a href="contact.html#quote">{ic('doc')}Free quote</a></div>
<script src="script.js" defer></script>
</body>
</html>
"""


def page_head(kicker, h1, lead, img=None, alt=""):
    pic = ""
    if img:
        pic = f'<figure class="ph-pano"><img src="images/{img}" alt="{alt}" width="2000" height="559"></figure>'
    return f"""<section class="page-head">
  <div class="wrap">
    {roof('roof roof-sm')}
    <p class="kicker">{kicker}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
  {pic}
</section>
"""


def cta(title="Bring in your plans — or pick one of ours", text="Free, fixed-price quotes with every item detailed and no hidden costs. Talk to the builder directly."):
    return f"""<section class="cta">
  <div class="wrap cta-in">
    <div>
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="cta-btns">
      <a class="btn btn-red" href="{PHONE_T}">{ic('phone')}Call {PHONE}</a>
      <a class="btn btn-line-light" href="contact.html#quote">Ask for a free quote {ic('arrow')}</a>
    </div>
  </div>
</section>
"""


def grid(items, cls="photo-grid"):
    out = []
    for f, cap in items:
        out.append(f'<figure><img src="images/work/{f}.jpg" alt="{cap}"><figcaption>{cap}</figcaption></figure>')
    return f'<div class="{cls}">' + "".join(out) + "</div>"


# ---------- photo sets ----------
NEW = [("skillion-home-front", "Skillion-roof home with feature cladding"), ("brick-home-entry", "Brick home with tiled feature pier"),
       ("townhouses-front-gardens", "Townhouses with landscaped front gardens"), ("alfresco-deck", "Covered alfresco and timber deck"),
       ("open-plan-dining", "Open-plan kitchen, dining and living"), ("kitchen-island-white", "Kitchen with stone-look island bench"),
       ("home-at-night", "Facade lighting at dusk"), ("family-home-front", "Family home with double garage"),
       ("ensuite-bath", "Bathroom with walk-in shower and bath"), ("skillion-home-entry", "Entry under a raked skillion roof"),
       ("kitchen-black-benchtop", "Kitchen with black benchtop and pendants"), ("verandah-home", "Brick home with a gabled verandah")]
EXT = [("weatherboard-extension", "Weatherboard home extended at the rear"), ("two-storey-extension", "Second-storey extension"),
       ("extension-kitchen-timber", "Timber kitchen in an extension"), ("extension-dining", "Light-filled dining room"),
       ("games-room-pool-table", "Games room extension"), ("home-bar", "Built-in home bar"),
       ("extension-bathroom", "New bathroom with spa bath"), ("freestanding-bath", "Freestanding bath")]
RENO = [("renovated-kitchen", "Renovated kitchen"), ("renovated-kitchen-white", "Renovated white kitchen"),
        ("renovated-open-plan", "Opened-up living and kitchen"), ("renovated-living-timber", "New timber floors and living area"),
        ("deck-outdoor-room", "Covered deck and outdoor room"), ("outdoor-kitchen-pizza-oven", "Outdoor kitchen with pizza oven")]
MORE_NEW = [("skillion-home-street", "Skillion-roof home from the street"), ("skillion-home-cladding", "Mixed brick and cladding facade"),
            ("townhouse-front-fence", "Townhouse with timber screen fence"), ("townhouses-street", "Townhouse development"),
            ("townhouses-row", "Row of new townhouses"), ("brick-home-street", "Single-storey brick home"),
            ("living-room", "Living room"), ("feature-window-home", "Home with a feature window"),
            ("open-plan-timber-floors", "Open-plan living with timber floors"), ("family-home-entry", "Entry and garden"),
            ("kitchen-island-pendants", "Island kitchen with pendant lights"), ("kitchen-sink-mosaic", "Kitchen with mosaic splashback")]
MORE_EXT = [("weatherboard-extension-garden", "Extended weatherboard home and garden"), ("games-room-bar", "Games room with bar"),
            ("extension-kitchen-pendants", "Kitchen in a new extension"), ("vanity-mirror", "Vanity with wide mirror"),
            ("renovated-kitchen-living", "Kitchen opened to the living area"), ("outdoor-room-timber", "Timber-lined outdoor room")]

# ---------- plans (figures from their brochure plans) ----------
PLANS = [  # slug, name, living, garage, porch, alfresco, total, squares, beds, baths, cars, width, length
    ("breeze-20", "Breeze 20", 129.12, 39.44, 4.65, 17.72, 190.93, 20.53, 3, 2, 2, 14.36, 23.93),
    ("riva-21", "Riva 21", 135.17, 39.97, 3.29, 16.85, 195.28, 21.00, 3, 2, 2, 14.96, 21.10),
    ("alure-22", "Alure 22", 151.16, 39.79, 6.38, 12.40, 209.73, 22.55, 4, 2, 2, 14.13, 26.03),
    ("vista-22", "Vista 22", 135.75, 42.40, 4.22, 22.24, 204.61, 22.00, 3, 2, 2, 15.98, 23.43),
    ("tierra-25", "Tierra 25", 168.37, 39.96, 7.77, 21.86, 237.96, 25.59, 3, 2, 2, 16.00, 25.17),
    ("vibe-25", "Vibe 25", 166.92, None, 5.65, 20.94, 233.20, 25.08, 3, 2, 2, 17.41, 22.72),
    ("cruz-26", "Cruz 26", 174.29, 40.70, 3.59, 20.15, 238.73, 25.67, 3, 2, 2, 17.22, 26.30),
    ("maddison-26", "Maddison 26", 175.77, 39.81, None, 20.08, 240.09, 25.82, 3, 2, 2, 14.54, 25.21),
    ("alexa-28", "Alexa 28", 186.90, 39.79, 8.10, 25.08, 259.87, 27.94, 4, 2, 2, 14.11, 26.83),
    ("tierra-28", "Tierra 28", 181.94, 37.96, 7.77, 32.42, 260.09, 27.97, 4, 2, 2, 16.00, 26.02),
    ("phoenix-29", "Phoenix 29", 203.55, 44.61, 4.78, 17.20, 270.14, 29.05, 3, 2, 2, 17.35, 27.56),
    ("pinehaven-30", "Pine Haven 30", 176.89, 42.27, 35.81, 21.74, 276.71, 29.75, 3, 2, 2, 27.39, 16.64),
]
NO_3D = {"tierra-28"}


def plan_card(p, eager=False):
    slug, name, liv, gar, por, alf, tot, sq, bd, ba, ca, w, l = p
    if slug in NO_3D:
        pic = f'<img class="fp-only" src="images/plans/{slug}-floor-plan.jpg" alt="{name} floor plan" width="665" height="900">'
    else:
        pic = f'<img src="images/plans/{slug}-elevation.jpg" alt="{name} — 3D colour front elevation" width="1200" height="675">'
    spaced = " ".join(name.upper()).replace("   ", "&nbsp;&nbsp; ")
    return f"""<article class="plan" id="{slug}">
  <div class="plan-pic">{pic}</div>
  <div class="plan-block">
    <h3 class="plan-name" aria-label="{name}">{spaced}</h3>
    <ul class="plan-ico">
      <li>{ic('bed')}<b>{bd}</b> bed</li><li>{ic('bath')}<b>{ba}</b> bath</li><li>{ic('car')}<b>{ca}</b> car</li>
    </ul>
    <dl class="plan-spec">
      <div><dt>Living</dt><dd>{liv:.2f} m²</dd></div>
      <div><dt>Total</dt><dd>{tot:.2f} m² <small>{sq:.2f} squares</small></dd></div>
    </dl>
    {dim(f'min. block {w:.2f} × {l:.2f} m', 'dim-light')}
    <p class="plan-links"><a href="downloads/{slug}-floor-plan.pdf">{ic('doc')}Brochure plan <span class="vh">for {name}</span> (PDF)</a>
    <a href="images/plans/{slug}-floor-plan.jpg">Floor plan image <span class="vh">for {name}</span></a></p>
  </div>
</article>"""


def write(name, html):
    (SITE / name).write_text(html, encoding="utf-8")


# =================== HOME ===================
jsonld = {
    "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": NAME,
    "url": DOMAIN, "logo": DOMAIN + "images/mcmahon-builders-logo.png", "image": DOMAIN + "images/og-image.jpg",
    "telephone": "+61 3 5174 6174", "email": EMAIL, "slogan": "Design. Build. Live.", "foundingDate": "2004",
    "address": {"@type": "PostalAddress", "streetAddress": "23-31 Eastern Park, Eastern Road", "addressLocality": "Traralgon",
                "addressRegion": "VIC", "postalCode": "3844", "addressCountry": "AU"},
    "areaServed": ["Traralgon", "Latrobe Valley", "Gippsland"],
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                   "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                                   "opens": "08:00", "closes": "17:00"}],
    "sameAs": [FACEBOOK],
}
home = head("index.html", "McMahon Builders | New homes, extensions & renovations, Traralgon",
            "Traralgon builder since 2004: custom new homes, house & land, extensions and renovations across Gippsland and the Latrobe Valley. Fixed quotes. Deal direct with your builder.",
            f'\n<script type="application/ld+json">{json.dumps(jsonld)}</script>')
home += f"""<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="kicker kicker-red">Design. Build. Live.</p>
      <h1>New homes, extensions &amp; renovations — <em>deal direct with your builder.</em></h1>
      <p class="lead">Based in Traralgon since 2004 and building right across Gippsland and the Latrobe Valley. Fixed quotes, plans and permits arranged, and face-to-face contact from the first sketch to handover.</p>
      <div class="hero-btns">
        <a class="btn btn-red btn-lg" href="{PHONE_T}">{ic('phone')}Call {PHONE}</a>
        <a class="btn btn-line-light btn-lg" href="contact.html#quote">Ask for a free quote {ic('arrow')}</a>
      </div>
    </div>
    <aside class="hero-tb" aria-label="Talk to the builder">
      <div class="htb-row htb-2"><div><span>Project</span>Your new home, extension or renovation</div><div><span>Area</span>Gippsland &amp; Latrobe Valley</div></div>
      <div class="htb-row"><div><span>Builder</span>McMahon Builders, Traralgon — est. 2004</div></div>
      <div class="htb-row htb-2"><div><span>Office</span><a href="{PHONE_T}">{PHONE}</a></div><div><span>Mobile</span><a href="{MOBILE_T}">{MOBILE}</a></div></div>
      <div class="htb-row htb-2"><div><span>Quote</span>Free &amp; fixed</div><div><span>Sheet</span>Design · Build · Live</div></div>
    </aside>
  </div>
  <figure class="hero-pano">
    {roof('roof roof-hero')}
    <img src="images/townhouses-skillion-panorama.jpg" alt="Pair of new skillion-roof townhouses built by McMahon Builders, with the McMahon site sign out front" width="2000" height="559">
  </figure>
</section>

<section class="facts" aria-label="Quick facts">
  <div class="wrap facts-in">
    <div class="fact"><span class="fact-k">Established</span><span class="fact-v">2004</span><span class="fact-s">Based in Traralgon</span></div>
    <div class="fact"><span class="fact-k">Quotes</span><span class="fact-v">Fixed</span><span class="fact-s">Every item detailed, no hidden costs</span></div>
    <div class="fact"><span class="fact-k">Build time</span><span class="fact-v">&lt; 6 months</span><span class="fact-s">For most new homes, depending on size</span></div>
    <div class="fact"><span class="fact-k">Registered</span><span class="fact-v">DB-U 21953</span><span class="fact-s">HIA 856 491 · CB-L 33050 · insured</span></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">How we work</p>
      <h2>The complete design-and-construct package</h2>
      <p>From the initial design, building permits and interior design to landscaping, fit-out and completion — with 100% commitment to you, the customer.</p>
    </div>
    <ol class="dbl">
      <li>
        <span class="dbl-n">01</span>
        <h3>Design</h3>
        <p>Start with a blank canvas or one of our plans. We handle drafting and plans, offer a full colour consultation and love making changes so the design suits your family.</p>
        {dim('your plans or ours')}
      </li>
      <li>
        <span class="dbl-n">02</span>
        <h3>Build</h3>
        <p>Council and building permits arranged for you, a fixed quote, quality materials and local trades. You deal with the builder throughout, with site meetings and regular progress updates.</p>
        {dim('fixed quote · no hidden costs')}
      </li>
      <li>
        <span class="dbl-n">03</span>
        <h3>Live</h3>
        <p>Attention to detail, quality workmanship and finishes that often exceed our clients' expectations — and a building journey that's informative, smooth and enjoyable.</p>
        {dim('handover')}
      </li>
    </ol>
  </div>
</section>

<section class="sec sec-paper">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">What we build</p>
      <h2>Whatever stage your family is at</h2>
    </div>
    <div class="feature">
      <figure class="feature-pic"><img src="images/work/skillion-home-front.jpg" alt="New skillion-roof home with dark brick and feature cladding" width="640" height="480"></figure>
      <div class="feature-txt">
        <h3>New homes</h3>
        <p>Custom homes built to your plans or ours, plus house &amp; land packages for first-home buyers, astute investors and growing families. Bring in your own plans for a free quote, or start from our continually developing range.</p>
        <p class="links"><a class="tlink" href="new-homes.html">New homes {ic('arrow')}</a><a class="tlink" href="plans.html">See our 12 plans {ic('arrow')}</a></p>
      </div>
    </div>
    <div class="feature feature-rev">
      <figure class="feature-pic"><img src="images/work/weatherboard-extension.jpg" alt="Weatherboard home in Gippsland with a sympathetic extension" width="640" height="427"></figure>
      <div class="feature-txt">
        <h3>Extensions</h3>
        <p>Love your current home and your location, but outgrown it? With over 10 years' experience extending homes across Gippsland, we have the design solution to turn your current home into your dream family home.</p>
        <p class="links"><a class="tlink" href="extensions-renovations.html">Extensions &amp; renovations {ic('arrow')}</a></p>
      </div>
    </div>
    <div class="feature">
      <figure class="feature-pic"><img src="images/work/renovated-kitchen.jpg" alt="Renovated kitchen with stone benchtops and a gas cooktop" width="640" height="427"></figure>
      <div class="feature-txt">
        <h3>Renovations</h3>
        <p>Meticulously renovating or restoring your existing home — kitchens, bathrooms, living areas and outdoor rooms. In most cases you can keep living at home while we work.</p>
        <p class="links"><a class="tlink" href="extensions-renovations.html#renovations">Renovations {ic('arrow')}</a></p>
      </div>
    </div>
    <ul class="also"><li>Units</li><li>Townhouses</li><li>House &amp; land packages</li><li>Design &amp; drafting</li><li>Council &amp; building permits</li><li>Colour consultation</li></ul>
  </div>
</section>

<section class="sec sec-dark">
  <div class="wrap">
    <div class="sec-head sec-head-split">
      <div>
        <p class="kicker kicker-red">Our plans</p>
        <h2>Twelve designs, ready to make your own</h2>
      </div>
      <p>Modern, stylish, functional — from the 3-bedroom Breeze 20 to the 4-bedroom Alexa 28. Every plan has a brochure, standard inclusions and a 3D colour elevation.</p>
    </div>
    <div class="plan-strip">
      <a href="plans.html#vista-22"><img src="images/plans/vista-22-elevation.jpg" alt="Vista 22 — 3D colour front elevation" width="1200" height="675"><span>V I S T A&nbsp; 2 2</span></a>
      <a href="plans.html#breeze-20"><img src="images/plans/breeze-20-elevation.jpg" alt="Breeze 20 — 3D colour front elevation" width="1200" height="675"><span>B R E E Z E&nbsp; 2 0</span></a>
      <a href="plans.html#tierra-25"><img src="images/plans/tierra-25-elevation.jpg" alt="Tierra 25 — 3D colour front elevation" width="1200" height="675"><span>T I E R R A&nbsp; 2 5</span></a>
    </div>
    <p class="center"><a class="btn btn-line-light" href="plans.html">Browse all plans {ic('arrow')}</a></p>
  </div>
</section>

<section class="sec">
  <div class="wrap direct">
    <div class="direct-txt">
      <p class="kicker">Why McMahon</p>
      <h2>You deal with “the builder” — not a sales team</h2>
      <p>When you choose to build with McMahon Builders you deal directly with the builder. We stand by our policy of face-to-face contact with our clients throughout the construction process. After all is said and done, client satisfaction remains our number-one focus.</p>
      <p>Many of our customers come back to us for their next home.</p>
      <ul class="ticks">
        <li>{ic('check')}Local — based in Traralgon</li><li>{ic('check')}Personalised service</li>
        <li>{ic('check')}Fixed quotes</li><li>{ic('check')}Flexible inclusions</li>
        <li>{ic('check')}Local trades, quality materials</li><li>{ic('check')}Qualified, registered &amp; insured</li>
      </ul>
      <p><a class="tlink" href="about.html">About McMahon Builders {ic('arrow')}</a></p>
    </div>
    <div class="direct-pics">
      <img src="images/work/alfresco-deck.jpg" alt="Covered alfresco with outdoor dining on a timber deck" width="640" height="427">
      <img src="images/work/open-plan-dining.jpg" alt="Open-plan dining and kitchen with pendant light" width="640" height="427">
    </div>
  </div>
</section>

<section class="sec sec-paper">
  <div class="wrap">
    <div class="sec-head sec-head-split">
      <div><p class="kicker">Recent work</p><h2>Homes we've built and transformed</h2></div>
      <p><a class="tlink" href="gallery.html">See the full gallery {ic('arrow')}</a></p>
    </div>
    <div class="mosaic">
      <img src="images/work/home-at-night.jpg" alt="New home facade lit at dusk" width="640" height="480">
      <img src="images/work/kitchen-island-white.jpg" alt="White kitchen with island bench" width="640" height="427">
      <img src="images/work/two-storey-extension.jpg" alt="Second-storey extension on a corner block" width="640" height="480">
      <img src="images/work/townhouses-front-gardens.jpg" alt="New townhouses with front gardens" width="640" height="480">
      <img src="images/work/outdoor-kitchen-pizza-oven.jpg" alt="Outdoor kitchen with barbecue and pizza oven" width="640" height="480">
    </div>
  </div>
</section>
""" + cta() + foot("index.html")
write("index.html", home)

# =================== NEW HOMES ===================
pg = head("new-homes.html", "New homes & house and land, Traralgon | McMahon Builders",
          "Custom new homes in Traralgon, Gippsland and the Latrobe Valley, built to your plans or ours. Fixed quotes, design, permits and colour consultation included.")
pg += page_head("New homes", "A new home designed around your family",
                "Whether you're starting with a blank canvas or one of our plans, McMahon Builders design and build quality homes with a personalised service — and a fixed quote.",
                "alfresco-panorama.jpg", "Covered alfresco dining area opening to the kitchen and dining room of a new home")
pg += f"""<section class="sec">
  <div class="wrap split">
    <div class="prose">
      <h2>Your plans or ours</h2>
      <p>Bring in your own plans for a free quote, or choose one of our continually developing range of plans and make it yours. We love designing homes and encourage you to make the changes that suit you and your family.</p>
      <p>Our standard inclusions list is extensive, detailed and flexible: choose from our standard range or select items you prefer from outside it.</p>
      <p>Found a block you love? We'll meet you on site to talk through finished floor heights, orientation, energy efficiency and landscaping.</p>
      <p class="links"><a class="btn btn-dark" href="plans.html">Browse our plans {ic('arrow')}</a> <a class="tlink" href="downloads/standard-inclusions.pdf">{ic('doc')}Standard inclusions (PDF)</a></p>
    </div>
    <aside class="title-block" aria-label="Included with every new home">
      <p class="tb-h">Included with every new home</p>
      <ul>
        <li><span>01</span>Fixed quote — every item detailed, no hidden costs</li>
        <li><span>02</span>Custom design — built to your plans or ours</li>
        <li><span>03</span>Design service — drafting and plans</li>
        <li><span>04</span>Permits — council and building</li>
        <li><span>05</span>Full colour consultation</li>
      </ul>
      {dim('design · build · live', 'dim-light')}
    </aside>
  </div>
</section>

<section class="sec sec-paper">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">Fixed quotes</p><h2>A quote you can build on</h2></div>
    <div class="cols3">
      <div><h3>Free and fixed</h3><p>Our quotes are free and fixed-price: in most cases every item is quoted, not just a “general allowance”, so you don't get extra costs during the build.</p></div>
      <div><h3>Change your mind</h3><p>You can still change selections during the building period with minimal fuss.</p></div>
      <div><h3>Under six months</h3><p>Depending on the size of your new home, we can complete it in under six months.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">House &amp; land</p><h2>Packages for first-home buyers, investors and growing families</h2>
    <p>We put together house &amp; land packages in Traralgon from time to time. <a href="plans.html#house-land">See past packages</a> or call us to ask what's available now.</p></div>
    {grid(NEW)}
    <p class="center"><a class="tlink" href="gallery.html">More photos in the gallery {ic('arrow')}</a></p>
  </div>
</section>
""" + cta() + foot("new-homes.html")
write("new-homes.html", pg)

# =================== PLANS ===================
cards = "\n".join(plan_card(p) for p in PLANS)
hl = [("Lot 7 View Hill Drive, Traralgon", "Breeze 20", "breeze-20", True),
      ("Lot 21 Galloway Street, Traralgon", "Tierra 25", "tierra-25", True),
      ("Lot 347 Wilkerson Way, Traralgon", "Vista 22", "vista-22", False),
      ("Lot 17 Galloway Street, Traralgon", None, None, True),
      ("9 Allard Street, Traralgon", "Breeze 20", "breeze-20", True)]
rows = "".join(
    f'<tr><td>{a}</td><td>' + (f'<a href="#{s}">{p}</a>' if p else "—") + '</td><td>'
    + ('<span class="chip chip-sold">Sold</span>' if sold else '<span class="chip">Ask us</span>') + "</td></tr>"
    for a, p, s, sold in hl)
pg = head("plans.html", "Home plans & house and land packages | McMahon Builders",
          "Twelve McMahon Builders home designs from Breeze 20 to Pine Haven 30: floor areas, bedrooms, minimum block sizes, brochure plans and standard inclusions.")
pg += page_head("Plans", "Modern. Stylish. Functional.",
                "Twelve home designs with brochure plans, standard inclusions and 3D colour elevations. Every plan can be changed to suit you — or bring in your own.")
pg += f"""<section class="sec sec-tight">
  <div class="wrap">
    <div class="plan-tools">
      <p>Sizes below are from each brochure plan. “sq” = squares (1 sq ≈ 9.29 m²).</p>
      <a class="btn btn-dark" href="downloads/standard-inclusions.pdf">{ic('doc')}Standard inclusions (PDF)</a>
    </div>
    <h2 class="vh">Our home plans</h2>
    <div class="plans">
{cards}
    </div>
  </div>
</section>

<section class="sec sec-paper" id="house-land">
  <div class="wrap narrow">
    <div class="sec-head"><p class="kicker">House &amp; land</p><h2>House &amp; land packages</h2>
    <p>Packages we've offered in Traralgon. New packages come up from time to time — call {PHONE} to ask what's available now.</p></div>
    <div class="table-wrap"><table class="hl">
      <caption class="vh">House and land packages</caption>
      <thead><tr><th scope="col">Lot</th><th scope="col">Plan</th><th scope="col">Status</th></tr></thead>
      <tbody>{rows}</tbody>
    </table></div>
  </div>
</section>
""" + cta("Like one of our plans?", "We'll tailor it to your block and your family, and give you a free fixed quote.") + foot("plans.html")
write("plans.html", pg)

# =================== EXTENSIONS & RENOVATIONS ===================
pg = head("extensions-renovations.html", "Home extensions & renovations, Gippsland | McMahon Builders",
          "Extend or renovate the home you love. Over 10 years extending and renovating homes across Gippsland: plans, permits, engineering and insurance arranged.")
pg += page_head("Extensions &amp; renovations", "Love your home? Love your location? Make it fit your family.",
                "Have you and your family outgrown your current home? Why not extend and renovate? With over 10 years' experience extending and renovating homes throughout Gippsland, McMahon Builders has the design solution to transform it into your dream family home.",
                "weatherboard-home-panorama.jpg", "Renovated weatherboard home with a second-storey addition and cottage garden")
pg += f"""<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">How it works</p><h2>We look after the whole project</h2></div>
    <ol class="steps">
      <li><span class="step-n">1</span><div><h3>Site visit</h3><p>We visit to complete inspections and hazard checks and talk through your ideas. Every project is different — this tells us whether you'll need to move out at any stage. In most cases you won't.</p></div></li>
      <li><span class="step-n">2</span><div><h3>Plans, permits &amp; insurance</h3><p>We arrange plans, permits, engineering and insurance, working with your draftsman or ours and suggesting ways to save money or improve the result. We deal with council on planning permits for you.</p></div></li>
      <li><span class="step-n">3</span><div><h3>Building</h3><p>Tiles, carpets, colours, doors, door furniture and joinery can still be changed during construction with minimal delay (as long as it isn't a major structural change).</p></div></li>
      <li><span class="step-n">4</span><div><h3>Always in touch</h3><p>Site meetings and regular progress updates throughout — and we're usually only a phone call away.</p></div></li>
    </ol>
  </div>
</section>

<section class="sec sec-paper" id="extensions">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">Extensions</p><h2>More room, same address</h2></div>
    {grid(EXT)}
  </div>
</section>

<section class="sec" id="renovations">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">Renovations</p><h2>Kitchens, living areas and outdoor rooms</h2>
    <p>Meticulously renovating or restoring your existing home, with the same personalised service as our new homes.</p></div>
    {grid(RENO)}
    <p class="center"><a class="tlink" href="faq.html#ext-faq">Extension &amp; renovation FAQs {ic('arrow')}</a></p>
  </div>
</section>
""" + cta("Thinking of extending?", "Call to arrange a site visit, or send us a few details and we'll get back to you.") + foot("extensions-renovations.html")
write("extensions-renovations.html", pg)

# =================== GALLERY ===================
pg = head("gallery.html", "Gallery of our work | McMahon Builders, Traralgon",
          "Photos of new homes, townhouses, extensions, renovations and outdoor rooms built by McMahon Builders in Traralgon and Gippsland.")
pg += page_head("Gallery", "Our work",
                "A selection of new homes, townhouses, extensions and renovations we've built across Gippsland and the Latrobe Valley.",
                "weatherboard-street-panorama.jpg", "Weatherboard home behind a white picket fence on a Gippsland street corner")
pg += f"""<nav class="subnav" aria-label="Gallery sections"><div class="wrap"><a href="#g-new">New homes</a><a href="#g-ext">Extensions</a><a href="#g-reno">Renovations</a></div></nav>
<section class="sec" id="g-new"><div class="wrap"><h2 class="g-h">New homes &amp; townhouses</h2>{grid(NEW + MORE_NEW, 'photo-grid g4')}</div></section>
<section class="sec sec-paper" id="g-ext"><div class="wrap"><h2 class="g-h">Extensions</h2>{grid(EXT + MORE_EXT[:4], 'photo-grid g4')}</div></section>
<section class="sec" id="g-reno"><div class="wrap"><h2 class="g-h">Renovations &amp; outdoor living</h2>{grid(RENO + MORE_EXT[4:], 'photo-grid g4')}</div></section>
""" + cta() + foot("gallery.html")
write("gallery.html", pg)

# =================== ABOUT ===================
vals = ["Local — based in Traralgon", "Personalised service", "Deal direct with “your builder”", "Quality", "Committed",
        "Focused", "Flexible", "Fixed quotes", "Qualified, registered &amp; insured"]
pg = head("about.html", "About McMahon Builders | Traralgon builder since 2004",
          "McMahon Builders was established in Traralgon in 2004. Deal directly with the builder, with face-to-face contact throughout your build.")
pg += page_head("About", "Building in Traralgon since 2004",
                "Since 2004 McMahon Builders have continually built and delivered quality projects for our clients across Gippsland and the Latrobe Valley.",
                "kitchen-panorama.jpg", "Timber kitchen with a large bench and garden views")
pg += f"""<section class="sec">
  <div class="wrap split">
    <div class="prose">
      <h2>You deal directly with “the builder”</h2>
      <p>When you choose to build with McMahon Builders you are dealing directly with the builder — you're not passed off to another member of a sales team. We stand by our policy of face-to-face contact with our clients throughout the construction process. After all is said and done, client satisfaction remains our number-one focus.</p>
      <p>We pride ourselves on delivering a personalised building experience: sourcing quality materials and using local trades so your building journey is informative, smooth, enjoyable and satisfying. We offer a level of attention to detail and commitment that often exceeds our clients' expectations.</p>
      <p>Many of our customers come back to McMahon Builders for their next project. Whether you're building your new family home or extending and renovating your existing one, our service to you stays the same.</p>
    </div>
    <aside class="title-block" aria-label="Registration">
      <p class="tb-h">Qualified, registered &amp; insured</p>
      <ul class="tb-rego">{''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a, b in REGO)}</ul>
      <p class="tb-note">Home owner warranty insurance, public liability and contractors all-risk insurance in place.</p>
      {dim('est. 2004 · Traralgon', 'dim-light')}
    </aside>
  </div>
</section>
<section class="sec sec-dark">
  <div class="wrap">
    <div class="sec-head"><p class="kicker kicker-red">What we stand for</p><h2>Nine things you can expect</h2></div>
    <ul class="values">{''.join(f'<li><span>{i:02d}</span>{v}</li>' for i, v in enumerate(vals, 1))}</ul>
  </div>
</section>
<section class="sec">
  <div class="wrap split split-pics">
    <div class="prose">
      <h2>Where we build</h2>
      <p>We're based in Traralgon and build right across Gippsland and the Latrobe Valley — new homes, units, townhouses, extensions and renovations.</p>
      <p><a class="tlink" href="{MAPS}" rel="noopener">{ic('pin')}Get directions to our office</a></p>
    </div>
    <div class="direct-pics">
      <img src="images/work/deck-outdoor-room.jpg" alt="Covered timber deck with glass balustrade" width="640" height="480">
      <img src="images/work/brick-home-entry.jpg" alt="Brick home entry with tiled pier and house number 6" width="640" height="427">
    </div>
  </div>
</section>
""" + cta() + foot("about.html")
write("about.html", pg)

# =================== FAQ ===================
NEW_FAQ = [
    ("We really like one of your designs but have our own ideas. Can we change it?", "Yes. We love designing homes and encourage you to make the changes that suit you and your family's new home."),
    ("Are your standard inclusions flexible?", "Yes. Our standard inclusions list is extensive, detailed and flexible. You can choose from our standard range, or select items you prefer from outside it."),
    ("We've found a block we love. Can we meet you on site to discuss our ideas?", "Yes. We can meet you there and discuss finished floor heights, orientation, energy efficiency, landscaping and more."),
    ("You're based in Traralgon. Do you build in other areas?", "Yes. We build right across Gippsland and the Latrobe Valley."),
    ("Do you offer fixed quotes?", "Yes. Our quotes are fixed, with the cost of items detailed and clearly outlined and no hidden costs. You can still change selections during the building period with minimal fuss."),
    ("What is your average build time?", "Depending on the size of your new home, we can complete it in under six months."),
    ("We have our own plans. Can you quote to build our new home?", "Yes — bring them in. Our quotes are free and fixed-price, meaning that in most cases every item is quoted rather than a “general allowance”, which avoids extra costs during the build."),
]
EXT_FAQ = [
    ("Do you have insurance covering our existing home during construction?", "It's always best to check with your current home insurer, as cover differs from insurer to insurer. McMahon Builders has several policies in place, giving significant cover: home owner warranty insurance, public liability and contractors all-risk insurance."),
    ("Can we live in our home during construction?", "In most cases, yes. Every extension and renovation is different, so we'll visit the site to complete inspections and hazard checks and discuss your requirements. That tells us whether you and your family will need to move out at any stage."),
    ("Can you arrange our plans, permits and insurance?", "Yes. We arrange all required plans, permits, engineering and insurance. We work closely with the draftsman of your choice or ours, offering suggestions to save you money or improve the finished result. We use local building surveyors and engineers (if required), prepare and submit the permit applications for you, and deal directly with council on planning permits (if required)."),
    ("Can we change our selections after work has started?", "Definitely — as long as it isn't a major structural change. Most selections are made before work starts, but tiles, carpets, colours, door furniture, doors and joinery can be re-selected during construction with minimal delay."),
    ("Can we meet with you at any stage?", "Yes. We're approachable and flexible, and usually only a phone call away. We'll meet on site to discuss anything during construction, and hold site meetings and give regular progress updates throughout."),
]
def faqs(items):
    return "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in NEW_FAQ + EXT_FAQ]}
pg = head("faq.html", "Frequently asked questions | McMahon Builders",
          "Answers about building a new home or extending and renovating with McMahon Builders: fixed quotes, build times, permits, insurance and changes.",
          f'\n<script type="application/ld+json">{json.dumps(faq_ld)}</script>')
pg += page_head("FAQ", "Questions we're often asked",
                "Straight answers about building a new home, or extending and renovating the one you have.")
pg += f"""<section class="sec sec-tight">
  <div class="wrap faq-wrap">
    <div id="new-faq"><h2 class="g-h">New homes</h2>{faqs(NEW_FAQ)}</div>
    <div id="ext-faq"><h2 class="g-h">Extensions &amp; renovations</h2>{faqs(EXT_FAQ)}</div>
  </div>
</section>
""" + cta("Another question?", "Call the builder directly — we're usually only a phone call away.") + foot("faq.html")
write("faq.html", pg)

# =================== CONTACT ===================
pg = head("contact.html", "Contact McMahon Builders | Traralgon (03) 5174 6174",
          "Call McMahon Builders on (03) 5174 6174, email enquiries@mcmahonbuilders.com.au or send an enquiry for a free fixed quote. Eastern Road, Traralgon.")
pg += page_head("Contact", "Let's talk about your build",
                "Questions or enquiries? Call or email us, or complete the form below and we'll get back to you as soon as possible.")
pg += f"""<section class="sec sec-tight">
  <div class="wrap contact">
    <aside class="title-block contact-block" aria-label="Contact details">
      <p class="tb-h">McMahon Builders</p>
      <ul class="c-list">
        <li>{ic('phone')}<div><span>Office</span><a href="{PHONE_T}">{PHONE}</a></div></li>
        <li>{ic('mobile')}<div><span>Mobile</span><a href="{MOBILE_T}">{MOBILE}</a></div></li>
        <li>{ic('mail')}<div><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{ic('pin')}<div><span>Address</span>{ADDR1}<br>{ADDR2}<br><a href="{MAPS}" rel="noopener">Get directions</a></div></li>
        <li>{ic('clock')}<div><span>Hours</span>Monday – Friday 8:00 am – 5:00 pm<br>Saturday &amp; Sunday closed</div></li>
      </ul>
      {dim('Traralgon · Gippsland', 'dim-light')}
    </aside>
    <div class="form-card" id="quote">
      <h2>Online enquiry</h2>
      <p>Ask for a free quote or a call back. Fields marked * are required.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="f2">
          <p class="field"><label for="f-name">Name *</label><input id="f-name" name="name" autocomplete="name" required></p>
          <p class="field"><label for="f-phone">Phone *</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></p>
        </div>
        <p class="field"><label for="f-email">Email *</label><input id="f-email" name="email" type="email" autocomplete="email" required></p>
        <div class="f2">
          <p class="field"><label for="f-type">Project</label><select id="f-type" name="project">
            <option>New home</option><option>House &amp; land package</option><option>Extension</option><option>Renovation</option><option>Unit / townhouse</option><option>Something else</option></select></p>
          <p class="field"><label for="f-plans">Plans</label><select id="f-plans" name="plans">
            <option>I have my own plans</option><option>I like one of your plans</option><option>Not sure yet</option></select></p>
        </div>
        <p class="field"><label for="f-msg">Enquiry</label><textarea id="f-msg" name="message" rows="5"></textarea></p>
        <p class="check"><input id="f-cb" type="checkbox" name="call-back" value="yes"><label for="f-cb">Please give me a call back</label></p>
        <button class="btn btn-red btn-lg" type="submit">Send enquiry {ic('arrow')}</button>
      </form>
    </div>
  </div>
</section>
""" + foot("contact.html")
write("contact.html", pg)

# =================== THANKS / 404 ===================
pg = head("thanks.html", "Thanks for your enquiry | McMahon Builders", "Thanks for contacting McMahon Builders. We'll get back to you as soon as possible.")
pg += f"""<section class="page-head page-short"><div class="wrap">{roof('roof roof-sm')}<p class="kicker">Message sent</p><h1>Thanks — we'll be in touch soon</h1>
<p class="lead">We've received your enquiry and will get back to you as soon as possible. If it's urgent, call {PHONE} or {MOBILE}.</p>
<p class="hero-btns"><a class="btn btn-red" href="{PHONE_T}">{ic('phone')}Call {PHONE}</a><a class="btn btn-line-light" href="plans.html">Browse our plans</a></p></div></section>
""" + foot("thanks.html")
write("thanks.html", pg)

pg = head("404.html", "Page not found | McMahon Builders", "Sorry, that page couldn't be found on the McMahon Builders website.")
pg += f"""<section class="page-head page-short"><div class="wrap">{roof('roof roof-sm')}<p class="kicker">Error 404</p><h1>That page isn't on the plans</h1>
<p class="lead">The page you're after may have moved. Try the home page, our plans, or give us a call on {PHONE}.</p>
<p class="hero-btns"><a class="btn btn-red" href="index.html">Go to the home page</a><a class="btn btn-line-light" href="plans.html">Browse our plans</a></p></div></section>
""" + foot("404.html")
write("404.html", pg)

# sitemap / robots
pages = ["", "new-homes.html", "plans.html", "extensions-renovations.html", "gallery.html", "about.html", "faq.html", "contact.html"]
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"  <url><loc>{DOMAIN}{p}</loc></url>\n" for p in pages) + "</urlset>\n")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
print("built")

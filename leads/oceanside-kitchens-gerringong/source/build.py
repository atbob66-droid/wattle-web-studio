#!/usr/bin/env python3
"""Build leads/oceanside-kitchens-gerringong/site/*.html from content below.
Run from repo root:  python3 leads/oceanside-kitchens-gerringong/source/build.py
then scripts/optimise_images.py and scripts/selfhost_fonts.py (both re-runnable)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parent / "site"
sys.path.insert(0, str(HERE))
from images import IMAGES  # noqa: E402

ALT = {n: a for _, _, n, a in IMAGES}
DOMAIN = "https://oceansidekitchens.com.au/"
NAME = "Oceanside Kitchens & Joinery"
PHONE, PHONE_T = "(02) 4234 4688", "+61242344688"
MOB, MOB_T = "0408 668 740", "+61408668740"
EMAIL = "oceansidekitchens@outlook.com.au"
ADDR = "13/15 Victoria Street, Gerringong NSW 2534"
MAPS = "https://www.google.com/maps/search/?api=1&query=13%2F15+Victoria+Street+Gerringong+NSW+2534"
OG_IMG = DOMAIN + "images/willow-vale-open-plan-kitchen.jpg"

# --- icons (one family: 24px stroke, round joins) ---------------------------
def ico(path, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{path}</svg>'

I_PHONE = ico('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>')
I_MAIL = ico('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>')
I_PIN = ico('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>')
I_CLOCK = ico('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')
I_MOB = ico('<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18.5h2"/>')
I_ARROW = ico('<path d="M5 12h14M13 6l6 6-6 6"/>')
I_CHECK = ico('<path d="m5 12.5 4.5 4.5L19 7.5"/>')
I_CAL = ico('<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>')
I_CUBE = ico('<path d="M12 3 4 7.5v9L12 21l8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>')
I_SAW = ico('<path d="M3 17h18M5 17V9h14v8"/><path d="M9 9V6h6v3M8 13h2M14 13h2"/>')
I_TEAM = ico('<circle cx="9" cy="8" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><circle cx="17" cy="9" r="2.3"/><path d="M15.5 14.2A4.5 4.5 0 0 1 21 18.5"/>')
I_TOOL = ico('<path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3l7.5-7.5"/><path d="M14.5 6.5 17 4l3 3-2.5 2.5"/>')
I_RECYCLE = ico('<path d="M7 19H4.5l3.8-6.6M17 19h2.5l-3.8-6.6M9 5.5 12 3l3 2.5"/><path d="M8.3 12.4 12 6l3.7 6.4M7 19h10"/>')
I_MENU = ico('<path d="M4 7h16M4 12h16M4 17h16"/>')

# the logo's swoosh, redrawn
WAVE = ('<svg class="wave" viewBox="0 0 120 24" aria-hidden="true" focusable="false">'
        '<path d="M2 20C18 20 26 4 42 4s22 16 38 16S104 6 118 3"/></svg>')

NAV = [("index.html", "Home"), ("projects.html", "Projects"), ("services.html", "Services"),
       ("about.html", "About"), ("contact.html", "Contact")]


def f(name):
    """images/<name>.jpg before the speed pass, the .webp after it (originals get removed)."""
    return f"{name}.jpg" if (SITE / "images" / f"{name}.jpg").exists() else f"{name}.webp"


def img(name, cls="", eager=False, w=None):
    c = f' class="{cls}"' if cls else ""
    lz = "" if eager else ' loading="lazy"'
    return f'<img src="images/{f(name)}" alt="{ALT[name]}"{c}{lz}>'


def head(file, title, desc, extra=""):
    url = DOMAIN + ("" if file == "index.html" else file)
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
<meta property="og:image" content="{OG_IMG}">
<meta property="og:locale" content="en_AU">
<meta name="theme-color" content="#0055A5">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@500;700&amp;family=Red+Hat+Text:wght@400;600&amp;display=swap">
<link rel="stylesheet" href="styles.css">
{extra}</head>
"""


def header(active):
    items = "".join(
        f'<li><a href="{f}"{" aria-current=\"page\"" if f == active else ""}>{t}</a></li>' for f, t in NAV)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><img src="images/oceanside-logo.png" alt="Oceanside Kitchens &amp; Joinery, home" width="198" height="60" class="logo" loading="eager"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{I_MENU}<span>Menu</span></button>
    <nav id="nav" class="nav" aria-label="Main"><ul>{items}</ul></nav>
    <a class="btn btn-blue head-cta" href="tel:{PHONE_T}">{I_PHONE}{PHONE}</a>
  </div>
</header>
<main id="main">
"""


def cta_band():
    return f"""
<section class="cta-band">
  <svg class="cta-waves" viewBox="0 0 600 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><path d="M0 150C100 150 150 40 250 40s150 110 250 110 100-60 100-60"/><path d="M0 175C100 175 150 65 250 65s150 110 250 110 100-60 100-60"/><path d="M0 125C100 125 150 15 250 15s150 110 250 110 100-60 100-60"/></svg>
  <div class="wrap cta-in">
    <div>
      <p class="eyebrow light">Concept &middot; Design &middot; Create</p>
      <h2>Start with a free design meeting.</h2>
      <p>Obligation-free, at your place or at our showroom in Gerringong (viewings by appointment). Bring your wishlist; we&rsquo;ll bring the 3D drawings.</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-white btn-lg" href="tel:{PHONE_T}">{I_PHONE}Call {PHONE}</a>
      <a class="btn btn-line btn-lg" href="contact.html#enquire">{I_MAIL}Send an enquiry</a>
      <p class="cta-small">Mobile <a href="tel:{MOB_T}">{MOB}</a></p>
    </div>
  </div>
</section>
"""


def footer():
    links = "".join(f'<li><a href="{f}">{t}</a></li>' for f, t in NAV)
    return f"""</main>
<footer class="site-foot">
  <div class="wrap foot-in">
    <div class="foot-brand">
      <img src="images/oceanside-logo.png" alt="Oceanside Kitchens &amp; Joinery" width="198" height="60" class="logo" loading="lazy">
      <p>New kitchens, kitchen renovations and custom joinery, designed in 3D and made to order in our own factory.</p>
    </div>
    <div>
      <h2 class="foot-h">Get in touch</h2>
      <ul class="foot-list">
        <li>{I_PHONE}<a href="tel:{PHONE_T}">{PHONE}</a></li>
        <li>{I_MOB}<a href="tel:{MOB_T}">{MOB}</a></li>
        <li>{I_MAIL}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{I_PIN}<a href="{MAPS}">{ADDR}</a></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Hours</h2>
      <ul class="foot-list">
        <li>{I_CLOCK}<span>Monday to Friday, 8:00am&ndash;4:00pm</span></li>
        <li>{I_CAL}<span>Showroom viewings by appointment</span></li>
      </ul>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-nav">{links}</ul>
    </div>
  </div>
  <div class="wrap foot-base"><p>&copy; 2026 {NAME.replace("&", "&amp;")}, Gerringong NSW</p></div>
</footer>
<div class="callbar"><a href="tel:{PHONE_T}">{I_PHONE}Call</a><a href="contact.html#enquire">{I_MAIL}Enquire</a></div>
<dialog class="lightbox" aria-label="Photo viewer"><figure><figcaption></figcaption></figure><button type="button" class="lb-close">Close</button></dialog>
<script src="script.js" defer></script>
</body>
</html>
"""


def page(file, title, desc, body, extra=""):
    (SITE / file).write_text(head(file, title, desc, extra) + header(file) + body + footer(), "utf-8")


def zoom(name, cls="", label=None):
    """A photo that opens bigger in the lightbox (falls back to the image file)."""
    cap = label or ALT[name]
    c = f' {cls}' if cls else ""
    return (f'<figure class="ph{c}"><a class="zoom" href="images/{f(name)}" data-cap="{cap}">'
            f'{img(name)}<span class="sr">View larger</span></a></figure>')


# =========================== HOME ===========================================
FEATURED = [
    ("bele-place-charcoal-kitchen", "Bele Place", "bele-place"),
    ("tingira-crescent-timber-island", "Tingira Crescent", "tingira-crescent"),
    ("millewa-avenue-kitchen", "Millewa Avenue", "millewa-avenue"),
    ("koraaga-road-kitchen", "Koraaga Road", "koraaga-road"),
    ("burra-street-kitchen-island", "Burra Street", "burra-street"),
]

feat = "".join(
    f'<li class="mos-{i}"><a href="projects.html#{a}">{img(n)}<span class="mos-cap">{t}{I_ARROW}</span></a></li>'
    for i, (n, t, a) in enumerate(FEATURED))

jsonld = {
    "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
    "name": NAME, "url": DOMAIN, "logo": DOMAIN + "images/oceanside-logo.png", "image": OG_IMG,
    "description": "Kitchen and joinery maker in Gerringong NSW: free 3D design service, custom kitchens and cabinets made to order in our own factory, kitchen renovations and installation.",
    "telephone": "+61 2 4234 4688", "email": EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": "13/15 Victoria Street", "addressLocality": "Gerringong",
                "addressRegion": "NSW", "postalCode": "2534", "addressCountry": "AU"},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                   "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                                   "opens": "08:00", "closes": "16:00"}],
    "slogan": "Concept - Design - Create",
}
LD = f'<script type="application/ld+json">{json.dumps(jsonld)}</script>\n'

home = f"""
<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow">{WAVE}Gerringong &middot; Kitchens &amp; joinery</p>
      <h1>Kitchens and joinery, designed in 3D and made in our own factory.</h1>
      <p class="lede">New kitchens and kitchen renovations from an obligation-free concept meeting, through 3D drawings you can see before anything is built, to modern, built-to-last cabinetry from trade-qualified cabinet-makers.</p>
      <div class="hero-actions">
        <a class="btn btn-blue btn-lg" href="tel:{PHONE_T}">{I_PHONE}Call {PHONE}</a>
        <a class="btn btn-ghost btn-lg" href="contact.html#enquire">Book a free design meeting</a>
      </div>
      <p class="hero-small">{I_CAL}Showroom viewings by appointment &middot; Victoria Street, Gerringong</p>
    </div>
    <figure class="hero-photo">
      <div class="dim" aria-hidden="true"><span>Willow Vale</span></div>
      <img src="images/{f('willow-vale-open-plan-kitchen')}" alt="{ALT['willow-vale-open-plan-kitchen']}" class="hero-img">
    </figure>
  </div>
</section>

<section class="facts" aria-label="Oceanside at a glance">
  <ul class="wrap facts-in">
    <li>{I_TEAM}<span><strong>Over 20 years</strong> in the detailed joinery industry</span></li>
    <li>{I_CUBE}<span><strong>Free design service</strong> with 3D drawings of your joinery</span></li>
    <li>{I_SAW}<span><strong>Made to order</strong> in our own factory</span></li>
    <li>{I_CHECK}<span><strong>Trade-qualified staff</strong> supervised throughout every job</span></li>
  </ul>
</section>

<section class="section process">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{WAVE}How we work</p>
      <h2>Concept. Design. Create.</h2>
      <p class="sec-lede">Three steps, one small team, and you see your kitchen before a single panel is cut.</p>
    </div>
    <ol class="steps">
      <li><span class="step-n">01</span><h3>Concept</h3><p>An obligation-free concept meeting at your site or at our modern showroom.</p></li>
      <li><span class="step-n">02</span><h3>Design</h3><p>3D design software gives a true image of your project, showing the cabinetry with walls, windows and doors in place, so you can picture the finished kitchen.</p></li>
      <li><span class="step-n">03</span><h3>Create</h3><p>Computerised machinery combined with trade-qualified cabinet-makers. The result: modern, built-to-last cabinetry.</p></li>
    </ol>
    <div class="plan-pair">
      <figure class="plan">{img('3d-drawing-u-shaped-kitchen')}<figcaption><span class="tag">Design</span>One of our 3D drawings</figcaption></figure>
      <figure class="plan done">{img('broughton-vale-gloss-kitchen')}<figcaption><span class="tag">Create</span>Finished kitchen, Broughton Vale</figcaption></figure>
    </div>
  </div>
</section>

<section class="section work">
  <div class="wrap">
    <div class="sec-head split">
      <div>
        <p class="eyebrow">{WAVE}Recent work</p>
        <h2>Kitchens we&rsquo;ve designed and built</h2>
      </div>
      <a class="text-link" href="projects.html">See all nine projects{I_ARROW}</a>
    </div>
    <ul class="mosaic">{feat}</ul>
  </div>
</section>

<section class="section ba">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow light">{WAVE}Before &amp; after</p>
      <h2>From green laminate to handle-less white</h2>
      <p class="sec-lede">One renovation from start to finish: we removed the old kitchen, stripped the room back and installed a new handle-less kitchen with a waterfall island.</p>
    </div>
    <ol class="ba-row">
      <li><figure>{img('handleless-before-1')}<figcaption><span class="tag">Before</span></figcaption></figure></li>
      <li><figure>{img('handleless-strip-out')}<figcaption><span class="tag">Strip-out</span></figcaption></figure></li>
      <li><figure>{img('handleless-after-1')}<figcaption><span class="tag tag-after">After</span></figcaption></figure></li>
    </ol>
    <a class="text-link light" href="projects.html#before-after">See every step of this renovation{I_ARROW}</a>
  </div>
</section>

<section class="section whole">
  <div class="wrap whole-in">
    <figure class="whole-photo">{img('millewa-avenue-timber-benchtop')}</figure>
    <div>
      <p class="eyebrow">{WAVE}The whole renovation</p>
      <h2>We take care of more than the cabinets</h2>
      <ul class="ticks">
        <li>{I_CHECK}Removal and disposal of your existing kitchen</li>
        <li>{I_RECYCLE}Recycling of old appliances, sinks and other suitable materials</li>
        <li>{I_TOOL}Carpentry: removing walls, fitting new doors and windows</li>
        <li>{I_TEAM}Punctual, reliable tradespeople for plumbing, electrical, gyprocking, tiling and painting</li>
        <li>{I_CLOCK}Projects personally overseen to finish within the agreed time frame</li>
      </ul>
      <a class="text-link" href="services.html">Everything we do{I_ARROW}</a>
    </div>
  </div>
</section>

<section class="section hardware">
  <div class="wrap hw-in">
    <div>
      <p class="eyebrow">{WAVE}Inside the cabinets</p>
      <h2>The latest hardware, with options for every budget</h2>
      <p>Kitchen hardware keeps getting better. We design around it: soft-close doors and drawers, lift-up overheads, heavy-duty pantry drawers, big built-in bins (including electric hands-free) and concealed LED lighting.</p>
      <p>We only use quality products, and we know cost is sometimes your number one concern, so there&rsquo;s a great range of very affordable options too.</p>
    </div>
    <div class="hw-photos">
      <figure class="ph">{img('bele-place-open-drawers')}</figure>
      <figure class="ph">{img('saxonia-road-pantry-drawers')}</figure>
    </div>
  </div>
</section>
""" + cta_band()

page("index.html", "Oceanside Kitchens & Joinery | Kitchens & renovations, Gerringong",
     "New kitchens, kitchen renovations and custom joinery in Gerringong. Free 3D design service, made to order in our own factory. Call (02) 4234 4688.",
     home, LD)

# =========================== PROJECTS =======================================
PROJECTS = [
    ("willow-vale", "Willow Vale", "willow", "Open-plan white kitchen with a long island, recycled-brick splashback and enamel pendants, plus a double-vanity bathroom."),
    ("bele-place", "Bele Place", "bele", "Charcoal handle-less kitchen with timber-grain panels and open shelving, and a matching timber-grain vanity."),
    ("tingira-crescent", "Tingira Crescent", "tingira", "Timber-veneer island, display shelving beside the fridge, a double vanity and textured drawer fronts."),
    ("millewa-avenue", "Millewa Avenue", "millewa", "White kitchen with a thick timber benchtop island, timber floating shelves, an appliance cupboard and pantry drawers."),
    ("koraaga-road", "Koraaga Road", "koraaga", "Classic white kitchen with a basket-shelf island, plus a double vanity."),
    ("broughton-vale", "Broughton Vale", "broughton", "Gloss white kitchen with black stone benchtops, twin island ovens, a window seat and a bathroom vanity."),
    ("burra-street", "Burra Street", "burra", "Timber-look overheads and a waterfall island inside, and a full outdoor kitchen on the alfresco."),
    ("saxonia-road", "Saxonia Road", "saxonia", "White kitchen with a dark glass splashback, island sink and full-extension pantry drawers."),
    ("jones-beach", "Jones Beach", "jones", "White shaker-style kitchen with glass-front overheads, built-in bookshelves and a floating vanity."),
]

chips = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t, _, _ in PROJECTS) + '<li><a href="#before-after">Before &amp; after</a></li>'
proj_html = ""
for i, (anchor, title, key, blurb) in enumerate(PROJECTS):
    names = [n for _, k, n, _ in IMAGES if k == key]
    lead, rest = names[0], names[1:5]
    flip = " flip" if i % 2 else ""
    small = "".join(f"<li>{zoom(n)}</li>" for n in rest)
    proj_html += f"""
<section class="project{flip}" id="{anchor}" aria-labelledby="{anchor}-h">
  <div class="wrap">
    <div class="proj-head">
      <span class="proj-n">{i + 1:02d}</span>
      <div><h2 id="{anchor}-h">{title}</h2><p>{blurb}</p></div>
    </div>
    <div class="proj-grid">
      {zoom(lead, "proj-lead")}
      <ul class="proj-more">{small}</ul>
    </div>
  </div>
</section>
"""

ba_names = [n for _, k, n, _ in IMAGES if k == "handleless"]
ba_labels = ["Before", "Before", "Strip-out", "Install", "After", "After"]
ba_items = "".join(
    f'<li><span class="tag{" tag-after" if l == "After" else ""}">{l}</span>{zoom(n)}</li>' for n, l in zip(ba_names, ba_labels))

projects = f"""
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">{WAVE}Projects</p>
    <h1>Kitchens, vanities and joinery we&rsquo;ve designed and built</h1>
    <p class="lede">Nine homes and one full before-and-after renovation. Tap any photo to see it larger.</p>
    <nav class="chips" aria-label="Jump to a project"><ul>{chips}</ul></nav>
  </div>
</section>
{proj_html}
<section class="project ba-proj" id="before-after" aria-labelledby="ba-h">
  <div class="wrap">
    <div class="proj-head">
      <span class="proj-n">{WAVE}</span>
      <div><h2 id="ba-h">Before &amp; after: handle-less kitchen</h2><p>The old kitchen came out, the room was stripped back, and a new handle-less kitchen with a waterfall island went in.</p></div>
    </div>
    <ol class="ba-steps">{ba_items}</ol>
  </div>
</section>
""" + cta_band()

page("projects.html", "Kitchen & joinery projects | Oceanside Kitchens, Gerringong",
     "Photos of kitchens, vanities, laundries and joinery designed and built by Oceanside Kitchens & Joinery, plus a handle-less kitchen before and after.",
     projects)

# =========================== SERVICES =======================================
drawings = [n for _, k, n, _ in IMAGES if k == "drawings"]
draw_html = "".join(f"<li>{zoom(n, 'drawing')}</li>" for n in drawings)
services = f"""
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">{WAVE}Services</p>
    <h1>Design, making and installation, all from one small team</h1>
    <p class="lede">Custom one-off kitchens and cabinets, designed with you in 3D, made to order in our own factory and installed by trade-qualified staff.</p>
    <nav class="chips" aria-label="On this page"><ul><li><a href="#design">Design &amp; quoting</a></li><li><a href="#making">Made to order</a></li><li><a href="#install">Installation &amp; renovation</a></li><li><a href="#hardware">Hardware</a></li><li><a href="#faq">Questions</a></li></ul></nav>
  </div>
</section>

<section class="section svc" id="design">
  <div class="wrap svc-in">
    <div class="svc-copy">
      <span class="step-n">01</span>
      <h2>Free design and itemised quotes</h2>
      <ul class="ticks">
        <li>{I_CUBE}A free design service: your joinery presented in high-definition 3D images</li>
        <li>{I_CHECK}Drawings show the walls, windows and doors with the cabinetry in position, so it&rsquo;s easy to picture the finished product</li>
        <li>{I_CHECK}Quotes with itemised wishlists: glass splashbacks, pantry options, wire pull-outs, cabinet lighting and more</li>
        <li>{I_CHECK}Specialists in architecturally designed and drawn joinery</li>
      </ul>
    </div>
    <ul class="drawings">{draw_html}</ul>
  </div>
</section>

<section class="section svc alt" id="making">
  <div class="wrap svc-in flip">
    <div class="svc-copy">
      <span class="step-n">02</span>
      <h2>Made to order in our own factory</h2>
      <p>Every kitchen and cabinet is a custom, one-off piece, built with computerised machinery and finished by trade-qualified cabinet-makers. Alongside kitchens we make vanities, laundries, built-in bookshelves, window seats and entertainment units (you&rsquo;ll find them all in <a href="projects.html">our projects</a>).</p>
      <ul class="ticks">
        <li>{I_TEAM}Over 20 years&rsquo; experience in the detailed joinery industry</li>
        <li>{I_CHECK}All staff are trade qualified and supervised throughout the project</li>
      </ul>
    </div>
    <div class="svc-photos">
      <figure class="ph">{img('tingira-crescent-textured-drawers')}</figure>
      <figure class="ph">{img('jones-beach-built-in-bookshelves')}</figure>
    </div>
  </div>
</section>

<section class="section svc" id="install">
  <div class="wrap svc-in">
    <div class="svc-copy">
      <span class="step-n">03</span>
      <h2>Installation and the whole renovation</h2>
      <ul class="ticks">
        <li>{I_CHECK}Removal and disposal of your existing kitchen</li>
        <li>{I_RECYCLE}Recycling of discarded appliances, sinks and other suitable materials</li>
        <li>{I_TOOL}Carpentry, including removing walls and fitting new doors and windows</li>
        <li>{I_TEAM}Punctual and reliable tradespeople covering plumbing, electrical, gyprocking, tiling and painting</li>
        <li>{I_CLOCK}Projects personally overseen for completion within the agreed time frame</li>
      </ul>
      <p class="note">We&rsquo;re a small company where customer satisfaction comes first; our business is driven by satisfied customers.</p>
    </div>
    <div class="svc-photos one">
      <figure class="ph">{img('handleless-install')}<figcaption>Installing a handle-less kitchen (see the <a href="projects.html#before-after">before and after</a>)</figcaption></figure>
    </div>
  </div>
</section>

<section class="section svc dark" id="hardware">
  <div class="wrap">
    <div class="sec-head">
      <span class="step-n">04</span>
      <h2>Hardware that makes a kitchen easier to live with</h2>
      <p class="sec-lede">We design modern kitchens around the latest hardware. A few of the options:</p>
    </div>
    <ul class="hw-list">
      <li><h3>Soft-close everything</h3><p>Soft-close hinges on doors and soft-close drawers.</p></li>
      <li><h3>Lift-up overheads</h3><p>Lift-up doors for wall cabinets, now with soft close too.</p></li>
      <li><h3>Pantry drawers</h3><p>Heavy-duty drawers made specifically for pantries.</p></li>
      <li><h3>Built-in bins</h3><p>Large bins built into the cabinetry, in soft-close or electric hands-free.</p></li>
      <li><h3>LED lighting</h3><p>Concealed under-cupboard LEDs, LED strip lighting and functional LED spotlights.</p></li>
      <li><h3>Affordable options</h3><p>Quality products only, with a great range of very affordable options when budget matters most.</p></li>
    </ul>
  </div>
</section>

<section class="section faq" id="faq">
  <div class="wrap faq-in">
    <div>
      <p class="eyebrow">{WAVE}Questions</p>
      <h2>Good to know</h2>
    </div>
    <div class="faq-list">
      <details><summary>Does the design cost anything?</summary><p>No. The concept meeting is obligation-free and the design service is free, including 3D images of your joinery.</p></details>
      <details><summary>Can I visit the showroom?</summary><p>Yes, by appointment. The showroom is at 13/15 Victoria Street, Gerringong. Call <a href="tel:{PHONE_T}">{PHONE}</a> to arrange a time, or we can meet at your place instead.</p></details>
      <details><summary>Will you take out my old kitchen?</summary><p>Yes. We remove and dispose of your existing kitchen and recycle old appliances, sinks and other suitable materials.</p></details>
      <details><summary>Do you organise the other trades?</summary><p>Yes. We have punctual, reliable tradespeople for plumbing, electrical, gyprocking, tiling and painting, and we do the carpentry ourselves, including removing walls and fitting doors and windows.</p></details>
      <details><summary>How do your quotes work?</summary><p>Quotes come with an itemised wishlist (for example glass splashbacks, pantry options, wire pull-outs and cabinet lighting), so you can see what each choice adds.</p></details>
    </div>
  </div>
</section>
""" + cta_band()

page("services.html", "Kitchen design, joinery & renovations | Oceanside Kitchens",
     "Free 3D kitchen design, itemised quotes, custom kitchens and cabinets made in our own factory, old kitchen removal, carpentry and trades. Gerringong NSW.",
     services)

# =========================== ABOUT ==========================================
about = f"""
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">{WAVE}About Oceanside</p>
    <h1>A small company where customer satisfaction comes first</h1>
  </div>
</section>

<section class="section about">
  <div class="wrap about-in">
    <div class="about-copy">
      <p class="lede">Oceanside Kitchens &amp; Joinery designs and builds modern kitchens and custom joinery from our factory and showroom in Gerringong.</p>
      <p>We have over 20 years&rsquo; experience in the detailed joinery industry, and we specialise in architecturally designed and drawn joinery: custom, one-off kitchens and cabinets made to order in our own factory.</p>
      <p>Our team pays attention to every detail and will work with you to uncover all of the possibilities, so you&rsquo;ll be happy with the result for years to come. We only use quality products, and we understand that sometimes cost is your number one concern, so there&rsquo;s a great range of very affordable options too.</p>
      <p>Every project is personally overseen for completion within the agreed time frame. Our business is driven by satisfied customers.</p>
    </div>
    <figure class="about-photo">{img('koraaga-road-island-baskets')}</figure>
  </div>
</section>

<section class="section values">
  <div class="wrap">
    <ul class="value-list">
      <li>{I_TEAM}<h2>Trade qualified</h2><p>All staff are trade qualified and supervised throughout the project.</p></li>
      <li>{I_SAW}<h2>Our own factory</h2><p>Computerised machinery and cabinet-makers, building every piece to order.</p></li>
      <li>{I_CUBE}<h2>See it first</h2><p>3D drawings show your cabinetry with walls, windows and doors in place.</p></li>
      <li>{I_CLOCK}<h2>Personally overseen</h2><p>Projects finished within the designated time frame.</p></li>
    </ul>
  </div>
</section>

<section class="section about-gallery">
  <div class="wrap">
    <div class="sec-head split">
      <div><p class="eyebrow">{WAVE}More than kitchens</p><h2>Vanities, laundries and built-ins too</h2></div>
      <a class="text-link" href="projects.html">See the projects{I_ARROW}</a>
    </div>
    <ul class="strip">
      <li>{zoom('tingira-crescent-vanity')}</li>
      <li>{zoom('broughton-vale-window-seat')}</li>
      <li>{zoom('bele-place-laundry')}</li>
      <li>{zoom('millewa-avenue-entertainment-unit')}</li>
    </ul>
  </div>
</section>
""" + cta_band()

page("about.html", "About us | Oceanside Kitchens & Joinery, Gerringong",
     "Over 20 years in the detailed joinery industry. Trade-qualified staff, our own factory and showroom in Gerringong, and projects personally overseen.",
     about)

# =========================== CONTACT ========================================
contact = f"""
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">{WAVE}Contact</p>
    <h1>Book a free design meeting</h1>
    <p class="lede">For a new kitchen or a kitchen renovation, give us a call or send the form below. Showroom viewings are by appointment only.</p>
  </div>
</section>

<section class="section contact">
  <div class="wrap contact-in">
    <div class="contact-card">
      <h2>Talk to us</h2>
      <ul class="contact-list">
        <li>{I_PHONE}<div><span class="lbl">Phone</span><a href="tel:{PHONE_T}">{PHONE}</a></div></li>
        <li>{I_MOB}<div><span class="lbl">Mobile</span><a href="tel:{MOB_T}">{MOB}</a></div></li>
        <li>{I_MAIL}<div><span class="lbl">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{I_PIN}<div><span class="lbl">Showroom (by appointment)</span>13/15 Victoria Street<br>Gerringong NSW 2534<br><a class="text-link small" href="{MAPS}">Get directions{I_ARROW}</a></div></li>
      </ul>
      <h2 class="hours-h">Hours</h2>
      <table class="hours">
        <caption class="sr">Office hours</caption>
        <tbody>
          <tr><th scope="row">Monday to Friday</th><td>8:00am &ndash; 4:00pm</td></tr>
          <tr><th scope="row">Showroom</th><td>By appointment</td></tr>
        </tbody>
      </table>
    </div>
    <div class="form-wrap" id="enquire">
      <h2>Send an enquiry</h2>
      <p>Tell us a little about your project and we&rsquo;ll get back to you to arrange a time.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field" class="form">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="row2">
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
          <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
        </div>
        <div class="row2">
          <div class="field"><label for="f-suburb">Suburb</label><input id="f-suburb" name="suburb" type="text" autocomplete="address-level2"></div>
          <div class="field"><label for="f-type">Project</label>
            <select id="f-type" name="project">
              <option>New kitchen</option><option>Kitchen renovation</option><option>Bathroom vanity</option><option>Laundry</option><option>Built-ins or other joinery</option>
            </select></div>
        </div>
        <fieldset class="field radios"><legend>Where would you like to meet?</legend>
          <label><input type="radio" name="meet" value="At my place" checked> At my place</label>
          <label><input type="radio" name="meet" value="At the showroom"> At the showroom</label>
        </fieldset>
        <div class="field"><label for="f-msg">About your project</label><textarea id="f-msg" name="message" rows="5"></textarea></div>
        <button class="btn btn-blue btn-lg" type="submit">{I_MAIL}Send enquiry</button>
      </form>
    </div>
  </div>
</section>
"""
page("contact.html", "Contact & showroom | Oceanside Kitchens & Joinery, Gerringong",
     "Call (02) 4234 4688 or 0408 668 740, or send an enquiry. Showroom at 13/15 Victoria Street, Gerringong, viewings by appointment.",
     contact)

page("thanks.html", "Thank you | Oceanside Kitchens & Joinery",
     "Thanks for your enquiry to Oceanside Kitchens & Joinery. We'll be in touch soon.",
     f"""
<section class="page-hero simple">
  <div class="wrap">
    <p class="eyebrow">{WAVE}Message sent</p>
    <h1>Thanks, we&rsquo;ve got your enquiry</h1>
    <p class="lede">We&rsquo;ll be in touch soon to talk about your project. If it&rsquo;s urgent, call <a href="tel:{PHONE_T}">{PHONE}</a>.</p>
    <p><a class="btn btn-blue" href="projects.html">Look through our projects</a></p>
  </div>
</section>
""")

page("404.html", "Page not found | Oceanside Kitchens & Joinery",
     "Sorry, that page isn't here. Find our kitchens, services and contact details on the Oceanside Kitchens & Joinery site.",
     f"""
<section class="page-hero simple">
  <div class="wrap">
    <p class="eyebrow">{WAVE}Page not found</p>
    <h1>Sorry, that page isn&rsquo;t here</h1>
    <p class="lede">It may have moved when we updated our website.</p>
    <p class="hero-actions"><a class="btn btn-blue" href="index.html">Go to the home page</a> <a class="btn btn-ghost" href="projects.html">See our projects</a></p>
  </div>
</section>
""")

# sitemap / robots
pages = ["", "projects.html", "services.html", "about.html", "contact.html"]
(SITE / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{DOMAIN}{p}</loc></url>\n" for p in pages) + "</urlset>\n", "utf-8")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n", "utf-8")
print("built")

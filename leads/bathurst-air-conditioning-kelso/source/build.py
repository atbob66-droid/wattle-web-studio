#!/usr/bin/env python3
"""Generates site/*.html for Bathurst Air Conditioning (shared header/footer)."""
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.bathurstairconditioning.com.au/"
PHONE = "0417 403 021"
TEL = "tel:+61417403021"
EMAIL = "brett@bathurstairconditioning.com.au"
FB = "https://www.facebook.com/pages/bathurst-air-conditioning/147969601953546"

def icon(name, cls="i"):
    p = {
        "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
        "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "split": '<rect x="3" y="6" width="18" height="7" rx="2"/><path d="M6 10.5h12M7 16.5c1-1 2 1 3 0M11 18c1-1 2 1 3 0M15 16.5c1-1 2 1 3 0"/>',
        "duct": '<path d="M3 8h13a3 3 0 0 1 3 3v9"/><path d="M3 13h9a2 2 0 0 1 2 2v5"/><path d="M8 8v5"/>',
        "cassette": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="8" y="8" width="8" height="8" rx="1"/><path d="M4 4l4 4M20 4l-4 4M4 20l4-4M20 20l-4-4"/>',
        "flame": '<path d="M12 21c-3.9 0-7-2.8-7-6.6 0-3.3 2.4-5.5 3.8-8.4.4 1.9 1.3 3 2.7 3.6C11.6 6.6 13 4.2 15.3 3c-.4 3 1.7 5 2.9 7 .5.9.8 2.1.8 3.4C19 18 15.9 21 12 21z"/><path d="M12 21c-1.7 0-3-1.2-3-2.9 0-1.6 1.3-2.6 2-4.1.8 1 3 2.2 3 4.1 0 1.7-.9 2.9-2 2.9z"/>',
        "vrv": '<rect x="3" y="14" width="7" height="6" rx="1"/><rect x="14" y="4" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="5" rx="1"/><path d="M10 17h2V6.5h2M12 14.5h2"/>',
        "snow": '<path d="M12 2v20M3.3 7l17.4 10M3.3 17 20.7 7"/><path d="m9 4 3 2 3-2M9 20l3-2 3 2M4.5 10.5 6 7.5 4.3 4.6M19.5 13.5 18 16.5l1.7 2.9M4.3 19.4 6 16.5l-1.5-3M19.7 4.6 18 7.5l1.5 3"/>',
        "fridge": '<rect x="5" y="2.5" width="14" height="19" rx="2"/><path d="M5 9.5h14M8.5 5.5v2M8.5 12.5v4"/>',
        "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
        "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5L3.5 17.1a2 2 0 0 0 2.8 2.8l5.8-5.8a4 4 0 0 0 5-5.4l-2.5 2.5-2.4-.4-.4-2.4z"/>',
        "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8 7.5 9.5 4.3-1.5 7.5-4.9 7.5-9.5V6z"/><path d="m8.8 12 2.2 2.2 4.4-4.4"/>',
        "badge": '<circle cx="12" cy="9" r="6"/><path d="m8.5 13.8-1.5 7.2 5-2.7 5 2.7-1.5-7.2"/><path d="m9.6 9 1.6 1.6 3.2-3.2"/>',
        "ruler": '<path d="M3 17 17 3l4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
        "fb": '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8.5c0-.3.2-.5.5-.5z"/>',
        "home": '<path d="M3 11.5 12 4l9 7.5"/><path d="M5.5 9.5V20h13V9.5"/><path d="M10 20v-5h4v5"/>',
        "shop": '<path d="M4 9.5V20h16V9.5"/><path d="M3 9.5 5 4h14l2 5.5c0 1.5-1.2 2.5-2.6 2.5S15.8 11 15.8 9.5c0 1.5-1.2 2.5-2.6 2.5h-2.4C9.4 12 8.2 11 8.2 9.5 8.2 11 7 12 5.6 12S3 11 3 9.5z"/><path d="M10 20v-5h4v5"/>',
        "factory": '<path d="M3 20V10l5 3v-3l5 3v-3l5 3V4h3v16z"/><path d="M7 17h2M12 17h2"/>',
    }[name]
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'

DOTS = '<span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>'

NAV = [("index.html", "Home"), ("services.html", "Heating & cooling"),
       ("refrigeration.html", "Refrigeration"), ("about.html", "About"),
       ("contact.html", "Contact")]

WORDMARK = ('<span class="wm"><span class="wm-top">bathurst<span class="wm-dots" aria-hidden="true"><i></i><i></i><i></i></span></span>'
            '<span class="wm-sub">air conditioning</span></span>')

def head(title, desc, path, extra=""):
    url = DOMAIN + ("" if path == "index.html" else path)
    return f'''<!doctype html>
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
<meta name="theme-color" content="#0a1f44">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="fonts/poppins-700-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/nunito-sans-400-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="fonts.css">
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def header(active):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>'
        for h, t in NAV)
    return f'''<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="Bathurst Air Conditioning home">{WORDMARK}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{icon("menu")}<span>Menu</span></button>
    <nav id="nav" class="nav" aria-label="Main"><ul>{items}</ul></nav>
    <a class="btn btn-red head-call" href="{TEL}">{icon("phone")}<span>{PHONE}</span></a>
  </div>
  <div class="temp-rule" aria-hidden="true"></div>
</header>
<main id="main">
'''

def footer():
    links = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f'''</main>
<section class="cta-band" aria-labelledby="cta-h">
  <div class="wrap cta-in">
    <div>
      <h2 id="cta-h">Too hot, too cold, or a fridge on the blink?</h2>
      <p>Call Brett for an obligation-free quote, anywhere around Bathurst, Lithgow and Oberon.</p>
    </div>
    <div class="cta-btns">
      <a class="btn btn-yellow btn-lg" href="{TEL}">{icon("phone")}Call {PHONE}</a>
      <a class="btn btn-ghost btn-lg" href="contact.html">{icon("mail")}Ask for a quote</a>
    </div>
  </div>
</section>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <a class="brand brand-light" href="index.html" aria-label="Bathurst Air Conditioning home">{WORDMARK}</a>
      <p>Air conditioning, heating, refrigeration and electrical for homes and businesses across the Central West of NSW.</p>
      <p class="foot-badge"><img src="images/daikin-specialist-dealer.webp" alt="Daikin Specialist Dealer" width="160" height="58" loading="lazy"></p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list">
        <li>{icon("phone")}<a href="{TEL}">{PHONE}</a> (Brett)</li>
        <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{icon("pin")}<span>Kelso NSW 2795. Servicing Bathurst, Lithgow, Oberon and beyond</span></li>
        <li>{icon("clock")}<span>Mon–Fri 7am–5pm · Sat 8am–1pm</span></li>
        <li>{icon("fb")}<a href="{FB}">Find us on Facebook</a></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-links">{links}</ul>
    </div>
  </div>
  <div class="wrap foot-legal">
    <p>© 2026 Bathurst Air Conditioning Pty Ltd · ABN 75 163 097 274 · Electrical Lic. No. 130906C · ARC Licence AU20441</p>
    {DOTS}
  </div>
</footer>
<a class="call-bar" href="{TEL}">{icon("phone")}Call Brett {PHONE}</a>
<script src="script.js" defer></script>
</body>
</html>
'''

def page(name, title, desc, body, extra=""):
    (SITE / name).write_text(head(title, desc, name, extra) + header(name) + body + footer(), encoding="utf-8")

def eyebrow(text, light=False):
    return f'<p class="eyebrow{" eyebrow-light" if light else ""}">{DOTS}{text}</p>'

# ---------------------------------------------------------------- index
SYSTEMS = [
    ("split", "Split systems", "Wall-mounted inverter splits for a bedroom, a living area or the whole house with multi-split."),
    ("duct", "Ducted systems", "Quiet whole-home heating and cooling, with the outlets tucked away in the ceiling."),
    ("cassette", "Cassette & floor-mounted", "Ceiling cassettes and floor consoles where a wall unit won't suit the room."),
    ("flame", "Gas ducted heating", "Gas ducted heating for Central West winters, with add-on cooling for summer."),
    ("vrv", "VRV systems", "Multi-zone VRV systems for larger homes, offices and commercial buildings."),
    ("snow", "Commercial refrigeration", "Coolrooms, freezer rooms, Skope glass-door fridges and under-bench units."),
]
cards = "".join(f'<li class="sys">{icon(i)}<h3>{h}</h3><p>{t}</p></li>' for i, h, t in SYSTEMS)

ld = {
    "@context": "https://schema.org", "@type": "HVACBusiness",
    "name": "Bathurst Air Conditioning",
    "legalName": "Bathurst Air Conditioning Pty Ltd",
    "description": "Air conditioning, heating and refrigeration specialists and Daikin Specialist Dealer, servicing Bathurst, Lithgow, Oberon and the Central West of NSW.",
    "url": DOMAIN, "image": DOMAIN + "images/og-image.jpg",
    "telephone": "+61 417 403 021", "email": EMAIL,
    "taxID": "75 163 097 274",
    "address": {"@type": "PostalAddress", "addressLocality": "Kelso", "addressRegion": "NSW", "postalCode": "2795", "addressCountry": "AU"},
    "areaServed": ["Bathurst", "Lithgow", "Oberon", "Central West NSW"],
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "17:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "13:00"}],
    "sameAs": [FB],
}
LD = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n'

DIAL = '''<div class="dial-card" aria-hidden="true">
  <div class="dial"><div class="dial-face"><span class="dial-mode">heat <b>·</b> cool</span><span class="dial-dots"><i></i><i></i><i></i></span></div></div>
</div>'''

index_body = f'''
<section class="hero">
  <svg class="airflow" viewBox="0 0 1200 500" preserveAspectRatio="none" aria-hidden="true"><path d="M0 380C200 300 330 430 560 340S900 180 1200 260"/><path d="M0 420C220 350 360 470 600 380S940 230 1200 310"/><path d="M0 460C240 400 390 500 640 420S980 290 1200 360"/></svg>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      {eyebrow("Bathurst · Lithgow · Oberon", True)}
      <h1>Air conditioning and heating specialists for the Central West</h1>
      <p class="lede">Professional, reliable heating and cooling for homes and businesses around Bathurst, Lithgow, Oberon and beyond. We design, install and service it, and we're a Daikin Specialist Dealer.</p>
      <div class="btns">
        <a class="btn btn-red btn-lg" href="{TEL}">{icon("phone")}Call Brett {PHONE}</a>
        <a class="btn btn-ghost btn-lg" href="contact.html">{icon("mail")}Free quote</a>
      </div>
      <ul class="hero-ticks">
        <li>{icon("shield")}Licensed &amp; fully insured</li>
        <li>{icon("clock")}Mon–Fri 7–5 · Sat 8–1</li>
      </ul>
    </div>
    {DIAL}
  </div>
</section>

<section class="trust" aria-label="Why Bathurst Air Conditioning">
  <ul class="wrap trust-list">
    <li>{icon("badge")}<span><strong>Daikin Specialist Dealer</strong> backed by Daikin's 5-year warranty</span></li>
    <li>{icon("bolt")}<span><strong>Electrical &amp; refrigeration</strong> licensed, so one tradesman does the lot</span></li>
    <li>{icon("ruler")}<span><strong>Obligation-free quotes</strong> and we'll try to better any written quote</span></li>
  </ul>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      {eyebrow("What we do")}
      <h2>Every kind of system, sized and fitted properly</h2>
      <p>We can design, manufacture, install and service a system to meet your every need. Sales and service agents for Daikin and Braemar.</p>
    </div>
    <ul class="sys-grid">{cards}</ul>
    <p class="more"><a class="link-arrow" href="services.html">See heating &amp; cooling, with our budget price guide {icon("arrow")}</a></p>
  </div>
</section>

<section class="section section-tint split-sec">
  <div class="wrap split">
    <div>
      {eyebrow("Daikin Specialist Dealer")}
      <h2>The right air conditioner makes all the difference</h2>
      <p>The right system, professionally installed, makes a big difference to both your home's energy use and your family's comfort. With so many options, choosing can be confusing, so we'll answer your questions, explain the technical side and help you weigh up options that suit your home and your budget.</p>
      <p>Then we install it neatly and professionally, with the protection of Daikin's 5-year warranty.</p>
      <a class="btn btn-blue" href="about.html">About us {icon("arrow")}</a>
    </div>
    <figure class="product-fig">
      <div class="product-tiles">
        <img src="images/daikin-wall-mounted-split.webp" alt="Daikin inverter wall-mounted split system indoor unit" width="240" height="190" loading="lazy">
        <img src="images/daikin-multi-split.webp" alt="Daikin wall-mounted split system head" width="240" height="190" loading="lazy">
      </div>
      <figcaption><img src="images/daikin-specialist-dealer.webp" alt="Daikin Specialist Dealer logo" width="160" height="58" loading="lazy"><img src="images/braemar-logo.webp" alt="Braemar heating and cooling logo" width="189" height="101" loading="lazy"></figcaption>
    </figure>
  </div>
</section>

<section class="section fridge-sec">
  <div class="wrap split split-rev">
    <figure class="fridge-row">
      <img src="images/skope-two-door-glass-fridge.webp" alt="Skope two-door glass-front commercial fridge" width="400" height="400" loading="lazy">
      <img src="images/skope-display-fridge.webp" alt="Skope stainless steel cake and food display fridge" width="400" height="400" loading="lazy">
    </figure>
    <div>
      <p class="sub-brand"><img src="images/bathurst-refrigeration-logo.webp" alt="Bathurst Refrigeration" width="190" height="47" loading="lazy"></p>
      <h2>Commercial refrigeration, sorted</h2>
      <p>Bathurst Refrigeration has you covered for all your commercial refrigeration needs: sales, service and maintenance, coolrooms and freezer rooms, and Skope glass-door fridges, new and used, in stock for sale or rental.</p>
      <a class="btn btn-blue" href="refrigeration.html">Bathurst Refrigeration {icon("arrow")}</a>
    </div>
  </div>
</section>

<section class="section section-navy area-sec">
  <div class="wrap area">
    <div>
      {eyebrow("Where we work", True)}
      <h2>Homes, shops and sites across the Central West</h2>
      <p>Domestic, commercial and industrial jobs, based in Kelso and coming to you.</p>
    </div>
    <ul class="towns">
      <li><span class="tdot r"></span>Bathurst</li>
      <li><span class="tdot y"></span>Lithgow</li>
      <li><span class="tdot b"></span>Oberon</li>
      <li><span class="tdot r"></span>Kelso</li>
      <li><span class="tdot y"></span>&amp; the Central West</li>
    </ul>
  </div>
</section>
'''
page("index.html", "Bathurst Air Conditioning | Heating & Cooling, Bathurst, Lithgow & Oberon",
     "Air conditioning, heating and refrigeration specialists in Bathurst, Lithgow and Oberon. Daikin Specialist Dealer: split, ducted, gas ducted and VRV systems. Call Brett on 0417 403 021.",
     index_body, LD)

# ---------------------------------------------------------------- services
PRICES = [("FTXS20L", "2.0–2.7 kW", "$1,840"), ("FTXS25L", "2.5–3.4 kW", "$1,925"),
          ("FTXS35L", "3.5–4.0 kW", "$2,090"), ("FTXS46L", "4.6–5.1 kW", "$2,410"),
          ("FTXS50L", "5.0–6.0 kW", "$2,610"), ("FTXS60L", "6.0–7.0 kW", "$2,785"),
          ("FTXS71L", "7.1–8.0 kW", "$3,125"), ("FTXS85L", "8.5–9.0 kW", "$3,765"),
          ("FTXS95L", "9.4–10.5 kW", "$4,135")]
rows = "".join(f'<tr><th scope="row">{m}</th><td>{k}</td><td>{p}</td></tr>' for m, k, p in PRICES)

DETAIL = [
    ("split", "Split systems", "Inverter wall-mounted splits are the go-to for a single room or open living area. Multi-split lets several indoor units share one outdoor unit."),
    ("duct", "Ducted systems", "One system for the whole house, with discreet ceiling outlets and quiet running. We work out the sizing and layout for your home."),
    ("cassette", "Cassette & floor-mounted systems", "Ceiling cassettes spread air evenly in shops and big rooms; floor consoles suit rooms with no good wall space."),
    ("flame", "Gas ducted heating & add-on cooling", "Gas ducted heating for proper Central West winters, and add-on cooling so the same ducts keep you cool in summer."),
    ("vrv", "VRV systems", "Variable refrigerant volume systems for larger homes and commercial buildings, with individual control of each zone."),
    ("wrench", "Service & repairs", "Servicing and repairs of the systems we sell and install, as sales and service agents for Daikin and Braemar."),
]
detail = "".join(f'<li class="svc">{icon(i)}<div><h3>{h}</h3><p>{t}</p></div></li>' for i, h, t in DETAIL)

services_body = f'''
<section class="page-hero">
  <div class="wrap">
    {eyebrow("Heating &amp; cooling", True)}
    <h1>Air conditioning and heating, designed, installed and serviced</h1>
    <p class="lede">Bathurst Air Conditioning can design, manufacture, install and service a system to meet your every need. We're sales and service agents for the leading brands, Daikin and Braemar.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      {eyebrow("Our range")}
      <h2>What we install and service</h2>
    </div>
    <ul class="svc-list">{detail}</ul>
  </div>
</section>

<section class="section section-tint">
  <div class="wrap price-wrap">
    <div class="price-intro">
      {eyebrow("Budget price guide")}
      <h2>Inverter wall-mounted systems, installed</h2>
      <p>Most jobs are quoted individually, but this guide helps you budget. We're confident in our price, quality and service, so give us the chance to better any written quote.</p>
      <a class="btn btn-red" href="{TEL}">{icon("phone")}Call for a quote</a>
    </div>
    <div class="price-card">
      <table class="price-table">
        <caption>Daikin inverter wall-mounted split systems, installed</caption>
        <thead><tr><th scope="col">Model</th><th scope="col">Capacity</th><th scope="col">Installed from</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
      <p class="fine">All prices are approximate, GST inclusive, based on standard single-storey back-to-back installations with a maximum of 3 metres of pipe, and subject to a site inspection.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div>
      {eyebrow("Why a specialist dealer")}
      <h2>Help choosing, then a neat, professional install</h2>
      <p>Daikin Specialist Dealers are experienced professionals who can answer all your questions, explain the technical side and help you weigh up your options, so you choose the right solution for your home and your budget.</p>
      <p>Once you've chosen, we take care of installing it, neatly and professionally, with the protection of Daikin's 5-year warranty.</p>
    </div>
    <ul class="check-list">
      <li>{icon("shield")}Fully licensed for refrigeration, air conditioning and electrical work</li>
      <li>{icon("badge")}Trained and backed by our manufacturers</li>
      <li>{icon("home")}Domestic, commercial and industrial</li>
      <li>{icon("pin")}Bathurst, Lithgow, Oberon and beyond</li>
    </ul>
  </div>
</section>
'''
page("services.html", "Air Conditioning & Heating Services | Bathurst Air Conditioning",
     "Split, ducted, cassette, gas ducted heating and VRV systems designed, installed and serviced around Bathurst, Lithgow and Oberon, with a budget price guide for Daikin inverter splits.",
     services_body)

# ---------------------------------------------------------------- refrigeration
REF = [("wrench", "Sales, service & maintenance", "Commercial refrigeration sold, serviced and kept running."),
       ("fridge", "Skope glass-door fridges", "New and used units in stock, ready for sale or rental."),
       ("shop", "Under-bench & speciality", "Under-bench fridges and speciality refrigeration units."),
       ("snow", "Coolrooms", "Coolrooms for commercial cold storage."),
       ("factory", "Freezer rooms", "Freezer rooms for commercial frozen storage."),
       ("phone", "And much more", "Just ask us how we can help.")]
ref = "".join(f'<li class="sys">{icon(i)}<h3>{h}</h3><p>{t}</p></li>' for i, h, t in REF)

ref_body = f'''
<section class="page-hero page-hero-ice">
  <div class="wrap page-hero-split">
    <div>
      {eyebrow("Bathurst Refrigeration", True)}
      <h1>Commercial refrigeration for Central West businesses</h1>
      <p class="lede">Bathurst Refrigeration has you covered for all your commercial refrigeration needs, from a single glass-door fridge to a coolroom.</p>
      <div class="btns"><a class="btn btn-yellow btn-lg" href="{TEL}">{icon("phone")}Call {PHONE}</a></div>
    </div>
    <p class="ref-logo" role="img" aria-label="Bathurst Refrigeration"><span class="wm wm-ref" aria-hidden="true"><span class="wm-top">bathurst<span class="wm-dots"><i></i><i></i><i></i></span></span><span class="wm-sub">refrigeration</span></span></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      {eyebrow("What we do")}
      <h2>Fridges, coolrooms and freezer rooms</h2>
    </div>
    <ul class="sys-grid">{ref}</ul>
  </div>
</section>

<section class="section section-tint">
  <div class="wrap">
    <div class="sec-head">
      {eyebrow("Skope fridges")}
      <h2>New and used Skope units, to buy or rent</h2>
      <p>Glass-door fridges in stock and ready to go. Ask what's available right now.</p>
    </div>
    <ul class="fridge-grid">
      <li><img src="images/skope-two-door-glass-fridge.webp" alt="Skope two-door glass-front upright fridge on castors" width="400" height="400" loading="lazy"><span>Glass-door uprights</span></li>
      <li><img src="images/skope-under-bench-fridge.webp" alt="Skope two-door under-bench bar fridge" width="400" height="400" loading="lazy"><span>Under-bench fridges</span></li>
      <li><img src="images/skope-display-fridge.webp" alt="Skope stainless steel food display cabinet with glass shelves" width="400" height="400" loading="lazy"><span>Display cabinets</span></li>
    </ul>
  </div>
</section>
'''
page("refrigeration.html", "Commercial Refrigeration Bathurst | Bathurst Refrigeration",
     "Bathurst Refrigeration: commercial refrigeration sales, service and maintenance, Skope glass-door fridges new and used for sale or rental, coolrooms and freezer rooms.",
     ref_body)

# ---------------------------------------------------------------- about
about_body = f'''
<section class="page-hero">
  <div class="wrap">
    {eyebrow("About us", True)}
    <h1>We may not be the biggest, but we aim to be the best</h1>
    <p class="lede">Bathurst Air Conditioning is a team of highly experienced, fully qualified tradespeople, specialising in heating and cooling the Central West of NSW.</p>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="prose">
      <h2>Qualified, insured and backed by the manufacturers</h2>
      <p>Our staff are fully licensed for refrigeration, air conditioning and electrical work, and fully insured. We're trained and backed by our manufacturers, so our work is always to industry standard.</p>
      <p>We're a Daikin Specialist Dealer and sales and service agents for Daikin and Braemar. Our team prides itself on high-quality workmanship, on homes, shops and commercial sites alike.</p>
      <p>Need commercial refrigeration as well? That's <a href="refrigeration.html">Bathurst Refrigeration</a>, part of the same business.</p>
    </div>
    <aside class="id-card" aria-label="Brett Davies">
      <p class="id-top">{DOTS}<span>Your tradesman</span></p>
      <p class="id-name">Brett Davies</p>
      <p class="id-role">Electrician &amp; Refrigeration / Air Conditioning Mechanic</p>
      <dl class="id-facts">
        <div><dt>Electrical licence</dt><dd>130906C</dd></div>
        <div><dt>ARC licence</dt><dd>AU20441</dd></div>
        <div><dt>ABN</dt><dd>75 163 097 274</dd></div>
        <div><dt>ACN</dt><dd>163 097 274</dd></div>
      </dl>
      <a class="btn btn-red btn-block" href="{TEL}">{icon("phone")}{PHONE}</a>
    </aside>
  </div>
</section>

<section class="section section-tint">
  <div class="wrap">
    <div class="sec-head">
      {eyebrow("What you get")}
      <h2>Prompt, professional, reliable service</h2>
    </div>
    <ul class="values">
      <li><span class="vdot r"></span><h3>All electrical work</h3><p>Brett is a licensed electrician too, so the wiring for your new system doesn't need a second trade.</p></li>
      <li><span class="vdot y"></span><h3>Domestic, commercial, industrial</h3><p>From a bedroom split to VRV systems, coolrooms and freezer rooms.</p></li>
      <li><span class="vdot b"></span><h3>Bathurst, Lithgow, Oberon</h3><p>Based in Kelso and servicing the Central West of NSW.</p></li>
    </ul>
  </div>
</section>
'''
page("about.html", "About Us | Bathurst Air Conditioning, Kelso NSW",
     "A team of experienced, fully licensed and insured air conditioning, refrigeration and electrical tradespeople in Kelso, servicing Bathurst, Lithgow, Oberon and the Central West.",
     about_body)

# ---------------------------------------------------------------- contact
contact_body = f'''
<section class="page-hero">
  <div class="wrap">
    {eyebrow("Contact", True)}
    <h1>Get an obligation-free quote</h1>
    <p class="lede">Call or email Brett, or send the form and we'll get back to you.</p>
  </div>
</section>

<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <a class="big-call" href="{TEL}">{icon("phone")}<span><small>Call Brett</small>{PHONE}</span></a>
      <ul class="c-list">
        <li>{icon("mail")}<div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{icon("pin")}<div><strong>Based in</strong>Kelso NSW 2795, servicing Bathurst, Lithgow, Oberon and beyond</div></li>
        <li>{icon("fb")}<div><strong>Facebook</strong><a href="{FB}">Bathurst Air Conditioning</a></div></li>
      </ul>
      <table class="hours">
        <caption>Opening hours</caption>
        <tbody>
          <tr><th scope="row">Monday – Friday</th><td>7:00 am – 5:00 pm</td></tr>
          <tr><th scope="row">Saturday</th><td>8:00 am – 1:00 pm</td></tr>
        </tbody>
      </table>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <h2>Send an enquiry</h2>
      <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div class="field-row">
        <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
      </div>
      <div class="field-row">
        <div class="field"><label for="f-town">Town or suburb</label><input id="f-town" name="town" autocomplete="address-level2"></div>
        <div class="field"><label for="f-type">What do you need?</label>
          <select id="f-type" name="type">
            <option>New air conditioning or heating</option>
            <option>Service or repair</option>
            <option>Commercial refrigeration</option>
            <option>Electrical work</option>
            <option>Something else</option>
          </select></div>
      </div>
      <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="5"></textarea></div>
      <button class="btn btn-red btn-lg" type="submit">Send enquiry</button>
    </form>
  </div>
</section>
'''
page("contact.html", "Contact Us | Bathurst Air Conditioning, 0417 403 021",
     "Call Brett on 0417 403 021 or email for an obligation-free air conditioning, heating or refrigeration quote in Bathurst, Lithgow and Oberon. Mon–Fri 7am–5pm, Sat 8am–1pm.",
     contact_body)

# ---------------------------------------------------------------- thanks / 404
page("thanks.html", "Thanks for Your Enquiry | Bathurst Air Conditioning",
     "Thanks for contacting Bathurst Air Conditioning. We'll be in touch soon.",
     f'''
<section class="page-hero page-hero-tall">
  <div class="wrap">
    {eyebrow("Message sent", True)}
    <h1>Thanks, we've got your enquiry</h1>
    <p class="lede">Brett will get back to you as soon as he can. If it's urgent, give him a call on <a href="{TEL}">{PHONE}</a>.</p>
    <div class="btns"><a class="btn btn-yellow btn-lg" href="index.html">Back to home</a></div>
  </div>
</section>
''')
page("404.html", "Page Not Found | Bathurst Air Conditioning",
     "Sorry, that page couldn't be found. Head back to Bathurst Air Conditioning's home page.",
     f'''
<section class="page-hero page-hero-tall">
  <div class="wrap">
    {eyebrow("Error 404", True)}
    <h1>Sorry, that page has gone cold</h1>
    <p class="lede">The page you're after isn't here. Try the home page, or call Brett on <a href="{TEL}">{PHONE}</a>.</p>
    <div class="btns"><a class="btn btn-yellow btn-lg" href="index.html">Back to home</a></div>
  </div>
</section>
''')
print("built")

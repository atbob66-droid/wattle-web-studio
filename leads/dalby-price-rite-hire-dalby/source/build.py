#!/usr/bin/env python3
"""Generate the Dalby Price-Rite Hire site pages into site/.
Usage: python3 source/build.py site   (run from leads/dalby-price-rite-hire-dalby)
Re-running overwrites the HTML; run scripts/optimise_images.py and
scripts/selfhost_fonts.py afterwards.
"""
import json, sys
from pathlib import Path

OUT = Path(sys.argv[1])
DOM = "https://dalbyhire.com.au/"
PHONE = "0429 44 88 03"
TEL = "tel:+61429448803"
EMAIL = "admin@dalbyhire.com.au"
HOURS = "Mon&ndash;Fri 7:00 am &ndash; 5:00 pm"

I = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'check': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
 'tag': '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
 'shield': '<path d="M12 3 4 6v6c0 4.5 3.4 8.2 8 9 4.6-.8 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
 'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'wrench': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
 'truck': '<path d="M2 7h11v9H2zM13 10h4l4 3v3h-8"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
 'list': '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
 'map': '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
}

def ic(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'

NAV = [("index.html", "Home"), ("equipment.html", "Equipment"), ("rates.html", "Rates"),
       ("mechanical-services.html", "Mechanical services"), ("about.html", "About"), ("contact.html", "Contact")]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@800&family=Barlow:wght@400;600&display=swap">')

JSONLD = {
  "@context": "https://schema.org", "@type": "LocalBusiness",
  "name": "Dalby Price-Rite Hire", "alternateName": "Price-Rite Hire",
  "description": "Equipment hire in Dalby and nearby areas: skid steers, 1.7 to 8 ton excavators, Dingo mini loader, 5 ton tipper truck, rollers, forklift and VMS data signs, plus Dalby Heavy Diesel mobile mechanical services.",
  "url": DOM, "logo": DOM + "images/price-rite-logo.png", "image": DOM + "images/og-image.jpg",
  "telephone": "+61 429 448 803", "email": EMAIL,
  "address": {"@type": "PostalAddress", "postOfficeBoxNumber": "246", "addressLocality": "Dalby",
              "addressRegion": "QLD", "postalCode": "4405", "addressCountry": "AU"},
  "areaServed": "Dalby and nearby areas",
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "17:00"}],
  "slogan": "Save time and money, do it yourself!",
}

def page(fname, title, desc, body, extra=""):
    url = DOM if fname == "index.html" else DOM + fname
    nav = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a></li>' for h, t in NAV)
    ld = f'<script type="application/ld+json">{json.dumps(JSONLD, ensure_ascii=False)}</script>\n' if fname == "index.html" else ""
    html = f'''<!doctype html>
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
<meta property="og:image" content="{DOM}images/og-image.jpg">
<meta name="theme-color" content="#111111">
<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
{ld}{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap head-row">
    <a class="brand" href="index.html"><img src="images/price-rite-badge.png" alt="" width="103" height="95"><span class="brand-text"><span class="brand-top">Dalby</span><span class="brand-name">Price-Rite <b>Hire</b></span></span><span class="sr-only">, home</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{ic("menu")}<span>Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="btn btn-yellow head-call" href="{TEL}">{ic("phone")} {PHONE}</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="hazard" aria-hidden="true"></div>
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="images/price-rite-logo.png" alt="Dalby Price-Rite Hire" width="224" height="95" loading="lazy">
      <p class="foot-motto">Save time and money, do it yourself!</p>
      <p>Equipment hire for builders, tradespeople, construction projects and the home handyman in Dalby and nearby areas.</p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list">
        <li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
        <li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ic("clock")}<span>{HOURS}<br>Sat&ndash;Sun closed</span></li>
        <li>{ic("pin")}<span>PO Box 246, Dalby QLD 4405</span></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-nav">{nav}</ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>&copy; 2026 Dalby Price-Rite Hire &middot; Dalby Heavy Diesel &middot; Dalby, Queensland</p>
  </div>
</footer>
<div class="callbar" aria-label="Quick contact">
  <a href="{TEL}">{ic("phone")} Call {PHONE}</a>
  <a href="rates.html">{ic("tag")} Rates</a>
</div>
<script src="script.js" defer></script>
</body>
</html>
'''
    (OUT / fname).write_text(html)


def tag(amount, unit="/day", pre=""):
    p = f'<span class="tag-pre">{pre}</span>' if pre else ""
    return f'<span class="tag">{p}<span class="tag-amt">{amount}</span><span class="tag-unit">{unit}</span></span>'

def head(eyebrow, h2, intro="", cls=""):
    p = f'<p class="sec-intro">{intro}</p>' if intro else ""
    return f'<div class="sec-head {cls}"><p class="eyebrow">{eyebrow}</p><h2>{h2}</h2>{p}</div>'

def cta(title="Need a machine on site this week?", text="Ring to check availability for your dates. Weekend, weekly and long-term hire is available by arrangement."):
    return f'''<section class="cta">
  <div class="hazard" aria-hidden="true"></div>
  <div class="wrap cta-row">
    <div>
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-black btn-lg" href="{TEL}">{ic("phone")} Call {PHONE}</a>
      <a class="btn btn-line btn-lg" href="mailto:{EMAIL}">{ic("mail")} Email us</a>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- machines
CARDS = [
  ("skid-steers", "Skid steers", "toyota-sdk5-skid-steer", "Toyota SDK 5 skid steer", "Two sizes, the SDK 5 and SDK 8, with spreader bar, post hole borer, trencher and broom attachments.", "$220", "/day", "from"),
  ("excavators", "Excavators", "yanmar-vio80-8-ton-excavator", "Yanmar ViO80 8 ton excavator", "1.7 ton to 8 ton. All excavators meet mine and gas field specifications.", "$220", "/day", "from"),
  ("mini-loader", "Dingo mini loader", "dingo-trencher", "Red Dingo mini loader with trencher attachment", "Made locally in Dalby. Self-contained on a trailer, with post hole borer and trencher.", "$150", "/day", ""),
  ("tipper-truck", "5 ton tipper truck", "5-ton-tipper-truck", "White 5 ton tipper truck", "5 ton payload, air-conditioned cab, simple 5-speed and drop-side tailgates.", "$220", "/day", ""),
  ("rollers", "Rollers", "cat-cb563-roller", "CAT CB-563 smooth drum roller", "CAT smooth drum rollers, from the trailer-mounted CB-114 to the CB-563.", "$150", "/day", "from"),
  ("fork-lifts", "Forklift", "toyota-3-ton-forklift", "Toyota 3 ton forklift", "Toyota 3 ton, dual fuel (petrol and gas). Smaller units on request.", "$200", "/week", ""),
  ("data-signs", "VMS data sign", "vms-data-sign", "Solar VMS electronic data sign on a trailer", "Solar-charged, remotely updated, rated for 110 km/h roadside warnings and advertising.", "$380", "/week", ""),
]

cards = "".join(f'''<li class="m-card">
  <a href="equipment.html#{a}">
    <span class="m-photo"><img src="images/{img}.jpg" alt="{alt}"></span>
    <span class="m-body"><span class="m-name">{name}</span><span class="m-text">{txt}</span></span>
    {tag(amt, unit, pre)}
  </a>
</li>''' for a, name, img, alt, txt, amt, unit, pre in CARDS) + f'''<li class="m-card m-att">
  <a href="equipment.html#attachments">
    <span class="m-photo"><img src="images/post-hole-borer.jpg" alt="Post hole borer attachment on a skid steer"></span>
    <span class="m-body"><span class="m-name">Attachments</span><span class="m-text">Post hole borer, trencher and sweeper broom for the skid steers and Dingo; spreader bar at no charge.</span></span>
    {tag("$33&ndash;44", "/day")}
  </a>
</li>'''

index = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow eyebrow-y">Equipment hire &middot; Dalby &amp; nearby areas</p>
      <h1>Save time and money. <span>Do it yourself.</span></h1>
      <p class="lead">Skid steers, mini excavators, the Dingo, a 5 ton tipper, rollers, a forklift and data signs, for builders, tradies, construction jobs and the home handyman.</p>
      <div class="hero-actions">
        <a class="btn btn-yellow btn-lg" href="{TEL}">{ic("phone")} Call {PHONE}</a>
        <a class="btn btn-ghost btn-lg" href="rates.html">{ic("tag")} See daily rates</a>
      </div>
      <ul class="hero-facts">
        <li>{ic("shield")} All machines gas field compliant</li>
        <li>{ic("cal")} Weekend, weekly &amp; long-term hire</li>
        <li>{ic("clock")} {HOURS}</li>
      </ul>
    </div>
    <figure class="hero-fleet">
      <img src="images/fleet-lineup.jpg" alt="The Price-Rite Hire fleet: yellow Yanmar excavator, blue mini excavator and skid steer, red Dingo with auger, forklift, tipper truck and a roadwork data sign" width="696" height="504">
    </figure>
  </div>
</section>
<div class="hazard" aria-hidden="true"></div>

<section class="section paper">
  <div class="wrap">
    {head("The hire fleet", "Pick your machine", "Every machine on our yard, with its published hire rate. Attachments for the skid steers and Dingo are available for a small extra fee.")}
    <ul class="m-grid">{cards}</ul>
    <p class="note">Rates as published on our <a href="rates.html">rates page</a>; subject to change without notice. Weekly, long-term and multi-day discount rates on request.</p>
  </div>
</section>

<section class="section split-sec">
  <div class="wrap split">
    <div class="split-media">
      <figure class="photo-frame"><img src="images/dingo-on-trailer.jpg" alt="Red Dingo mini loader loaded on its own trailer with attachments, on a lawn" width="350" height="235"></figure>
      <figure class="photo-frame small"><img src="images/cat-cb114-roller.jpg" alt="Operator in hi-vis on a yellow CAT CB-114 roller finishing a footpath" width="225" height="221"></figure>
    </div>
    <div class="split-copy">
      <p class="eyebrow">Why hire from us</p>
      <h2>The right gear, well maintained, ready when you are</h2>
      <p>We&rsquo;ve built a great reputation as one of Dalby&rsquo;s most innovative and competitive equipment hire companies, by understanding what each customer needs to hire and aiming to exceed their expectations.</p>
      <ul class="ticks">
        <li>{ic("check")} A modern, ever-expanding range of well-maintained equipment</li>
        <li>{ic("check")} Specialised mini access equipment for tight sites</li>
        <li>{ic("check")} Excavators that meet mine and gas field specifications</li>
        <li>{ic("check")} The latest hydraulic attachments to get the job done</li>
      </ul>
      <a class="text-link" href="about.html">More about Price-Rite Hire {ic("arrow")}</a>
    </div>
  </div>
</section>

<section class="section dark dhd-band">
  <div class="wrap dhd-row">
    <div>
      <p class="eyebrow eyebrow-y">Also from us: Dalby Heavy Diesel</p>
      <h2>Mobile mechanical services for heavy machinery</h2>
      <p>Mining, agriculture, construction and transport. A mobile service that comes to you, wherever and whenever it&rsquo;s needed.</p>
      <a class="btn btn-yellow" href="mechanical-services.html">{ic("wrench")} Mechanical services</a>
    </div>
    <ul class="dhd-list">
      <li>Mechanical repairs to heavy machinery</li>
      <li>Servicing of heavy machinery</li>
      <li>Roadworthy certificates (machinery inspections)</li>
      <li>Field support</li>
      <li>Fleet maintenance</li>
    </ul>
  </div>
</section>
{cta()}'''

page("index.html", "Dalby Price-Rite Hire | Excavator, Skid Steer & Equipment Hire in Dalby",
     "Equipment hire in Dalby: skid steers, 1.7 to 8 ton excavators, Dingo mini loader, 5 ton tipper truck, rollers, forklift and data signs. Call 0429 44 88 03.",
     index)

# ---------------------------------------------------------------- equipment
def row(img, alt, name, text, rate_html, w, h, extra=""):
    return f'''<article class="eq-item">
  <div class="eq-photo"><img src="images/{img}.jpg" alt="{alt}" width="{w}" height="{h}"></div>
  <div class="eq-copy"><h3>{name}</h3><p>{text}</p>{extra}</div>
  <div class="eq-rate">{rate_html}</div>
</article>'''

ATT = [("spreader-bar", "Spreader bar", "Black spreader bar attachment", 608, 326),
       ("post-hole-borer", "Post hole borer", "Post hole borer auger fitted to a skid steer", 228, 228),
       ("trencher-attachment", "Trencher", "Digga trencher attachment", 323, 202),
       ("sweeper-broom", "Sweeper broom", "Cleana sweeper broom attachment by Digga", 608, 411)]
atts = "".join(f'<li><span class="att-photo"><img src="images/{i}.jpg" alt="{a}" width="{w}" height="{h}"></span><span>{n}</span></li>' for i, n, a, w, h in ATT)

quick = "".join(f'<li><a href="#{a}">{n}</a></li>' for a, n, *_ in CARDS)

equipment = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-y">Equipment</p>
    <h1>Our hire fleet</h1>
    <p class="lead">Dalby Price-Rite Hire offers a range of machinery and equipment, plus attachments for your convenience. Rates are per day unless marked otherwise.</p>
    <nav class="jump" aria-label="Jump to a machine"><ul>{quick}</ul></nav>
  </div>
</section>
<div class="hazard" aria-hidden="true"></div>

<section class="section paper eq">
  <div class="wrap">
    <div class="eq-group" id="skid-steers">
      {head("Skid steers", "Two sizes: SDK 5 and SDK 8", "Attachments for the skid steers are available on request for a minor additional fee.")}
      {row("toyota-sdk5-skid-steer", "Toyota SDK 5 skid steer with bucket", "Toyota SDK 5 skid steer", "Simple and easy to operate, giving you maximum muscle at your disposal. The compact model of the fleet, it&rsquo;s great for confined areas and is transported on its own trailer. Post hole borer, trencher and spreader bar attachments are available for the SDK 5.", tag("$220"), 406, 298)}
      {row("toyota-huski-sdk8-skid-steer", "Toyota Huski SDK 8 skid steer with bucket", "Toyota Huski SDK 8 skid steer", "Built for the job and made for the operator: a spacious cabin with low-vibration, low-fatigue controls for outstanding operator comfort. Class-leading visibility makes it the contractor&rsquo;s choice for larger jobs. Broom and spreader bar attachments are available for the SDK 8.", tag("$280"), 406, 298)}
      <div class="att" id="attachments">
        <h3>Attachments available</h3>
        <ul class="att-list">{atts}</ul>
      </div>
    </div>

    <div class="eq-group" id="excavators">
      {head("Excavators", "1.7 ton to 8 ton", "All excavators meet mine and gas field specifications.")}
      {row("yanmar-vio80-8-ton-excavator", "Yellow Yanmar ViO80 8 ton excavator", "8 ton excavator: Yanmar ViO80", "With features unmatched by any other model in its class, the Yanmar ViO80 has an air-conditioned cab and is the only true compact-radius machine in its weight division. A variety of buckets is available.", tag("$440"), 225, 282)}
      {row("3-ton-excavator-post-hole-borer", "Yellow 3 ton excavator fitted with a post hole borer", "3 ton excavator", "The great all-round machine: compact, with enough power for the biggest jobs, easily transported and easy to operate. Able to post hole bore.", tag("$240"), 200, 247)}
      {row("1-7-ton-excavator", "Blue 1.7 ton mini excavator", "1.7 ton excavator", "Compact yet powerful, and it can be transported on a trailer. Designed for limited site access, it suits everyone from the home handyman to the biggest contract job. It takes a post hole borer and fits through gateways as small as 1 metre wide.", tag("$220"), 225, 236)}
    </div>

    <div class="eq-group" id="mini-loader">
      {head("Mini loader", "Dingo mini loader")}
      {row("dingo-mini-loader", "Red Dingo mini loader with a bucket in front of a dirt pile", "Dingo mini loader", "The Dingo needs no introduction. Made locally in Dalby, it&rsquo;s the great outfit for all those DIY projects. Self-contained on a trailer with post hole borer and trencher attachments available, and easily transported. A must-have for home improvements.", tag("$150") + '<p class="eq-add">Post hole borer <b>$33</b> &middot; Trencher <b>$33</b> per day</p>', 280, 210)}
    </div>

    <div class="eq-group" id="tipper-truck">
      {head("Tipper truck", "5 ton tipper truck")}
      {row("5-ton-tipper-truck", "White 5 ton tipper truck", "5 ton tipper truck", "5 ton payload capacity with a simple 5-speed transmission. Air-conditioned cabin, easy to drive, with drop-side tailgates that make loading and unloading easier.", tag("$220"), 243, 178)}
    </div>

    <div class="eq-group" id="rollers">
      {head("Rollers", "CAT smooth drum rollers")}
      {row("cat-cb114-roller", "Yellow CAT CB-114 roller with operator on a footpath job", "CAT CB-114 roller", "Dual vibrating drums with water sprayers: a must-have on any roadway, footpath or driveway project. Easily transported to site on its own trailer, and provides the perfect finish to every job.", tag("$150"), 225, 221)}
      {row("cat-cb563-roller", "Yellow CAT CB-563 smooth drum roller on a gravel site", "CAT CB-563 roller", "The road builder&rsquo;s must-have. Air-conditioned cabin, variable pitch vibration modes and simple hydrostatic lever operation.", tag("P.O.A.", "", ""), 225, 245)}
    </div>

    <div class="eq-group" id="fork-lifts">
      {head("Forklift", "Toyota 3 ton forklift")}
      {row("toyota-3-ton-forklift", "Toyota 3 ton forklift", "Toyota 3 ton forklift", "Dual fuel, petrol and gas. Suspension seat coupled with a container mast. Smaller units are available on request. Long-term rental rates are available on request and by prior arrangement.", tag("$200", "/week"), 300, 227)}
    </div>

    <div class="eq-group" id="data-signs">
      {head("Data signs", "VMS data sign")}
      {row("vms-data-sign", "Solar-powered VMS data sign on a trailer showing Roadwork Ahead Detour", "VMS data sign", "Designed for maximum visibility, the VMS data sign is great for roadside warnings (110 km/h rating), advertising and general information. It can be updated from a remote server and charges by solar, so it&rsquo;s convenient wherever it&rsquo;s placed.", tag("$380", "/week"), 200, 305)}
    </div>
  </div>
</section>
{cta("Not sure which machine suits the job?", "Tell us what you&rsquo;re doing and where, and we&rsquo;ll point you to the right machine and attachments.")}'''

page("equipment.html", "Equipment for Hire in Dalby | Dalby Price-Rite Hire",
     "Skid steers (SDK 5, SDK 8), 1.7, 3 and 8 ton excavators, Dingo mini loader, 5 ton tipper truck, CAT rollers, Toyota forklift and VMS data signs for hire in Dalby.",
     equipment)

# ---------------------------------------------------------------- rates
RATES = [
  ("Skid steers", [("SDK 5 skid steer", "$220.00", [("Spreader bar", "$0.00"), ("Post hole borer", "$44.00"), ("Trencher", "$44.00")]),
                   ("SDK 8 skid steer", "$280.00", [("Spreader bar", "$0.00"), ("Sweeper broom", "P.O.A.")])]),
  ("Excavators", [("1.7 ton excavator", "$220.00", []), ("3 ton excavator", "$240.00", []), ("8 ton excavator", "$440.00", [])]),
  ("Mini loader", [("Dingo mini loader", "$150.00", [("Post hole borer", "$33.00"), ("Trencher", "$33.00")])]),
  ("Truck", [("Tipper truck", "$220.00", [])]),
  ("Rollers", [("CAT CB114 roller", "$150.00", []), ("CAT CB563 roller", "P.O.A.", [])]),
  ("Weekly hire", [("Data sign", "$380.00 per week", []), ("Toyota forklift", "$200.00 per week", [])]),
]
rows = ""
for grp, items in RATES:
    rows += f'<tbody><tr class="r-grp"><th colspan="2" scope="colgroup">{grp}</th></tr>'
    for m, r, att in items:
        rows += f'<tr><th scope="row">{m}</th><td>{r}</td></tr>'
        for a, ar in att:
            rows += f'<tr class="r-att"><th scope="row"><span>+ {a}</span></th><td>{ar}</td></tr>'
    rows += '</tbody>'

rates = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-y">Rates</p>
    <h1>Hire rates</h1>
    <p class="lead">Daily rates for every machine and attachment. Weekend hire rates are available. Weekly and long-term hire rates, as well as multi-day discount rates, are available on request and by prior arrangement only.</p>
  </div>
</section>
<div class="hazard" aria-hidden="true"></div>
<section class="section paper">
  <div class="wrap rate-wrap">
    <div class="rate-sheet">
      <table class="rates">
        <caption>Daily hire rates</caption>
        <thead><tr><th scope="col">Machine / attachment</th><th scope="col">Daily rate</th></tr></thead>
        {rows}
      </table>
      <p class="note">Please note these rates are subject to change without notice. P.O.A. = price on application.</p>
    </div>
    <aside class="rate-side">
      <h2>Book a machine</h2>
      <p>Call to check availability and lock in your dates, or ask about weekend, weekly and long-term rates.</p>
      <a class="btn btn-yellow btn-block" href="{TEL}">{ic("phone")} {PHONE}</a>
      <a class="btn btn-outline btn-block" href="contact.html">{ic("mail")} Send an enquiry</a>
      <ul class="side-list">
        <li>{ic("clock")} {HOURS}</li>
        <li>{ic("shield")} All machines gas field compliant</li>
      </ul>
    </aside>
  </div>
</section>'''

page("rates.html", "Hire Rates | Dalby Price-Rite Hire",
     "Daily hire rates for skid steers, excavators, Dingo mini loader, tipper truck and rollers, plus weekly rates for the forklift and data sign. Dalby Price-Rite Hire.",
     rates)

# ---------------------------------------------------------------- mechanical
mech = f'''<section class="page-hero dhd-hero">
  <div class="wrap dhd-hero-grid">
    <div>
      <p class="eyebrow eyebrow-y">Dalby Heavy Diesel</p>
      <h1>Mobile mechanical services for heavy machinery</h1>
      <p class="lead">Dalby Heavy Diesel offers mechanical services across a range of industries and areas. As a mobile service, we can provide assistance wherever and whenever it&rsquo;s required.</p>
      <div class="hero-actions">
        <a class="btn btn-yellow btn-lg" href="{TEL}">{ic("phone")} Call {PHONE}</a>
      </div>
    </div>
    <figure class="dhd-banner"><img src="images/dalby-heavy-diesel-banner.jpg" alt="Dalby Heavy Diesel: mining, agriculture, construction, transport. Field support unit. 0429 44 88 03" width="600" height="131"></figure>
  </div>
</section>
<div class="hazard" aria-hidden="true"></div>
<section class="section paper">
  <div class="wrap">
    {head("What we do", "Services offered")}
    <ol class="svc-list">
      <li><span class="svc-n">01</span><h3>Mechanical repairs</h3><p>Repairs to various types of heavy machinery.</p></li>
      <li><span class="svc-n">02</span><h3>Roadworthy certificates</h3><p>Machinery inspections.</p></li>
      <li><span class="svc-n">03</span><h3>Servicing</h3><p>Servicing of heavy machinery.</p></li>
      <li><span class="svc-n">04</span><h3>Field support</h3><p>A mobile field support unit that comes to the machine.</p></li>
      <li><span class="svc-n">05</span><h3>Fleet maintenance</h3><p>Ongoing maintenance for machinery fleets.</p></li>
    </ol>
  </div>
</section>
<section class="section sectors">
  <div class="wrap">
    <h2 class="sectors-h">Industries we work in</h2>
    <ul class="sector-list"><li>Mining</li><li>Agriculture</li><li>Construction</li><li>Transport</li></ul>
  </div>
</section>
{cta("Machine down?", "Call Dalby Heavy Diesel and tell us what you&rsquo;re working with and where it is.")}'''

page("mechanical-services.html", "Mobile Heavy Machinery Mechanic, Dalby | Dalby Heavy Diesel",
     "Dalby Heavy Diesel: mobile mechanical repairs, servicing, roadworthy certificates (machinery inspections), field support and fleet maintenance for heavy machinery.",
     mech)

# ---------------------------------------------------------------- about
about = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-y">About us</p>
    <h1>Equipment hire for Dalby and nearby areas</h1>
    <p class="lead">Here at Dalby Price-Rite Hire we stock a great range of equipment for builders, tradespeople and construction projects, plus everything for the home handyman and DIY renovator.</p>
  </div>
</section>
<div class="hazard" aria-hidden="true"></div>
<section class="section paper">
  <div class="wrap split">
    <div class="split-copy prose">
      <h2>Innovative, competitive, and focused on you</h2>
      <p>Dalby Price-Rite Hire has built a great reputation as one of Dalby&rsquo;s most innovative and competitive equipment hire companies. We&rsquo;ve done it by understanding our customers&rsquo; hire requirements and aiming to exceed their expectations.</p>
      <p>Our focus on a modern, ever-expanding range of well-maintained equipment means the right tools, equipment and knowledge are available whenever you need them.</p>
      <p>We have the greater Dalby area covered with our range of specialised mini access equipment, including mini bobcats, mini excavators, a 5 ton tipper truck, data signs, Dingos and the latest hydraulic attachments to get the job done.</p>
    </div>
    <div class="split-media">
      <figure class="photo-frame"><img src="images/dingo-mini-loader.jpg" alt="Red Dingo mini loader with bucket in front of a dirt pile" width="280" height="210"></figure>
    </div>
  </div>
</section>
<section class="section dark">
  <div class="wrap">
    <ul class="pillars">
      <li>{ic("shield", "i i-lg")}<h3>Safety first</h3><p>We strive for the highest level of safety, with all machines gas field compliant.</p></li>
      <li>{ic("wrench", "i i-lg")}<h3>Well maintained</h3><p>A modern, ever-expanding range of equipment, kept in good order.</p></li>
      <li>{ic("truck", "i i-lg")}<h3>Easy to move</h3><p>Compact machines on their own trailers, sized for tight sites and narrow gateways.</p></li>
    </ul>
  </div>
</section>
{cta()}'''

page("about.html", "About Us | Dalby Price-Rite Hire",
     "Dalby Price-Rite Hire stocks a great range of well-maintained, gas field compliant equipment for builders, tradespeople, construction and DIY in Dalby and nearby areas.",
     about)

# ---------------------------------------------------------------- contact
opts = "".join(f"<option>{n}</option>" for n in ["Not sure yet", "SDK 5 skid steer", "SDK 8 skid steer", "1.7 ton excavator", "3 ton excavator", "8 ton excavator", "Dingo mini loader", "Tipper truck", "Roller", "Forklift", "Data sign", "Mechanical services (Dalby Heavy Diesel)"])
contact = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-y">Contact</p>
    <h1>Book a machine or ask a question</h1>
    <p class="lead">The quickest way is a phone call. You can also email us or use the form, and we&rsquo;ll get back to you.</p>
  </div>
</section>
<div class="hazard" aria-hidden="true"></div>
<section class="section paper">
  <div class="wrap contact-grid">
    <div class="contact-card">
      <h2>Get in touch</h2>
      <ul class="c-list">
        <li>{ic("phone", "i i-lg")}<div><span class="c-lab">Mobile</span><a href="{TEL}">{PHONE}</a></div></li>
        <li>{ic("mail", "i i-lg")}<div><span class="c-lab">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{ic("clock", "i i-lg")}<div><span class="c-lab">Hours</span><span>{HOURS}<br>Sat&ndash;Sun closed</span></div></li>
        <li>{ic("pin", "i i-lg")}<div><span class="c-lab">Postal address</span><span>PO Box 246<br>Dalby QLD 4405</span></div></li>
        <li>{ic("map", "i i-lg")}<div><span class="c-lab">Service area</span><span>Dalby and nearby areas</span></div></li>
      </ul>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don&rsquo;t fill this out: <input name="bot-field"></label></p>
      <h2>Send an enquiry</h2>
      <div class="f-row">
        <p><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></p>
        <p><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></p>
      </div>
      <p><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></p>
      <div class="f-row">
        <p><label for="f-machine">Machine or service</label><select id="f-machine" name="machine">{opts}</select></p>
        <p><label for="f-dates">Dates needed</label><input id="f-dates" name="dates" placeholder="e.g. Sat 12 to Mon 14"></p>
      </div>
      <p><label for="f-msg">About the job</label><textarea id="f-msg" name="message" rows="5"></textarea></p>
      <p><button class="btn btn-yellow btn-lg" type="submit">Send enquiry {ic("arrow")}</button></p>
    </form>
  </div>
</section>'''

page("contact.html", "Contact Us | Dalby Price-Rite Hire",
     "Call Dalby Price-Rite Hire on 0429 44 88 03, email admin@dalbyhire.com.au or send an enquiry to book a skid steer, excavator, Dingo, tipper or roller in Dalby.",
     contact)

# ---------------------------------------------------------------- thanks / 404
thanks = f'''<section class="page-hero tall">
  <div class="wrap narrow">
    <p class="eyebrow eyebrow-y">Message sent</p>
    <h1>Thanks, we&rsquo;ve got your enquiry</h1>
    <p class="lead">We&rsquo;ll get back to you as soon as we can. If you need a machine in a hurry, give us a call.</p>
    <div class="hero-actions"><a class="btn btn-yellow btn-lg" href="{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn btn-ghost btn-lg" href="index.html">Back to home</a></div>
  </div>
</section>'''
page("thanks.html", "Thanks for Your Enquiry | Dalby Price-Rite Hire", "Thanks for contacting Dalby Price-Rite Hire. We'll get back to you soon.", thanks)

nf = f'''<section class="page-hero tall">
  <div class="wrap narrow">
    <p class="eyebrow eyebrow-y">Page not found</p>
    <h1>Sorry, that page isn&rsquo;t here</h1>
    <p class="lead">It may have moved when our website was updated. Try the equipment list or rates, or give us a call.</p>
    <div class="hero-actions"><a class="btn btn-yellow btn-lg" href="equipment.html">See the equipment</a><a class="btn btn-ghost btn-lg" href="{TEL}">{ic("phone")} {PHONE}</a></div>
  </div>
</section>'''
page("404.html", "Page Not Found | Dalby Price-Rite Hire", "This page couldn't be found. See Dalby Price-Rite Hire's equipment, rates and contact details.", nf)

(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{DOM if h == 'index.html' else DOM + h}</loc></url>\n" for h, _ in NAV) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n")
print("built")

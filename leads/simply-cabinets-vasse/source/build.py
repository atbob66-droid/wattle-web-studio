#!/usr/bin/env python3
"""Generates site/*.html for Simply Cabinets (shared header/footer)."""
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://simplycabinets.com.au/"
TEL = "tel:+61455533832"
PHONE = "0455 533 832"
EMAIL = "admin@simplycabinets.com.au"
ADDR = "19a Burler Drive, Vasse WA 6280"
MAPS = "https://www.google.com/maps/search/?api=1&query=19a+Burler+Drive+Vasse+WA+6280"


def svg(path):
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{path}</svg>'


PH = svg('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>')
ARR = svg('<path d="M5 12h14M13 6l6 6-6 6"/>')
PIN = svg('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>')
CLK = svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')
MAIL = svg('<rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3 7 9 6 9-6"/>')
TAPE = svg('<rect x="2" y="6" width="14" height="12" rx="2"/><circle cx="9" cy="12" r="3"/><path d="M16 15h6v3h-6M18 15v-2M20 15v-2"/>')
CHECK = svg('<path d="m5 12 4.5 4.5L19 7"/>')

NAV = [("index.html", "Home"), ("services.html", "What we make"), ("design.html", "Design &amp; renovate"),
       ("gallery.html", "Gallery"), ("about.html", "About"), ("contact.html", "Contact")]


def head(page, title, desc, og_img="kitchen-island-timber-ceiling.jpg", extra=""):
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
<meta property="og:image" content="{DOMAIN}images/{og_img}">
<meta name="theme-color" content="#b31b22">
<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500&display=swap">
<link rel="stylesheet" href="styles.css">{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap head-row">
    <a class="brand" href="index.html"><img src="images/logo.png" alt="Simply Cabinets, home" width="447" height="100"></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span>Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main"><ul>{nav}<li class="nav-call"><a class="btn btn-red btn-sm" href="{TEL}">{PH} {PHONE}</a></li></ul></nav>
  </div>
</header>
<main id="main">
"""


def foot():
    pages = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-top">
      <img class="foot-logo" src="images/logo-white.png" alt="Simply Cabinets" width="447" height="100" loading="lazy">
      <p>Family owned and operated cabinet makers based in Busselton. Custom kitchens, bathrooms, laundries, bench tops and alfresco kitchens for homes across south-west WA since 2004.</p>
    </div>
    <div class="foot-grid">
      <div><h2>Talk to us</h2><ul><li><a href="{TEL}">{PH} {PHONE}</a></li><li><a href="mailto:{EMAIL}">{MAIL} {EMAIL}</a></li><li><a href="{MAPS}" rel="noopener">{PIN} {ADDR}</a></li></ul></div>
      <div><h2>Hours</h2><ul class="hours-list"><li><span>Mon–Thurs</span><span>7am–3pm</span></li><li><span>Fridays</span><span>7am–1pm</span></li><li><span>Sat &amp; Sun</span><span>Closed</span></li></ul></div>
      <div><h2>Pages</h2><ul>{pages}</ul></div>
    </div>
    <div class="foot-legal"><span>&copy; 2026 Simply Cabinets</span><span>Member of the Housing Industry Association</span><span>Vasse &middot; Busselton &middot; South West WA</span></div>
  </div>
</footer>
<div class="callbar"><a href="{TEL}">{PH} Call {PHONE}</a><a href="contact.html">{TAPE} Free quote</a></div>
<script src="script.js" defer></script>
</body>
</html>
"""


def label(text):
    return f'<p class="label">{text}</p>'


def pic(name, alt, cls="", w=None):
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="images/{name}.jpg" alt="{alt}">'


def cta_band():
    return f"""
<section class="cta-band">
  <div class="wrap cta-grid">
    <div>
      {label("Free measure &amp; quote")}
      <h2>Tell us about your kitchen, bathroom or laundry</h2>
      <p>One of our designers will meet you at your home to talk through your ideas, take measurements and give you a quote.</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-red btn-lg" href="{TEL}">{PH} Call {PHONE}</a>
      <a class="btn btn-ghost-light btn-lg" href="contact.html">Send an enquiry {ARR}</a>
      <p class="cta-hours">{CLK} Mon–Thurs 7am–3pm &middot; Fri 7am–1pm</p>
    </div>
  </div>
</section>
"""


QUOTE = """<figure class="quote">
  <blockquote><p>We want to convey our appreciation for the quality of workmanship and professionalism that went into the installation of our new kitchen recently. All who have seen it have remarked on how good it looks. We are extremely pleased with the finished product and really appreciate Andrew’s sound advice when considering design options. We are delighted with the finished result and are very glad we selected Simply Cabinets.</p></blockquote>
  <figcaption>Errol &amp; Lyn <span>new kitchen</span></figcaption>
</figure>"""

# ---------------------------------------------------------------- index
jsonld = {
    "@context": "https://schema.org",
    "@type": "HomeAndConstructionBusiness",
    "name": "Simply Cabinets",
    "description": "Custom-built kitchens, bathrooms, laundries, bench tops and alfresco kitchens in Busselton and south-west WA.",
    "url": DOMAIN,
    "logo": DOMAIN + "images/logo.png",
    "image": DOMAIN + "images/kitchen-island-timber-ceiling.jpg",
    "telephone": "+61 455 533 832",
    "email": EMAIL,
    "foundingDate": "2004",
    "address": {"@type": "PostalAddress", "streetAddress": "19a Burler Drive", "addressLocality": "Vasse",
                "addressRegion": "WA", "postalCode": "6280", "addressCountry": "AU"},
    "areaServed": ["Busselton", "South West WA"],
    "memberOf": {"@type": "Organization", "name": "Housing Industry Association"},
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "07:00", "closes": "15:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "07:00", "closes": "13:00"},
    ],
}
LD = f'\n<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>'

ROOMS = [
    ("kitchens", "kitchen-white-shaker-pendants", "White shaker-style kitchen with an island bench and pendant lights", "Kitchens"),
    ("bathrooms", "bathroom-double-vanity", "Bathroom with a wall-hung double vanity and two vessel basins", "Bathrooms"),
    ("laundries", "laundry-butler-sink", "Laundry with a white butler sink and patterned tiled splashback", "Laundries"),
    ("alfresco", "alfresco-outdoor-kitchen", "Outdoor alfresco kitchen with a built-in barbecue and drinks fridge", "Alfresco kitchens"),
]
rooms_html = "".join(
    f'<li><a class="room" href="services.html#{a}">{pic(img, alt)}<span class="room-name">{n} {ARR}</span></a></li>' for a, img, alt, n in ROOMS)

index = head("index.html", "Simply Cabinets | Custom kitchens, bathrooms & laundries, Busselton",
             "Busselton cabinet makers since 2004. Custom-built kitchens, bathrooms, laundries, solid-surface bench tops and alfresco kitchens across south-west WA. Free measure and quote.", extra=LD) + f"""
<section class="hero">
  <div class="hero-copy">
    <p class="tagline">Simply stunning &ndash; simply unique</p>
    <h1>Custom kitchens, bathrooms and laundries, made in Busselton</h1>
    <p class="lead">One of Busselton’s most respected cabinet makers. We design, custom build and install quality cabinetry for kitchens, bathrooms, laundries, bench tops and alfresco kitchens across south-west WA.</p>
    <div class="hero-actions">
      <a class="btn btn-red btn-lg" href="{TEL}">{PH} Call {PHONE}</a>
      <a class="btn btn-line btn-lg" href="contact.html">{TAPE} Free measure &amp; quote</a>
    </div>
    <ul class="facts">
      <li><strong>2004</strong><span>established</span></li>
      <li><strong>HIA</strong><span>member</span></li>
      <li><strong>Family</strong><span>owned &amp; operated</span></li>
    </ul>
  </div>
  <div class="hero-photo">
    {pic("kitchen-island-timber-ceiling", "White kitchen with a long island bench under a raked timber-lined ceiling, built by Simply Cabinets")}
    <div class="ruler" aria-hidden="true"></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      {label("What we make")}
      <h2>Quality cabinetry for almost every room in your home</h2>
      <p>Whether you’re after a single piece or a complete renovation, we have the team and the know-how to deliver it to the highest industry standards.</p>
    </div>
    <ul class="rooms">{rooms_html}</ul>
    <p class="more-link"><a href="services.html">Also bench tops, home offices, entertainment units and clever storage {ARR}</a></p>
  </div>
</section>

<section class="section tint">
  <div class="wrap split">
    <div class="split-photo stack">
      {pic("kitchen-window-splashback-island", "Kitchen with a window splashback, island bench and stools under a timber ceiling")}
      {pic("vanity-stone-top", "Vanity with a stone-look top, wide drawers and a basin", "stack-small")}
    </div>
    <div class="split-copy">
      {label("Planning to renovate?")}
      <h2>Design, build, install and hand over: one team from start to finish</h2>
      <p>We provide complete renovation solutions: the design, custom build, installation and handover of your room. No matter what your style, traditional or contemporary, Simply Cabinets has the design team and the highly skilled craftspeople to create a solution that’s simply right for you.</p>
      <ol class="steps">
        <li><span class="n">01</span><div><h3>We come to you</h3><p>One of our experienced designers meets you at your home to talk through your ideas.</p></div></li>
        <li><span class="n">02</span><div><h3>Design it together</h3><p>Hardware, materials and finishes chosen with you, to suit your needs and your budget.</p></div></li>
        <li><span class="n">03</span><div><h3>Custom built and installed</h3><p>Built by our craftspeople, installed and handed over ready to use.</p></div></li>
      </ol>
      <a class="text-link" href="design.html">How our design process works {ARR}</a>
    </div>
  </div>
</section>

<section class="section quote-sec">
  <div class="wrap narrow">
    {label("From our customers")}
    {QUOTE}
  </div>
</section>

<section class="section dark">
  <div class="wrap">
    <div class="sec-head">
      {label("Clever storage")}
      <h2>The details you’ll use every day</h2>
      <p>Corner drawers, sink drawers, undermount sinks, appliance cupboards and display cabinets, with quality fittings from brands like Blum.</p>
    </div>
    <div class="storage">
      <figure>{pic("sink-drawer-organiser", "Stainless double sink with a timber chopping board above a pull-out sink drawer")}<figcaption>Sink drawer &amp; undermount sink</figcaption></figure>
      <figure>{pic("corner-drawers", "Corner drawers opening out of a grey kitchen corner")}<figcaption>Corner drawers</figcaption></figure>
      <figure>{pic("pull-out-under-sink", "Pull-out storage and bin under a kitchen sink")}<figcaption>Pull-out storage</figcaption></figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split rev">
    <div class="split-copy">
      {label("Bench tops")}
      <h2>Acrylic solid-surface bench tops, made by us</h2>
      <p>We also specialise in the manufacture of acrylic solid-surface bench tops, working with materials such as Corian, Staron, HI-MACS and Freestyle. Our cabinetry uses quality materials and fittings, including Polytec and Blum.</p>
      <ul class="brands" aria-label="Materials and hardware we use"><li>Corian</li><li>Staron</li><li>HI-MACS</li><li>Freestyle</li><li>Polytec</li><li>Blum</li></ul>
      <a class="text-link" href="services.html#bench-tops">More about bench tops {ARR}</a>
    </div>
    <div class="split-photo">
      {pic("kitchen-waterfall-island", "Kitchen with a white waterfall-edge island bench, pendant lights and timber floor")}
    </div>
  </div>
</section>
{cta_band()}
""" + foot()

# ---------------------------------------------------------------- services
def row(anchor, img, alt, lab, title, body, items=None, rev=False, extra_img=None):
    li = ""
    if items:
        li = '<ul class="ticks">' + "".join(f"<li>{CHECK} {x}</li>" for x in items) + "</ul>"
    ex = ""
    if extra_img:
        ex = pic(extra_img[0], extra_img[1], "stack-small")
    return f"""
<section class="section{' tint' if rev else ''}" id="{anchor}">
  <div class="wrap split{' rev' if rev else ''}">
    <div class="split-photo{' stack' if extra_img else ''}">{pic(img, alt)}{ex}</div>
    <div class="split-copy">
      {label(lab)}
      <h2>{title}</h2>
      {body}
      {li}
    </div>
  </div>
</section>"""


services = head("services.html", "Kitchens, bathrooms, laundries & bench tops | Simply Cabinets",
                "Custom kitchens, bathrooms, laundries, alfresco kitchens, home offices, entertainment units and acrylic solid-surface bench tops, designed and built by Simply Cabinets in Busselton.",
                og_img="kitchen-white-shaker-pendants.jpg") + f"""
<section class="page-hero">
  <div class="wrap">
    {label("What we make")}
    <h1>Kitchens, bathrooms, laundries and more</h1>
    <p class="lead">Simply Cabinets can transform your kitchen, bathroom or laundry into a totally new and exciting room, with a unique blend of style, efficiency and functionality. We combine your ideas and your needs with high-quality materials to create cabinetry that matches your lifestyle, and your budget.</p>
    <nav class="jump" aria-label="On this page"><a href="#kitchens">Kitchens</a><a href="#bathrooms">Bathrooms</a><a href="#laundries">Laundries</a><a href="#alfresco">Alfresco</a><a href="#office-living">Office &amp; living</a><a href="#bench-tops">Bench tops</a><a href="#storage">Storage &amp; hardware</a></nav>
  </div>
  <div class="ruler" aria-hidden="true"></div>
</section>
""" + row("kitchens", "kitchen-white-shaker-pendants", "White shaker-style kitchen with island bench, black range and pendant lights", "Kitchens",
          "Custom-built kitchens, traditional or contemporary",
          "<p>Every kitchen is designed around your ideas, your needs and your budget, from a classic shaker-style kitchen to a sleek contemporary island. We design it, custom build it and install it.</p>",
          ["Design consultation at your home", "Islands, pantries and appliance cupboards", "Display cabinets and open shelving", "Solid-surface bench tops made by us"],
          extra_img=("kitchen-black-white-island", "Kitchen with a black-fronted island, white bench tops and stainless appliances")) \
    + row("bathrooms", "bathroom-double-vanity", "Bathroom with a wall-hung white double vanity and two vessel basins", "Bathrooms &amp; ensuites",
          "Vanities and bathroom cabinetry",
          "<p>Wall-hung or floor-standing vanities, double basins, drawers and storage built to fit your bathroom or ensuite exactly, with bench tops to suit.</p>",
          ["Single and double vanities", "Floating, wall-hung designs", "Solid-surface and stone-look tops"], rev=True,
          extra_img=("ensuite-floating-vanity", "Ensuite with a floating timber-look vanity and large mirror")) \
    + row("laundries", "laundry-butler-sink", "Laundry with a white butler sink, mixer tap and patterned tiles", "Laundries",
          "Laundries, designed to fit",
          "<p>Laundry cabinetry and bench tops designed to fit your space and the way you use it, finished to the same standard as your kitchen.</p>") \
    + row("alfresco", "alfresco-bbq-pizza-oven", "Alfresco kitchen with a built-in barbecue, pizza oven and white cabinetry", "Alfresco kitchens",
          "Outdoor kitchens for entertaining",
          "<p>Alfresco kitchens designed and built for entertaining outdoors, with room for your barbecue, a drinks fridge and plenty of bench space.</p>", rev=True,
          extra_img=("alfresco-outdoor-kitchen", "Outdoor kitchen with charcoal cabinets, barbecue and drinks fridge")) \
    + row("office-living", "entertainment-unit", "Built-in entertainment unit with open shelving beside a fireplace", "Office &amp; living",
          "Home offices, entertainment units and bars",
          "<p>Cabinetry for the rest of the house: built-in desks and office storage, entertainment units, display cabinets and bars with wine storage.</p>",
          extra_img=("home-office", "Home office with a built-in corner desk and timber-look cupboards")) \
    + row("bench-tops", "corian-waterfall-bench", "Kitchen island with a white Corian waterfall bench top", "Bench tops",
          "Acrylic solid-surface bench tops",
          "<p>We specialise in the manufacture of acrylic solid-surface bench tops for kitchens, bathrooms, laundries and alfresco areas, using materials including:</p>",
          ["Corian", "Staron", "HI-MACS", "Freestyle"], rev=True,
          extra_img=("staron-bench-kitchen", "Kitchen with a Staron bench top and island")) \
    + row("storage", "sink-drawer-white", "White pull-out sink drawer with an organiser under a double sink", "Storage &amp; hardware",
          "Drawer systems, doors and clever storage",
          "<p>Good cabinetry is as much about what’s inside. We use quality fittings, including Blum drawer systems and Polytec doors and panels, and can build in:</p>",
          ["Corner drawers and sink drawers", "Undermount sinks", "Concorde units", "Appliance cupboards and display cabinets", "Cutlery drawers"],
          extra_img=("cutlery-drawers", "Open cutlery drawer above a deep drawer in a white kitchen")) \
    + cta_band() + foot()

# ---------------------------------------------------------------- design
design = head("design.html", "Design & renovation process | Simply Cabinets Busselton",
              "How Simply Cabinets works: an initial meeting at your home, design with your choice of hardware, materials and finishes, then custom build, installation and handover across south-west WA.",
              og_img="kitchen-window-splashback-island.jpg") + f"""
<section class="page-hero">
  <div class="wrap">
    {label("Design &amp; renovate")}
    <h1>It all begins with a conversation at your place</h1>
    <p class="lead">Whether you’re looking to refurbish your home, resurface your kitchen or fit out your bathroom or laundry, we have the skills and expertise to turn your ideas into reality.</p>
  </div>
  <div class="ruler" aria-hidden="true"></div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="split-photo">{pic("kitchen-window-splashback-island", "Kitchen with a window splashback, island bench and stools under a timber ceiling")}</div>
    <div class="split-copy">
      {label("How it works")}
      <h2>From first meeting to handover</h2>
      <ol class="steps">
        <li><span class="n">01</span><div><h3>Get in touch</h3><p>Call us on <a href="{TEL}">{PHONE}</a> or send an enquiry to arrange an initial meeting.</p></div></li>
        <li><span class="n">02</span><div><h3>We meet at your home</h3><p>One of our experienced designers comes to you to discuss your ideas and measure up. Measure and quote are free.</p></div></li>
        <li><span class="n">03</span><div><h3>Design to your needs and budget</h3><p>We work closely with you to decide hardware, materials and finishes, taking into account your requirements and your budget, to develop a design that ticks all the right boxes.</p></div></li>
        <li><span class="n">04</span><div><h3>Built, installed, handed over</h3><p>Our craftspeople custom build your cabinetry, then install it and hand over the finished room.</p></div></li>
      </ol>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="wrap">
    <div class="sec-head">
      {label("Who we work with")}
      <h2>Homeowners, new homebuilders, renovators and developers</h2>
      <p>If you’re building a new home, renovating or developing, you can rely on Simply Cabinets to get the job done to the highest industry standards.</p>
    </div>
    <div class="trio">
      <div><h3>New homes</h3><p>Kitchens, bathrooms, laundries and alfresco kitchens designed and built for your new build.</p></div>
      <div><h3>Renovations</h3><p>Complete renovation solutions: design, custom build, installation and handover of your room.</p></div>
      <div><h3>Single pieces</h3><p>Whether you’re after a single piece, like a vanity, an entertainment unit or a new bench top, or a whole room, we have the team and the know-how.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap gallery-strip">
    {pic("kitchen-island-patterned-splashback", "Kitchen island with timber-look bar stools and a patterned tile splashback")}
    {pic("kitchen-lit-island", "Kitchen with a lit island bench and white cabinetry")}
    {pic("bar-wine-storage", "Bar with wine racks, glass-front fridges and a brick-look feature wall")}
  </div>
</section>
{cta_band()}
""" + foot()

# ---------------------------------------------------------------- gallery
GAL = [
    ("Kitchens", [
        ("kitchen-island-timber-ceiling", "White kitchen with a long island under a raked timber ceiling"),
        ("kitchen-white-u-shape", "White U-shaped kitchen with timber floor"),
        ("kitchen-glass-splashback", "Kitchen with a pale blue glass splashback and wine fridge"),
        ("kitchen-island-patterned-splashback", "Kitchen island with a patterned tile splashback"),
        ("kitchen-black-white-island", "Kitchen with a black island and white bench tops"),
        ("kitchen-black-island", "Black and white kitchen with a large island"),
        ("kitchen-waterfall-island", "Waterfall-edge island with pendant lights"),
        ("kitchen-island-wine-rack", "Grey kitchen island with built-in wine racks"),
        ("kitchen-grey-island", "Grey kitchen with a white island and rangehood"),
        ("kitchen-timber-look-galley", "Timber-look kitchen with patterned tile splashback"),
        ("kitchen-black-white", "Kitchen with black lower cabinets and white bench tops"),
        ("kitchen-white-bench-black-overheads", "White L-shaped bench with black overhead cupboards"),
        ("kitchen-grey-gloss", "Grey gloss kitchen with a double fridge"),
        ("kitchen-waterfall-bench", "White kitchen with a waterfall bench and plantation shutters"),
        ("kitchen-black-splashback", "Kitchen with a black splashback and grey cabinets"),
        ("kitchen-teal-splashback", "Kitchen with a teal glass splashback and wine fridge"),
        ("kitchen-lit-island", "Kitchen island with blue under-bench lighting"),
        ("kitchen-bbq-wall", "Kitchen with a stone feature wall and built-in barbecue"),
    ]),
    ("Bathrooms &amp; laundries", [
        ("bathroom-double-vanity", "Wall-hung double vanity with vessel basins"),
        ("ensuite-floating-vanity", "Ensuite with a floating timber-look vanity"),
        ("vanity-stone-top", "Vanity with stone-look top and wide drawers"),
        ("bathroom-white-vanity", "White double vanity with drawers"),
        ("laundry-butler-sink", "Laundry with a butler sink and patterned tiles"),
    ]),
    ("Alfresco &amp; living", [
        ("alfresco-outdoor-kitchen", "Outdoor kitchen with barbecue and drinks fridge"),
        ("alfresco-bbq-pizza-oven", "Alfresco kitchen with barbecue and pizza oven"),
        ("bar-wine-storage", "Bar with wine racks and glass-front fridges"),
        ("entertainment-unit", "Built-in entertainment unit beside a fireplace"),
        ("home-office", "Home office with a built-in corner desk"),
    ]),
    ("Storage &amp; details", [
        ("sink-drawer-organiser", "Sink with chopping board above a sink drawer"),
        ("corner-drawers", "Corner drawers in a grey kitchen"),
        ("pull-out-under-sink", "Pull-out storage under a sink"),
        ("sink-drawer-white", "White sink drawer with organiser"),
        ("cutlery-drawers", "Cutlery drawer and deep drawer"),
        ("corian-waterfall-bench", "Corian waterfall bench top"),
    ]),
]
gal_html = ""
for i, (t, items) in enumerate(GAL):
    figs = "".join(f'<li><a href="images/{n}.jpg">{pic(n, a)}</a></li>' for n, a in items)
    gal_html += f'<section class="gal-group"><h2>{t} <span>{len(items)} photos</span></h2><ul class="gal">{figs}</ul></section>'

gallery = head("gallery.html", "Gallery of kitchens, bathrooms & laundries | Simply Cabinets",
               "Photos of kitchens, bathrooms, laundries, alfresco kitchens and storage designed and built by Simply Cabinets in Busselton and the South West.",
               og_img="kitchen-black-white-island.jpg") + f"""
<section class="page-hero">
  <div class="wrap">
    {label("Gallery")}
    <h1>Our work around the South West</h1>
    <p class="lead">A selection of kitchens, bathrooms, laundries and alfresco areas we’ve designed, built and installed. Tap any photo to see it larger.</p>
  </div>
  <div class="ruler" aria-hidden="true"></div>
</section>
<div class="wrap gal-wrap">{gal_html}</div>
{cta_band()}
""" + foot()

# ---------------------------------------------------------------- about
about = head("about.html", "About Simply Cabinets | Busselton cabinet makers since 2004",
             "Established in 2004, Simply Cabinets is a family owned and operated Busselton cabinet maker and member of the Housing Industry Association.",
             og_img="bathroom-double-vanity.jpg") + f"""
<section class="page-hero">
  <div class="wrap">
    {label("About us")}
    <h1>A family business, building in Busselton since 2004</h1>
    <p class="lead">Established in 2004, Simply Cabinets has grown to become one of Busselton’s most sought-after cabinet makers.</p>
  </div>
  <div class="ruler" aria-hidden="true"></div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="split-copy">
      <p>We design and custom build quality cabinets for kitchens, bathrooms, laundries and alfresco areas. We also specialise in the manufacture of acrylic solid-surface bench tops. For those planning to renovate, we provide complete solutions, overseeing every stage of the project from the initial design concept through to completion.</p>
      <p>As a member of the Housing Industry Association, Simply Cabinets is committed to delivering projects to the highest industry standards. We only use quality materials and fittings, and employ a dedicated team of highly skilled craftspeople with extensive experience in the cabinet making industry.</p>
      <p>Simply Cabinets is family owned and operated, based in Busselton, and provides professional cabinet making services throughout south-west WA. Our commitment is to work with you to provide the very best products and service.</p>
      <ul class="facts facts-row">
        <li><strong>2004</strong><span>established</span></li>
        <li><strong>HIA</strong><span>member</span></li>
        <li><strong>South West</strong><span>WA, from Busselton</span></li>
      </ul>
    </div>
    <div class="split-photo stack">
      {pic("kitchen-white-u-shape", "White U-shaped kitchen with timber floor and overhead cupboards")}
      {pic("ensuite-floating-vanity", "Ensuite with a floating timber-look vanity", "stack-small")}
    </div>
  </div>
</section>

<section class="section tint quote-sec">
  <div class="wrap narrow">
    {label("From our customers")}
    {QUOTE}
  </div>
</section>
{cta_band()}
""" + foot()

# ---------------------------------------------------------------- contact
contact = head("contact.html", "Contact Simply Cabinets | Free measure & quote, Vasse WA",
               "Call Simply Cabinets on 0455 533 832 or send an enquiry for a free measure and quote. 19a Burler Drive, Vasse WA. Open Mon–Thurs 7am–3pm, Fri 7am–1pm.",
               og_img="kitchen-glass-splashback.jpg") + f"""
<section class="page-hero">
  <div class="wrap">
    {label("Contact us")}
    <h1>Book your free measure and quote</h1>
    <p class="lead">Busselton’s professional cabinet makers for total kitchen, laundry and bathroom solutions. We welcome your enquiries.</p>
  </div>
  <div class="ruler" aria-hidden="true"></div>
</section>

<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <a class="big-phone" href="{TEL}">{PH} {PHONE}</a>
      <ul class="info-list">
        <li>{MAIL}<div><h2>Email</h2><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{PIN}<div><h2>Address</h2><p>19a Burler Drive<br>Vasse, Busselton WA 6280</p><a class="text-link" href="{MAPS}" rel="noopener">Get directions {ARR}</a></div></li>
        <li>{CLK}<div><h2>Opening hours</h2>
          <table class="hours"><tbody>
            <tr><th scope="row">Monday–Thursday</th><td>7am – 3pm</td></tr>
            <tr><th scope="row">Friday</th><td>7am – 1pm</td></tr>
            <tr><th scope="row">Saturday &amp; Sunday</th><td>Closed</td></tr>
          </tbody></table></div></li>
      </ul>
    </div>
    <div class="form-card">
      <h2>Send us an enquiry</h2>
      <p>Tell us a little about your project and we’ll be in touch.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="field"><label for="f-name">Name <span aria-hidden="true">*</span></label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field-row">
          <div class="field"><label for="f-email">Email <span aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="f-phone">Phone <span aria-hidden="true">*</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
        </div>
        <div class="field"><label for="f-subject">Subject</label><input id="f-subject" name="subject" type="text" placeholder="e.g. New kitchen, Dunsborough"></div>
        <div class="field"><label for="f-desc">Description</label><textarea id="f-desc" name="description" rows="5"></textarea></div>
        <button class="btn btn-red btn-lg" type="submit">Send enquiry {ARR}</button>
        <p class="small">Fields marked * are required.</p>
      </form>
    </div>
  </div>
</section>
""" + foot()

# ---------------------------------------------------------------- thanks / 404
thanks = head("thanks.html", "Thanks for your enquiry | Simply Cabinets",
              "Thanks for contacting Simply Cabinets. We'll be in touch about your project soon.") + f"""
<section class="page-hero tall">
  <div class="wrap narrow">
    {label("Message sent")}
    <h1>Thanks, we’ve got your enquiry</h1>
    <p class="lead">We’ll be in touch soon. If it’s urgent, call us on <a href="{TEL}">{PHONE}</a> (Mon–Thurs 7am–3pm, Fri 7am–1pm).</p>
    <p><a class="btn btn-red" href="gallery.html">Browse the gallery {ARR}</a></p>
  </div>
  <div class="ruler" aria-hidden="true"></div>
</section>
""" + foot()

notfound = head("404.html", "Page not found | Simply Cabinets",
                "Sorry, that page couldn't be found. Find custom kitchens, bathrooms and laundries from Simply Cabinets, Busselton.") + f"""
<section class="page-hero tall">
  <div class="wrap narrow">
    {label("404")}
    <h1>Sorry, that page doesn’t measure up</h1>
    <p class="lead">The page you were looking for isn’t here. Try the home page, our gallery, or give us a call on <a href="{TEL}">{PHONE}</a>.</p>
    <p><a class="btn btn-red" href="index.html">Back to home {ARR}</a></p>
  </div>
  <div class="ruler" aria-hidden="true"></div>
</section>
""" + foot()

for name, html in [("index.html", index), ("services.html", services), ("design.html", design), ("gallery.html", gallery),
                   ("about.html", about), ("contact.html", contact), ("thanks.html", thanks), ("404.html", notfound)]:
    (SITE / name).write_text(html)

(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{DOMAIN}{'' if p == 'index.html' else p}</loc></url>\n" for p in ["index.html", "services.html", "design.html", "gallery.html", "about.html", "contact.html"]) + "</urlset>\n")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
print("built")

#!/usr/bin/env python3
"""Generates site/*.html for ACS Interiors (Juno's build script; not deployed)."""
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.acsinteriors.com.au/"
PHONE = "(03) 9338 4398"
TEL = "tel:+61393384398"
EMAIL = "enquiries@acsinteriors.com.au"
MAPS = "https://www.google.com/maps/search/?api=1&query=ACS+Interiors+19+Webb+Road+Airport+West+VIC+3042"

NAV = [
    ("index.html", "Home"),
    ("kitchens.html", "Kitchens"),
    ("bathrooms-laundries.html", "Bathrooms &amp; laundries"),
    ("wardrobes-furniture.html", "Robes &amp; furniture"),
    ("commercial.html", "Commercial"),
    ("flat-pack.html", "Flat pack"),
    ("about.html", "About"),
    ("contact.html", "Contact"),
]

ICON = {
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "quote": '<path d="M4 4h16v12H8l-4 4z"/><path d="M8 9h8M8 12h5"/>',
    "check": '<path d="m5 12 4.5 4.5L19 7"/>',
    "fax": '<path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="9" rx="2"/><path d="M7 15h10v6H7z"/>',
}


def i(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON[name]}</svg>'


# Their logo wordmark rebuilt as SVG paths (squared, rounded-corner letters), white on their orange.
def wordmark():
    c, r = 1.6, 4
    g = {
        "A": (22, f"M{c},20 V{c+r} Q{c},{c} {c+r},{c} H{22-c-r} Q{22-c},{c} {22-c},{c+r} V20 M-3,11.2 H{22-c}"),
        "C": (21, f"M21,{c} H{c+r} Q{c},{c} {c},{c+r} V{20-c-r} Q{c},{20-c} {c+r},{20-c} H21"),
        "S": (21, f"M21,{c} H{c+r} Q{c},{c} {c},{c+r} V6.2 Q{c},10 {c+r},10 H{21-c-r} Q{21-c},10 {21-c},13.8 V{20-c-r} Q{21-c},{20-c} {21-c-r},{20-c} H0"),
        "I": (3.2, f"M{c},0 V20"),
        "N": (21, f"M{c},20 V{c+r} Q{c},{c} {c+r},{c} H{21-c-r} Q{21-c},{c} {21-c},{c+r} V20"),
        "T": (20, f"M0,{c} H20 M10,{c} V20"),
        "E": (20, f"M20,{c} H{c+r} Q{c},{c} {c},{c+r} V{20-c-r} Q{c},{20-c} {c+r},{20-c} H20 M{c},10 H17"),
        "R": (21, f"M{c},20 V{c+r} Q{c},{c} {c+r},{c} H{21-c-r} Q{21-c},{c} {21-c},{c+r} V6.4 Q{21-c},10.2 {21-c-r},10.2 H{c} M12,10.2 L{21-c},20"),
        "O": (21, f"M{c+r},{c} H{21-c-r} Q{21-c},{c} {21-c},{c+r} V{20-c-r} Q{21-c},{20-c} {21-c-r},{20-c} H{c+r} Q{c},{20-c} {c},{20-c-r} V{c+r} Q{c},{c} {c+r},{c} Z"),
    }
    x, parts = 3.0, []
    for ch in "ACS INTERIORS":
        if ch == " ":
            x += 9
            continue
        w, d = g[ch]
        parts.append(f'<path transform="translate({x:.1f} 0)" d="{d}"/>')
        x += w + 5.5
    width = x - 5.5 + 1
    return (f'<svg class="wm" viewBox="-1 -1 {width+2:.0f} 33" aria-hidden="true" fill="none" stroke="currentColor" '
            f'stroke-width="3.2">{"".join(parts)}<text x="{width:.0f}" y="31" text-anchor="end" fill="currentColor" stroke="none" '
            f'font-family="Saira, Arial, sans-serif" font-weight="600" font-size="7.4" letter-spacing="1.5">COMMERCIAL &amp; DOMESTIC JOINERY</text></svg>')


WM = wordmark()


def logo():
    return (f'<a class="brand" href="index.html"><span class="sr">ACS Interiors, home</span>'
            f'{WM}</a>')


def head(page, title, desc, extra=""):
    url = DOMAIN if page == "index.html" else DOMAIN + page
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
<meta name="theme-color" content="#1f2326">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Saira:wght@500;600;700&amp;family=Source+Sans+3:wght@400;600&amp;display=swap">
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(page):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == page else ""}>{t}</a></li>' for h, t in NAV
    )
    return f"""<header class="site-head">
  <div class="wrap head-in">
    {logo()}
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{items}</ul></nav>
    <div class="head-cta"><a class="head-phone" href="{TEL}">{i("phone")}<span>{PHONE}</span></a><a class="btn btn-orange" href="contact.html#quote">Request a quote</a></div>
  </div>
</header>
<main id="main">
"""


def footer():
    links = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV[1:])
    return f"""</main>
<footer class="site-foot">
  <div class="board-edge" aria-hidden="true"></div>
  <div class="wrap foot-grid">
    <div class="foot-brand">
      {logo()}
      <p>High quality cabinetry, joinery and interior fit-outs: designed, made and installed by second-generation cabinet makers.</p>
    </div>
    <div>
      <h2 class="foot-h">Visit the showroom</h2>
      <p>19 Webb Road<br>Airport West VIC 3042</p>
      <p><a class="link-light" href="{MAPS}" target="_blank" rel="noopener">Get directions</a></p>
    </div>
    <div>
      <h2 class="foot-h">Talk to us</h2>
      <p>Phone <a class="link-light" href="{TEL}">{PHONE}</a><br>Fax (03) 9338 8009<br><a class="link-light" href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p>Mon&ndash;Fri 8.00am&ndash;4.30pm<br>After hours &amp; Saturday by appointment</p>
    </div>
    <div>
      <h2 class="foot-h">What we make</h2>
      <ul class="foot-links">{links}</ul>
    </div>
  </div>
  <div class="wrap foot-base"><p>&copy; 2026 ACS Interiors Pty Ltd. Commercial &amp; domestic joinery, Airport West, Melbourne.</p></div>
</footer>
<div class="callbar"><a href="{TEL}">{i("phone")}<span>Call</span></a><a href="contact.html#quote">{i("quote")}<span>Get a quote</span></a></div>
<script src="script.js" defer></script>
</body>
</html>
"""


def page_hero(kicker, h1, lead, img=None, alt=""):
    pic = ""
    if img:
        pic = f'<div class="ph-img edge"><img src="images/{img}.jpg" alt="{alt}"></div>'
    return f"""<section class="page-hero{' has-img' if img else ''}">
  <div class="wrap ph-in">
    <div class="ph-text">
      <p class="kicker"><span>{kicker}</span></p>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="btns"><a class="btn btn-orange" href="contact.html#quote">Request a quote {i("arrow")}</a><a class="btn btn-ghost-light" href="{TEL}">{i("phone")}<span>{PHONE}</span></a></div>
    </div>
    {pic}
  </div>
</section>
<div class="board-edge" aria-hidden="true"></div>
"""


def gallery(items, label):
    figs = "".join(
        f'<li><figure><img src="images/{f}.jpg" alt="{a}"><figcaption>{a}</figcaption></figure></li>'
        for f, a in items
    )
    return f'<ul class="gallery" aria-label="{label}">{figs}</ul>'


def cta(h="Planning something?", p="Call us, email or send a few details and measurements and we&rsquo;ll be in touch about a quote. You&rsquo;re welcome to visit the Airport West showroom too."):
    return f"""<section class="cta">
  <div class="wrap cta-in edge-l">
    <div><h2>{h}</h2><p>{p}</p></div>
    <div class="btns"><a class="btn btn-orange btn-lg" href="contact.html#quote">Request a quote {i("arrow")}</a><a class="btn btn-ghost-light btn-lg" href="{TEL}">{i("phone")}<span>{PHONE}</span></a></div>
  </div>
</section>
"""


def related(cur):
    opts = [("kitchens.html", "Kitchens", "kitchen-waterfall-island-dark"),
            ("bathrooms-laundries.html", "Bathrooms &amp; laundries", "vanity-dark-timber"),
            ("wardrobes-furniture.html", "Robes &amp; furniture", "living-room-wall-unit"),
            ("commercial.html", "Commercial", "food-court-pendants-bench")]
    lis = "".join(
        f'<li><a href="{h}"><img src="images/{im}.jpg" alt=""><span>{t} {i("arrow")}</span></a></li>'
        for h, t, im in opts if h != cur)
    return f"""<section class="section related">
  <div class="wrap"><h2 class="h3">More of our work</h2><ul class="rel">{lis}</ul></div>
</section>
"""


def write(name, html):
    (SITE / name).write_text(html, encoding="utf-8")


# ---------------------------------------------------------------- index
JSONLD = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","name":"ACS Interiors","legalName":"ACS Interiors Pty Ltd","description":"Commercial and domestic joinery: kitchens, bathrooms, laundries, wardrobes, furniture, commercial fit-outs and DIY flat pack cabinets, designed, manufactured and installed in Airport West, Melbourne.","url":"https://www.acsinteriors.com.au/","telephone":"+61 3 9338 4398","faxNumber":"+61 3 9338 8009","email":"enquiries@acsinteriors.com.au","foundingDate":"2005","image":"https://www.acsinteriors.com.au/images/og-image.jpg","logo":"https://www.acsinteriors.com.au/apple-touch-icon.png","address":{"@type":"PostalAddress","streetAddress":"19 Webb Road","addressLocality":"Airport West","addressRegion":"VIC","postalCode":"3042","addressCountry":"AU"},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"16:30"}]}</script>
"""

CATS = [
    ("kitchens.html", "Kitchens", "Islands, waterfall stone benchtops, gloss and timber finishes, pantries and integrated appliances.", "kitchen-timber-island-stone", "A timber veneer kitchen island with a stone waterfall benchtop"),
    ("bathrooms-laundries.html#bathrooms", "Bathrooms &amp; vanities", "Floating, timber and two-pac vanities made to suit the room.", "vanity-floating-timber", "A floating timber vanity with a white top"),
    ("bathrooms-laundries.html#laundries", "Laundries", "Stacked machine towers, tall storage and bench space that works hard.", "laundry-white-cabinets", "A white laundry with a long bench and tall cupboard"),
    ("wardrobes-furniture.html#wardrobes", "Wardrobes", "Built-in robes and linen cupboards in painted and timber finishes.", "wardrobe-white-shaker", "White shaker-style built-in wardrobe doors"),
    ("wardrobes-furniture.html#furniture", "Furniture", "Wall units, TV cabinets, sideboards, bookcases, desks and shelving.", "living-room-wall-unit", "A living room wall unit with a long low cabinet and fireplace"),
    ("commercial.html", "Commercial", "Food court and caf&eacute; fit-outs, banquettes, seating, counters and partitions.", "food-court-pendants-bench", "A timber food court bench under woven pendant lights"),
]

cards = "".join(
    f'<li><a class="card" href="{h}"><span class="card-img"><img src="images/{im}.jpg" alt="{alt}"></span><span class="card-body"><span class="card-t">{t}</span><span class="card-d">{d}</span><span class="card-go">See the work {i("arrow")}</span></span></a></li>'
    for h, t, d, im, alt in CATS)

index = head("index.html", "ACS Interiors | Kitchens, Bathrooms &amp; Custom Joinery, Airport West Melbourne",
             "Second-generation cabinet makers in Airport West: kitchens, bathrooms, laundries, wardrobes, furniture and commercial joinery, designed, made and installed. Call (03) 9338 4398.",
             JSONLD) + header("index.html") + f"""<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-text">
      <p class="kicker"><span>Airport West &middot; Melbourne &middot; Est. 2005</span></p>
      <h1>High quality cabinetry, joinery and interior fit-outs</h1>
      <p class="lead">Second-generation cabinet makers designing, making and installing kitchens, bathrooms, laundries, robes, furniture and commercial joinery.</p>
      <div class="btns"><a class="btn btn-orange btn-lg" href="contact.html#quote">Request a quote {i("arrow")}</a><a class="btn btn-ghost-light btn-lg" href="{TEL}">{i("phone")}<span>{PHONE}</span></a></div>
    </div>
    <figure class="hero-img edge"><img src="images/hero-white-kitchen-pendants.jpg" alt="A white kitchen with a stone island bench, timber stools and three pendant lights"></figure>
  </div>
  <div class="wrap">
    <ul class="hero-facts">
      <li><strong>2005</strong><span>ACS Interiors established</span></li>
      <li><strong>40+ years</strong><span>of family cabinet making behind it</span></li>
      <li><strong>Design &middot; make &middot; install</strong><span>one team, start to finish</span></li>
    </ul>
  </div>
</section>
<div class="board-edge" aria-hidden="true"></div>
<section class="section">
  <div class="wrap">
    <div class="sec-head"><p class="kicker kicker-dark"><span>What we make</span></p><h2>Joinery for every room, and for business</h2><p>From a family kitchen to a shopping centre food court, everything is built with the same precision machinery and old style craftsmanship.</p></div>
    <ul class="cards">{cards}</ul>
  </div>
</section>
<section class="split board">
  <div class="wrap split-in">
    <div class="split-img edge"><img src="images/kitchen-waterfall-island-dark.jpg" alt="A white kitchen with a dark timber island under a thick white waterfall benchtop"></div>
    <div class="split-text">
      <p class="kicker kicker-dark"><span>Our company</span></p>
      <h2>A family tradition, carried on</h2>
      <p>ACS Interiors was established in 2005, but the heritage of the business began over 40 years ago. As second-generation cabinet makers, <strong>Charles and Adrian</strong> continue the tradition their father began: designing, manufacturing and installing high quality cabinetry, joinery and interior fit-outs.</p>
      <p>With their wealth of experience and up to date precision machinery, the business has grown while keeping their father&rsquo;s old style craftsmanship and service.</p>
      <a class="text-link" href="about.html">More about ACS Interiors {i("arrow")}</a>
    </div>
  </div>
</section>
<section class="section steps-sec">
  <div class="wrap">
    <div class="sec-head"><p class="kicker kicker-dark"><span>How it works</span></p><h2>One team from first sketch to final fit</h2></div>
    <ol class="steps">
      <li><span class="step-n">01</span><h3>Design</h3><p>Talk through your space and how you use it, in the Airport West showroom or by appointment after hours and on Saturdays.</p></li>
      <li><span class="step-n">02</span><h3>Manufacture</h3><p>Cabinetry and joinery made to measure on up to date precision machinery, with the care of a family trade.</p></li>
      <li><span class="step-n">03</span><h3>Install</h3><p>The same people who made it fit it, so it goes in properly and finishes the way it was drawn.</p></li>
    </ol>
  </div>
</section>
<section class="dark-band">
  <div class="wrap band-in">
    <div class="band-text">
      <p class="kicker"><span>Beyond the gallery</span></p>
      <h2>Outdoor kitchens, architectural and commercial joinery</h2>
      <p>Their combined expertise goes well beyond the photos here: outdoor kitchens, architectural and commercial joinery, plus tables, banquettes, seating and partitions.</p>
      <a class="btn btn-orange" href="commercial.html">Commercial joinery {i("arrow")}</a>
    </div>
    <div class="band-img edge"><img src="images/food-court-joinery-wide.jpg" alt="A shopping centre food court with white tables, timber chairs and a long central bench"></div>
  </div>
</section>
<section class="section flat-tease">
  <div class="wrap tease-in">
    <svg class="flat-svg" viewBox="0 0 240 160" aria-hidden="true"><g fill="#fff" stroke="#1f2326" stroke-width="2"><rect x="18" y="20" width="70" height="110" rx="2"/><rect x="98" y="20" width="70" height="110" rx="2"/><rect x="178" y="60" width="50" height="70" rx="2"/></g><g fill="#f49021"><rect x="18" y="20" width="5" height="110"/><rect x="98" y="20" width="5" height="110"/><rect x="178" y="60" width="4" height="70"/></g><g fill="#1f2326" font-family="Saira, sans-serif" font-weight="700" font-size="16"><text x="46" y="80">A</text><text x="126" y="80">B</text><text x="196" y="100">C</text></g><g fill="#9aa0a6"><circle cx="30" cy="34" r="2.5"/><circle cx="30" cy="116" r="2.5"/><circle cx="110" cy="34" r="2.5"/><circle cx="110" cy="116" r="2.5"/><circle cx="188" cy="72" r="2.5"/><circle cx="188" cy="118" r="2.5"/></g></svg>
    <div>
      <p class="kicker kicker-dark"><span>DIY flat pack</span></p>
      <h2>Prefer to put it together yourself?</h2>
      <p>Custom made, high quality flat pack kitchens, laundries, vanities and robes, made to fit your space and budget: pre-drilled, pre-edged, clearly labelled and supplied with all the hardware.</p>
      <a class="text-link" href="flat-pack.html">How flat pack works {i("arrow")}</a>
    </div>
  </div>
</section>
<section class="visit">
  <div class="wrap visit-in">
    <div class="visit-text">
      <p class="kicker"><span>Visit the showroom</span></p>
      <h2>19 Webb Road, Airport West</h2>
      <table class="hours"><caption class="sr">Showroom hours</caption><tbody><tr><th scope="row">Monday &ndash; Friday</th><td>8.00am &ndash; 4.30pm</td></tr><tr><th scope="row">After hours &amp; Saturday</th><td>By appointment</td></tr></tbody></table>
      <div class="btns"><a class="btn btn-orange" href="contact.html#quote">Request a quote {i("arrow")}</a><a class="btn btn-ghost-light" href="{MAPS}" target="_blank" rel="noopener">{i("pin")}<span>Get directions</span></a></div>
    </div>
    <ul class="visit-list">
      <li>{i("phone")}<span><a href="{TEL}">{PHONE}</a></span></li>
      <li>{i("mail")}<span><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
      <li>{i("fax")}<span>Fax (03) 9338 8009</span></li>
      <li>{i("pin")}<span>19 Webb Road, Airport West VIC 3042</span></li>
    </ul>
  </div>
</section>
""" + footer()
write("index.html", index)

# ---------------------------------------------------------------- kitchens
K = [("kitchen-island-white-pendants", "White island kitchen with timber stools and pendant lights"),
     ("kitchen-timber-island-stone", "Timber veneer island with a stone waterfall benchtop"),
     ("kitchen-dark-tall-pantry", "Tall dark pantry wall with built-in ovens"),
     ("kitchen-galley-gloss-white", "Gloss white galley kitchen with a garden window"),
     ("kitchen-window-splashback", "Window splashback behind a white bench with copper pendants"),
     ("kitchen-long-island-stools", "Long white island with timber stools in an open plan room"),
     ("kitchen-stone-waterfall-dark", "Stone waterfall island with dark cabinetry"),
     ("kitchen-open-shelving-dark", "Dark open shelving above a white benchtop"),
     ("kitchen-white-integrated-ovens", "White kitchen with integrated ovens and a double fridge space"),
     ("kitchen-timber-drawers-island", "Island of timber drawers under a granite benchtop"),
     ("kitchen-integrated-fridge", "Integrated fridge behind a tall dark door"),
     ("kitchen-classic-cream", "Classic cream kitchen with raised panel doors and a dark benchtop"),
     ("kitchen-white-drawers-rangehood", "White drawers under a cooktop and stainless rangehood"),
     ("kitchen-stone-island-tiles", "Stone island with dark panels on a tiled floor"),
     ("kitchen-classic-white-l-shape", "White L-shaped kitchen with raised panel doors")]
write("kitchens.html", head("kitchens.html", "Custom Kitchens Melbourne | ACS Interiors, Airport West",
      "Custom kitchens designed, made and installed by ACS Interiors in Airport West: islands, waterfall stone benchtops, gloss, two-pac and timber finishes. Call (03) 9338 4398.")
      + header("kitchens.html")
      + page_hero("Kitchens", "Kitchens made for the way you cook and live",
                  "Designed, manufactured and installed by second-generation cabinet makers. A selection of our kitchens: islands and waterfall benchtops, gloss white and dark finishes, timber veneers and classic raised panel doors.",
                  "kitchen-waterfall-island-dark", "A white kitchen with a dark island under a white waterfall benchtop")
      + f'<section class="section"><div class="wrap"><div class="sec-head"><h2>Recent kitchens</h2><p>Every kitchen is made to measure, so no two are the same.</p></div>{gallery(K, "Kitchen photos")}</div></section>'
      + cta("Planning a new kitchen?") + related("kitchens.html") + footer())

# ---------------------------------------------------------------- bathrooms & laundries
B = [("vanity-floating-timber", "Floating timber vanity with a white top"),
     ("vanity-double-basin", "Long double-basin vanity with white drawers"),
     ("vanity-dark-timber", "Dark timber vanity with a black stone top"),
     ("vanity-white-drawers", "White vanity with drawers and a square basin"),
     ("vanity-timber-stone-top", "Timber vanity with a stone top and wall mirror"),
     ("vanity-timber-tall", "Timber vanity with drawers and cupboards")]
L = [("laundry-white-cabinets", "White laundry with a long bench and tall cupboard"),
     ("laundry-stacked-tower", "Stacked washer and dryer tower beside a laundry sink"),
     ("laundry-cupboards-tower", "Laundry with overhead cupboards and a machine tower")]
write("bathrooms-laundries.html", head("bathrooms-laundries.html", "Bathroom Vanities &amp; Laundries | ACS Interiors, Airport West",
      "Made-to-measure bathroom vanities and laundry cabinetry by ACS Interiors, Airport West Melbourne: floating, timber and white vanities, stacked machine towers and storage.")
      + header("bathrooms-laundries.html")
      + page_hero("Bathrooms &amp; laundries", "Vanities and laundries, made to fit",
                  "Bathroom and laundry joinery designed, made and installed to suit the room: floating and floor-standing vanities, timber and white finishes, machine towers and tall storage.",
                  "floating-timber-vanity-wide", "A floating timber vanity with a white top and a wide mirror")
      + f'<section class="section" id="bathrooms"><div class="wrap"><div class="sec-head"><p class="kicker kicker-dark"><span>Bathrooms</span></p><h2>Vanities</h2></div>{gallery(B, "Bathroom vanity photos")}</div></section>'
      + f'<section class="section board" id="laundries"><div class="wrap laundry-in"><div class="sec-head"><p class="kicker kicker-dark"><span>Laundries</span></p><h2>Laundries</h2><p>Benches, sinks, overhead cupboards and towers that stack the washer and dryer to save floor space.</p></div>{gallery(L, "Laundry photos")}</div></section>'
      + cta("Updating a bathroom or laundry?") + related("bathrooms-laundries.html") + footer())

# ---------------------------------------------------------------- robes & furniture
W = [("wardrobe-white-shaker", "White shaker-style built-in wardrobe"),
     ("wardrobe-timber-doors", "Built-in wardrobe with timber veneer doors"),
     ("wardrobe-white-linen", "White linen cupboard beside timber joinery")]
F = [("living-room-wall-unit", "Living room wall unit with a low cabinet and fireplace"),
     ("tv-wall-white", "White TV wall with a dark shelf and tall storage"),
     ("sideboard-timber", "Timber sideboard with drawers and cupboards"),
     ("low-cabinet-flap-open", "Low grey cabinet with a flap door open"),
     ("bookcase-timber", "Timber bookcase with adjustable shelves"),
     ("floating-shelves-desk", "Floating timber shelves above a wall desk"),
     ("tv-unit-long-white", "Long white TV unit"),
     ("study-desk-shelves", "Timber study desk with drawers and shelves"),
     ("sideboard-plywood", "Plywood sideboard with open shelves"),
     ("tv-cabinet-white-panels", "White TV cabinet with louvred panels"),
     ("tv-cabinet-timber-panels", "Timber TV cabinet below a projector screen"),
     ("fireplace-surround", "White fireplace surround"),
     ("low-cabinet-grey", "Low grey cabinet on timber floors")]
write("wardrobes-furniture.html", head("wardrobes-furniture.html", "Built-in Wardrobes &amp; Custom Furniture | ACS Interiors Melbourne",
      "Built-in wardrobes, linen cupboards, wall units, TV cabinets, sideboards, bookcases and desks, made to measure by ACS Interiors in Airport West, Melbourne.")
      + header("wardrobes-furniture.html")
      + page_hero("Robes &amp; furniture", "Wardrobes, wall units and furniture",
                  "Built-in robes and made-to-measure furniture: TV and wall units, sideboards, bookcases, desks and shelving, in painted, two-pac and timber finishes.",
                  "tv-unit-wide", "A white wall unit with a dark shelf for the television")
      + f'<section class="section" id="wardrobes"><div class="wrap robes-in"><div class="sec-head"><p class="kicker kicker-dark"><span>Wardrobes</span></p><h2>Built-in robes</h2><p>Robes and linen cupboards built into the room, floor to ceiling.</p></div>{gallery(W, "Wardrobe photos")}</div></section>'
      + f'<section class="section board" id="furniture"><div class="wrap"><div class="sec-head"><p class="kicker kicker-dark"><span>Furniture</span></p><h2>Furniture and wall units</h2></div>{gallery(F, "Furniture photos")}</div></section>'
      + cta() + related("wardrobes-furniture.html") + footer())

# ---------------------------------------------------------------- commercial
C = [("cafe-banquette-seating", "Caf&eacute; banquette seating with timber panels and white tables"),
     ("food-court-dining", "Food court dining area with timber and glass joinery"),
     ("food-court-feature-wall", "Food court feature wall of timber and glass panels"),
     ("food-court-curved-bench", "Long curved timber bench in a food court"),
     ("food-court-pendants-bench", "Timber communal bench under woven pendant lights"),
     ("commercial-servery-unit", "Timber and stainless steel servery unit"),
     ("recycling-station", "Timber recycling station with labelled openings"),
     ("banquette-row", "Row of upholstered banquettes with white tables"),
     ("washroom-vanity-bench", "Commercial washroom vanity bench"),
     ("leather-ottoman-seat", "Upholstered ottoman seat in a shopping centre"),
     ("timber-desk-waterfall", "Timber waterfall desk")]
write("commercial.html", head("commercial.html", "Commercial Joinery &amp; Fit-outs | ACS Interiors Melbourne",
      "Commercial joinery and interior fit-outs by ACS Interiors: food court and caf&eacute; joinery, banquettes, seating, tables, counters, partitions and architectural joinery.")
      + header("commercial.html")
      + page_hero("Commercial", "Commercial joinery and interior fit-outs",
                  "Architectural and commercial joinery for food courts, caf&eacute;s and public spaces: tables, banquettes, seating, servery units and partitions, built to stand up to heavy daily use.",
                  "food-court-tables", "A shopping centre food court with white tables, timber chairs and woven pendant lights")
      + f'<section class="section"><div class="wrap"><div class="sec-head"><h2>Commercial work</h2><p>Precision machinery lets us produce consistent joinery across large fit-outs while keeping the detail right.</p></div>{gallery(C, "Commercial joinery photos")}</div></section>'
      + cta("Have a commercial project?", "Send us the drawings or a description of the job and we&rsquo;ll be in touch to talk it through and quote.")
      + related("commercial.html") + footer())

# ---------------------------------------------------------------- flat pack
write("flat-pack.html", head("flat-pack.html", "DIY Flat Pack Kitchens, Laundries &amp; Robes | ACS Interiors",
      "Custom made DIY flat pack kitchens, laundries, vanities and robes from ACS Interiors in Airport West: pre-drilled, pre-edged, labelled, with all hardware supplied.")
      + header("flat-pack.html")
      + page_hero("DIY flat pack", "Custom made flat pack, ready to assemble",
                  "High quality flat pack options made to fit your space and budget. Whether it&rsquo;s a kitchen, laundry, vanity or robe, it comes to you ready to put together.")
      + f"""<section class="section">
  <div class="wrap fp-in">
    <div>
      <h2>What you get</h2>
      <ul class="ticks">
        <li>{i("check")}<span><strong>Made to measure</strong> to fit your space and budget</span></li>
        <li>{i("check")}<span><strong>Pre-drilled and pre-edged</strong> panels</span></li>
        <li>{i("check")}<span><strong>Clearly labelled</strong> to help you assemble it</span></li>
        <li>{i("check")}<span><strong>All the hardware</strong> you need to assemble the cabinets</span></li>
        <li>{i("check")}<span><strong>Stone or laminate benchtops</strong> and splashbacks can be organised too</span></li>
      </ul>
      <h3>Available for</h3>
      <ul class="chips"><li>Kitchens</li><li>Laundries</li><li>Vanities</li><li>Robes</li></ul>
    </div>
    <figure class="fp-fig">
      <svg viewBox="0 0 360 300" role="img" aria-labelledby="fpt"><title id="fpt">Diagram: flat pack panels, each pre-edged, pre-drilled and labelled</title>
        <g fill="#fff" stroke="#1f2326" stroke-width="2"><rect x="20" y="30" width="110" height="200" rx="2"/><rect x="150" y="30" width="110" height="200" rx="2"/><rect x="280" y="110" width="60" height="120" rx="2"/><rect x="20" y="250" width="320" height="30" rx="2"/></g>
        <g fill="#f49021"><rect x="20" y="30" width="7" height="200"/><rect x="150" y="30" width="7" height="200"/><rect x="280" y="110" width="6" height="120"/><rect x="20" y="250" width="320" height="6"/></g>
        <g fill="#9aa0a6"><circle cx="42" cy="50" r="4"/><circle cx="42" cy="210" r="4"/><circle cx="108" cy="50" r="4"/><circle cx="108" cy="210" r="4"/><circle cx="172" cy="50" r="4"/><circle cx="172" cy="210" r="4"/><circle cx="238" cy="50" r="4"/><circle cx="238" cy="210" r="4"/><circle cx="298" cy="128" r="4"/><circle cx="298" cy="212" r="4"/></g>
        <g font-family="Saira, sans-serif" font-weight="700" fill="#1f2326"><text x="66" y="140" font-size="30">A</text><text x="196" y="140" font-size="30">B</text><text x="302" y="180" font-size="22">C</text><text x="170" y="273" font-size="15">D</text></g>
      </svg>
      <figcaption>Every panel edged, drilled and labelled before it leaves us.</figcaption>
    </figure>
  </div>
</section>
""" + cta("Want a flat pack price?", "Call or email with your measurements (a rough sketch is fine) and tell us what you&rsquo;d like, and we&rsquo;ll talk you through the options.")
      + footer())

# ---------------------------------------------------------------- about
write("about.html", head("about.html", "About ACS Interiors | Second-Generation Cabinet Makers, Airport West",
      "ACS Interiors was established in 2005, with a family cabinet making heritage of over 40 years. Charles and Adrian design, make and install cabinetry, joinery and fit-outs.")
      + header("about.html")
      + page_hero("About us", "Second-generation cabinet makers",
                  "ACS Interiors was established in 2005, but the heritage of the business began over 40 years ago.",
                  "sideboard-timber", "A timber sideboard in warm afternoon light")
      + f"""<section class="section">
  <div class="wrap about-in">
    <div class="prose">
      <h2>Our company</h2>
      <p>As second-generation cabinet makers, <strong>Charles and Adrian</strong> have continued the tradition their father began: designing, manufacturing and installing high quality cabinetry, joinery and interior fit-outs.</p>
      <p>Their combined expertise extends beyond the gallery on this site to other joinery work, including outdoor kitchens, architectural and commercial joinery, and joinery for tables, banquettes, seating and partitions.</p>
      <p>With their wealth of experience and up to date precision machinery, the business has grown while still keeping their father&rsquo;s old style craftsmanship and service.</p>
    </div>
    <aside class="facts edge-l">
      <h2 class="h3">At a glance</h2>
      <dl>
        <div><dt>Established</dt><dd>2005</dd></div>
        <div><dt>Family heritage</dt><dd>Over 40 years</dd></div>
        <div><dt>Run by</dt><dd>Charles and Adrian</dd></div>
        <div><dt>We</dt><dd>Design, manufacture and install</dd></div>
        <div><dt>Showroom</dt><dd>19 Webb Road, Airport West</dd></div>
      </dl>
    </aside>
  </div>
</section>
<section class="section board">
  <div class="wrap">
    <div class="sec-head"><h2>Quality, design and service</h2></div>
    <ul class="pillars">
      <li><h3>Quality</h3><p>Precision machinery and old style craftsmanship, in the same workshop.</p></li>
      <li><h3>Design</h3><p>Every job is designed for its space, from a single vanity to a food court.</p></li>
      <li><h3>Service</h3><p>A family business: the people who design it are the people who make and install it.</p></li>
    </ul>
  </div>
</section>
""" + cta() + related("about.html") + footer())

# ---------------------------------------------------------------- contact
write("contact.html", head("contact.html", "Contact ACS Interiors | Showroom &amp; Quotes, Airport West VIC",
      "Contact ACS Interiors: 19 Webb Road, Airport West VIC 3042. Phone (03) 9338 4398, enquiries@acsinteriors.com.au. Showroom open Mon to Fri 8.00am to 4.30pm.")
      + header("contact.html")
      + f"""<section class="page-hero">
  <div class="wrap ph-in">
    <div class="ph-text">
      <p class="kicker"><span>Contact</span></p>
      <h1>Talk to us about your project</h1>
      <p class="lead">Call, email or send a message to request a quote. You&rsquo;re welcome to visit the showroom during the week, or by appointment after hours and on Saturdays.</p>
    </div>
  </div>
</section>
<div class="board-edge" aria-hidden="true"></div>
<section class="section">
  <div class="wrap contact-in">
    <div class="contact-details">
      <ul class="visit-list dark">
        <li>{i("phone")}<span><strong>Phone</strong><a href="{TEL}">{PHONE}</a></span></li>
        <li>{i("mail")}<span><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
        <li>{i("fax")}<span><strong>Fax</strong>(03) 9338 8009</span></li>
        <li>{i("pin")}<span><strong>Showroom</strong>19 Webb Road, Airport West VIC 3042<br><a href="{MAPS}" target="_blank" rel="noopener">Get directions</a></span></li>
      </ul>
      <h2 class="h3">Showroom hours</h2>
      <table class="hours light"><caption class="sr">Showroom hours</caption><tbody><tr><th scope="row">Monday &ndash; Friday</th><td>8.00am &ndash; 4.30pm</td></tr><tr><th scope="row">After hours &amp; Saturday</th><td>By appointment</td></tr></tbody></table>
    </div>
    <div class="form-card edge-l" id="quote">
      <h2>Send a message or request a quote</h2>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="f-row"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
        <div class="f-two">
          <div class="f-row"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="f-row"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        </div>
        <div class="f-two">
          <div class="f-row"><label for="f-suburb">Suburb</label><input id="f-suburb" name="suburb" autocomplete="address-level2"></div>
          <div class="f-row"><label for="f-type">What is it for?</label><select id="f-type" name="project"><option>Kitchen</option><option>Bathroom / vanity</option><option>Laundry</option><option>Wardrobes</option><option>Furniture</option><option>Commercial joinery</option><option>DIY flat pack</option><option>Something else</option></select></div>
        </div>
        <div class="f-row"><label for="f-msg">Tell us about the job</label><textarea id="f-msg" name="message" rows="5" placeholder="Rough sizes, finishes you like, timing"></textarea></div>
        <button class="btn btn-orange btn-lg" type="submit">Send message {i("arrow")}</button>
      </form>
    </div>
  </div>
</section>
""" + footer())

# ---------------------------------------------------------------- thanks + 404
for name, title, h1, p in [
    ("thanks.html", "Thanks for your message | ACS Interiors", "Thanks, we&rsquo;ve got your message",
     "We&rsquo;ll be in touch soon. If it&rsquo;s urgent, call us on the number below during showroom hours."),
    ("404.html", "Page not found | ACS Interiors", "Sorry, that page isn&rsquo;t here",
     "The page may have moved. Try the menu above, or head back to the home page."),
]:
    write(name, head(name, title, "ACS Interiors, commercial and domestic joinery in Airport West, Melbourne. Call (03) 9338 4398.")
          + header(name)
          + f"""<section class="page-hero short">
  <div class="wrap ph-in"><div class="ph-text">
    <p class="kicker"><span>ACS Interiors</span></p>
    <h1>{h1}</h1>
    <p class="lead">{p}</p>
    <div class="btns"><a class="btn btn-orange" href="index.html">Back to home {i("arrow")}</a><a class="btn btn-ghost-light" href="{TEL}">{i("phone")}<span>{PHONE}</span></a></div>
  </div></div>
</section>
<div class="board-edge" aria-hidden="true"></div>
""" + footer())
print("ok")

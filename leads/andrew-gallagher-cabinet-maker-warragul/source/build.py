#!/usr/bin/env python3
"""Build Andrew Gallagher Cabinet Maker site pages into ../site."""
from pathlib import Path
import json

B = Path(__file__).resolve().parent
SITE = B.parent / "site"
DOMAIN = "https://www.agcabinets.com.au"
NAME = "Andrew Gallagher Cabinet Maker"
PHONE = "(03) 5623 6637"
TEL = "tel:+61356236637"
EMAIL = "reception@agcabinets.com.au"
ADDR1, ADDR2 = "14 Cadby Court", "Warragul VIC 3820"
MAPS = "https://www.google.com/maps/search/?api=1&query=Andrew+Gallagher+Cabinet+Maker+14+Cadby+Court+Warragul+VIC+3820"
ABN = "69 077 672 676"
YEAR = 2026

IMGS = {}
GROUPS = {}
for line in (B / "images.tsv").read_text().splitlines():
    src, dst, alt, grp = line.split("\t")
    IMGS[dst] = alt
    GROUPS.setdefault(grp, []).append(dst)

NAV = [
    ("index.html", "Home"),
    ("kitchens.html", "Kitchens"),
    ("bathrooms.html", "Bathrooms"),
    ("laundries-robes.html", "Laundries &amp; robes"),
    ("services.html", "Services"),
    ("about.html", "About"),
    ("contact.html", "Contact"),
]

I = {
    "phone": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
    "mail": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "pin": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
    "clock": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "arrow": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "check": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
    "ext": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>',
}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif&amp;family=Manrope:wght@400;600;700&amp;display=swap">')

WORDMARK = ('<span class="wm"><span class="wm-name">Andrew Gallagher</span>'
            '<span class="wm-sub">Cabinet Maker &middot; Warragul</span></span>')


def img(name, cls="", alt=None):
    c = f' class="{cls}"' if cls else ""
    a = IMGS[name] if alt is None else alt
    return f'<img src="images/{name}" alt="{a}"{c}>'


def head(page, title, desc, extra=""):
    url = f"{DOMAIN}/{'' if page == 'index.html' else page}"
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
<meta property="og:image" content="{DOMAIN}/images/og-image.jpg">
<meta name="theme-color" content="#1f2124">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="{NAME}, home">{WORDMARK}</a>
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main">
      <ul>
{nav_items(page)}
      </ul>
    </nav>
    <a class="btn btn-dark head-call" href="{TEL}">{I['phone']}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
"""


def nav_items(page):
    out = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == page else ""
        out.append(f'        <li><a href="{href}"{cur}>{label}</a></li>')
    return "\n".join(out)


HOURS = [("Monday", "7:00am &ndash; 3:30pm"), ("Tuesday", "7:00am &ndash; 3:30pm"),
         ("Wednesday", "7:00am &ndash; 3:30pm"), ("Thursday", "7:00am &ndash; 3:30pm"),
         ("Friday", "7:00am &ndash; 1:00pm"), ("Saturday &amp; Sunday", "Closed"),
         ("Public holidays", "Closed")]

FOOT = f"""</main>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      {WORDMARK}
      <p>Kitchens, bathrooms, laundries, robes, benchtops and storage &mdash; for renovations and new homes in Warragul, South East Melbourne and surrounding areas.</p>
    </div>
    <div>
      <h2 class="foot-h">Showroom &amp; factory</h2>
      <ul class="foot-list">
        <li>{I['phone']}<a href="{TEL}">{PHONE}</a></li>
        <li>{I['mail']}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{I['pin']}<a href="{MAPS}">{ADDR1},<br>{ADDR2}</a></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Opening hours</h2>
      <ul class="foot-list hours-mini">
        <li><span>Mon&ndash;Thu</span> 7:00am &ndash; 3:30pm</li>
        <li><span>Friday</span> 7:00am &ndash; 1:00pm</li>
        <li><span>Sat, Sun &amp; public holidays</span> Closed</li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Our work</h2>
      <ul class="foot-links">
        <li><a href="kitchens.html">Kitchens</a></li>
        <li><a href="bathrooms.html">Bathrooms</a></li>
        <li><a href="laundries-robes.html">Laundries, robes &amp; more</a></li>
        <li><a href="services.html">Services &amp; materials</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>&copy; {YEAR} Andrew Gallagher Cabinet Maker Pty Ltd &middot; ABN {ABN} &middot; Warragul, Victoria</p>
  </div>
</footer>
<a class="call-bar" href="{TEL}">{I['phone']}Call {PHONE}</a>
<script src="script.js" defer></script>
</body>
</html>
"""


def page_hero(eyebrow, h1, lead, photo):
    return f"""<section class="phero">
  <div class="wrap phero-in">
    <div class="phero-text">
      <p class="eyebrow">{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="actions">
        <a class="btn btn-oak" href="{TEL}">{I['phone']}Call {PHONE}</a>
        <a class="btn btn-line" href="contact.html">Send an enquiry{I['arrow']}</a>
      </div>
    </div>
    <figure class="phero-img">{img(photo)}</figure>
  </div>
</section>
"""


def cta_band():
    return f"""<section class="visit">
  <div class="wrap visit-in">
    <div>
      <p class="eyebrow eyebrow-light">Visit the showroom</p>
      <h2>Come and see the samples in person.</h2>
      <p>Our large showroom at the Warragul factory is full of products, samples and design ideas. Sit down with us and we&rsquo;ll make sure everything is ticked off for your new room.</p>
    </div>
    <div class="visit-card">
      <p class="visit-addr">{I['pin']}<span>{ADDR1}<br>{ADDR2}</span></p>
      <p class="visit-addr">{I['clock']}<span>Mon&ndash;Thu 7:00am &ndash; 3:30pm<br>Fri 7:00am &ndash; 1:00pm</span></p>
      <div class="actions">
        <a class="btn btn-paper" href="{TEL}">{I['phone']}Call {PHONE}</a>
        <a class="btn btn-ghost" href="{MAPS}">Get directions{I['arrow']}</a>
      </div>
    </div>
  </div>
</section>
"""


def gallery(names, cls="gal"):
    items = "\n".join(f'    <figure>{img(n)}</figure>' for n in names)
    return f'<div class="{cls}">\n{items}\n  </div>'


def write(name, html):
    (SITE / name).write_text(html)


MATERIALS = [("Laminate", "m-lam"), ("Vinyl wrap", "m-vin"), ("Two-pack painted", "m-two"),
             ("Solid timber", "m-tim"), ("Timber veneers", "m-ven"), ("Reconstituted stone", "m-rec"),
             ("Acrylic", "m-acr"), ("Natural granite", "m-gra"), ("Marble", "m-mar")]


def materials_board():
    chips = "\n".join(f'      <li><span class="swatch {c}" aria-hidden="true"></span>{n}</li>' for n, c in MATERIALS)
    return f'<ul class="board">\n{chips}\n    </ul>'


STEPS = [("First meeting", "Sit down with us in the showroom to talk through your room, your style and your budget."),
         ("Quoting", "A clear quote for the cabinetry you need, with alternatives to suit entry-level through to high-end builds."),
         ("Drafting", "Your design is drawn up so layout, materials and storage are all ticked off before anything is made."),
         ("Build", "Made at our Warragul factory &mdash; and we can show you the progress of your cabinets as they are created."),
         ("Installation", "Installed by our team, with support right through to the finished room.")]


def steps():
    items = "\n".join(f'      <li><span class="step-n">{i:02d}</span><h3>{t}</h3><p>{d}</p></li>'
                      for i, (t, d) in enumerate(STEPS, 1))
    return f'<ol class="steps">\n{items}\n    </ol>'


# ---------------------------------------------------------------- index
LD = {
    "@context": "https://schema.org",
    "@type": "HomeAndConstructionBusiness",
    "name": "Andrew Gallagher Cabinet Maker",
    "legalName": "Andrew Gallagher Cabinet Maker Pty Ltd",
    "url": DOMAIN + "/",
    "image": DOMAIN + "/images/og-image.jpg",
    "telephone": "+61 3 5623 6637",
    "email": EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Warragul",
                "addressRegion": "VIC", "postalCode": "3820", "addressCountry": "AU"},
    "areaServed": ["Warragul", "South East Melbourne", "West Gippsland"],
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "07:00", "closes": "15:30"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "07:00", "closes": "13:00"},
    ],
    "taxID": "69 077 672 676",
}
ld = f'<script type="application/ld+json">{json.dumps(LD)}</script>\n'

ROOMS = [("kitchens.html", "Kitchens", "kitchen-web-027-1.jpg", "Islands, pantries and full kitchens for new homes and renovations."),
         ("bathrooms.html", "Bathrooms", "bathroom-web-519copelandsroadwarragul-016.jpg", "Floating vanities, double vanities and ensuite joinery."),
         ("laundries-robes.html", "Laundries &amp; robes", "robe-a3.jpg", "Laundries, walk-in robes, studies, bars and wine rooms."),
         ("services.html", "Benchtops &amp; storage", "kitchen-040-1.jpg", "Stone, timber and laminate benchtops; storage for every room.")]

rooms = "\n".join(f"""      <a class="room" href="{h}">
        <span class="room-img">{img(p)}</span>
        <span class="room-body"><span class="room-t">{t}{I['arrow']}</span><span class="room-d">{d}</span></span>
      </a>""" for h, t, p, d in ROOMS)

index = head("index.html", "Andrew Gallagher Cabinet Maker | Kitchens &amp; cabinetry, Warragul",
             "Custom kitchens, bathrooms, laundries, robes, benchtops and storage, made at our Warragul factory for over 30 years. Showroom at 14 Cadby Court. Call (03) 5623 6637.", ld)
index += f"""<section class="hero">
  <div class="hero-text">
    <p class="eyebrow">Cabinet maker &middot; Warragul &middot; over 30 years</p>
    <h1>Inspiring designs, <em>practical solutions.</em></h1>
    <p class="lead">Exceptional quality kitchens, bathrooms, laundries, robes, benchtops and storage &mdash; designed, made and installed from our Warragul factory, for renovations and new homes.</p>
    <div class="actions">
      <a class="btn btn-oak" href="{TEL}">{I['phone']}Call {PHONE}</a>
      <a class="btn btn-line" href="kitchens.html">See our kitchens{I['arrow']}</a>
    </div>
    <p class="hero-note">{I['pin']}Showroom at {ADDR1}, Warragul &middot; Mon&ndash;Fri</p>
  </div>
  <figure class="hero-img">{img("kitchen-web-024-1.jpg")}</figure>
</section>

<section class="intro wrap">
  <div class="groove" aria-hidden="true"></div>
  <div class="intro-grid">
    <h2>Cabinetry made for the way you live, from Warragul to South East Melbourne.</h2>
    <div>
      <p>Andrew Gallagher Cabinet Maker has been creating excellence in cabinetry for over 30 years. We design and build bespoke joinery with a focus on both function and good looks &mdash; using premium materials, hinges and runners so everything lasts and runs smoothly.</p>
      <p>From entry-level projects to high-end builds, we offer options to suit spaces of all sizes and budgets, and we support you from the first consultation to the final installation.</p>
    </div>
  </div>
</section>

<section class="rooms-sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">What we make</p>
      <h2>Every room with a cupboard door.</h2>
    </div>
    <div class="rooms">
{rooms}
    </div>
  </div>
</section>

<section class="process">
  <div class="wrap process-in">
    <div class="process-head">
      <p class="eyebrow eyebrow-light">How it works</p>
      <h2>Step by step, from first meeting to installation.</h2>
      <p>We take you through every stage &mdash; quoting, drafting, build and installation &mdash; and show you the progress of your cabinets as they are made.</p>
      <a class="btn btn-paper" href="services.html">Our services{I['arrow']}</a>
    </div>
    {steps()}
  </div>
</section>

<section class="mat wrap">
  <div class="mat-grid">
    <div>
      <p class="eyebrow">Materials</p>
      <h2>A finish for every client.</h2>
      <p>We specialise in joinery using a wide range of products, so we can create cabinets to suit every home and budget. See the samples at our showroom.</p>
      <a class="text-link" href="services.html#materials">Materials and suppliers{I['arrow']}</a>
    </div>
    {materials_board()}
  </div>
</section>

<section class="work">
  <div class="wrap">
    <div class="sec-head sec-head-row">
      <div>
        <p class="eyebrow">Recent work</p>
        <h2>Kitchens, bathrooms and more from around Gippsland.</h2>
      </div>
      <a class="text-link" href="kitchens.html">View all projects{I['arrow']}</a>
    </div>
    <div class="mosaic">
      <figure class="mo-a">{img("kitchen-herbeldesignerhomes-008-1.jpg")}</figure>
      <figure class="mo-b">{img("bathroom-webl-022-1.jpg")}</figure>
      <figure class="mo-c">{img("kitchen-p-015-1.jpg")}</figure>
      <figure class="mo-d">{img("living-a1.jpg")}</figure>
      <figure class="mo-e">{img("kitchen-fo1-1.jpg")}</figure>
    </div>
  </div>
</section>

<section class="trust wrap">
  <ul class="trust-list">
    <li><strong>30+ years</strong><span>creating excellence in cabinetry</span></li>
    <li><strong>Showroom</strong><span>at our Warragul factory</span></li>
    <li><strong>Registered</strong><span>Building Practitioner</span></li>
    <li><strong>CMA</strong><span>Cabinet Makers Association</span></li>
  </ul>
</section>
{cta_band()}"""
index += FOOT
write("index.html", index)

# ---------------------------------------------------------------- kitchens
k = GROUPS["kitchen"]
kit = head("kitchens.html", "Custom kitchens in Warragul | Andrew Gallagher Cabinet Maker",
           "Custom kitchens designed and built in Warragul: islands, butler's pantries and full kitchens in stone, timber, two-pack and laminate. Visit our showroom.")
kit += page_hero("Kitchens", "Kitchens built around how you cook and live.",
                 "Finding a cabinet maker with real kitchen experience is the key to a kitchen that works as well as it looks. We tailor every kitchen to your needs and style, and offer advice on design, materials and layout.",
                 "kitchen-web-027-1.jpg")
kit += f"""<section class="wrap gal-sec">
  <div class="groove" aria-hidden="true"></div>
  <div class="sec-head"><p class="eyebrow">Kitchen gallery</p><h2>{len(k) - 1} kitchens we&rsquo;ve made.</h2>
  <p class="sec-lead">Find inspiration for your dream kitchen &mdash; from warm timber and stone to crisp white and charcoal.</p></div>
  {gallery([n for n in k if n != "kitchen-web-027-1.jpg"])}
</section>
{cta_band()}"""
kit += FOOT
write("kitchens.html", kit)

# ---------------------------------------------------------------- bathrooms
b = GROUPS["bathroom"]
bath = head("bathrooms.html", "Bathroom vanities &amp; cabinetry, Warragul | Andrew Gallagher Cabinet Maker",
            "Custom bathroom vanities and ensuite joinery made in Warragul: floating vanities, double vanities, timber and stone. Call (03) 5623 6637.")
bath += page_hero("Bathrooms", "Vanities and bathroom joinery, made to measure.",
                  "Floating vanities, double vanities and ensuite storage &mdash; built to fit your space and finished in timber, two-pack, laminate or stone.",
                  b[0])
bath += f"""<section class="wrap gal-sec">
  <div class="groove" aria-hidden="true"></div>
  <div class="sec-head"><p class="eyebrow">Bathroom gallery</p><h2>Bathrooms and ensuites.</h2>
  <p class="sec-lead">Renovations and new homes across Warragul and surrounds.</p></div>
  {gallery(b[1:])}
</section>
{cta_band()}"""
bath += FOOT
write("bathrooms.html", bath)

# ---------------------------------------------------------------- laundries & robes
lr = head("laundries-robes.html", "Laundries, robes &amp; storage, Warragul | Andrew Gallagher Cabinet Maker",
          "Laundries, walk-in robes, studies, entertainment units, bars and wine rooms, custom made in Warragul. See our work and visit the showroom.")
lr += page_hero("Laundries, robes &amp; more", "Storage for every other room in the house.",
                "Laundries, walk-in robes, studies, entertainment walls, bars and wine rooms &mdash; the same quality cabinetry, wherever you need it.",
                "laundry-036.jpg")
SUBS = [("laundry", "Laundries &amp; utility", "Hard-working laundries with room for the machines, the baskets and everything else."),
        ("robe", "Robes &amp; walk-in wardrobes", "Hanging space, shelving and drawers planned around what you own."),
        ("study", "Studies &amp; desks", "Built-in desks, shelving and cupboards for working from home."),
        ("living", "Living, bars &amp; wine rooms", "Entertainment walls, hallway storage, home bars and a wine room or two.")]
jump = " ".join(f'<a href="#{g}">{t}</a>' for g, t, _ in SUBS)
lr += f'<nav class="wrap jump" aria-label="On this page">{jump}</nav>\n'
for i, (g, t, d) in enumerate(SUBS):
    names = [n for n in GROUPS[g] if n != "laundry-036.jpg"]
    lr += f"""<section class="wrap gal-sec" id="{g}">
  <div class="groove" aria-hidden="true"></div>
  <div class="sec-head"><h2>{t}</h2><p class="sec-lead">{d}</p></div>
  {gallery(names)}
</section>
"""
lr += cta_band() + FOOT
write("laundries-robes.html", lr)

# ---------------------------------------------------------------- services
SUP = [("Albedor", "https://www.albedor.com.au/"), ("Caesarstone", "https://www.caesarstone.com.au/"),
       ("Hafele", "https://www.hafele.com.au/"), ("Laminex", "https://www.laminex.com.au/"),
       ("Stone Ambassador", "https://stoneambassador.com.au/")]
sup = "\n".join(f'      <li><a href="{u}" rel="noopener">{n}{I["ext"]}<span class="sr">(opens their website)</span></a></li>' for n, u in SUP)
svc = head("services.html", "Services &amp; materials | Andrew Gallagher Cabinet Maker, Warragul",
           "Everything for your renovation or new build cabinetry: quoting, drafting, build and installation. Laminate, vinyl wrap, two-pack, timber, veneer, stone, acrylic, granite and marble.")
svc += page_hero("Services &amp; products", "Everything for your renovation or new build cabinetry.",
                 "Andrew Gallagher Cabinet Maker creates exceptional cabinetry using the highest quality materials &mdash; and we can take you through it step by step.",
                 "kitchen-herbeldesignerhomes-009-1.jpg")
svc += f"""<section class="wrap svc-list">
  <div class="groove" aria-hidden="true"></div>
  <div class="intro-grid">
    <h2>What we make</h2>
    <ul class="ticks">
      <li>{I['check']}Kitchens, islands and pantries</li>
      <li>{I['check']}Bathroom vanities and ensuite joinery</li>
      <li>{I['check']}Laundries</li>
      <li>{I['check']}Robes and walk-in wardrobes</li>
      <li>{I['check']}Benchtops</li>
      <li>{I['check']}Storage solutions for any room</li>
      <li>{I['check']}Renovations and new homes</li>
    </ul>
  </div>
</section>
<section class="process">
  <div class="wrap process-in">
    <div class="process-head">
      <p class="eyebrow eyebrow-light">Our process</p>
      <h2>Our dedication starts at the first meeting.</h2>
      <p>With a large showroom at our Warragul factory, we&rsquo;re happy to sit down with you and make sure everything is ticked off to complete your dream room.</p>
    </div>
    {steps()}
  </div>
</section>
<section class="mat wrap" id="materials">
  <div class="mat-grid">
    <div>
      <p class="eyebrow">Materials</p>
      <h2>Our diverse range means cabinets to suit every client.</h2>
      <p>We specialise in creating joinery using all of these products. Our experience means we can give you useful advice on design choices, materials and layout, so the room works as well as it looks.</p>
    </div>
    {materials_board()}
  </div>
</section>
<section class="suppliers">
  <div class="wrap sup-in">
    <div>
      <p class="eyebrow">Our main suppliers</p>
      <h2>Explore the range.</h2>
      <p>Follow these links to find out more about the vast array of products and materials available &mdash; then come and see the samples in our showroom.</p>
    </div>
    <ul class="sup-list">
{sup}
    </ul>
  </div>
</section>
<section class="wrap quote-sec">
  <blockquote><p>&ldquo;Our excellent reputation relies on our uncompromising commitment to producing durable and unique custom-made joinery.&rdquo;</p></blockquote>
</section>
{cta_band()}"""
svc += FOOT
write("services.html", svc)

# ---------------------------------------------------------------- about
ab = head("about.html", "About us | Andrew Gallagher Cabinet Maker, Warragul",
          "Over 30 years designing and crafting bespoke joinery in Warragul. Premium materials, hinges and runners, and support from first consultation to installation.")
ab += page_hero("About us", "A wealth of experience in bespoke joinery.",
                "We design and craft cabinetry tailored to your requirements, with a focus on both function and good looks.",
                "bathroom-25bellavistadrivewarragul-041.jpg")
ab += f"""<section class="wrap about-sec">
  <div class="groove" aria-hidden="true"></div>
  <div class="about-grid">
    <div class="prose">
      <h2>Quality you can feel every time a drawer closes.</h2>
      <p>Andrew Gallagher Cabinet Maker offers a wealth of experience and expertise in designing and crafting bespoke joinery. With a focus on both functionality and aesthetic appeal, we specialise in creating unique cabinetry tailored to your specific requirements. Our commitment to quality shows in our use of premium materials, hinges and runners, for durability and smooth operation.</p>
      <p>Whether you&rsquo;re planning a renovation of your kitchen, bathroom, living area or laundry, we provide solutions for spaces of all sizes and budgets. From entry-level projects to high-end builds, we offer alternatives that suit your lifestyle and preferences.</p>
      <p>We pride ourselves on our passion for delivering superior designs and joinery, and we&rsquo;re dedicated to supporting you through the entire renovation process, from initial consultation to final installation.</p>
      <h2>The showroom</h2>
      <p>Our showroom is a treasure trove of inspiration, with a wide range of products, samples and design ideas. Our team is committed to crafting cabinets that meet and exceed your expectations &mdash; reflecting our dedication to craftsmanship and customer satisfaction.</p>
    </div>
    <aside class="facts">
      <h2 class="facts-h">At a glance</h2>
      <dl>
        <div><dt>Experience</dt><dd>Over 30 years creating cabinetry</dd></div>
        <div><dt>Showroom</dt><dd>{ADDR1}, {ADDR2}</dd></div>
        <div><dt>Service area</dt><dd>Warragul, South East Melbourne and surrounding areas</dd></div>
        <div><dt>Registered</dt><dd>Building Practitioner</dd></div>
        <div><dt>Industry</dt><dd>Cabinet Makers Association</dd></div>
        <div><dt>ABN</dt><dd>{ABN}</dd></div>
      </dl>
      <a class="btn btn-oak" href="{TEL}">{I['phone']}Call {PHONE}</a>
    </aside>
  </div>
</section>
<section class="wrap duo">
  <figure>{img("kitchen-herbeldesignerhomes-007-1.jpg")}</figure>
  <figure>{img("living-4ambrosecourtwarragul-041.jpg")}</figure>
</section>
<section class="wrap quote-sec">
  <blockquote><p>For inspiring designs and practical solutions that lift your living spaces, trust Andrew Gallagher Cabinet Maker to bring your vision to life with precision and care.</p></blockquote>
</section>
{cta_band()}"""
ab += FOOT
write("about.html", ab)

# ---------------------------------------------------------------- contact
rows = "\n".join(f'        <tr><th scope="row">{d}</th><td>{h}</td></tr>' for d, h in HOURS)
ct = head("contact.html", "Contact &amp; showroom hours | Andrew Gallagher Cabinet Maker, Warragul",
          "Call (03) 5623 6637, email reception@agcabinets.com.au or visit our showroom at 14 Cadby Court, Warragul. Open Monday to Friday.")
ct += f"""<section class="wrap contact-top">
  <p class="eyebrow">Contact us</p>
  <h1>We&rsquo;d love to hear from you.</h1>
  <p class="lead">Call, email or drop in to the showroom at our Warragul factory to start planning your new kitchen, bathroom, laundry or robe.</p>
</section>
<section class="wrap contact-grid">
  <div class="contact-info">
    <ul class="c-list">
      <li>{I['phone']}<div><span class="c-l">Phone</span><a href="{TEL}">{PHONE}</a></div></li>
      <li>{I['mail']}<div><span class="c-l">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
      <li>{I['pin']}<div><span class="c-l">Showroom &amp; factory</span><span>{ADDR1}, {ADDR2}</span><a class="text-link" href="{MAPS}">Get directions{I['arrow']}</a></div></li>
    </ul>
    <h2 class="h-sm">Opening hours</h2>
    <table class="hours">
      <tbody>
{rows}
      </tbody>
    </table>
  </div>
  <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="contact">
    <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
    <h2 class="h-sm">Send an enquiry</h2>
    <div class="row2">
      <p><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></p>
      <p><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></p>
    </div>
    <p><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></p>
    <p><label for="f-room">What are you planning?</label>
      <select id="f-room" name="project">
        <option>Kitchen</option><option>Bathroom</option><option>Laundry</option><option>Robe or walk-in wardrobe</option><option>Benchtops or storage</option><option>Something else</option>
      </select></p>
    <p><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="5" placeholder="New home or renovation? Rough timing? Tell us a little about it."></textarea></p>
    <button class="btn btn-oak" type="submit">Send enquiry{I['arrow']}</button>
  </form>
</section>
<section class="wrap contact-photo">
  <figure>{img("kitchen-em1-1.jpg")}</figure>
</section>
"""
ct += FOOT
write("contact.html", ct)

# ---------------------------------------------------------------- thanks / 404
for fn, title, desc, h1, p in [
    ("thanks.html", "Thank you | Andrew Gallagher Cabinet Maker", "Thanks for your enquiry. We'll be in touch soon.",
     "Thanks &mdash; we&rsquo;ve got your enquiry.", f"We&rsquo;ll get back to you soon. If it&rsquo;s urgent, call us on <a href=\"{TEL}\">{PHONE}</a>."),
    ("404.html", "Page not found | Andrew Gallagher Cabinet Maker", "Sorry, that page couldn't be found.",
     "Sorry, we couldn&rsquo;t find that page.", "It may have moved. Try one of the links below or head back to the home page."),
]:
    h = head(fn, title, desc)
    h += f"""<section class="wrap simple">
  <div class="groove" aria-hidden="true"></div>
  <h1>{h1}</h1>
  <p class="lead">{p}</p>
  <div class="actions">
    <a class="btn btn-oak" href="index.html">Back to home{I['arrow']}</a>
    <a class="btn btn-line" href="kitchens.html">See our kitchens</a>
  </div>
</section>
"""
    h += FOOT
    write(fn, h)

# ---------------------------------------------------------------- extras
pages = ["", "kitchens.html", "bathrooms.html", "laundries-robes.html", "services.html", "about.html", "contact.html"]
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"  <url><loc>{DOMAIN}/{p}</loc></url>\n" for p in pages) + "</urlset>\n")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
(SITE / "script.js").write_text("(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');if(!b||!n)return;b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus()}})})();\n")
(SITE / "styles.css").write_text((B / "styles.css").read_text())
print("built")

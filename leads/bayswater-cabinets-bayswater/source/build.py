#!/usr/bin/env python3
"""Generate Bayswater Cabinets site pages (shared header/footer)."""
import json
from pathlib import Path

SITE = Path("/home/user/wattle-web-studio/leads/bayswater-cabinets-bayswater/site")
DOMAIN = "https://www.cabinets.net.au/"
PHONE = "08 9271 5042"
TEL = "tel:+61892715042"
EMAIL = "mail@cabinets.net.au"
ADDR = "24 John Street, Bayswater WA 6053"
MAPS = "https://www.google.com/maps/search/?api=1&query=24+John+Street+Bayswater+WA+6053"
FONTS = "https://fonts.googleapis.com/css2?family=Jost:wght@400;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap"

I = {
    "phone": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
    "arrow": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "clock": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "pin": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.3-7-12a7 7 0 0 1 14 0c0 5.7-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>',
    "mail": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "doc": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 12h7M9 16h7"/></svg>',
    "team": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20a6 6 0 0 1 12 0M14 20a4.5 4.5 0 0 1 7.5-3.4"/></svg>',
    "ruler": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="m3 17 14-14 4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/></svg>',
    "star": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v18M3 12h18M6 6l12 12M18 6 6 18"/></svg>',
}

MONO = ('<svg class="mono" viewBox="0 0 48 40" aria-hidden="true">'
        '<path d="M5 3v33"/><circle cx="14.5" cy="26.5" r="9.5"/>'
        '<path d="M43 20.3a9.5 9.5 0 1 0 0 12.4"/></svg>')

NAV = [("index.html", "Home"), ("kitchens.html", "Kitchens"), ("cabinetry.html", "Robes &amp; cabinetry"),
       ("gallery.html", "Gallery"), ("about.html", "About"), ("contact.html", "Contact")]


def dim(label, cls=""):
    """Shop-drawing dimension line eyebrow."""
    return f'<p class="dim {cls}"><span class="dim-t">{label}</span></p>'


def head(page, title, desc, h_extra=""):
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
<meta name="theme-color" content="#2a160c">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="styles.css">
{h_extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html">{MONO}<span class="brand-t"><span class="b1">bayswater</span><span class="b2">cabinets</span></span><span class="sr">Bayswater Cabinets, home</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{''.join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{t}</a></li>' for h, t in NAV)}</ul></nav>
    <a class="btn btn-dark head-cta" href="contact.html">Request a quote</a>
  </div>
</header>
<main id="main">
"""


def foot():
    return f"""</main>
<footer class="site-foot">
  <div class="wrap">
    <svg class="elev" viewBox="0 0 600 70" preserveAspectRatio="none" aria-hidden="true"><path d="M1 4h598M1 60h598M1 68h598M1 4v64M599 4v64M120 4v56M240 4v56M360 4v56M480 4v56M240 22h120M240 41h120M100 26v14M140 26v14M220 26v14M380 26v14M460 26v14M500 26v14"/></svg>
    <div class="foot-grid">
      <div>
        <p class="foot-brand">{MONO}<span><span class="b1">bayswater</span><span class="b2">cabinets</span></span></p>
        <p>A small family-owned cabinet maker in Bayswater, Perth. Kitchens, bathrooms, laundries, buffets, entertainment units and wardrobes.</p>
      </div>
      <div>
        <h2 class="foot-h">Get in touch</h2>
        <ul class="foot-list">
          <li><a href="{TEL}">{I['phone']}{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{I['mail']}{EMAIL}</a></li>
          <li><a href="{MAPS}">{I['pin']}{ADDR}</a></li>
        </ul>
      </div>
      <div>
        <h2 class="foot-h">Opening hours</h2>
        <ul class="foot-list plain">
          <li>Mon&ndash;Thu 8am&ndash;4pm</li><li>Fri 8am&ndash;1pm</li><li>Sat&ndash;Sun closed</li>
        </ul>
      </div>
      <div>
        <h2 class="foot-h">Pages</h2>
        <ul class="foot-list plain">{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
      </div>
    </div>
    <p class="copy">&copy; 2026 Bayswater Cabinets Pty Ltd</p>
  </div>
</footer>
<div class="callbar"><a href="{TEL}">{I['phone']}Call {PHONE}</a><a href="contact.html">{I['doc']}Quote</a></div>
<script src="script.js" defer></script>
</body>
</html>
"""


def fig(name, alt, cls=""):
    return f'<figure class="ph {cls}"><img src="images/{name}.jpg" alt="{alt}"></figure>'


def quote_band():
    return f"""
<section class="band-dark" aria-labelledby="qb-h"><div class="wrap qb">
  <div>
    {dim('Your project', 'on-dark')}
    <h2 id="qb-h">Tell us what you&rsquo;re planning and we&rsquo;ll put it in writing.</h2>
    <p>Every job starts with a detailed written quote, tailored to your needs and budget. No job is too large or small.</p>
  </div>
  <div class="qb-act">
    <a class="btn btn-light btn-lg" href="contact.html">Request a quote {I['arrow']}</a>
    <a class="btn btn-ghost btn-lg" href="{TEL}">{I['phone']}{PHONE}</a>
    <p class="qb-hours">{I['clock']}Mon&ndash;Thu 8&ndash;4 &middot; Fri 8&ndash;1</p>
  </div>
</div></section>
"""


def write(name, html):
    (SITE / name).write_text(html, encoding="utf-8")


# ---------------------------------------------------------------- index
ld = {
    "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
    "name": "Bayswater Cabinets",
    "legalName": "Bayswater Cabinets Pty Ltd",
    "description": "Small family-owned cabinet maker in Bayswater, Perth: kitchens including alfresco kitchens, bathroom and laundry cabinetry, buffets, entertainment units and wardrobes.",
    "url": DOMAIN, "telephone": "+61 8 9271 5042", "faxNumber": "+61 8 9271 6228", "email": EMAIL,
    "image": DOMAIN + "images/og-image.jpg",
    "address": {"@type": "PostalAddress", "streetAddress": "24 John Street", "addressLocality": "Bayswater",
                "addressRegion": "WA", "postalCode": "6053", "addressCountry": "AU"},
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "08:00", "closes": "16:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday"], "opens": "08:00", "closes": "13:00"}],
}
ld_tag = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n'

write("index.html", head("index.html", "Bayswater Cabinets | Kitchens, Robes &amp; Cabinet Making in Perth",
                         "Family-owned cabinet maker in Bayswater, Perth. Custom kitchens, alfresco kitchens, bathroom and laundry cabinets, buffets, entertainment units and wardrobes. Detailed written quotes.",
                         ld_tag) + f"""
<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      {dim('Cabinet makers &middot; Bayswater WA')}
      <h1>Kitchens and cabinetry, made with an extreme amount of pride.</h1>
      <p class="lead">We&rsquo;re a small family-owned business. We work only with quality materials and tailor every kitchen, robe and unit to your needs and budget.</p>
      <div class="btns"><a class="btn btn-dark btn-lg" href="contact.html">Request a quote {I['arrow']}</a><a class="btn btn-line btn-lg" href="{TEL}">{I['phone']}{PHONE}</a></div>
      <ul class="hero-meta"><li>{I['clock']}Mon&ndash;Thu 8&ndash;4, Fri 8&ndash;1</li><li>{I['pin']}John Street, Bayswater WA</li></ul>
    </div>
    <div class="hero-media">
      <figure class="ph ph-hero"><img src="images/kitchen-island-glass-display-bar.jpg" alt="A white kitchen with a long island bench, black bar stools, a lit glass display cabinet and soft lighting under the bench"></figure>
      <p class="hero-tag"><span>Kitchens</span><span>Alfresco</span><span>Robes</span><span>Units</span></p>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="make-h"><div class="wrap">
  <div class="sec-head">
    {dim('What we make')}
    <h2 id="make-h">From the kitchen to the wardrobe, made to fit</h2>
  </div>
  <ol class="drawers">
    <li><a href="kitchens.html"><span class="dr-n">01</span><span class="dr-t"><strong>Kitchens</strong><span>Including alfresco kitchens: islands, pantries, display cabinets and breakfast bars.</span></span><img src="images/kitchen-walnut-drawers-led-splashback.jpg" alt="Walnut-look drawers below a lit stone benchtop and white overhead cupboards"><span class="dr-go">{I['arrow']}</span></a></li>
    <li><a href="cabinetry.html#bathroom-laundry"><span class="dr-n">02</span><span class="dr-t"><strong>Bathrooms &amp; laundries</strong><span>Vanities, laundry cupboards and storage, made to suit the room.</span></span><span class="dr-draw"><svg viewBox="0 0 160 110" aria-hidden="true"><path d="M14 24h132v66H14zM14 90h132v6H14zM24 8h112v16H24zM20 30h58v54H20zM84 30h58v16H84zM84 50h58v16H84zM84 70h58v14H84zM70 50v8M104 38h18M104 58h18M104 77h18"/></svg></span><span class="dr-go">{I['arrow']}</span></a></li>
    <li><a href="cabinetry.html#buffets-entertainment"><span class="dr-n">03</span><span class="dr-t"><strong>Buffets &amp; entertainment units</strong><span>TV units, buffets, bookcases and lit glass display cabinets.</span></span><img src="images/entertainment-unit-timber.jpg" alt="A timber entertainment unit with open shelves and speaker cloth panels"><span class="dr-go">{I['arrow']}</span></a></li>
    <li><a href="cabinetry.html#wardrobes"><span class="dr-n">04</span><span class="dr-t"><strong>Wardrobes</strong><span>Built-in robes with panel or mirrored sliding doors, and bed bases with drawers.</span></span><img src="images/wardrobe-mirror-sliding-doors.jpg" alt="A bedroom with black mirrored sliding wardrobe doors"><span class="dr-go">{I['arrow']}</span></a></li>
  </ol>
</div></section>

<section class="sec sec-linen" aria-labelledby="fam-h"><div class="wrap split">
  <div class="split-media">
    {fig('kitchen-timber-island-wine-rack', 'A timber kitchen with lit glass-front cupboards, a stone-clad island with a built-in wine rack and white bar stools', 'ph-tall')}
    {fig('kitchen-white-island-black-bar-stools', 'A white kitchen with a dark island and three black bar stools', 'ph-inset')}
  </div>
  <div class="prose">
    {dim('About us')}
    <h2 id="fam-h">A small family business that cares how it&rsquo;s finished</h2>
    <p>Bayswater Cabinets is a small family-owned business that takes an extreme amount of pride in the quality of work we manufacture. We only work with quality materials, and we take pride in the finished product.</p>
    <p>No job is too large or small. We can tailor a solution to meet your needs and budget.</p>
    <ul class="ticks">
      <li>{I['doc']}<span><strong>A detailed written quote</strong> for every job, so you know exactly what you&rsquo;re getting.</span></li>
      <li>{I['team']}<span><strong>Other trades organised for you.</strong> We can coordinate the other trades on any project we take on.</span></li>
      <li>{I['ruler']}<span><strong>Made to measure,</strong> from a single unit to a whole kitchen.</span></li>
    </ul>
    <a class="link-arrow" href="about.html">More about us {I['arrow']}</a>
  </div>
</div></section>

<section class="sec" aria-labelledby="work-h"><div class="wrap">
  <div class="sec-head row">
    <div>{dim('Recent work')}<h2 id="work-h">A few of the kitchens and units we&rsquo;ve made</h2></div>
    <a class="link-arrow" href="gallery.html">See the full gallery {I['arrow']}</a>
  </div>
  <div class="mosaic">
    {fig('kitchen-lit-island-display', 'A kitchen with a timber-look island, back-lit glass panel and warm feature lighting', 'm1')}
    {fig('kitchen-cream-shaker-island', 'A cream shaker-style island with a granite top on dark timber floors', 'm2')}
    {fig('bar-display-cabinets-glass', 'Built-in glass display and bar cabinets with lit shelves', 'm3')}
    {fig('kitchen-white-glass-splashback', 'A white kitchen with glass-front uppers, a grey glass splashback and stainless appliances', 'm4')}
    {fig('bookcase-built-in-cornice', 'A painted built-in bookcase with a deep moulded cornice', 'm5')}
  </div>
</div></section>
""" + quote_band() + foot())

# ---------------------------------------------------------------- kitchens
kit_grid = [
    ("kitchen-timber-glass-uppers", "Timber kitchen with frosted glass uppers, a lit display niche and a stainless fridge"),
    ("kitchen-white-dark-timber-island", "White kitchen with a dark timber-look island and stainless fridge"),
    ("kitchen-black-cabinets-granite", "Black overhead and base cabinets with a granite benchtop"),
    ("kitchen-raised-panel-granite", "Timber raised-panel cabinets with a black granite top and terracotta tiles"),
    ("kitchen-grey-gloss-tall-cabinets", "Grey gloss tall cabinets and a matching kitchen on red timber floors"),
    ("kitchen-white-gloss-steel-cooker", "White gloss kitchen with a wide stainless cooker and rangehood"),
    ("kitchen-timber-curved-island", "A timber kitchen with a curved island, black top and bar stools"),
    ("kitchen-white-gloss-drawers", "White gloss drawers and cupboards around a stainless oven"),
    ("kitchen-walnut-tall-pantry", "Walnut-look drawers and tall pantry beside white overhead cupboards"),
]
write("kitchens.html", head("kitchens.html", "Custom Kitchens in Perth | Bayswater Cabinets",
                            "Custom kitchens and alfresco kitchens made by Bayswater Cabinets: islands, pantries, display cabinets and breakfast bars, tailored to your needs and budget.") + f"""
<section class="page-head"><div class="wrap ph-in">
  <div>
    {dim('Kitchens')}
    <h1>Custom kitchens, inside and out</h1>
    <p class="lead">From compact galley kitchens to big islands and alfresco kitchens, we make every kitchen to suit the room, the way you cook and your budget.</p>
    <div class="btns"><a class="btn btn-dark btn-lg" href="contact.html">Request a kitchen quote {I['arrow']}</a></div>
  </div>
  {fig('kitchen-timber-island-stone-top', 'A timber kitchen with a long island, white stone benchtop, bar stools and a wine fridge', 'ph-wide')}
</div></section>

<section class="sec" aria-labelledby="k-styles"><div class="wrap split rev">
  <div class="prose">
    {dim('Every style')}
    <h2 id="k-styles">Gloss, timber, shaker or something of your own</h2>
    <p>Look through our past kitchens and you&rsquo;ll see everything from warm timber with lit glass display cupboards, to crisp white gloss with stainless steel, to classic cream shaker doors with granite tops.</p>
    <p>Islands, breakfast bars, tall pantries, wine racks, appliance towers and display cabinets: tell us what you need and we&rsquo;ll tailor a solution to meet your needs and budget.</p>
    <ul class="ticks">
      <li>{I['doc']}<span><strong>Detailed written quote</strong> before any work starts.</span></li>
      <li>{I['team']}<span><strong>We can organise the other trades</strong> and coordinate them with your kitchen.</span></li>
    </ul>
  </div>
  <div class="split-media pair">
    {fig('kitchen-white-lit-pantry-panel', 'A white kitchen with a stone island and a back-lit pantry panel')}
    {fig('kitchen-cream-shaker-island', 'A cream shaker island with a granite top')}
  </div>
</div></section>

<section class="sec sec-linen" aria-labelledby="k-alf"><div class="wrap narrow center">
  {dim('Alfresco kitchens')}
  <h2 id="k-alf">Cooking outside? We make alfresco kitchens too.</h2>
  <p>Alfresco kitchens are part of what we specialise in. Talk to us about the space you have and how you like to entertain, and we&rsquo;ll quote it in writing.</p>
</div></section>

<section class="sec" aria-labelledby="k-more"><div class="wrap">
  <div class="sec-head row">
    <div>{dim('More kitchens')}<h2 id="k-more">More kitchens we&rsquo;ve made</h2></div>
    <a class="link-arrow" href="gallery.html">All 24 kitchens in the gallery {I['arrow']}</a>
  </div>
  <div class="grid3">{''.join(fig(n, a) for n, a in kit_grid)}</div>
</div></section>
""" + quote_band() + foot())

# ---------------------------------------------------------------- cabinetry
write("cabinetry.html", head("cabinetry.html", "Wardrobes, Vanities, Buffets &amp; Entertainment Units | Bayswater Cabinets",
                             "Built-in wardrobes, bathroom vanities, laundry cabinets, buffets, entertainment units, bookcases and display cabinets, made by Bayswater Cabinets in Perth.") + f"""
<section class="page-head"><div class="wrap narrow">
  {dim('Robes &amp; cabinetry')}
  <h1>Wardrobes, bathrooms, laundries and furniture for every room</h1>
  <p class="lead">Kitchens are only part of what we make. We build cabinetry for the whole house, made to measure and finished with the same care.</p>
  <ul class="jump"><li><a href="#bathroom-laundry">Bathrooms &amp; laundries</a></li><li><a href="#buffets-entertainment">Buffets &amp; entertainment units</a></li><li><a href="#wardrobes">Wardrobes</a></li></ul>
</div></section>

<section class="sec sec-linen" id="bathroom-laundry" aria-labelledby="c-bath"><div class="wrap split">
  <div class="prose">
    {dim('Bathrooms &amp; laundries')}
    <h2 id="c-bath">Vanities and laundry cabinets that make the most of the space</h2>
    <p>We make bathroom and laundry cabinetry to suit your room and your budget: vanities, laundry cupboards and storage, made to measure.</p>
    <p>Renovating? We can organise other trades to coordinate with the project, and you&rsquo;ll get a detailed written quote up front.</p>
    <a class="link-arrow" href="contact.html">Ask about a bathroom or laundry {I['arrow']}</a>
  </div>
  <figure class="drawing" aria-label="Line drawing of a vanity cabinet">
    <svg viewBox="0 0 420 300" aria-hidden="true">
      <path class="d-main" d="M40 70h340v170H40zM40 240h340v14H40zM40 70h340M60 40h300v30H60z"/>
      <path class="d-main" d="M50 80h155v150H50zM215 80h155v42H215zM215 130h155v46H215zM215 184h155v46H215z"/>
      <path class="d-main" d="M190 145v20M270 99h45M270 151h45M270 205h45"/>
      <path class="d-dim" d="M40 280h340M40 272v16M380 272v16M400 70v184M392 70h16M392 254h16"/>
      <text x="210" y="295" text-anchor="middle">made to your width</text>
    </svg>
  </figure>
</div></section>

<section class="sec" id="buffets-entertainment" aria-labelledby="c-buf"><div class="wrap">
  <div class="split rev">
    <div class="prose">
      {dim('Buffets &amp; entertainment units')}
      <h2 id="c-buf">Furniture built in, made to fit</h2>
      <p>Entertainment units sized to your TV and gear, timber buffets, built-in bookcases with proper cornices, and glass display and bar cabinets with lighting. Even a cabinet to hide the heater.</p>
    </div>
    {fig('entertainment-unit-timber', 'A timber entertainment unit with open shelves, speaker cloth panels and a TV on top', 'ph-wide')}
  </div>
  <div class="grid3 mt">
    {fig('bar-display-cabinets-glass', 'Built-in black bar and glass display cabinets with lit shelves')}
    {fig('bookcase-and-display-hutch', 'A painted built-in bookcase beside a timber display hutch with glass doors')}
    {fig('buffet-timber-arched-doors', 'A timber buffet with arched panel doors')}
    {fig('bookcase-built-in-cornice', 'A painted built-in bookcase with a deep moulded cornice')}
    {fig('corner-cabinets-timber', 'L-shaped timber cabinets with raised-panel doors and a laminate top')}
    {fig('buffet-heater-cabinet', 'A timber buffet with doors that open to reveal a built-in heater')}
  </div>
</div></section>

<section class="sec sec-linen" id="wardrobes" aria-labelledby="c-robe"><div class="wrap">
  <div class="sec-head">
    {dim('Wardrobes')}
    <h2 id="c-robe">Robes and bedroom storage</h2>
    <p class="sec-lead">Built-in wardrobes with painted panel doors or mirrored sliders, and bed bases with deep storage drawers.</p>
  </div>
  <div class="grid3">
    {fig('wardrobe-white-panel-doors', 'Cream panel wardrobe doors beside a robe with a mirror and drawers')}
    {fig('wardrobe-mirror-sliding-doors', 'A bedroom with black mirrored sliding wardrobe doors')}
    {fig('bed-base-storage-drawers', 'A timber bed base with large storage drawers pulled open')}
  </div>
</div></section>
""" + quote_band() + foot())

# ---------------------------------------------------------------- gallery
kitchens_all = [
    ("kitchen-island-glass-display-bar", "White kitchen with a long island, black stools and a lit glass display cabinet"),
    ("kitchen-walnut-drawers-led-splashback", "Walnut-look drawers below a lit benchtop and white uppers"),
    ("kitchen-white-island-black-bar-stools", "White kitchen with a dark island and black bar stools"),
    ("kitchen-timber-island-wine-rack", "Timber kitchen with a stone-clad island and wine rack"),
    ("kitchen-timber-island-stone-top", "Timber kitchen with a long island and white stone top"),
    ("kitchen-timber-glass-uppers", "Timber kitchen with frosted glass uppers"),
    ("kitchen-timber-steel-handles", "Timber cabinets with long steel handles and a glass splashback"),
    ("kitchen-lit-island-display", "Kitchen with a back-lit island panel and warm lighting"),
    ("kitchen-white-lit-pantry-panel", "White kitchen with a stone island and lit panel"),
    ("kitchen-white-dark-timber-island", "White kitchen with a dark timber-look island"),
    ("kitchen-white-glass-splashback", "White kitchen with glass uppers and a grey splashback"),
    ("kitchen-white-breakfast-bar", "White kitchen with a breakfast bar and chrome stools"),
    ("kitchen-white-gloss-drawers", "White gloss drawers around a stainless oven"),
    ("kitchen-white-gloss-steel-cooker", "White gloss kitchen with a wide stainless cooker"),
    ("kitchen-curved-bench-island", "Kitchen with a curved bench and stone island"),
    ("kitchen-curved-white-bench", "White kitchen with a curved bench and round breakfast table"),
    ("kitchen-cream-shaker-island", "Cream shaker island with a granite top"),
    ("kitchen-cream-shaker-cabinets", "Cream shaker cabinets with a granite benchtop"),
    ("kitchen-raised-panel-granite", "Timber raised-panel cabinets with black granite"),
    ("kitchen-timber-black-granite", "Timber cabinets with black granite and stainless appliances"),
    ("kitchen-timber-curved-island", "Timber kitchen with a curved island"),
    ("kitchen-black-cabinets-granite", "Black cabinets with a granite benchtop"),
    ("kitchen-grey-gloss-tall-cabinets", "Grey gloss tall cabinets"),
    ("kitchen-walnut-tall-pantry", "Walnut-look drawers and tall pantry"),
]
units_all = [
    ("entertainment-unit-timber", "Timber entertainment unit"),
    ("bar-display-cabinets-glass", "Glass bar and display cabinets"),
    ("bookcase-built-in-cornice", "Built-in bookcase with cornice"),
    ("bookcase-and-display-hutch", "Bookcase and timber display hutch"),
    ("buffet-timber-arched-doors", "Timber buffet with arched doors"),
    ("corner-cabinets-timber", "L-shaped timber cabinets"),
    ("buffet-heater-cabinet", "Timber buffet hiding a heater"),
]
robes_all = [
    ("wardrobe-white-panel-doors", "Cream panel wardrobe doors"),
    ("wardrobe-mirror-sliding-doors", "Black mirrored sliding robe doors"),
    ("bed-base-storage-drawers", "Timber bed base with storage drawers"),
]


def gal(items):
    return "".join(f'<figure class="ph g"><img src="images/{n}.jpg" alt="{a}"><figcaption>{a}</figcaption></figure>' for n, a in items)


write("gallery.html", head("gallery.html", "Gallery: Kitchens, Units &amp; Robes | Bayswater Cabinets",
                           "Photos of kitchens, entertainment units, buffets, bookcases and wardrobes made by Bayswater Cabinets, a family-owned cabinet maker in Bayswater, Perth.") + f"""
<section class="page-head"><div class="wrap narrow">
  {dim('Gallery')}
  <h1>Our work</h1>
  <p class="lead">Every photo here is a job we&rsquo;ve made. Have a look for ideas, then tell us what you have in mind.</p>
  <ul class="jump"><li><a href="#g-kitchens">Kitchens (24)</a></li><li><a href="#g-units">Units &amp; furniture (7)</a></li><li><a href="#g-robes">Wardrobes (3)</a></li></ul>
</div></section>
<section class="sec tight" id="g-kitchens" aria-labelledby="gk"><div class="wrap">
  <h2 id="gk" class="g-h">Kitchens</h2>
  <div class="gallery">{gal(kitchens_all)}</div>
</div></section>
<section class="sec tight sec-linen" id="g-units" aria-labelledby="gu"><div class="wrap">
  <h2 id="gu" class="g-h">Buffets, entertainment units &amp; display cabinets</h2>
  <div class="gallery">{gal(units_all)}</div>
</div></section>
<section class="sec tight" id="g-robes" aria-labelledby="gr"><div class="wrap">
  <h2 id="gr" class="g-h">Wardrobes &amp; bedrooms</h2>
  <div class="gallery">{gal(robes_all)}</div>
</div></section>
""" + quote_band() + foot())

# ---------------------------------------------------------------- about
write("about.html", head("about.html", "About Us | Bayswater Cabinets, Family-Owned Cabinet Makers",
                         "Bayswater Cabinets is a small family-owned cabinet maker in Bayswater, Perth that takes pride in quality work, quality materials and detailed written quotes.") + f"""
<section class="page-head"><div class="wrap ph-in">
  <div>
    {dim('About us')}
    <h1>A small family business, proud of every job</h1>
    <p class="lead">Bayswater Cabinets is a small family-owned business that takes an extreme amount of pride in the quality of work we manufacture.</p>
  </div>
  {fig('kitchen-feature-display-shelf', 'A dark timber display niche with a lit shelf above white gloss drawers', 'ph-port')}
</div></section>

<section class="sec" aria-labelledby="a-what"><div class="wrap split rev">
  <div class="prose">
    {dim('What we do')}
    <h2 id="a-what">Everything from alfresco kitchens to wardrobes</h2>
    <p>We specialise in alfresco kitchens, kitchens, bathrooms, buffets, entertainment units, laundries and wardrobes.</p>
    <p>At Bayswater Cabinets we only work with quality materials and pride ourselves on the finished product. No job is too large or small, and we can tailor a solution to meet your needs and budget.</p>
    <p>We offer a detailed written quote, and we can organise other trades to coordinate with any project we take on.</p>
  </div>
  <ul class="facts">
    <li><span class="f-k">Family</span><span class="f-v">owned and run</span></li>
    <li><span class="f-k">Quality</span><span class="f-v">materials only</span></li>
    <li><span class="f-k">Written</span><span class="f-v">detailed quotes</span></li>
    <li><span class="f-k">Trades</span><span class="f-v">coordinated for you</span></li>
  </ul>
</div></section>

<section class="sec sec-linen" aria-labelledby="a-find"><div class="wrap split">
  {fig('kitchen-timber-steel-handles', 'Timber kitchen cabinets with long steel handles and a glass splashback', 'ph-wide')}
  <div class="prose">
    {dim('Find us')}
    <h2 id="a-find">On John Street, Bayswater</h2>
    <p>You&rsquo;ll find us at {ADDR}. We&rsquo;re open Monday to Thursday 8am to 4pm and Friday 8am to 1pm.</p>
    <p><a class="link-arrow" href="{MAPS}">Get directions {I['arrow']}</a></p>
  </div>
</div></section>
""" + quote_band() + foot())

# ---------------------------------------------------------------- contact
write("contact.html", head("contact.html", "Contact &amp; Quotes | Bayswater Cabinets, Bayswater WA",
                           "Contact Bayswater Cabinets for a detailed written quote. Phone 08 9271 5042, email mail@cabinets.net.au, or visit 24 John Street, Bayswater WA 6053.") + f"""
<section class="page-head"><div class="wrap narrow">
  {dim('Contact')}
  <h1>Request a quote</h1>
  <p class="lead">Call, email or send us the details below. We&rsquo;ll get back to you to talk it through and put together a detailed written quote.</p>
</div></section>
<section class="sec tight-top" aria-label="Contact details and form"><div class="wrap contact">
  <div class="c-details">
    <a class="c-big" href="{TEL}">{I['phone']}<span><small>Phone</small>{PHONE}</span></a>
    <a class="c-big" href="mailto:{EMAIL}">{I['mail']}<span><small>Email</small>{EMAIL}</span></a>
    <div class="c-block">
      <h2 class="c-h">{I['pin']}Address</h2>
      <p>{ADDR}</p>
      <p><a class="link-arrow" href="{MAPS}">Get directions {I['arrow']}</a></p>
      <p class="muted">Fax: 08 9271 6228</p>
    </div>
    <div class="c-block">
      <h2 class="c-h">{I['clock']}Opening hours</h2>
      <table class="hours"><tbody>
        <tr><th scope="row">Monday &ndash; Thursday</th><td>8:00am &ndash; 4:00pm</td></tr>
        <tr><th scope="row">Friday</th><td>8:00am &ndash; 1:00pm</td></tr>
        <tr><th scope="row">Saturday &ndash; Sunday</th><td>Closed</td></tr>
      </tbody></table>
    </div>
  </div>
  <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="contact">
    <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
    <h2 class="c-h">Send us the details</h2>
    <div class="f-row">
      <p><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></p>
      <p><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></p>
    </div>
    <p><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></p>
    <p><label for="f-type">What are you after?</label><select id="f-type" name="project"><option>Kitchen</option><option>Alfresco kitchen</option><option>Bathroom or laundry</option><option>Buffet or entertainment unit</option><option>Wardrobes</option><option>Something else</option></select></p>
    <p><label for="f-msg">Tell us about the job</label><textarea id="f-msg" name="message" rows="6" required></textarea></p>
    <p><button class="btn btn-dark btn-lg" type="submit">Send enquiry {I['arrow']}</button></p>
  </form>
</div></section>
""" + foot())

# ---------------------------------------------------------------- thanks / 404
write("thanks.html", head("thanks.html", "Thanks for Your Enquiry | Bayswater Cabinets",
                          "Thanks for contacting Bayswater Cabinets. We'll be in touch soon about your quote.") + f"""
<section class="page-head center-page"><div class="wrap narrow center">
  {dim('Message sent')}
  <h1>Thanks, we&rsquo;ve got your message</h1>
  <p class="lead">We&rsquo;ll be in touch soon. If it&rsquo;s urgent, give us a call on <a href="{TEL}">{PHONE}</a> (Mon&ndash;Thu 8&ndash;4, Fri 8&ndash;1).</p>
  <div class="btns center"><a class="btn btn-dark btn-lg" href="gallery.html">Browse the gallery {I['arrow']}</a><a class="btn btn-line btn-lg" href="index.html">Back to home</a></div>
</div></section>
""" + foot())

write("404.html", head("404.html", "Page Not Found | Bayswater Cabinets",
                       "Sorry, that page couldn't be found. Head back to Bayswater Cabinets' home page or get in touch.") + f"""
<section class="page-head center-page"><div class="wrap narrow center">
  {dim('404')}
  <h1>Sorry, that page doesn&rsquo;t exist</h1>
  <p class="lead">It may have moved when we updated our website. Try one of these instead.</p>
  <div class="btns center"><a class="btn btn-dark btn-lg" href="index.html">Home</a><a class="btn btn-line btn-lg" href="kitchens.html">Kitchens</a><a class="btn btn-line btn-lg" href="contact.html">Contact us</a></div>
</div></section>
""" + foot())

pages = ["", "kitchens.html", "cabinetry.html", "gallery.html", "about.html", "contact.html"]
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"  <url><loc>{DOMAIN}{p}</loc></url>\n" for p in pages) + "</urlset>\n")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
(SITE / "script.js").write_text("""(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');if(!b||!n)return;b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});})();
""")
print("ok")

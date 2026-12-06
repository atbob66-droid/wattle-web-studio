#!/usr/bin/env python3
"""Generate the Rusden Europro Automotive site into site/ (see rebuild.sh)."""
import json, sys
from pathlib import Path

OUT = Path(sys.argv[1])
DOM = "https://www.rusdeneuropro.com.au/"
PHONE = "(02) 6280 6263"
TEL = "tel:+61262806263"
MOB = "0403 681 837"
MTEL = "tel:+61403681837"
EMAIL = "rusdeneuropro@gmail.com"
ADDR = "22 Lyell Street, Fyshwick ACT 2609"
MAP = "https://www.google.com/maps/search/?api=1&query=22+Lyell+Street+Fyshwick+ACT+2609"

I = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'check': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
 'wrench': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
 'gear': '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
 'book': '<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h11"/>',
 'clip': '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 10l2 2 4-4M9 16h6"/>',
 'battery': '<rect x="3" y="7" width="16" height="11" rx="2"/><path d="M21 11v3M7 12.5h4M9 10.5v4M14 12.5h2"/>',
 'tyre': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 3v5M12 16v5M3 12h5M16 12h5"/>',
 'spark': '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 'brush': '<path d="M14 4l6 6-8 8H6v-6z"/><path d="M11 7l6 6"/>',
 'sun': '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18"/>',
 'tow': '<path d="M2 16V9h9v7M11 12h5l3 4"/><circle cx="6" cy="17" r="2"/><circle cx="17" cy="17" r="2"/><path d="M19 16h3"/>',
 'car': '<path d="M4 16V12l2-5h12l2 5v4z"/><circle cx="7.5" cy="16.5" r="1.8"/><circle cx="16.5" cy="16.5" r="1.8"/><path d="M4 12h16"/>',
 'cap': '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 'swap': '<path d="M4 8h14l-3-3M20 16H6l3 3"/>',
 'bolt': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
 'fax': '<rect x="6" y="3" width="12" height="6"/><rect x="3" y="9" width="18" height="9" rx="2"/><rect x="7" y="15" width="10" height="6"/>',
}

def ic(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'

NAV = [("index.html", "Home"), ("services.html", "Services"), ("zestino.html", "Zestino tyres"),
       ("shop.html", "Parts shop"), ("about.html", "About us"), ("contact.html", "Contact")]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Saira+Condensed:wght@700&family=Source+Sans+3:wght@400;600&display=swap">')

JSONLD = {
  "@context": "https://schema.org", "@type": "AutoRepair",
  "name": "Rusden Europro Automotive",
  "description": "Motor vehicle and transmission specialists in Fyshwick, Canberra: mechanical repairs, logbook servicing, ACT RWC and NSW pink slip inspections, tyres, upgrades, smash repair and towing.",
  "url": DOM, "logo": DOM + "images/rusden-europro-logo.png", "image": DOM + "images/og-image.jpg",
  "telephone": "+61 2 6280 6263", "faxNumber": "+61 2 6280 6261", "email": EMAIL,
  "address": {"@type": "PostalAddress", "streetAddress": "22 Lyell Street", "addressLocality": "Fyshwick",
              "addressRegion": "ACT", "postalCode": "2609", "addressCountry": "AU"},
  "openingHoursSpecification": [
      {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:30", "closes": "17:00"},
      {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "13:00"}],
  "priceRange": "Logbook service from $140",
}

HOURS_TABLE = '''<table class="hours">
  <caption class="sr-only">Opening hours</caption>
  <tbody>
    <tr><th scope="row">Monday &ndash; Friday</th><td>8:30 am &ndash; 5:00 pm</td></tr>
    <tr><th scope="row">Saturday</th><td>9:00 am &ndash; 1:00 pm</td></tr>
    <tr><th scope="row">Sunday</th><td>Closed</td></tr>
  </tbody>
</table>'''

def page(fname, title, desc, body):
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
<meta name="theme-color" content="#d71921">
<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="topline">
    <div class="wrap topline-row">
      <span>{ic("pin")} 22 Lyell Street, Fyshwick</span>
      <span class="tl-hours">{ic("clock")} Mon&ndash;Fri 8:30&ndash;5 &middot; Sat 9&ndash;1</span>
    </div>
  </div>
  <div class="wrap head-row">
    <a class="brand" href="index.html"><img src="images/rusden-europro-logo.png" alt="Rusden Europro Automotive, home" width="403" height="269"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{ic("menu")}<span>Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="btn btn-red head-call" href="{TEL}">{ic("phone")} {PHONE}</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="images/rusden-europro-logo-light.png" alt="Rusden Europro Automotive" width="403" height="269" loading="lazy">
      <p>Motor vehicle and transmission specialists in Fyshwick, Canberra. Quality repairs, servicing, tyres and upgrades.</p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list">
        <li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
        <li>{ic("phone")}<a href="{MTEL}">{MOB}</a></li>
        <li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ic("pin")}<a href="{MAP}">22 Lyell Street<br>Fyshwick ACT 2609</a></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Opening hours</h2>
      {HOURS_TABLE}
    </div>
    <div>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-nav">{nav}</ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>&copy; 2026 Rusden Europro Automotive &middot; Fyshwick, Canberra</p>
  </div>
</footer>
<div class="callbar" aria-label="Quick contact">
  <a href="{TEL}">{ic("phone")} Call to book</a>
  <a href="{MAP}">{ic("pin")} Directions</a>
</div>
<script src="script.js" defer></script>
</body>
</html>
'''
    (OUT / fname).write_text(html)


def head(eyebrow, h2, intro="", cls=""):
    p = f'<p class="sec-intro">{intro}</p>' if intro else ""
    return f'<div class="sec-head {cls}"><p class="eyebrow">{eyebrow}</p><h2>{h2}</h2>{p}</div>'

def cta(title="Book in your car", text="Ring the workshop to book a service or get a free quote. Courtesy cars, pick-up and delivery available."):
    return f'''<section class="cta">
  <div class="wrap cta-row">
    <div>
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-white btn-lg" href="{TEL}">{ic("phone")} {PHONE}</a>
      <a class="btn btn-line-w btn-lg" href="contact.html">Send an enquiry {ic("arrow")}</a>
    </div>
  </div>
</section>'''

LOGBOOK = ["Engine oil and oil filter", "Vehicle safety check", "Top up coolant and water", "Pump up tyres", "Adjust handbrake", "Battery test", "Vehicle light check", "Stamp logbook"]

def jobcard():
    a = "".join(f"<li>{ic('check')} {x}</li>" for x in LOGBOOK)
    return f'''<div class="jobs">
  <article class="job">
    <p class="job-no">Job card 01</p>
    <h3>Routine logbook service</h3>
    <p class="job-price"><span>from</span> $140</p>
    <p class="job-oil">10W40 semi-synthetic engine oil</p>
    <ul class="job-list">{a}</ul>
  </article>
  <article class="job job-eu">
    <p class="job-no">Job card 02</p>
    <h3>European vehicle service</h3>
    <p class="job-price"><span>from</span> $220</p>
    <p class="job-oil">5W40 fully synthetic engine oil</p>
    <ul class="job-list">{a}<li>{ic('check')} Service light reset</li></ul>
  </article>
</div>'''

SVC = [
 ("wrench", "Mechanical repairs", "Engine and diesel engine, cooling system, brakes and clutch, electrical, suspension and exhaust.", "services.html#repairs"),
 ("swap", "Transmission", "Transmission repairs from our transmission specialist.", "services.html#repairs"),
 ("book", "Logbook servicing", "Routine and European services that keep your logbook stamped.", "services.html#servicing"),
 ("clip", "Inspections", "ACT RWC, NSW pink slip, taxi inspections and gas certificates.", "services.html#inspections"),
 ("battery", "Batteries &amp; call-out", "Delkor or AC Delco batteries with 3 years&rsquo; warranty; jump starts.", "services.html#batteries"),
 ("tyre", "Tyres &amp; wheels", "Tyres fitted, balancing, wheel alignment and puncture repair.", "zestino.html"),
 ("spark", "Upgrades", "CarPlay and Android Auto, cameras, LED lights, exhausts, lift kits.", "services.html#upgrades"),
 ("tow", "Towing", "Canberra local towing and interstate towing.", "services.html#towing"),
]

# ---------------------------------------------------------------- index
svc_cards = "".join(f'<li><a class="svc" href="{href}">{ic(i, "i svc-i")}<span class="svc-t">{t}</span><span class="svc-d">{d}</span></a></li>' for i, t, d, href in SVC)

index = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow"><span class="slash" aria-hidden="true"></span>Fyshwick, Canberra</p>
      <h1>Motor vehicle and transmission specialists</h1>
      <p class="lead">Quality automotive repairs, transmission work and servicing at 22 Lyell Street, Fyshwick, with over 30 years in the trade. Ring us to book in a service or get a free quote.</p>
      <div class="hero-actions">
        <a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")} Book in: {PHONE}</a>
        <a class="btn btn-dark-line btn-lg" href="{MAP}">{ic("pin")} Get directions</a>
      </div>
      <ul class="hero-facts">
        <li><strong>$140</strong><span>logbook service from</span></li>
        <li><strong>30+ yrs</strong><span>experienced mechanics</span></li>
        <li><strong>Sat</strong><span>open Saturday 9&ndash;1</span></li>
      </ul>
    </div>
    <figure class="hero-photo">
      <img src="images/red-mustang-on-hoist-workshop.jpg" alt="A red classic Mustang raised on a hoist in the Rusden Europro workshop in Fyshwick" width="1200" height="798">
    </figure>
  </div>
</section>

<section class="section graphite">
  <div class="wrap jobs-wrap">
    <div class="jobs-intro">
      <p class="eyebrow eyebrow-light"><span class="slash" aria-hidden="true"></span>Servicing</p>
      <h2>Logbook servicing with clear prices</h2>
      <p>Both services include a vehicle safety check and a stamped logbook. Premium services can add air and pollen filters, spark plugs, timing belt, drive belts and pulleys.</p>
      <a class="btn btn-red" href="{TEL}">{ic("phone")} Book a service</a>
    </div>
    {jobcard()}
  </div>
</section>

<section class="section">
  <div class="wrap">
    {head("What we do", "Repairs, servicing and more under one roof", "From a routine service to transmission work, inspections, tyres and upgrades.")}
    <ul class="svc-grid">{svc_cards}</ul>
    <p class="more-row"><a class="text-link" href="services.html">See every service {ic("arrow")}</a></p>
  </div>
</section>

<section class="perks">
  <div class="wrap perks-row">
    <h2 class="sr-only">Extras for our customers</h2>
    <ul class="perk-list">
      <li>{ic("car", "i i-lg")}<span><b>Courtesy cars</b> available</span></li>
      <li>{ic("swap", "i i-lg")}<span><b>Pick-up and delivery</b> vehicle service</span></li>
      <li>{ic("bolt", "i i-lg")}<span><b>Emergency</b> call-out service</span></li>
      <li>{ic("cap", "i i-lg")}<span><b>10% off labour</b> on vehicle service for students with a valid student card</span></li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <figure class="split-photo">
      <img src="images/rusden-team.jpg" alt="The Rusden Europro team standing together in the workshop" width="1600" height="1067">
    </figure>
    <div class="split-copy">
      <p class="eyebrow"><span class="slash" aria-hidden="true"></span>The workshop</p>
      <h2>Experienced hands on your car</h2>
      <p>Our workshop is led by Timmy, an ACT RWC inspector, NSW rego inspector and transmission specialist with more than 30 years as a mechanic, and Mick, our suspension specialist, also with more than 30 years&rsquo; experience.</p>
      <p>In the office you&rsquo;ll find Pan, our office manager, and Jing, our marketing specialist, while Toni looks after Zestino tyre wholesale.</p>
      <a class="text-link" href="about.html">Meet the team {ic("arrow")}</a>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="wrap">
    {head("Tyres and parts", "Zestino dealer and parts shop")}
    <div class="duo">
      <a class="duo-tile" href="zestino.html">
        <img src="images/zestino-semi-slick-tyre.jpg" alt="Zestino semi-slick tyre on a bronze alloy wheel" width="1288" height="1600">
        <span class="duo-cap"><span class="duo-t">Zestino tyres</span><span class="duo-d">Canberra dealer for Zestino semi-slick tyres. Supplied and fitted.</span></span>
      </a>
      <a class="duo-tile" href="shop.html">
        <img src="images/parts-shop-counter.jpg" alt="The parts shop counter at Rusden Europro with car care products on shelves" width="640" height="480">
        <span class="duo-cap"><span class="duo-t">Rusden Vehicle Mart</span><span class="duo-d">Wipers, fluids, cleaners, batteries and accessories at the counter.</span></span>
      </a>
    </div>
  </div>
</section>

<section class="section visit">
  <div class="wrap visit-grid">
    <div>
      <p class="eyebrow"><span class="slash" aria-hidden="true"></span>Visit us</p>
      <h2>22 Lyell Street, Fyshwick</h2>
      {HOURS_TABLE}
      <div class="hero-actions">
        <a class="btn btn-red" href="{TEL}">{ic("phone")} {PHONE}</a>
        <a class="btn btn-dark-line" href="{MAP}">{ic("pin")} Directions</a>
      </div>
    </div>
    <figure class="visit-photo">
      <img src="images/rusden-motors-sign-lyell-street.jpg" alt="The Rusden Motors sign at number 22 Lyell Street, Fyshwick, with the workshop building behind" width="680" height="452">
    </figure>
  </div>
</section>
{cta()}'''

page("index.html", "Rusden Europro Automotive | Mechanic & Transmission Specialists, Fyshwick",
     "European car and transmission specialists at 22 Lyell Street, Fyshwick. Logbook service from $140, repairs, ACT RWC and NSW pink slips, tyres. Call (02) 6280 6263.",
     index)

# ---------------------------------------------------------------- services
def block(id_, icon, title, body, img=None, alt="", w=0, h=0):
    fig = f'<figure class="sb-photo"><img src="images/{img}" alt="{alt}" width="{w}" height="{h}"></figure>' if img else ""
    return f'''<article class="sblock{' has-photo' if img else ''}" id="{id_}">
  <div class="sb-copy"><h3>{ic(icon, "i sb-i")} {title}</h3>{body}</div>{fig}
</article>'''

def ul(items):
    return '<ul class="ticks">' + "".join(f"<li>{ic('check')} {x}</li>" for x in items) + "</ul>"

services = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light"><span class="slash" aria-hidden="true"></span>Services</p>
    <h1>Mechanical repairs and vehicle servicing specialists</h1>
    <p class="lead">Everything we do at 22 Lyell Street, Fyshwick. Ring {PHONE} to book in or get a free quote.</p>
  </div>
</section>

<section class="section">
  <h2 class="sr-only">Our services</h2>
  <div class="wrap sblocks">
    {block("repairs", "wrench", "Mechanical repairs", ul(["Engine and diesel engine", "Transmission", "Cooling system", "Brakes and clutch", "Electrical system", "Suspension system", "Exhaust system", "Window regulators and door locks", "A/C system and A/C re-gas"]), "mechanic-under-bonnet.jpg", "Mechanic working under the bonnet of a car in the workshop", 1200, 798)}
    <div class="sblock sb-jobs" id="servicing">
      <div class="sb-copy"><h3>{ic("book", "i sb-i")} Logbook servicing</h3><p>Routine and European vehicle services. Premium services can also include replacing the air filter, pollen filter, spark plugs, timing belt, drive belts and pulleys.</p></div>
      {jobcard()}
    </div>
    {block("inspections", "clip", "Vehicle inspections", ul(["ACT RWC", "NSW pink slip", "Taxi inspection", "Gas certificate"]), "mechanic-wheel-on-hoist.jpg", "Mechanic checking a wheel on a car raised on a hoist", 680, 452)}
    {block("batteries", "battery", "Battery replacement and call-out", "<p>Replacement Delkor or AC Delco batteries with a 3-year warranty, plus a call-out service for jump starts or battery replacement.</p>")}
    {block("upgrades", "spark", "Vehicle upgrades", ul(["CarPlay and Android Auto head unit systems", "Reverse cameras and reverse sensors", "HID and LED headlight upgrades", "X-Force and HKS exhaust systems", "HKS and K&amp;N intake systems", "Coil-over kits and 4WD lift kits", "Bull bars, tow bars, roof racks and wide mirrors"]), "twin-tip-exhaust-fitted.jpg", "Polished twin-tip exhaust fitted under a white car", 853, 640)}
    {block("tyres", "tyre", "Tyre service", "<p><strong>We are the Zestino semi-slick tyre dealer for Canberra</strong>, supplying and fitting the Zestino semi-slick range.</p>" + ul(["Replace wheels and tyres", "Wheel balance and wheel alignment", "Puncture repair", "4x4 AT/MT tyres, Haida passenger tyres", "Bridgestone, Michelin, Pirelli, Dunlop and Continental tyres", "Run-flat tyres"]) + '<p><a class="text-link" href="zestino.html">Zestino tyre prices ' + ic("arrow") + '</a></p>', "zestino-tyres-outside-workshop.jpg", "Stacks of Zestino tyres outside the workshop beside a Zestino flag", 720, 960)}
    {block("smash", "car", "Smash repair", ul(["Vehicle repair, parts removal and refit, and paint", "Paintless dent repair for hail damage", "Brake caliper painting"]))}
    {block("plasti-dip", "brush", "Plasti Dip paint", "<p>Paint wheels, smoked tail lights, grilles or the whole vehicle.</p>", "plasti-dip-painted-wheels.jpg", "Alloy wheels painted bright pink, orange and blue", 640, 853)}
    {block("glass", "sun", "Windscreens, windows and tint", ul(["Genuine or UYAO windscreen replacement", "Genuine, aftermarket or second-hand window glass", "SunTek carbon charcoal window tint"]))}
    {block("parts", "gear", "Rusden car parts mart", '<p>We sell the most popular vehicle products at the counter, from W&uuml;rth and Liqui Moly to Tomcat wipers.</p><p><a class="text-link" href="shop.html">See the parts shop ' + ic("arrow") + '</a></p>')}
    {block("towing", "tow", "Towing service", "<p>Canberra local towing and interstate towing.</p>")}
  </div>
</section>

<section class="section tint">
  <div class="wrap">
    {head("From the workshop", "Recent work")}
    <ul class="gallery">
      <li><img src="images/blue-lancer-painted-wheels.jpg" alt="Blue Mitsubishi Lancer with black wheels and red pinstripe in the workshop" width="853" height="640"></li>
      <li><img src="images/exhaust-system-underside.jpg" alt="Stainless twin-tip exhaust system seen from under a car" width="640" height="853"></li>
      <li><img src="images/black-hatch-headlights.jpg" alt="Black hatchback in the workshop with its headlights on" width="1200" height="799"></li>
      <li><img src="images/red-lancer-before-after.jpg" alt="Two photos of the front of a red Mitsubishi Lancer" width="640" height="887"></li>
      <li><img src="images/subaru-wheels-before-after.jpg" alt="Photos of a white Subaru and its alloy wheels" width="640" height="887"></li>
      <li><img src="images/workshop-hoists.jpg" alt="Cars raised on hoists in the Rusden Europro workshop" width="680" height="452"></li>
    </ul>
  </div>
</section>
{cta()}'''

page("services.html", "Services | Rusden Europro Automotive, Fyshwick",
     "Mechanical and transmission repairs, logbook servicing from $140, ACT RWC and NSW pink slips, batteries, upgrades, tyres, smash repair, Plasti Dip, tint and towing.",
     services)

# ---------------------------------------------------------------- shop
SHOP = [
 ("Fitted in the workshop", [("Delkor battery", "from $180 with fitment"), ("CarPlay and Android Auto system", "from $800 with fitment"), ("Textar brake pads", "from $250 a pair with fitment")]),
 ("Fluids and additives", [("W&uuml;rth windscreen de-icer", "$30 per bottle"), ("Liqui Moly fuel system cleaner and conditioner", "$30 per bottle"), ("Nulon DOT4 brake fluid", "$12.85 per bottle"), ("WD-40 multi-purpose lubricant", "$12 per bottle"), ("Penrite OEM red coolant", "$62 per bottle")]),
 ("Cleaning and care", [("W&uuml;rth interior cleaner", "$30 per bottle"), ("Bars Bugs windscreen cleaner", "$5 per bottle"), ("Tomcat tyre shine", "$10 per bottle"), ("BTC surface wipes", "$6 per pack"), ("Sedona all-purpose cloth", "$10 each"), ("Alcohol 75% sanitiser", "100 ml $1 &middot; 500 ml $3.50")]),
 ("Accessories", [("Tomcat soft blade wipers", "$40 a pair"), ("BTC long-arm phone mount", "$15 each"), ("Fyndr USB charger", "$20 per pack"), ("Air freshener", "$4 each"), ("Cigarette ash jumbo bucket", "$5 each")]),
]
shop_html = ""
for grp, items in SHOP:
    rows = "".join(f'<tr><th scope="row">{n}</th><td>{p}</td></tr>' for n, p in items)
    shop_html += f'<div class="price-card"><h3>{grp}</h3><table class="plist"><caption class="sr-only">{grp}</caption><tbody>{rows}</tbody></table></div>'

shop = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light"><span class="slash" aria-hidden="true"></span>Parts shop</p>
    <h1>Rusden Vehicle Mart</h1>
    <p class="lead">Popular vehicle products at the counter at 22 Lyell Street, from fluids and wipers to batteries and CarPlay systems fitted in the workshop.</p>
  </div>
</section>
<section class="section">
  <div class="wrap shop-grid">
    <div class="price-cols"><h2 class="sr-only">Price list</h2>{shop_html}</div>
    <aside class="shop-side">
      <figure class="side-photo"><img src="images/parts-shop-shelves.jpg" alt="Shelves of oils, coolant and car care products in the Rusden parts shop" width="640" height="480"></figure>
      <figure class="side-photo"><img src="images/btc-surface-wipes.jpg" alt="Packs of BTC surface wipes on the shop counter" width="640" height="480"></figure>
      <p class="note">Prices subject to change. Call {PHONE} to check stock.</p>
    </aside>
  </div>
</section>
{cta("Need something fitted?", "Batteries, brake pads and CarPlay systems are fitted in our workshop. Ring to book a time.")}'''

page("shop.html", "Parts Shop | Rusden Europro Automotive, Fyshwick",
     "Rusden Vehicle Mart in Fyshwick: wipers, de-icer, fuel system cleaner, brake fluid, coolant, cleaners and accessories, plus batteries, brake pads and CarPlay fitted.",
     shop)

# ---------------------------------------------------------------- zestino
G07A = [("205/45/R16", "$150"), ("225/45/R17", "$158"), ("215/45/R17", "$185"), ("235/45/R17", "$187"), ("235/40/R18", "$190"), ("255/35/R18", "$195"), ("235/40/R17", "$200"), ("225/40/R18", "$205"), ("265/35/R18", "$220"), ("235/35/R19", "$220")]
G07R = [("195/50/R15", "$175"), ("195/55/R15", "$175"), ("205/40/R17", "$178"), ("205/45/R16", "$183"), ("205/45/R17", "$193"), ("205/50/R15", "$193"), ("205/55/R16", "$193"), ("215/40/R17", "$193"), ("215/45/R17", "$193"), ("235/40/R18", "$198"), ("225/45/R17", "$213"), ("225/40/R18", "$215"), ("235/40/R17", "$215"), ("245/40/R17", "$222"), ("235/45/R17", "$230"), ("235/45/R18", "$230"), ("245/40/R18", "$230"), ("235/35/R19", "$240"), ("255/40/R17", "$240"), ("255/35/R18", "$245"), ("265/35/R18", "$250"), ("245/35/R19", "$250"), ("245/40/R19", "$260"), ("265/30/R19", "$260"), ("265/40/R18", "$268"), ("275/30/R19", "$275"), ("275/35/R18", "$275"), ("285/35/R18", "$283"), ("275/35/R19", "$285"), ("285/30/R19", "$285"), ("295/30/R19", "$295"), ("285/35/R20", "$330")]
G07RS = [("195/50/R15", "$198"), ("195/55/R15", "$205"), ("205/40/R17", "$205"), ("205/45/R16", "$215"), ("205/45/R17", "$222"), ("205/50/R15", "$222"), ("215/40/R17", "$222"), ("205/55/R16", "$230"), ("215/45/R17", "$230"), ("225/45/R17", "$245"), ("235/40/R17", "$250"), ("245/40/R17", "$255"), ("255/40/R18", "$270"), ("235/40/R18", "$278"), ("245/40/R18", "$280"), ("255/35/R18", "$288"), ("235/45/R18", "$295"), ("235/35/R19", "$297"), ("245/40/R19", "$305"), ("265/35/R18", "$307"), ("245/35/R19", "$310"), ("265/30/R19", "$315"), ("275/30/R19", "$338"), ("275/35/R19", "$340"), ("265/40/R18", "$345"), ("275/35/R18", "$345"), ("285/30/R19", "$350"), ("285/35/R18", "$360"), ("295/30/R19", "$365"), ("285/35/R20", "$398")]

def tyre_table(name, tw, rows, open_=False):
    r = "".join(f'<tr><th scope="row">{s}</th><td>{p}</td></tr>' for s, p in rows)
    return f'''<details class="tyre"{' open' if open_ else ''}>
  <summary><span class="ty-name">Gredge {name}</span><span class="ty-tw">{tw}</span><span class="ty-n">{len(rows)} sizes</span></summary>
  <table class="plist ty-table"><caption class="sr-only">Zestino Gredge {name} {tw} prices by size</caption>
  <thead><tr><th scope="col">Size</th><th scope="col">Price</th></tr></thead><tbody>{r}</tbody></table>
</details>'''

zestino = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light"><span class="slash" aria-hidden="true"></span>Zestino tyres</p>
    <h1>Zestino semi-slick tyre dealer for Canberra</h1>
    <p class="lead">We supply and fit the Zestino semi-slick range, plus Zestino drag radials and 4WD mud-terrain tyres. Prices by size below; call {PHONE} to order or book a fitting.</p>
  </div>
</section>
<section class="section">
  <div class="wrap tyre-top">
    <div class="tyre-feature">
      <article class="tf">
        <img src="images/zestino-mt-tyres.jpg" alt="Three Zestino Grack M/T mud-terrain tyres" width="640" height="480">
        <div><h2>4WD MT tyres</h2><p class="tf-price">from <b>$1,000</b> a set</p><p>with fitment and balance</p></div>
      </article>
      <article class="tf">
        <img src="images/zestino-gredge-07rs-stack.jpg" alt="A stack of new Zestino Gredge 07RS semi-slick tyres" width="480" height="640">
        <div><h2>ST400 drag radial <span class="tw">TW000</span></h2>
        <table class="plist"><caption class="sr-only">Zestino ST400 drag radial prices</caption><tbody><tr><th scope="row">255/60/R15</th><td>$340</td></tr><tr><th scope="row">275/60/R15</th><td>$365</td></tr></tbody></table></div>
      </article>
    </div>
  </div>
  <div class="wrap">
    {head("Semi-slick range", "Zestino Gredge prices by size", "Tap a range to see every size.")}
    <div class="tyres">
      {tyre_table("07A", "TW280", G07A, True)}
      {tyre_table("07R", "TW240", G07R)}
      {tyre_table("07RS", "TW140", G07RS)}
    </div>
    <p class="note">Prices per tyre as listed by Rusden Europro. Call to confirm stock and fitting.</p>
  </div>
</section>
{cta("Order Zestino tyres", "Tell us your size and car, and we&rsquo;ll check stock and book in a fitting.")}'''

page("zestino.html", "Zestino Tyres Canberra | Rusden Europro Automotive",
     "Zestino semi-slick tyre dealer in Canberra: Gredge 07A, 07R and 07RS prices by size, ST400 drag radials and 4WD MT tyres, supplied and fitted in Fyshwick.",
     zestino)

# ---------------------------------------------------------------- about
TEAM = [
 ("Workshop", [("timmy.png", "Timmy", "ACT RWC inspector, NSW rego inspector, transmission specialist, 30+ years experienced mechanic", 288, 343, "50% 20%"),
               ("mick.jpg", "Mick", "Suspension specialist, 30+ years experienced mechanic", 800, 534, "40% 40%"),
               ("matias.jpg", "Matias", "Workshop assistant", 828, 1183, "50% 30%"),
               ("raymond.jpg", "Raymond", "Workshop assistant", 800, 534, "50% 40%")]),
 ("Office", [("pan.jpg", "Pan", "Office manager", 1024, 683, "45% 40%"),
             ("jing.jpg", "Jing", "Marketing specialist", 800, 534, "50% 40%"),
             ("toni.jpg", "Toni", "Zestino tyre wholesaler", 591, 863, "50% 25%")]),
]
team_html = ""
for grp, ppl in TEAM:
    lis = "".join(f'<li class="person"><img src="images/{f}" alt="{n}" width="{w}" height="{h}" style="object-position:{pos}"><h4>{n}</h4><p>{r}</p></li>' for f, n, r, w, h, pos in ppl)
    team_html += f'<h3 class="team-h">{grp}</h3><ul class="team">{lis}</ul>'

about = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light"><span class="slash" aria-hidden="true"></span>About us</p>
    <h1>We are Rusden Europro Automotive</h1>
    <p class="lead">Quality automotive repairs, transmission specialists and servicing at 22 Lyell Street, Fyshwick.</p>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div class="split-copy">
      <h2>Motor vehicle and transmission specialists</h2>
      <p>Please ring us on <a href="{TEL}">{PHONE}</a> to book in a service or get a free quote.</p>
      <p>We also provide a courtesy car service, pick-up and delivery, and an emergency call-out service. Students who show a valid student card get 10% off labour on vehicle servicing.</p>
    </div>
    <figure class="split-photo">
      <img src="images/rusden-team.jpg" alt="The Rusden Europro team standing together in the workshop" width="1600" height="1067">
    </figure>
  </div>
</section>
<section class="section tint">
  <div class="wrap">
    {head("The team", "Who you&rsquo;ll meet")}
    {team_html}
  </div>
</section>
<section class="section">
  <div class="wrap">
    <ul class="strip">
      <li><img src="images/workshop-hoists.jpg" alt="Cars on hoists in the workshop" width="680" height="452"></li>
      <li><img src="images/mechanic-wheel-on-hoist.jpg" alt="Mechanic working on a wheel of a car on a hoist" width="680" height="452"></li>
      <li><img src="images/courtesy-car-sticker.jpg" alt="Rusden Europro courtesy service sticker on a car door" width="680" height="452"></li>
    </ul>
  </div>
</section>
{cta()}'''

page("about.html", "About Us | Rusden Europro Automotive, Fyshwick",
     "Meet the Rusden Europro team in Fyshwick: 30+ years experienced mechanics, ACT RWC and NSW rego inspections, transmission and suspension specialists.",
     about)

# ---------------------------------------------------------------- contact
contact = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light"><span class="slash" aria-hidden="true"></span>Contact</p>
    <h1>Book in or get a free quote</h1>
    <p class="lead">Call the workshop, email us, or send an enquiry below and we&rsquo;ll get back to you.</p>
  </div>
</section>
<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-card">
      <h2>Contact details</h2>
      <ul class="c-list">
        <li>{ic("phone", "i i-lg")}<div><span class="c-lab">Phone</span><a href="{TEL}">{PHONE}</a></div></li>
        <li>{ic("phone", "i i-lg")}<div><span class="c-lab">Mobile</span><a href="{MTEL}">{MOB}</a></div></li>
        <li>{ic("mail", "i i-lg")}<div><span class="c-lab">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{ic("pin", "i i-lg")}<div><span class="c-lab">Workshop</span><a href="{MAP}">22 Lyell Street<br>Fyshwick ACT 2609</a></div></li>
        <li>{ic("chat", "i i-lg")}<div><span class="c-lab">WeChat</span><span>Europro_canberra</span></div></li>
        <li>{ic("fax", "i i-lg")}<div><span class="c-lab">Fax</span><span>(02) 6280 6261</span></div></li>
      </ul>
      <h2 class="mt">Opening hours</h2>
      {HOURS_TABLE}
      <figure class="visit-photo small"><img src="images/rusden-motors-sign-lyell-street.jpg" alt="The Rusden Motors sign at 22 Lyell Street, Fyshwick" width="680" height="452"></figure>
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
        <p><label for="f-car">Car (make, model, year)</label><input id="f-car" name="car"></p>
        <p><label for="f-need">What do you need?</label><select id="f-need" name="service"><option>Service</option><option>Repair</option><option>Inspection (RWC / pink slip)</option><option>Tyres</option><option>Upgrade</option><option>Smash repair or paint</option><option>Towing</option><option>Something else</option></select></p>
      </div>
      <p><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="5"></textarea></p>
      <p><button class="btn btn-red btn-lg" type="submit">Send enquiry {ic("arrow")}</button></p>
    </form>
  </div>
</section>'''

page("contact.html", "Contact | Rusden Europro Automotive, 22 Lyell St Fyshwick",
     "Call (02) 6280 6263 or 0403 681 837, email rusdeneuropro@gmail.com or visit 22 Lyell Street, Fyshwick ACT. Open Mon to Fri 8:30 to 5, Sat 9 to 1.",
     contact)

thanks = f'''<section class="page-hero tall">
  <div class="wrap">
    <p class="eyebrow eyebrow-light"><span class="slash" aria-hidden="true"></span>Message sent</p>
    <h1>Thanks, we&rsquo;ve got your enquiry</h1>
    <p class="lead">We&rsquo;ll get back to you as soon as we can. To book in sooner, give the workshop a call.</p>
    <div class="hero-actions"><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")} {PHONE}</a><a class="btn btn-line-w btn-lg" href="index.html">Back to home</a></div>
  </div>
</section>'''
page("thanks.html", "Thanks for Your Enquiry | Rusden Europro Automotive", "Thanks for contacting Rusden Europro Automotive in Fyshwick. We'll be in touch soon.", thanks)

nf = f'''<section class="page-hero tall">
  <div class="wrap">
    <p class="eyebrow eyebrow-light"><span class="slash" aria-hidden="true"></span>Page not found</p>
    <h1>Sorry, that page isn&rsquo;t here</h1>
    <p class="lead">It may have moved when our website was updated. Try our services or give us a call.</p>
    <div class="hero-actions"><a class="btn btn-red btn-lg" href="services.html">Our services</a><a class="btn btn-line-w btn-lg" href="{TEL}">{ic("phone")} {PHONE}</a></div>
  </div>
</section>'''
page("404.html", "Page Not Found | Rusden Europro Automotive", "This page couldn't be found. See Rusden Europro Automotive's services, tyres and contact details.", nf)

(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{DOM if h == 'index.html' else DOM + h}</loc></url>\n" for h, _ in NAV) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n")
print("built")

#!/usr/bin/env python3
"""Generate The Famous Australian Sign Co site pages (shared header/footer)."""
import json
from pathlib import Path

SITE = Path("/home/user/wattle-web-studio/leads/famous-australian-sign-co-albury/site")
DOMAIN = "https://www.famoussigns.com.au/"
NAME = "The Famous Australian Sign Co"
TEL = "02 6040 5225"; TEL_H = "tel:+61260405225"
MOB = "0416 203 917"; MOB_H = "tel:+61416203917"
FAX = "02 6040 5335"
EMAIL = "allan@famoussigns.com.au"
ADDR = "1/952 Carcoola Street, Albury NSW 2640"
MAP = "https://www.google.com/maps/search/?api=1&query=1%2F952+Carcoola+Street+Albury+NSW+2640"
FB = "https://www.facebook.com/p/The-Famous-Australian-Sign-Co-100068190260567/"
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;700&family=Zilla+Slab:ital,wght@0,700;1,700&display=swap">'

P = {
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "store": '<path d="M3 9l1.5-5h15L21 9"/><path d="M3 9h18v2a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0z"/><path d="M5 13v8h14v-8"/><path d="M10 21v-5h4v5"/>',
 "truck": '<path d="M1 5h14v11H1z"/><path d="M15 9h4l3 3v4h-7z"/><circle cx="5.5" cy="18.5" r="2"/><circle cx="18.5" cy="18.5" r="2"/>',
 "bulb": '<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V16h8v-1.3A7 7 0 0 0 12 2z"/>',
 "neon": '<path d="M4 17c2-6 4-6 5-3s3 3 4-2 3-6 4-3 2 6 3 5"/><path d="M2 21h20"/><path d="M2 3h20"/>',
 "flag": '<path d="M4 22V3"/><path d="M4 4h14l-3 5 3 5H4"/>',
 "print": '<path d="M6 9V2h12v7"/><rect x="2" y="9" width="20" height="9" rx="2"/><path d="M6 14h12v8H6z"/>',
 "type": '<path d="M4 7V4h16v3"/><path d="M9 20h6"/><path d="M12 4v16"/>',
 "sticker": '<path d="M15.5 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V8.5z"/><path d="M15 3v4a2 2 0 0 0 2 2h4"/>',
 "pen": '<path d="M12 19l7-7 3 3-7 7z"/><path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18z"/><path d="M2 2l7.6 7.6"/><circle cx="11" cy="11" r="2"/>',
 "building": '<rect x="4" y="2" width="16" height="20" rx="1"/><path d="M9 22v-4h6v4M8 6h.01M12 6h.01M16 6h.01M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01"/>',
 "arrow": '<path d="M5 12h14M13 5l7 7-7 7"/>',
 "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
 "fb": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "fax": '<path d="M6 9V2h12v7"/><rect x="2" y="9" width="20" height="13" rx="2"/><path d="M6 13h4M6 17h4M14 13h4v4h-4z"/>',
}
def ic(n): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{P[n]}</svg>'

NAV = [("index.html", "Home"), ("services.html", "Services"), ("work.html", "Our work"), ("about.html", "About"), ("contact.html", "Contact")]

def head(file, title, desc, extra=""):
    url = DOMAIN + ("" if file == "index.html" else file)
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
<meta property="og:locale" content="en_AU">
<meta name="theme-color" content="#07401f">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap hdr">
    <a class="brand" href="index.html"><img src="images/famous-australian-sign-co-logo.jpg" alt="The Famous Australian Sign Co logo: a kangaroo and an emu either side of the company name" width="300" height="185" loading="eager"><span class="brand-name">The Famous Australian Sign&nbsp;Co<small>Signwriters &middot; Albury</small></span></a>
    <nav class="nav" aria-label="Main">
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu"><span class="bars" aria-hidden="true"></span>Menu</button>
      <ul id="menu">{"".join(f'<li><a href="{h}"' + (' aria-current="page"' if h == file else '') + f'>{t}</a></li>' for h, t in NAV)}</ul>
    </nav>
    <a class="btn btn-gold hdr-call" href="{TEL_H}" aria-label="Call {TEL}">{ic("phone")}<span>{TEL}</span></a>
  </div>
</header>
<main id="main">
'''

def foot():
    return f'''</main>
<footer class="site-footer">
  <div class="wrap ft">
    <div class="ft-brand">
      <img src="images/famous-australian-sign-co-logo.jpg" alt="" width="300" height="185" loading="lazy">
      <p><strong>{NAME}</strong><br>Signs of all kinds for Albury, Wodonga, the Riverina, Southern New South Wales and North East Victoria.</p>
    </div>
    <div>
      <h2>Contact</h2>
      <ul>
        <li><a href="{TEL_H}">Phone {TEL}</a></li>
        <li><a href="{MOB_H}">Mobile {MOB}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{FB}" rel="noopener">Facebook</a></li>
      </ul>
    </div>
    <div>
      <h2>Visit</h2>
      <ul>
        <li>1/952 Carcoola Street<br>Albury NSW 2640</li>
        <li><a href="{MAP}" rel="noopener">Get directions</a></li>
        <li>Mon&ndash;Fri 8:30am&ndash;5:30pm<br>Weekends by appointment</li>
      </ul>
    </div>
    <div>
      <h2>Pages</h2>
      <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
    </div>
  </div>
  <div class="wrap ft-bottom">
    <span>&copy; 2026 {NAME}. All rights reserved.</span>
    <span>Albury &middot; Wodonga &middot; Riverina &middot; Southern NSW &middot; North East Victoria</span>
  </div>
</footer>
<div class="callbar"><a class="cb-call" href="{TEL_H}">{ic("phone")}Call {TEL}</a><a class="cb-mail" href="contact.html">{ic("mail")}Email</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''

def pr(img, title, sub="", w=300, h=225, cls="", alt=None):
    alt = alt or title
    c = f' class="print {cls}"' if cls else ' class="print"'
    s = f'<span>{sub}</span>' if sub else ''
    return f'<figure{c}><img src="images/work/{img.replace('.jpg', '.webp')}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"><figcaption><b>{title}</b>{s}</figcaption></figure>'

def cta(title="Need a sign? Talk to Allan.", text=f"Call the workshop on {TEL}, or send us an email and we&rsquo;ll get back to you."):
    return f'''<section class="cta">
  <div class="wrap cta-in">
    <div><h2>{title}</h2><p>{text}</p></div>
    <div class="btn-row"><a class="btn btn-green btn-lg" href="{TEL_H}">{ic("phone")}Call {TEL}</a><a class="btn btn-outline btn-lg" href="contact.html">{ic("mail")}Send an enquiry</a></div>
  </div>
</section>
'''

HOURS = '''<table class="hours">
  <caption class="vh">Trading hours</caption>
  <tbody>
  <tr><th scope="row">Monday &ndash; Friday</th><td>8:30am &ndash; 5:30pm</td></tr>
  <tr><th scope="row">Saturday &amp; Sunday</th><td>By appointment</td></tr>
  </tbody>
</table>'''

SERVICES = [
 ("store", "Shop fronts", "Fascia signs, window lettering and business signage that makes your shop easy to find."),
 ("building", "Corporate installations", "Pylon and building signs installed for national brands and local businesses."),
 ("truck", "Vehicles &amp; trailers", "Cars, vans, utes and trailers lettered with your name, logo and phone number."),
 ("bulb", "Illuminated signs", "Signs that keep working for you after dark."),
 ("neon", "Neon signs", "Neon for shopfronts, bars and businesses that want to glow."),
 ("flag", "Banners &amp; displays", "Banners and displays for events, sales, sites and shows."),
 ("print", "Digital printing", "Full-colour digital printing for signs, posters and panels."),
 ("sticker", "Vinyl stickers &amp; lettering", "Computerised lettering and vinyl stickers cut to suit."),
]

def jsonld():
    d = {
        "@context": "https://schema.org", "@type": "LocalBusiness",
        "name": NAME, "url": DOMAIN, "image": DOMAIN + "images/og-image.jpg",
        "logo": DOMAIN + "images/famous-australian-sign-co-logo.jpg",
        "description": "Signwriters in Albury NSW: signs of all kinds, shop fronts, vehicle signage, illuminated and neon signs, digital printing, banners, displays and vinyl stickers.",
        "telephone": "+61 2 6040 5225", "faxNumber": "+61 2 6040 5335", "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "1/952 Carcoola Street", "addressLocality": "Albury", "addressRegion": "NSW", "postalCode": "2640", "addressCountry": "AU"},
        "areaServed": ["Albury", "Wodonga", "Riverina", "Southern New South Wales", "North East Victoria"],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:30", "closes": "17:30"}],
        "sameAs": [FB],
    }
    return '<script type="application/ld+json">\n' + json.dumps(d, indent=1, ensure_ascii=False) + '\n</script>\n'

# ---------------- index ----------------
idx = head("index.html", "Signwriters Albury | The Famous Australian Sign Co",
  "Signwriters in Albury for over 20 years: shop fronts, vehicle signage, illuminated and neon signs, banners, digital printing and vinyl stickers. Call 02 6040 5225.",
  jsonld())
idx += f'''<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow">Signwriters &middot; Albury NSW</p>
      <h1>Signs that get your business <span class="hl">noticed.</span></h1>
      <p class="lead">Operating for over 20 years, we bring a wealth of experience to businesses who want to project their image: shop fronts, vehicles, illuminated and neon signs, banners and more.</p>
      <div class="hero-btns">
        <a class="btn btn-gold btn-lg" href="{TEL_H}">{ic("phone")}Call {TEL}</a>
        <a class="btn btn-line btn-lg" href="work.html">See our work{ic("arrow")}</a>
      </div>
      <ul class="hero-facts">
        <li>{ic("pin")}Carcoola Street, Albury</li>
        <li>{ic("clock")}Mon&ndash;Fri 8:30&ndash;5:30</li>
      </ul>
    </div>
    <div class="board-wrap" aria-hidden="true">
      <div class="dim"><span>Made to be read from the road</span></div>
      <div class="board">
        <span class="b-top">The Famous</span>
        <span class="b-name">Australian Sign&nbsp;Co</span>
        <span class="b-tel">Phone {TEL}</span>
        <span class="co co1">Cast vinyl lettering</span>
        <span class="co co2">Digital print panel</span>
        <span class="co co3">Phone big &amp; clear</span>
      </div>
      <div class="posts"><i></i><i></i></div>
    </div>
  </div>
</section>
<div class="chips" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="tag">What we make</p>
      <h2>All kinds of signs, under one roof</h2>
      <p>From a single vinyl sticker to a pylon sign on the highway, we&rsquo;ll make your corporate image stand out from the crowd.</p>
    </div>
    <ul class="svc-grid">
      {"".join(f'<li>{ic(i)}<h3>{t}</h3><p>{d}</p></li>' for i, t, d in SERVICES)}
    </ul>
    <p style="margin-top:var(--s4)"><a class="btn btn-outline" href="services.html">All our services{ic("arrow")}</a></p>
  </div>
</section>

<section class="sec white">
  <div class="wrap">
    <div class="sec-head">
      <p class="tag">Around the region</p>
      <h2>You&rsquo;ve probably driven past our work</h2>
      <p>Shop fronts, pylons and building signs from Albury, Wodonga and Benalla.</p>
    </div>
    <div class="prints-row">
      {pr("mcdonalds-benalla-building.jpg", "McDonald&rsquo;s", "Benalla", 300, 247, alt="McDonald&rsquo;s and McCaf&eacute; building signs at the Benalla restaurant")}
      {pr("beaurepaires-wodonga-pylon.jpg", "Beaurepaires", "Wodonga", 300, 187, alt="Beaurepaires pylon sign listing tyre and car care services in Wodonga")}
      {pr("leckys-albury-shopfront.jpg", "Lecky&rsquo;s", "Albury", 300, 225, alt="Yellow Lecky&rsquo;s shopfront fascia sign in Albury")}
      {pr("malibu-boats-sign.jpg", "Malibu Boats", "", 300, 193, alt="Large Malibu Boats sign mounted on a building")}
    </div>
    <div class="row-foot">
      <p style="margin:0">Corporate installations, shop fronts, general signage and design work.</p>
      <a class="btn btn-green" href="work.html">See all our work{ic("arrow")}</a>
    </div>
  </div>
</section>

<section class="sec paper-2">
  <div class="wrap proof">
    <div>
      <p class="tag">Design first</p>
      <h2>We draw it up before we make it</h2>
      <p>Our graphic designers can interpret your business into a graphic display, or create your imagery in a unique way to get you noticed.</p>
      <p>For the Snowy Valleys Way entrance signs we drew up the front and rear of each sign to scale, with every colour and material called out before a single panel was cut:</p>
      <ul class="spec-list">
        <li>1800mm &times; 5000mm sign faces</li>
        <li>Powder-coated and cast vinyl panels in matched PMS colours</li>
        <li>Class 2 reflective lettering and backgrounds</li>
        <li>Brushed aluminium background panel</li>
      </ul>
      <div class="chip-row" aria-label="PMS colours called out on the drawing">
        <span class="chip"><i style="background:#0095d3"></i><span>PMS 308-1c</span></span>
        <span class="chip"><i style="background:#e87722"></i><span>PMS 46-2c</span></span>
        <span class="chip"><i style="background:#5b2c83"></i><span>PMS 179-3c</span></span>
      </div>
    </div>
    <div class="proof-art">
      <span class="proof-stamp">Proof</span>
      {pr("snowy-valleys-way-front-drawing.jpg", "Front", "1800 &times; 5000", 300, 397, "tall", alt="Scale drawing of the front of the Snowy Valleys Way welcome sign with colours and materials labelled")}
      {pr("snowy-valleys-way-rear-drawing.jpg", "Rear", "1800 &times; 5000", 300, 398, "tall", alt="Scale drawing of the rear of the Snowy Valleys Way sign with colours and materials labelled")}
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap split">
    <div>
      <p class="tag">About us</p>
      <h2>Over 20 years of signs in Albury</h2>
      <p>The Famous Australian Sign Co is run by Allan Wood from our workshop on Carcoola Street, Albury. We&rsquo;ve been operating for over 20 years, making signs for shops, trades, councils, events and national brands.</p>
      <p>We service:</p>
      <ul class="area">
        <li>Albury</li><li>Wodonga</li><li>Riverina</li><li>Southern NSW</li><li>North East Victoria</li>
      </ul>
      <p><a href="about.html">More about us</a></p>
    </div>
    <div class="panel">
      <h3>Trading hours</h3>
      {HOURS}
      <ul class="contact-lines">
        <li>{ic("phone")}<span><b>Phone</b><a href="{TEL_H}">{TEL}</a></span></li>
        <li>{ic("mail")}<span><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
        <li>{ic("pin")}<span><b>Workshop</b>{ADDR}<br><a href="{MAP}" rel="noopener">Get directions</a></span></li>
      </ul>
    </div>
  </div>
</section>
'''
idx += cta() + foot()
(SITE / "index.html").write_text(idx)

# ---------------- services ----------------
def block(n, icon, title, body, items, media, flip=False):
    return f'''<div class="svc-block{' flip' if flip else ''}" id="{title.split()[0].lower().replace('&amp;','')}">
  <div>
    <p class="num">{n:02d}</p>
    <h2 style="font-size:clamp(1.8rem,1.5rem + 1.3vw,2.5rem)">{title}</h2>
    <p>{body}</p>
    <ul class="ticks">{"".join(f"<li>{i}</li>" for i in items)}</ul>
  </div>
  <div class="svc-media">{media}</div>
</div>'''
def iconbox(n): return f'<div class="svc-icon" aria-hidden="true">{ic(n)}</div>'

sv = head("services.html", "Sign Services: Shop Fronts, Vehicles, Illuminated | Albury",
  "Shop front signs, vehicle and trailer signage, illuminated and neon signs, banners, displays, digital printing and vinyl stickers from The Famous Australian Sign Co, Albury.")
sv += f'''<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Services</p>
    <h1>Signs of all kinds</h1>
    <p>We service Albury, Wodonga, the Riverina, Southern New South Wales and North East Victoria with all kinds of signs, neon signs, digital printing, illuminated signs, computerised lettering, vehicles, banners, displays and vinyl stickers.</p>
  </div>
</section>
<div class="chips" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></div>
<section class="sec-sm">
  <div class="wrap">
{block(1, "store", "Shop fronts &amp; business signs", "Your shop front is the first thing customers see. We make the signs that tell them who you are and what you do, before they&rsquo;ve even parked.", ["Fascia and awning signs", "Window lettering", "Business signs of all kinds"], pr("hume-building-society-high-st-wodonga.jpg", "Hume Building Society", "Wodonga", 300, 225, alt="Hume Building Society shop front signage on High Street, Wodonga"))}
{block(2, "building", "Corporate installations", "We&rsquo;ve made and installed signs for national brands as well as local businesses, from pylon signs to signs on the building itself.", ["Pylon and directory signs", "Building and fascia signs", "Installation"], pr("kfc-west-end.jpg", "KFC", "West End", 300, 189, alt="KFC wall sign with the Colonel above the counter area"), True)}
{block(3, "truck", "Vehicles &amp; trailers", "A signwritten vehicle advertises your business everywhere it goes. We letter cars, vans, utes and trailers with your name, logo and phone number.", ["Cars, vans and utes", "Trailers"], pr("workshop-vehicles-carcoola-street.jpg", "Our own vehicles", "Albury", 300, 196, alt="A signwritten van and car parked outside The Famous Australian Sign Co workshop"))}
{block(4, "bulb", "Illuminated &amp; neon signs", "Illuminated and neon signs keep your business visible after dark, on the street and in the window.", ["Illuminated signs", "Neon signs"], iconbox("bulb"), True)}
{block(5, "flag", "Banners, displays &amp; digital printing", "Full-colour digital printing for banners, displays, posters and sign panels, for your business, your site or your next event.", ["Banners", "Displays", "Digital printing"], pr("tumbafest-town-entrance-sign.jpg", "Tumbafest", "Town entrance signs", 300, 221, alt="Tumbafest town entrance sign: Tumbarumba&rsquo;s weekend celebration of music, wine and great entertainment"))}
{block(6, "sticker", "Vinyl stickers &amp; computerised lettering", "Our computerised lettering system cuts lettering and vinyl stickers to suit signs, windows, vehicles and more.", ["Computerised lettering", "Vinyl stickers"], iconbox("type"), True)}
{block(7, "pen", "Graphic design", "Our graphic designers can interpret your business into a graphic display, or just create your imagery in a unique manner to get you noticed.", ["Sign design and drawings to scale", "Posters and event graphics"], pr("tallangatta-fifties-festival-poster.jpg", "Tallangatta 50s Festival", "Poster", 300, 451, "tall", alt="Colourful poster for the Tallangatta Fifties Festival with classic cars and performers"))}
  </div>
</section>
'''
sv += cta("Tell us what you need", "Call the workshop or send an enquiry, and we&rsquo;ll talk you through it.") + foot()
(SITE / "services.html").write_text(sv)

# ---------------- work ----------------
def group(title, text, prints):
    return f'''<section class="work-group">
  <div class="wg-head"><h2>{title}</h2><p>{text}</p></div>
  <div class="prints-grid">{"".join(prints)}</div>
</section>'''

wk = head("work.html", "Our Work: Signs Around Albury &amp; Wodonga | Famous Australian Sign Co",
  "Shop fronts, corporate installations, general signage and design work by The Famous Australian Sign Co for businesses around Albury, Wodonga and North East Victoria.")
wk += f'''<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Our work</p>
    <h1>Our work around the region</h1>
    <p>A selection of signs we&rsquo;ve made for businesses, events and councils across Albury, Wodonga and beyond.</p>
  </div>
</section>
<div class="chips" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></div>
<div class="wrap">
{group("Corporate installations", "Pylon and building signs for national brands.", [
  pr("mcdonalds-benalla-building.jpg", "McDonald&rsquo;s", "Benalla", 300, 247, alt="McDonald&rsquo;s and McCaf&eacute; building signs in Benalla"),
  pr("mcdonalds-benalla-site.jpg", "McDonald&rsquo;s", "Benalla", 300, 224, alt="McDonald&rsquo;s Benalla restaurant with its pylon sign from the road"),
  pr("beaurepaires-wodonga-pylon.jpg", "Beaurepaires", "Wodonga", 300, 187, alt="Beaurepaires pylon sign in Wodonga"),
  pr("kfc-west-end.jpg", "KFC", "West End", 300, 189, alt="KFC wall sign above the counter"),
])}
{group("Shop fronts", "Fascia, awning and window signs for local businesses.", [
  pr("leckys-albury-shopfront.jpg", "Lecky&rsquo;s", "Albury", 300, 225, alt="Yellow Lecky&rsquo;s shopfront sign in Albury"),
  pr("hume-building-society-high-st-wodonga.jpg", "Hume Building Society", "Wodonga", 300, 225, alt="Hume Building Society shop front on High Street, Wodonga"),
  pr("dean-st-pharmacy-shopfront.jpg", "Dean St Pharmacy", "", 300, 170, alt="Dean St Pharmacy awning and fascia signs on a heritage building"),
  pr("kart-equip-shopfront.jpg", "Kart Equip", "", 300, 151, alt="Kart Equip and Revolution Racegear shop front signs"),
  pr("falcon-spares-repairs-sign.jpg", "Falcon Spares &amp; Repairs", "", 300, 174, alt="Falcon Spares and Repairs sign on a brick workshop"),
  pr("spargo-motors-sign.jpg", "Spargo Motors", "", 300, 151, alt="Spargo Motors car yard building sign"),
])}
{group("General signage", "Billboards, estate signs, town entrance signs and more.", [
  pr("malibu-boats-sign.jpg", "Malibu Boats", "", 300, 193, alt="Malibu Boats building sign"),
  pr("airside-north-industrial-estate-sign.jpg", "Airside North Industrial Estate", "", 300, 431, "tall", alt="Airside North Industrial Estate land for sale sign with site map"),
  pr("lavington-panthers-billboard.jpg", "Lavington Panthers sign", "", 246, 300, "tall", alt="Green Hume Building Society billboard reading More access, more service and less fees at Lavington Panthers"),
  pr("tumbafest-town-entrance-sign.jpg", "Tumbafest", "Town entrance signs", 300, 221, alt="Tumbafest town entrance sign artwork"),
])}
{group("Design &amp; drawings", "Scale drawings and graphics, drawn up before anything is made.", [
  pr("snowy-valleys-way-front-drawing.jpg", "Snowy Valleys Way", "Front", 300, 397, "tall", alt="Scale drawing of the front of the Snowy Valleys Way welcome sign"),
  pr("snowy-valleys-way-rear-drawing.jpg", "Snowy Valleys Way", "Rear", 300, 398, "tall", alt="Scale drawing of the rear of the Snowy Valleys Way sign"),
  pr("tallangatta-fifties-festival-poster.jpg", "Tallangatta 50s Festival", "Poster", 300, 451, "tall", alt="Tallangatta Fifties Festival poster"),
])}
{group("Vehicles", "Our own van and car, lettered in the workshop.", [
  pr("workshop-vehicles-carcoola-street.jpg", "Our workshop", "Carcoola St, Albury", 300, 196, alt="Signwritten van and car outside The Famous Australian Sign Co workshop"),
])}
</div>
'''
wk += cta("Want your business up there too?") + foot()
(SITE / "work.html").write_text(wk)

# ---------------- about ----------------
ab = head("about.html", "About Us | The Famous Australian Sign Co, Albury Signwriters",
  "The Famous Australian Sign Co has been operating in Albury for over 20 years. Owner Allan Wood and our graphic designers make signs for businesses across the region.")
ab += f'''<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / About</p>
    <h1>Over 20 years of signs in Albury</h1>
    <p>Located in Albury, The Famous Australian Sign Co offers a wealth of experience to businesses who want to project their image.</p>
  </div>
</section>
<div class="chips" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></div>
<section class="sec">
  <div class="wrap split">
    <div class="narrow">
      <p class="tag">Who we are</p>
      <h2>A sign shop that&rsquo;s been part of the region for over two decades</h2>
      <p>The Famous Australian Sign Co is owned and run by <strong>Allan Wood</strong>, from our workshop at 1/952 Carcoola Street, Albury. We&rsquo;ve been operating for over 20 years.</p>
      <p>We make all kinds of signs: shop fronts, business and corporate signs, vehicle and trailer signage, illuminated and neon signs, banners and displays, digital printing, computerised lettering and vinyl stickers.</p>
      <p>Our graphic designers have the ability to interpret your business into a graphic display, or just create your imagery in a unique manner to get you noticed. Our aim is simple: to make your corporate image stand out from the crowd.</p>
      <p><a class="btn btn-green" href="services.html">What we make{ic("arrow")}</a></p>
    </div>
    <div>
      {pr("workshop-vehicles-carcoola-street.jpg", "Our workshop", "Carcoola Street, Albury", 300, 196, alt="The Famous Australian Sign Co workshop with signwritten van and car out the front")}
      <div class="note" style="margin-top:var(--s4);max-width:420px">{ic("user")}<span><strong>Talk to Allan.</strong> Call {TEL} or <a href="mailto:{EMAIL}">email Allan</a> about your sign.</span></div>
    </div>
  </div>
</section>
<section class="sec dark">
  <div class="wrap split rev">
    <div class="panel">
      <h3>Trading hours</h3>
      {HOURS}
      <p style="margin:0">Weekends by appointment: call ahead and we&rsquo;ll arrange a time.</p>
    </div>
    <div>
      <p class="tag">Where we work</p>
      <h2>Albury, Wodonga and well beyond</h2>
      <p>We service Albury, Wodonga, the Riverina, Southern New South Wales and North East Victoria. Our work stands from Benalla to Tumbarumba and the Snowy Valleys.</p>
      <ul class="area">
        <li>Albury</li><li>Wodonga</li><li>Riverina</li><li>Southern NSW</li><li>North East Victoria</li>
      </ul>
    </div>
  </div>
</section>
'''
ab += cta() + foot()
(SITE / "about.html").write_text(ab)

# ---------------- contact ----------------
ct = head("contact.html", "Contact Us | The Famous Australian Sign Co, Albury",
  "Call 02 6040 5225 or email allan@famoussigns.com.au. Visit us at 1/952 Carcoola Street, Albury NSW 2640, Monday to Friday 8:30am to 5:30pm.")
ct += f'''<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Contact</p>
    <h1>Let&rsquo;s talk about your sign</h1>
    <p>Call, email or drop in to the workshop. Tell us what you need and where it&rsquo;s going, and we&rsquo;ll take it from there.</p>
  </div>
</section>
<div class="chips" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></div>
<section class="sec">
  <div class="wrap contact-grid">
    <div>
      <p class="tag">Contact details</p>
      <h2>The Famous Australian Sign Co</h2>
      <ul class="contact-lines">
        <li>{ic("user")}<span><b>Owner</b>Allan Wood</span></li>
        <li>{ic("phone")}<span><b>Phone</b><a href="{TEL_H}">{TEL}</a></span></li>
        <li>{ic("phone")}<span><b>Mobile</b><a href="{MOB_H}">{MOB}</a></span></li>
        <li>{ic("mail")}<span><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
        <li>{ic("pin")}<span><b>Workshop</b>1/952 Carcoola Street<br>Albury NSW 2640<br><a href="{MAP}" rel="noopener">Get directions</a></span></li>
        <li>{ic("fax")}<span><b>Fax</b>{FAX}</span></li>
      </ul>
      <div class="panel" style="margin-top:var(--s4)">
        <h3>Trading hours</h3>
        {HOURS}
        <p style="margin:0">Weekends by appointment.</p>
      </div>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <h2>Send an enquiry</h2>
      <p>Tell us about the sign you need and we&rsquo;ll get back to you.</p>
      <div class="two">
        <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
      </div>
      <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-type">What do you need? <span class="opt">(optional)</span></label>
        <select id="f-type" name="type">
          <option value="">Choose one</option>
          <option>Shop front or business sign</option>
          <option>Vehicle or trailer signage</option>
          <option>Illuminated or neon sign</option>
          <option>Banner or display</option>
          <option>Digital printing</option>
          <option>Vinyl stickers or lettering</option>
          <option>Something else</option>
        </select>
      </div>
      <div class="field"><label for="f-msg">Your comments or questions</label><textarea id="f-msg" name="message" required></textarea></div>
      <button class="btn btn-green btn-lg" type="submit">Send enquiry{ic("arrow")}</button>
      <p class="small">Prefer to talk? Call <a href="{TEL_H}">{TEL}</a>.</p>
    </form>
  </div>
</section>
'''
ct += foot()
(SITE / "contact.html").write_text(ct)

# ---------------- thanks / 404 ----------------
th = head("thanks.html", "Thanks for Your Enquiry | The Famous Australian Sign Co",
  "Thanks for getting in touch with The Famous Australian Sign Co in Albury. We'll get back to you as soon as we can.")
th += f'''<section class="simple">
  <div class="wrap narrow">
    <p class="tag">Message sent</p>
    <h1>Thanks, we&rsquo;ve got your enquiry</h1>
    <p>We&rsquo;ll get back to you as soon as we can. If it&rsquo;s urgent, call us on <a href="{TEL_H}">{TEL}</a>.</p>
    <p><a class="btn btn-green" href="index.html">Back to the home page</a></p>
  </div>
</section>
''' + foot()
(SITE / "thanks.html").write_text(th)

nf = head("404.html", "Page Not Found | The Famous Australian Sign Co",
  "Sorry, that page couldn't be found. Head back to The Famous Australian Sign Co home page or call 02 6040 5225.")
nf += f'''<section class="simple">
  <div class="wrap narrow">
    <p class="big" aria-hidden="true">404</p>
    <h1>Sorry, that page isn&rsquo;t here</h1>
    <p>It may have moved when our website was updated. Try one of these instead:</p>
    <p><a class="btn btn-green" href="index.html">Home page</a> <a class="btn btn-outline" href="work.html">Our work</a> <a class="btn btn-outline" href="contact.html">Contact</a></p>
  </div>
</section>
''' + foot()
(SITE / "404.html").write_text(nf)

(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
urls = ["", "services.html", "work.html", "about.html", "contact.html"]
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>2026-12-08</lastmod></url>\n" for u in urls) + "</urlset>\n")
(SITE / "script.js").write_text('''(function () {
  var nav = document.querySelector('.nav');
  var btn = document.querySelector('.menu-btn');
  if (!nav || !btn) return;
  btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && nav.classList.contains('open')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.focus(); }
  });
})();
''')
print("ok")

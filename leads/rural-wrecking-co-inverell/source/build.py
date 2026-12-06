#!/usr/bin/env python3
"""Generate the Rural Wrecking Co site into site/ (see rebuild.sh)."""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(sys.argv[1])
DOM = "https://www.ruralwrecking.com.au/"
PHONE = "02 6725 4617"
TEL = "tel:+61267254617"
FAX = "02 6725 4607"
EMAIL = "parts@ruralwrecking.com.au"
MAP = "https://www.google.com/maps/dir/?api=1&destination=-29.6579532,151.0149399"
YT = "https://www.youtube.com/watch?v=oWG6EfeRH0k"
MODELS = json.load(open(HERE / "models.json"))

I = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
 'search': '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
 'play': '<path d="M8 5v14l11-7z" fill="currentColor" stroke="none"/>',
 'fax': '<rect x="6" y="3" width="12" height="6"/><rect x="3" y="9" width="18" height="9" rx="2"/><rect x="7" y="15" width="10" height="6"/>',
 'route': '<circle cx="6" cy="19" r="2"/><circle cx="18" cy="5" r="2"/><path d="M8 19h8a3.5 3.5 0 0 0 0-7H8a3.5 3.5 0 0 1 0-7h8"/>',
 'truck': '<path d="M2 16V7h11v9M13 10h4l4 4v2h-8"/><circle cx="6" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
 'tag': '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
 'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14a6.5 6.5 0 0 1 3.5 6"/>',
}

def ic(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'

def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

NAV = [("index.html", "Home"), ("now-wrecking.html", "Now wrecking"),
       ("yard.html", "The yard"), ("contact.html", "Find us & contact")]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Public+Sans:wght@400;600;700&display=swap">')

JSONLD = {
  "@context": "https://schema.org", "@type": "AutoPartsStore",
  "name": "Rural Wrecking Co Pty Ltd",
  "description": "Tractor buyers, dismantlers and spare parts specialists near Inverell, Northern NSW. Wrecking most major makes and models.",
  "url": DOM, "logo": DOM + "images/rural-wrecking-logo.png", "image": DOM + "images/og-image.jpg",
  "telephone": "+61 2 6725 4617", "faxNumber": "+61 2 6725 4607", "email": EMAIL,
  "address": {"@type": "PostalAddress", "streetAddress": "\"Lochiel\", 337 Oakwood Road",
              "addressLocality": "Inverell", "addressRegion": "NSW", "postalCode": "2360", "addressCountry": "AU"},
  "geo": {"@type": "GeoCoordinates", "latitude": -29.6579532, "longitude": 151.0149399},
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "07:30", "closes": "16:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "07:30", "closes": "14:30"}],
  "sameAs": ["https://www.youtube.com/watch?v=oWG6EfeRH0k"],
}


def page(fname, title, desc, body, h_extra=""):
    nav = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a></li>' for h, t in NAV)
    canon = DOM if fname == "index.html" else DOM + fname
    ld = (f'<script type="application/ld+json">{json.dumps(JSONLD, ensure_ascii=False)}</script>\n'
          if fname == "index.html" else "")
    return f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOM}images/og-image.jpg">
<meta name="theme-color" content="#1c2a6e">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
{ld}{h_extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><img src="images/rural-wrecking-logo.png" alt="Rural Wrecking Co home" width="480" height="101"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{ic('menu')}<span>Menu</span></button>
    <nav id="nav" class="nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="btn btn-yellow head-call" href="{TEL}">{ic('phone')}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div>
      <p class="foot-name">Rural Wrecking Co Pty Ltd</p>
      <p>Tractor buyers, dismantlers &amp; spare parts specialists. Family owned and operated near Inverell, Northern NSW.</p>
      <p class="small">ABN 48 053 335 667</p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list">
        <li>{ic('phone')}<a href="{TEL}">{PHONE}</a></li>
        <li>{ic('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ic('fax')}Fax {FAX}</li>
        <li>{ic('pin')}<span>“Lochiel”, 337 Oakwood Road,<br>Inverell NSW 2360</span></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Trading hours</h2>
      <ul class="foot-list plain">
        <li>Mon–Thu 7.30am – 4.00pm</li>
        <li>Fri 7.30am – 2.30pm</li>
        <li>Closed weekends &amp; NSW public holidays</li>
      </ul>
      <p class="small">All times NSW time.</p>
    </div>
    <div>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-list plain">{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
    </div>
  </div>
  <div class="wrap foot-base"><p>© 2026 Rural Wrecking Co Pty Ltd</p><p>“We’ll wreck ’em”</p></div>
</footer>
<div class="callbar"><a href="{TEL}">{ic('phone')}Call {PHONE}</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''


def fig(src, alt, cls="", cap=None):
    c = f'<figcaption>{cap}</figcaption>' if cap else ""
    return f'<figure class="{cls}"><img src="images/{src}" alt="{alt}">{c}</figure>'


HOURS = '''<table class="hours">
  <caption class="sr">Trading hours (NSW time)</caption>
  <tbody>
    <tr><th scope="row">Monday – Thursday</th><td>7.30am – 4.00pm</td></tr>
    <tr><th scope="row">Friday</th><td>7.30am – 2.30pm</td></tr>
    <tr><th scope="row">Weekends</th><td>Closed</td></tr>
    <tr><th scope="row">NSW public holidays</th><td>Closed</td></tr>
  </tbody>
</table>'''

BRANDS = list(MODELS.keys())
ALSO = "Chamberlain, Deutz-Fahr, Fiat, JCB, Lamborghini, Massey Ferguson, McCormick and Same"

# ---------------------------------------------------------------- index
chips = "".join(
    f'<li><a class="tag tag-lg" href="now-wrecking.html#{slug(b)}"><span class="tag-name">{b}</span>'
    f'<span class="tag-count">{len(MODELS[b])} models</span></a></li>' for b in BRANDS)
total = sum(len(v) for v in MODELS.values())

index = f'''
<section class="hero">
  <img class="hero-img" src="images/aerial-wrecking-yard-oakwood.jpg" alt="Aerial view of the Rural Wrecking Co yard near Inverell: rows of tractors beside the sheds, surrounded by paddocks">
  <div class="hero-panel">
    <div class="wrap">
      <div class="hero-copy">
        <p class="kicker"><span class="tag tag-sm">Oakwood Road, Inverell NSW</span></p>
        <h1>Tractor dismantlers &amp; spare parts specialists</h1>
        <p class="lede">Wrecking most major makes and models. A family owned and operated yard near Inverell in Northern NSW — we buy tractors, dismantle them, and sell the parts.</p>
        <div class="btns">
          <a class="btn btn-yellow btn-lg" href="{TEL}">{ic('phone')}Call {PHONE}</a>
          <a class="btn btn-ghost btn-lg" href="now-wrecking.html">{ic('search')}Search what we’re wrecking</a>
        </div>
        <p class="hero-hours">{ic('clock')}<span>Open Mon–Thu 7.30am–4pm · Fri 7.30am–2.30pm</span></p>
      </div>
    </div>
  </div>
</section>

<section class="band band-paper">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">Now wrecking</p>
      <h2>{total} models across the major makes</h2>
      <p>Specialising in John Deere, Case, Case IH, New Holland, Caterpillar, Ford, International, Steiger and Versatile. Pick a make to see every model on our list.</p>
    </div>
    <ul class="tag-cloud">{chips}</ul>
    <p class="also">Also wrecking some models of {ALSO} — call us to enquire.</p>
  </div>
</section>

<section class="band band-navy split">
  <div class="wrap split-in">
    {fig('case-mx285-in-shed.jpg', 'A red Case MX285 tractor on a float inside the Rural Wrecking Co shed', 'split-img ratio-43')}
    <div class="split-copy">
      <p class="eyebrow eyebrow-y">Need a part?</p>
      <h2>Talk to Pete, George or Matt</h2>
      <p>Tell us the make and model and the part you’re after, and we’ll check the yard for you. You’ll find us at “Lochiel”, 337 Oakwood Road — 19 km north-west of Inverell.</p>
      <ul class="facts">
        <li>{ic('users')}<span>Family owned and operated</span></li>
        <li>{ic('tag')}<span>Tractor buyers, dismantlers &amp; parts supplier</span></li>
        <li>{ic('pin')}<span>Near Inverell, Northern NSW</span></li>
      </ul>
      <div class="btns">
        <a class="btn btn-yellow" href="{TEL}">{ic('phone')}Call {PHONE}</a>
        <a class="btn btn-ghost" href="mailto:{EMAIL}">{ic('mail')}Email us</a>
      </div>
    </div>
  </div>
</section>

<section class="band band-paper">
  <div class="wrap">
    <div class="sec-head sec-row">
      <div><p class="eyebrow">Through the yard</p><h2>Tractors in for wrecking</h2></div>
      <a class="link-arrow" href="yard.html">See the yard &amp; video tour {ic('arrow')}</a>
    </div>
    <div class="mosaic">
      {fig('steiger-panther-st310.jpg', 'A lime-green Steiger Panther ST310 articulated tractor in the yard', 'm-big', 'Steiger Panther')}
      {fig('john-deere-4040.jpg', 'A green John Deere 4040 tractor in the yard', '', 'John Deere 4040')}
      {fig('caterpillar-challenger.jpg', 'A yellow Caterpillar Challenger track tractor', '', 'Caterpillar Challenger')}
      {fig('new-holland-tg285.jpg', 'A blue New Holland TG285 tractor in a shed', '', 'New Holland TG285')}
      {fig('ford-7700.jpg', 'A blue Ford 7700 tractor', '', 'Ford 7700')}
    </div>
  </div>
</section>

<section class="band band-yellow buy">
  <div class="wrap buy-in">
    <div class="buy-copy">
      <p class="eyebrow eyebrow-n">Tractor buyers</p>
      <h2>Got an old tractor to move on?</h2>
      <p>We’re tractor buyers as well as dismantlers. If you’ve got a tractor you’re finished with, give us a call and tell us about it.</p>
      <a class="btn btn-navy" href="{TEL}">{ic('phone')}Call {PHONE}</a>
    </div>
    {fig('case-ih-stx500-on-float.jpg', 'A Case IH STX500 tractor strapped onto a float with spare tyres, arriving at the yard', 'buy-img')}
  </div>
</section>

<section class="band band-paper visit">
  <div class="wrap visit-in">
    <div>
      <p class="eyebrow">Visit the yard</p>
      <h2>Look for the tractor mailbox</h2>
      <p class="addr">“Lochiel”, 337 Oakwood Road, Inverell NSW 2360</p>
      <p>From Inverell, travel out Yetman (Bannockburn) Road 15 km, turn left onto Oakwood Road and go another 4 km. We’re on the left, with the tractor mailbox.</p>
      {HOURS}
      <div class="btns">
        <a class="btn btn-navy" href="{MAP}">{ic('route')}Get directions</a>
        <a class="link-arrow" href="contact.html">More directions &amp; contact {ic('arrow')}</a>
      </div>
    </div>
    {fig('rural-wrecking-roadside-sign.jpg', 'The green Rural Wrecking Pty Ltd roadside sign: Tractor dismantlers and parts supplier, Lochiel Inverell, phone (02) 6725 4617', 'visit-img ratio-43')}
  </div>
</section>
'''

# ---------------------------------------------------------------- now wrecking
jump = "".join(f'<li><a class="tag" href="#{slug(b)}">{b}</a></li>' for b in BRANDS)
sections = ""
for b in BRANDS:
    lis = "".join(f'<li>{b} <b>{m}</b></li>' for m in MODELS[b])
    sections += f'''<section class="make" id="{slug(b)}" data-make>
      <h2><span>{b}</span><small>{len(MODELS[b])} models</small></h2>
      <ul class="models">{lis}</ul>
    </section>'''

wrecking = f'''
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow eyebrow-y">Now wrecking</p>
    <h1>Models we’re wrecking</h1>
    <p class="lede">Specialising in major makes and models including John Deere, Case, New Holland, Case IH, Caterpillar, Ford, International, Steiger and Versatile. Find your model below, then call to check the part you need.</p>
  </div>
</section>
<section class="band band-paper">
  <div class="wrap">
    <div class="finder">
      <div class="finder-box">
        <label for="q">Search for your model</label>
        <div class="search">{ic('search')}<input id="q" type="search" placeholder="e.g. 4040, Magnum, Challenger" autocomplete="off"></div>
        <p class="finder-out" id="q-out" aria-live="polite"></p>
      </div>
      <nav aria-label="Jump to a make"><ul class="jump">{jump}</ul></nav>
    </div>
    <div class="no-match" id="no-match" hidden>
      <h2>Not on our list?</h2>
      <p>Give us a call on <a href="{TEL}">{PHONE}</a> to check. We also wreck some models of {ALSO}.</p>
    </div>
    <div class="makes">{sections}</div>
    <aside class="also-box">
      <h2>Also wrecking</h2>
      <p>Some models of {ALSO}. Call us on <a href="{TEL}">{PHONE}</a> to enquire.</p>
    </aside>
  </div>
</section>
'''

# ---------------------------------------------------------------- yard
gal = [
 ('case-ih-9370-quadtrack.jpg', 'A red Case IH 9370 Quadtrack in the workshop', 'Case IH 9370 Quadtrack'),
 ('case-mx255.jpg', 'A red Case MX255 tractor', 'Case MX255'),
 ('case-mx80c.jpg', 'A red Case MX80C tractor', 'Case MX80C'),
 ('case-ih-red-tractor.jpg', 'A red Case IH tractor in the yard', 'Case IH'),
 ('john-deere-8400.jpg', 'A green John Deere 8400 tractor', 'John Deere 8400'),
 ('john-deere-9400.jpg', 'A green John Deere 9400 four-wheel-drive tractor', 'John Deere 9400'),
 ('john-deere-4430.jpg', 'A green John Deere 4430 tractor in the yard', 'John Deere 4430'),
 ('john-deere-5515.jpg', 'A green John Deere 5515 tractor', 'John Deere 5515'),
 ('john-deere-4wd.jpg', 'A green John Deere four-wheel-drive tractor with dual wheels', 'John Deere 4WD'),
 ('john-deere-track-tractor.jpg', 'A green John Deere track tractor', 'John Deere track tractor'),
 ('john-deere-row-crop-tractors.jpg', 'Two John Deere tractors in a paddock', 'John Deere tractors'),
 ('ford-6610.jpg', 'A blue Ford 6610 tractor', 'Ford 6610'),
 ('new-holland-articulated.jpg', 'A blue New Holland articulated tractor', 'New Holland'),
 ('new-holland-tractor-yard.jpg', 'A blue New Holland tractor in the yard with its bonnet open', 'New Holland'),
 ('steiger-panther-st325.jpg', 'A green Steiger Panther ST325 tractor', 'Steiger Panther ST325'),
 ('cat-challenger-on-float.jpg', 'A Caterpillar Challenger track tractor on a float', 'Caterpillar Challenger'),
 ('versatile-tractors-on-float.jpg', 'Two blue tractors loaded on a float', 'Arriving on the float'),
 ('john-deere-on-float.jpg', 'A green John Deere tractor on a float', 'John Deere'),
 ('steiger-on-float.jpg', 'A red Steiger articulated tractor on a float with tyres', 'Steiger'),
 ('john-deere-track-tractor-on-float.jpg', 'A John Deere track tractor loaded on a float', 'John Deere track tractor'),
 ('restored-john-deere-display.jpg', 'A vintage John Deere tractor painted green with yellow steel wheels', 'Vintage John Deere'),
]
gitems = "".join(fig(s, a, '', c) for s, a, c in gal)

yard = f'''
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow eyebrow-y">The yard</p>
    <h1>Take a look around the yard</h1>
    <p class="lede">Rural Wrecking Co is a family owned and operated business, situated near Inverell in Northern NSW. Watch our video for a tour around the yard.</p>
  </div>
</section>
<section class="band band-paper">
  <div class="wrap">
    <div class="video">
      <a class="video-link" href="{YT}" data-yt="oWG6EfeRH0k">
        <img src="images/yard-tour-video.jpg" alt="Rural Wrecking Co yard tour video on YouTube">
        <span class="play">{ic('play')}<span>Play the yard tour</span></span>
      </a>
    </div>
    <p class="video-note">The video plays from YouTube.</p>
  </div>
</section>
<section class="band band-navy">
  <div class="wrap aerial">
    {fig('aerial-wrecking-yard-oakwood.jpg', 'Aerial photo of the Rural Wrecking Co yard, with rows of tractors, sheds and the house among trees', 'aerial-img')}
    <div>
      <p class="eyebrow eyebrow-y">From above</p>
      <h2>Rows and rows of tractors</h2>
      <p>The yard at “Lochiel” on Oakwood Road, 19 km north-west of Inverell, with the sheds and the tractors laid out in rows.</p>
      <a class="btn btn-yellow" href="now-wrecking.html">{ic('search')}See the models we’re wrecking</a>
    </div>
  </div>
</section>
<section class="band band-paper">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Tractor photos</p><h2>Some of the tractors through the yard</h2></div>
    <div class="gallery">{gitems}</div>
  </div>
</section>
'''

# ---------------------------------------------------------------- contact
contact = f'''
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow eyebrow-y">Find us &amp; contact</p>
    <h1>Get in touch with Rural Wrecking Co</h1>
    <p class="lede">Contact Pete, George or Matt on <a href="{TEL}">{PHONE}</a>, or send us the make, model and part you need.</p>
  </div>
</section>
<section class="band band-paper">
  <div class="wrap contact-grid">
    <div>
      <ul class="cards">
        <li><span class="ci">{ic('phone')}</span><div><h2>Phone</h2><p><a href="{TEL}">{PHONE}</a><br><span class="small">Ask for Pete, George or Matt</span></p></div></li>
        <li><span class="ci">{ic('mail')}</span><div><h2>Email</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></li>
        <li><span class="ci">{ic('fax')}</span><div><h2>Fax</h2><p>{FAX}</p></div></li>
        <li><span class="ci">{ic('pin')}</span><div><h2>Address</h2><p>“Lochiel”, 337 Oakwood Road,<br>Inverell NSW 2360</p></div></li>
      </ul>
      <h2 class="h3">Trading hours</h2>
      {HOURS}
      <p class="small">All times are NSW time.</p>
    </div>
    <div class="form-card">
      <h2>Send a parts enquiry</h2>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="row2">
          <p><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></p>
          <p><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></p>
        </div>
        <p><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></p>
        <div class="row2">
          <p><label for="f-make">Make</label><input id="f-make" name="make" placeholder="e.g. John Deere"></p>
          <p><label for="f-model">Model</label><input id="f-model" name="model" placeholder="e.g. 4040"></p>
        </div>
        <p><label for="f-msg">Part you need, or tractor you’re selling</label><textarea id="f-msg" name="message" rows="5" required></textarea></p>
        <button class="btn btn-navy btn-lg" type="submit">Send enquiry {ic('arrow')}</button>
      </form>
    </div>
  </div>
</section>
<section class="band band-navy">
  <div class="wrap dir-grid">
    <div>
      <p class="eyebrow eyebrow-y">How to find us</p>
      <h2>19 km north-west of Inverell</h2>
      <div class="route">
        <h3>From Inverell</h3>
        <p>Travel out Yetman (Bannockburn) Road 15 km, turn left onto Oakwood Road, travel another 4 km and you’ll find us on the left (with the tractor mailbox).</p>
      </div>
      <div class="route">
        <h3>From Delungra</h3>
        <p>Head towards Inverell approx. 3 km and turn left onto Mt Russell Road. Follow it to the crossroads at Mt Russell and turn left, then follow that road to the next set of crossroads, turn right (towards Oakwood) and follow it for 10 km. You’ll find us on the right (with the tractor mailbox).</p>
      </div>
      <p>If you need directions, please don’t hesitate to call us.</p>
      <a class="btn btn-yellow" href="{MAP}">{ic('route')}Open in Google Maps</a>
    </div>
    {fig('map-oakwood-road.jpg', 'Map showing Rural Wrecking on Oakwood Road, north-west of Inverell, between Delungra, Mt Russell and Oakwood (not to scale)', 'map-img', 'Map not to scale')}
  </div>
</section>
'''

thanks = f'''
<section class="page-head page-head-tall">
  <div class="wrap">
    <p class="eyebrow eyebrow-y">Message sent</p>
    <h1>Thanks — we’ve got your enquiry</h1>
    <p class="lede">We’ll get back to you as soon as we can during trading hours. If it’s urgent, call Pete, George or Matt on <a href="{TEL}">{PHONE}</a>.</p>
    <div class="btns"><a class="btn btn-yellow" href="index.html">Back to home</a><a class="btn btn-ghost" href="now-wrecking.html">See what we’re wrecking</a></div>
  </div>
</section>
'''

notfound = f'''
<section class="band band-paper nf">
  <div class="wrap nf-in">
    <img src="images/rural-wrecking-mascot.png" alt="The Rural Wrecking Co cartoon mascot holding a spanner, with two old tractors">
    <div>
      <p class="eyebrow">Error 404</p>
      <h1>This page has been wrecked</h1>
      <p class="lede">We couldn’t find that page. Try one of these instead, or give us a call on <a href="{TEL}">{PHONE}</a>.</p>
      <div class="btns"><a class="btn btn-navy" href="index.html">Home</a><a class="btn btn-outline" href="now-wrecking.html">Now wrecking</a><a class="btn btn-outline" href="contact.html">Contact</a></div>
    </div>
  </div>
</section>
'''

PAGES = [
 ("index.html", "Rural Wrecking Co | Tractor Wreckers & Parts, Inverell NSW",
  "Tractor buyers, dismantlers and spare parts specialists near Inverell, NSW. Wrecking John Deere, Case IH, New Holland, Caterpillar, Ford, International, Steiger and more.", index),
 ("now-wrecking.html", "Now Wrecking: Tractor Models | Rural Wrecking Co, Inverell",
  f"Search the {total} tractor models Rural Wrecking Co is wrecking for parts: John Deere, Case, Case IH, New Holland, Caterpillar, Ford, International, Steiger, Versatile.", wrecking),
 ("yard.html", "The Yard & Video Tour | Rural Wrecking Co, Inverell",
  "Take a tour of the Rural Wrecking Co tractor wrecking yard near Inverell, Northern NSW: video tour, aerial photo and tractors through the yard.", yard),
 ("contact.html", "Find Us & Contact | Rural Wrecking Co, Oakwood Road Inverell",
  "Call 02 6725 4617 or email parts@ruralwrecking.com.au. 337 Oakwood Road, Inverell NSW. Open Mon–Thu 7.30am–4pm, Fri 7.30am–2.30pm. Directions from Inverell and Delungra.", contact),
 ("thanks.html", "Thanks for Your Enquiry | Rural Wrecking Co",
  "Thanks for contacting Rural Wrecking Co, tractor dismantlers and spare parts specialists near Inverell NSW.", thanks),
 ("404.html", "Page Not Found | Rural Wrecking Co",
  "Sorry, that page couldn't be found. Rural Wrecking Co: tractor dismantlers and parts near Inverell NSW.", notfound),
]

OUT.mkdir(parents=True, exist_ok=True)
for f, t, d, b in PAGES:
    (OUT / f).write_text(page(f, t, d, b))
(OUT / "styles.css").write_text((HERE / "styles.css").read_text())
(OUT / "script.js").write_text((HERE / "script.js").read_text())
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n")
urls = "".join(f"  <url><loc>{DOM if f == 'index.html' else DOM + f}</loc></url>\n"
               for f, *_ in PAGES if f not in ("thanks.html", "404.html"))
(OUT / "sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
print("built", len(PAGES), "pages;", total, "models")

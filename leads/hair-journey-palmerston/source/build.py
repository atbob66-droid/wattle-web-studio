#!/usr/bin/env python3
"""Builds leads/hair-journey-palmerston/site/ from the content below."""
import json, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
DOMAIN = 'https://www.hairjourney.com.au/'
BOOK = 'https://youreontime-booking.com/hairjourney/'
STORE = 'https://youreontime-booking.com/hairjourney/store'
VOUCH = 'https://youreontime-booking.com/hairjourney/giftvouchers'
FB = 'https://www.facebook.com/hairjourney.canberra'
IG = 'https://www.instagram.com/hairjourney.canberra/'
PHONE, TEL = '0498 555 127', 'tel:0498555127'
EMAIL = 'info@hairjourney.com.au'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Hair+Journey+Shop+5+2+Tiptree+Crescent+Palmerston+ACT+2913'

ICONS = {
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 'cal': '<rect x="3" y="4.5" width="18" height="16.5" rx="2"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4M8 14h2M14 14h2M8 17.5h2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'menu': '<path d="M3 6h18M3 12h18M3 18h18"/>',
 'scissors': '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>',
 'drop': '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/><path d="M9.5 14.5a2.5 2.5 0 0 0 2.5 2.5"/>',
 'wind': '<path d="M3 8h11a3 3 0 1 0-3-3M3 12h16a3 3 0 1 1-3 3M3 16h7"/>',
 'leaf': '<path d="M5 19c0-8 5-14 15-15-1 10-7 15-15 15z"/><path d="M5 19 13 11"/>',
 'brow': '<path d="M3 11c4-4 10-5 18-2"/><path d="M6 16c2-1 4-1.5 6-1.5s4 .5 6 1.5"/>',
 'gift': '<rect x="3" y="8" width="18" height="13" rx="1.5"/><path d="M3 12h18M12 8v13M12 8c-1.5-3-5.5-4-6-1.5S9 8 12 8zm0 0c1.5-3 5.5-4 6-1.5S15 8 12 8z"/>',
 'bag': '<path d="M5 8h14l-1 13H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
 'car': '<path d="M5 17h14M4 17v-5l2-5h12l2 5v5M4 12h16"/><circle cx="7.5" cy="17" r="1.8"/><circle cx="16.5" cy="17" r="1.8"/>',
 'chat': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
 'chair': '<path d="M7 4h10v8H7zM5 12h14M12 12v5M7 21h10M12 17v4"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 'fb': '<path d="M15 3h-2.5A4.5 4.5 0 0 0 8 7.5V10H5.5v4H8v7h4v-7h3l.5-4H12V8a1 1 0 0 1 1-1h2z"/>',
 'ig': '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/>',
}
def ic(name, cls=''):
    return f'<svg class="ic {cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

NAV = [('index.html', 'Home'), ('services.html', 'Services &amp; prices'), ('salon.html', 'The salon'), ('contact.html', 'Contact')]

HOURS = [('Monday', None), ('Tuesday', ('10:00am', '4:00pm')), ('Wednesday', ('10:00am', '5:00pm')),
         ('Thursday', ('10:00am', '4:00pm')), ('Friday', ('10:00am', '4:00pm')), ('Saturday', ('9:00am', '2:00pm')), ('Sunday', None)]

def hours_table(cls='hours'):
    rows = ''.join(f'<tr><th scope="row">{d}</th><td>{(h[0] + " – " + h[1]) if h else "Closed"}</td></tr>' for d, h in HOURS)
    return f'<table class="{cls}"><caption class="sr-only">Opening hours</caption><tbody>{rows}<tr><th scope="row">Public holidays</th><td>Closed</td></tr></tbody></table>'

def head(page, title, desc, preload=''):
    url = DOMAIN + ('' if page == 'index.html' else page)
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
<meta name="theme-color" content="#24211e">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{preload}<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600&family=Playfair+Display:ital,wght@0,500;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
'''

def header(page):
    cur = ' aria-current="page"'
    links = ''.join(f'<li><a href="{h}"{cur if h == page else ""}>{t}</a></li>' for h, t in NAV)
    return f'''</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap head">
    <a class="brand" href="index.html"><img src="images/hj-monogram.png" width="36" height="40" alt=""><span class="brand-text"><span class="brand-name">Hair Journey</span><span class="brand-sub">Palmerston · Gungahlin</span></span></a>
    <nav class="site-nav" id="site-nav" aria-label="Main">
      <ul>{links}</ul>
      <a class="nav-call" href="{TEL}">{ic('phone')}{PHONE}</a>
    </nav>
    <a class="btn btn-gold head-book" href="{BOOK}">{ic('cal')}<span>Book online</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{ic('menu')}<span>Menu</span></button>
  </div>
</header>
<main id="main">
'''

def footer():
    links = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f'''</main>
<footer class="site-footer">
  <div class="wrap foot">
    <div class="foot-brand">
      <img src="images/hj-monogram.png" width="45" height="50" alt="" loading="lazy">
      <p class="foot-name">Hair Journey</p>
      <p class="foot-tag"><em>Our experience will be your journey</em></p>
      <p class="social"><a href="{FB}" aria-label="Hair Journey on Facebook">{ic('fb')}</a><a href="{IG}" aria-label="Hair Journey on Instagram">{ic('ig')}</a></p>
    </div>
    <div>
      <h2 class="foot-h">Visit</h2>
      <p>Shop 5, Palmerston Shops<br>2 Tiptree Crescent<br>Palmerston ACT 2913</p>
      <p><a href="{MAPS}">Get directions</a> · Free parking</p>
    </div>
    <div>
      <h2 class="foot-h">Get in touch</h2>
      <p><a href="{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p><a href="{BOOK}">Book online</a><br><a href="{VOUCH}">Gift vouchers</a></p>
    </div>
    <div>
      <h2 class="foot-h">Open</h2>
      <p class="foot-hours">Tue, Thu, Fri 10–4<br>Wed 10–5 · Sat 9–2<br>Closed Sun, Mon &amp; public holidays</p>
    </div>
  </div>
  <div class="wrap foot-base">
    <ul class="foot-links">{links}</ul>
    <p>© 2026 Hair Journey · 5GN Pty Ltd · ABN 62 652 789 234</p>
  </div>
</footer>
<div class="mobile-bar" aria-label="Quick actions">
  <a href="{BOOK}" class="mb-book">{ic('cal')}Book online</a>
  <a href="{TEL}" class="mb-call">{ic('phone')}Call</a>
</div>
<script src="script.js" defer></script>
</body>
</html>
'''

def page_hero(kicker, h1, lede):
    return f'''<section class="page-hero">
  <div class="wrap">
    <p class="kicker">{kicker}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
    <span class="journey-rule" aria-hidden="true"></span>
  </div>
</section>
'''

def cta_band():
    return f'''<section class="cta-band">
  <div class="wrap cta-inner">
    <div>
      <p class="kicker kicker-light">Ready when you are</p>
      <h2>Your hair journey begins with a booking</h2>
      <p>Book online for a secure, convenient and instant service, or give us a call.</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-gold" href="{BOOK}">{ic('cal')}Book online</a>
      <a class="btn btn-ghost-light" href="{TEL}">{ic('phone')}{PHONE}</a>
    </div>
  </div>
</section>
'''

def write(name, body):
    with open(os.path.join(SITE, name), 'w', encoding='utf-8') as f:
        f.write(body)

# ---------------------------------------------------------------- price list
PRICES = [
 ('cuts', 'Ladies cuts', None, [('Fringe trim', '$15'), ('Cut only', '$58'), ('Re-style cut', '$79', 'Includes shampoo'), ('Style cut &amp; blow-dry', '$87', 'Includes shampoo'), ('Dramatic change cut &amp; blow-dry', '$112', 'Includes shampoo')]),
 ('mens', 'Mens cuts', None, [('Clipper cut', '$27'), ('Style cut', '$40')]),
 ('children', 'Children’s cuts', None, [('Fringe trim', '$10'), ('0–2 yrs', '$27'), ('3–7 yrs', '$29'), ('3–7 yrs girls cut &amp; blow-dry', '$49'), ('8–12 yrs', '$32'), ('8–12 yrs girls cut &amp; blow-dry', '$52'), ('13–17 yrs boys cut', '$37'), ('13–17 yrs girls cut', '$52'), ('13–17 yrs girls cut &amp; blow-dry', '$67')]),
 ('colouring', 'Colouring', None, [('Toner', '$115'), ('Regrowth', '$115'), ('Short', '$120'), ('Medium', '$140'), ('Long', '$150'), ('Extra long / thick', '$170')]),
 ('foiling', 'Foiling', None, [('14 foils added to a colour', '$63'), ('14 foils', '$115'), ('Quarter head', '$145'), ('Half head', '$185'), ('Three-quarter head', '$195'), ('Full head', '$235')]),
 ('creative', 'Creative colouring', 'Includes toner &amp; blow-dry', [('Regrowth scalp bleach', '$160'), ('Scalp bleach roots to ends', '$250'), ('Half balayage (mid-length to ends)', '$190'), ('Full balayage (includes base colour)', '$260'), ('Colour correction', 'POA')]),
 ('blowdry', 'Blow-drys', 'Includes shampoo, except shampoo &amp; dry off', [('Shampoo &amp; dry off', '$30'), ('Pensioner basic set', '$55'), ('Short', '$55'), ('Medium', '$65'), ('Long', '$75'), ('Extra long / thick', '$85')]),
 ('ghd', 'GHD curl or straighten', None, [('Short hair', '$45'), ('Medium hair', '$55'), ('Long hair', '$85'), ('Short hair, with shampoo &amp; blow-dry', '$75'), ('Medium hair, with shampoo &amp; blow-dry', '$85'), ('Long hair, with shampoo &amp; blow-dry', '$105')]),
 ('upstyling', 'Upstyling', None, [('30 minutes', '$60'), ('45 minutes', '$85'), ('60 minutes', '$110'), ('Above 60 minutes', '$120–$160')]),
 ('treatments', 'Treatments', 'Keratin prices may change depending on length, hair density, time and desired result.', [('Basin express', '$25'), ('Natural care', '$40'), ('Integrity reconstruction', '$100'), ('Bhave keratin', '$350–$550')]),
 ('threading', 'Threading / waxing', None, [('Eyebrow', '$18'), ('Eyebrow &amp; upper lip', '$25'), ('Eyebrow, upper lip &amp; chin', '$38'), ('Eyebrow, lip &amp; sideburns', '$38'), ('Eyebrow, lip, chin &amp; forehead', '$42'), ('Full face', '$45'), ('Sideburns', '$18'), ('Sideburns &amp; cheeks', '$27')]),
 ('tinting', 'Tinting', None, [('Eyebrow tint', '$18'), ('Eyelash tint', '$25'), ('Eyelash &amp; eyebrow tint', '$35')]),
 ('combos', 'Threading / waxing &amp; tinting', None, [('Eyebrows &amp; eyebrow tint', '$30'), ('Eyebrow &amp; eyelash tint', '$38'), ('Eyebrow, eyebrow tint &amp; eyelash tint', '$53'), ('Full face, eyebrow tint &amp; eyelash tint', '$70')]),
 ('waxing', 'Body waxing', None, [('Eyebrow wax', '$23'), ('Underarm', '$20'), ('Bikini', '$25'), ('Shoulder', '$28'), ('Stomach', '$28'), ('Half arm', '$28'), ('Full arm (including eyebrow shaping)', '$35'), ('Bottom half leg', '$30'), ('Top half leg', '$40'), ('Three-quarter leg', '$40'), ('G-string', '$40'), ('Full face', '$53'), ('Brazilian', '$55'), ('Full leg', '$58'), ('Full leg &amp; bikini line', '$68'), ('Brazilian &amp; back', '$78'), ('Full leg &amp; Brazilian', '$95'), ('Full leg, full arm &amp; underarm', '$100'), ('Full leg, full arm, underarm &amp; bikini line', '$118'), ('Full body (excluding face and Brazilian)', '$130'), ('Full body (including face and Brazilian)', '$215')]),
 ('cleanup', 'Face clean-up', None, [('30 minutes', '$55'), ('45 minutes', '$70')]),
]
GROUPS = [
 ('Cuts', ['cuts', 'mens', 'children']),
 ('Colour', ['colouring', 'foiling', 'creative']),
 ('Styling', ['blowdry', 'ghd', 'upstyling']),
 ('Treatments', ['treatments']),
 ('Brows, waxing &amp; face', ['threading', 'tinting', 'combos', 'waxing', 'cleanup']),
]
PBY = {p[0]: p for p in PRICES}

def menu_card(key):
    k, title, note, items = PBY[key]
    rows = ''
    for it in items:
        sub = f'<span class="pl-sub">{it[2]}</span>' if len(it) > 2 else ''
        rows += f'<li><span class="pl-name">{it[0]}{sub}</span><span class="pl-dots" aria-hidden="true"></span><span class="pl-price">{it[1]}</span></li>'
    n = f'<p class="pl-note">{note}</p>' if note else ''
    return f'<div class="menu-card" id="{k}"><h3>{title}</h3>{n}<ul class="price-list">{rows}</ul></div>'

# ---------------------------------------------------------------- index
def index():
    preload = '<link rel="preload" as="image" href="images/salon-round-mirrors.webp" imagesrcset="images/salon-round-mirrors-800.webp 800w, images/salon-round-mirrors.webp 1600w" imagesizes="(max-width: 899px) 112vw, 700px" fetchpriority="high">\n'
    ld = {"@context": "https://schema.org", "@type": "HairSalon", "name": "Hair Journey",
          "description": "Friendly, professional hair salon in Palmerston, Canberra ACT, established August 2013. Cuts, colour, balayage, blow-drys, keratin treatments, threading, waxing and tinting.",
          "url": DOMAIN, "image": DOMAIN + "images/og-image.jpg", "logo": DOMAIN + "images/hj-monogram.png",
          "telephone": "+61498555127", "email": EMAIL, "foundingDate": "2013-08", "taxID": "62 652 789 234",
          "address": {"@type": "PostalAddress", "streetAddress": "Shop 5, 2 Tiptree Crescent", "addressLocality": "Palmerston", "addressRegion": "ACT", "postalCode": "2913", "addressCountry": "AU"},
          "openingHoursSpecification": [
              {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Thursday", "Friday"], "opens": "10:00", "closes": "16:00"},
              {"@type": "OpeningHoursSpecification", "dayOfWeek": "Wednesday", "opens": "10:00", "closes": "17:00"},
              {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "14:00"}],
          "sameAs": [FB, IG], "potentialAction": {"@type": "ReserveAction", "target": BOOK}}
    preload += f'<script type="application/ld+json">{json.dumps(ld)}</script>\n'
    svc = [
        ('scissors', 'Cuts', 'Ladies, mens and children’s cuts, from a fringe trim to a dramatic change.', 'From $10', 'services.html#cuts'),
        ('drop', 'Colour &amp; balayage', 'Regrowth, full colour, foils, scalp bleach, balayage and colour correction.', 'From $63', 'services.html#colouring'),
        ('wind', 'Blow-drys &amp; upstyles', 'Blow-drys, GHD curls or straightening, and upstyles for an occasion.', 'From $30', 'services.html#blowdry'),
        ('leaf', 'Treatments &amp; keratin', 'Basin express and natural care treatments, reconstruction and Bhave keratin.', 'From $25', 'services.html#treatments'),
        ('brow', 'Brows, waxing &amp; tinting', 'Threading, waxing, eyebrow and eyelash tinting, and face clean-ups.', 'From $18', 'services.html#threading'),
    ]
    cards = ''.join(f'<a class="svc" href="{h}"><span class="svc-ic">{ic(i)}</span><span class="svc-body"><span class="svc-title">{t}</span><span class="svc-text">{d}</span><span class="svc-from">{p} {ic("arrow")}</span></span></a>' for i, t, d, p, h in svc)
    body = head('index.html', 'Hair Journey | Hair salon in Palmerston, Gungahlin ACT',
                'Friendly hair salon at Palmerston shops, Gungahlin, since 2013. Cuts, colour, balayage, blow-drys, keratin, brows and waxing. Free parking. Book online.', preload)
    body += header('index.html')
    body += f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="kicker">Hair salon · Palmerston, Gungahlin ACT</p>
      <h1>Excellent, old-fashioned service in a friendly, relaxed&nbsp;salon</h1>
      <p class="lede">A Hair Journey for all ages, genders and lifestyles, using Green Chemistry products and mindful of the chemicals and waste we use every day.</p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="{BOOK}">{ic('cal')}Book online</a>
        <a class="btn btn-line" href="{TEL}">{ic('phone')}{PHONE}</a>
      </div>
      <p class="hero-small">{ic('pin')}Shop 5, Palmerston Shops · <strong>Free parking</strong></p>
    </div>
    <figure class="hero-photo">
      <span class="mirror">
        <img fetchpriority="high" decoding="async" src="images/salon-round-mirrors.jpg" width="1600" height="1200" alt="Inside Hair Journey: black styling chairs facing a row of round mirrors on timber shelves, with tall shopfront windows">
      </span>
      <span class="since" aria-hidden="true"><span class="since-s">Est.</span><span class="since-b">2013</span></span>
    </figure>
  </div>
</section>

<section class="facts" aria-label="At a glance">
  <div class="wrap facts-grid">
    <p class="fact">{ic('sun')}<span><strong>Established</strong>August 2013</span></p>
    <p class="fact">{ic('chat')}<span><strong>Consultation</strong>Always complimentary</span></p>
    <p class="fact">{ic('leaf')}<span><strong>Green Chemistry</strong>products</span></p>
    <p class="fact">{ic('car')}<span><strong>Free parking</strong>at Palmerston shops</span></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">Services</p>
      <h2>Everything from a fringe trim to a full balayage</h2>
      <p>Our full price list is online, so you know where you stand before you sit down. Not sure what you need? Every visit can start with a complimentary consultation.</p>
    </div>
    <div class="svc-grid">{cards}
      <a class="svc svc-all" href="services.html"><span class="svc-body"><span class="svc-title">See the full price list</span><span class="svc-text">Every service and price, grouped so it’s easy to find.</span><span class="svc-from">Services &amp; prices {ic("arrow")}</span></span></a>
    </div>
  </div>
</section>

<section class="section section-oat">
  <div class="wrap split">
    <figure class="arch">
      <img src="images/salon-product-shelves.jpg" width="1600" height="1200" loading="lazy" alt="Timber shelves stocked with hair care products beside the styling stations and round mirrors">
    </figure>
    <div class="split-copy">
      <p class="kicker">About us</p>
      <h2>Welcome, comfortable and looked&nbsp;after</h2>
      <p>At Hair Journey, we are committed to providing excellent old-fashioned service so our clients always feel welcome and comfortable in a friendly, relaxed atmosphere.</p>
      <p>We strive to contribute to the community, the environment and the future by using Green Chemistry products, and we support and encourage our team to work at the highest level of professionalism.</p>
      <blockquote class="pull"><p>Our experience will be your journey…</p></blockquote>
      <a class="text-link" href="salon.html">More about the salon {ic('arrow')}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head sec-head-c">
      <p class="kicker">Your visit</p>
      <h2>How your hair journey goes</h2>
    </div>
    <ol class="journey">
      <li><span class="j-dot" aria-hidden="true"></span><h3>Book online</h3><p>Pick a time that suits you on our booking page. It’s secure and instant, or call <a href="{TEL}">{PHONE}</a>.</p></li>
      <li><span class="j-dot" aria-hidden="true"></span><h3>Get a reminder</h3><p>We send a courtesy reminder by text. If plans change, 24 hours’ notice is appreciated.</p></li>
      <li><span class="j-dot" aria-hidden="true"></span><h3>Arrive and park free</h3><p>Aim to arrive 5–10 minutes early. There’s free parking right at Palmerston shops.</p></li>
      <li><span class="j-dot" aria-hidden="true"></span><h3>Talk it through</h3><p>Your consultation is complimentary, so we can plan the right cut, colour or treatment together.</p></li>
    </ol>
  </div>
</section>

<section class="section section-dark">
  <div class="wrap visit">
    <div>
      <p class="kicker kicker-light">Find us</p>
      <h2>Palmerston shops, Gungahlin</h2>
      <p class="visit-addr">{ic('pin')}<span>Shop 5, Palmerston Shops<br>2 Tiptree Crescent, Palmerston ACT 2913</span></p>
      <p class="visit-addr">{ic('car')}<span>Free parking</span></p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="{MAPS}">{ic('pin')}Get directions</a>
        <a class="btn btn-ghost-light" href="contact.html">Contact us</a>
      </div>
    </div>
    <div class="hours-card">
      <h3>{ic('clock')}Opening hours</h3>
      {hours_table()}
    </div>
  </div>
</section>

<section class="section gifts">
  <div class="wrap gifts-grid">
    <a class="gift" href="{VOUCH}"><span class="gift-ic">{ic('gift')}</span><span><span class="gift-t">Gift vouchers</span><span class="gift-d">Share the gift of a Hair Journey experience.</span></span>{ic('arrow', 'gift-arrow')}</a>
    <a class="gift" href="{STORE}"><span class="gift-ic">{ic('bag')}</span><span><span class="gift-t">Online shop</span><span class="gift-d">View our entire range of hair care.</span></span>{ic('arrow', 'gift-arrow')}</a>
  </div>
</section>
'''
    body += cta_band() + footer()
    write('index.html', body)

# ---------------------------------------------------------------- services
def services():
    chips = ''.join(f'<li><a href="#g{i}">{g}</a></li>' for i, (g, _) in enumerate(GROUPS))
    groups = ''
    for i, (g, keys) in enumerate(GROUPS):
        groups += f'<section class="pgroup" id="g{i}" aria-labelledby="g{i}h"><div class="pgroup-head"><span class="pg-num" aria-hidden="true">0{i+1}</span><h2 id="g{i}h">{g}</h2></div><div class="menu-cols">' + ''.join(menu_card(k) for k in keys) + '</div></section>'
    body = head('services.html', 'Services &amp; prices | Hair Journey, Palmerston ACT',
                'Full price list for Hair Journey, Palmerston: ladies, mens and children’s cuts, colour, foils, balayage, blow-drys, upstyles, keratin, threading, waxing and tinting.')
    body += header('services.html')
    body += page_hero('Services &amp; prices', 'Our price list', 'Consultation is always complimentary. Prices may change depending on length, hair density, time and desired result, and all prices are subject to change without notice.')
    body += f'''<nav class="chips-bar" aria-label="Price list sections"><div class="wrap"><ul class="chips">{chips}</ul></div></nav>
<div class="section prices"><div class="wrap">
<p class="consult">{ic('chat')}<span><strong>Consultation · Complimentary.</strong> Not sure what to book? Ask for a consultation and we’ll plan it together.</span></p>
{groups}
</div></div>
'''
    body += cta_band() + footer()
    write('services.html', body)

# ---------------------------------------------------------------- salon
def salon():
    body = head('salon.html', 'The salon | Hair Journey, Palmerston ACT',
                'About Hair Journey: a friendly, relaxed salon at Palmerston shops since August 2013, using Green Chemistry products. Milkshake, Depot and Bhave ranges, gift vouchers and online shop.')
    body += header('salon.html')
    body += page_hero('The salon', 'A Hair Journey for all ages, genders and lifestyles', 'Established in August 2013 at the Palmerston shops in Gungahlin. Friendly, relaxed and professional.')
    body += f'''<section class="section">
  <div class="wrap split split-rev">
    <div class="split-copy">
      <p class="kicker">Who we are</p>
      <h2>Old-fashioned service, every visit</h2>
      <p>At Hair Journey, we are committed to providing excellent old-fashioned service to ensure our clients always feel welcome and comfortable in a friendly, relaxed atmosphere.</p>
      <p>We offer a Hair Journey for all ages, genders and lifestyles, and we are mindful of the chemicals and waste used in everyday life. We strive to contribute to the community, the environment and the future by using Green Chemistry products.</p>
      <p>We are dedicated to supporting and encouraging our team to excel at the highest level of professionalism, so your experience with us is a journey of distinction.</p>
    </div>
    <div class="badge-wrap" aria-hidden="true">
      <div class="badge"><img src="images/hj-monogram.png" width="90" height="101" alt="" loading="lazy"><span class="badge-s">Established</span><span class="badge-b">August 2013</span><span class="badge-l"></span><span class="badge-s">Palmerston · ACT</span></div>
    </div>
  </div>
</section>

<section class="section section-oat">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">Inside</p>
      <h2>Light, calm and easy to find</h2>
      <p>Big shopfront windows, round mirrors, timber shelves and free parking out the front at Palmerston shops.</p>
    </div>
    <div class="duo">
      <figure><img src="images/salon-round-mirrors.jpg" width="1600" height="1200" loading="lazy" alt="Row of styling stations with round mirrors and timber shelves"><figcaption>The styling stations</figcaption></figure>
      <figure><img src="images/salon-product-shelves.jpg" width="1600" height="1200" loading="lazy" alt="Shelves of hair care products running along the salon windows"><figcaption>Our hair care range</figcaption></figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">What we use</p>
      <h2>Products we trust</h2>
      <p>We can order you any product in our ranges.</p>
    </div>
    <div class="brands">
      <article class="brand-card"><h3>milk_shake</h3><p class="brand-line">Natural, healthy and extraordinary results</p><ul class="ticks"><li>Environmentally friendly packaging</li><li>Certified organic ingredients such as honey, milk and yoghurt proteins and fruit extracts</li><li>Does not contain SLES, parabens, sulphates, sodium chloride or animal keratins</li></ul></article>
      <article class="brand-card"><h3>Depot</h3><p class="brand-line">Classic men’s grooming, made in Italy</p><ul class="ticks"><li>Products for shaving and styling your hair</li><li>Born from traditional formulas</li><li>True updated classics for today’s man</li></ul></article>
      <article class="brand-card"><h3>Bhave keratin</h3><p class="brand-line">Australian owned, no animal testing</p><ul class="ticks"><li>Reduces frizz, gives hair manageability and adds shine</li><li>Rebuilds severely damaged hair, restoring strength and elasticity</li><li>Certified organic ingredients and active raw natural keratin technology; no parabens, sulphates or sodium chloride</li></ul></article>
      <article class="brand-card"><h3>Accessories</h3><p class="brand-line">Little extras for at home</p><ul class="ticks"><li>Janeke detangling Superbrush</li><li>Hot Tools Volumizer one-step blowout</li><li>Love Silk 100% mulberry silk pillowcase</li></ul></article>
    </div>
  </div>
</section>

<section class="section gifts gifts-oat">
  <div class="wrap gifts-grid">
    <a class="gift" href="{VOUCH}"><span class="gift-ic">{ic('gift')}</span><span><span class="gift-t">Gift vouchers</span><span class="gift-d">Share the gift of a Hair Journey experience.</span></span>{ic('arrow', 'gift-arrow')}</a>
    <a class="gift" href="{STORE}"><span class="gift-ic">{ic('bag')}</span><span><span class="gift-t">Online shop</span><span class="gift-d">View our entire range of hair care.</span></span>{ic('arrow', 'gift-arrow')}</a>
  </div>
</section>
'''
    body += cta_band() + footer()
    write('salon.html', body)

# ---------------------------------------------------------------- contact
def contact():
    body = head('contact.html', 'Contact &amp; opening hours | Hair Journey, Palmerston ACT',
                'Book online or call Hair Journey on 0498 555 127. Shop 5, Palmerston Shops, 2 Tiptree Crescent, Palmerston ACT 2913. Free parking. Opening hours and booking terms.')
    body += header('contact.html')
    body += page_hero('Contact', 'Book, call or drop us a line', 'The quickest way to get an appointment is our online booking page. For anything else, call, email or send a message below.')
    body += f'''<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <a class="c-row c-book" href="{BOOK}"><span class="c-ic">{ic('cal')}</span><span><span class="c-t">Book online</span><span class="c-d">Secure, convenient and instant</span></span></a>
      <a class="c-row" href="{TEL}"><span class="c-ic">{ic('phone')}</span><span><span class="c-t">{PHONE}</span><span class="c-d">Call the salon</span></span></a>
      <a class="c-row" href="mailto:{EMAIL}"><span class="c-ic">{ic('mail')}</span><span><span class="c-t">{EMAIL}</span><span class="c-d">Email us</span></span></a>
      <a class="c-row" href="{MAPS}"><span class="c-ic">{ic('pin')}</span><span><span class="c-t">Shop 5, Palmerston Shops</span><span class="c-d">2 Tiptree Crescent, Palmerston ACT 2913 · Free parking · Get directions</span></span></a>
      <div class="hours-card hours-light">
        <h2 class="h3">{ic('clock')}Opening hours</h2>
        {hours_table()}
      </div>
      <p class="social-row"><a href="{FB}">{ic('fb')}Facebook</a><a href="{IG}">{ic('ig')}Instagram</a></p>
    </div>
    <div class="form-card">
      <h2>Send us a message</h2>
      <p>We’ll get back to you as soon as we can. To book a time, please use <a href="{BOOK}">online booking</a>.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field-row">
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        </div>
        <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="5" required></textarea></div>
        <button class="btn btn-dark" type="submit">Send message {ic('arrow')}</button>
      </form>
    </div>
  </div>
</section>

<section class="section section-oat" id="terms">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">Good to know</p>
      <h2>Booking terms &amp; conditions</h2>
    </div>
    <div class="terms">
      <div><h3>Appointments</h3><p>Please aim to arrive 5–10 minutes before your appointment. A courtesy reminder will be sent by text message. We appreciate 24 hours’ notice if you need to cancel or reschedule. As a courtesy to other clients, if you arrive 15 minutes late or more we reserve the right to reschedule your appointment. Please reschedule if you are feeling unwell.</p></div>
      <div><h3>Weddings</h3><p>A 25% deposit is required, paid one month in advance. For cancellations made less than 10 days before the appointment, the deposit will not be refunded.</p></div>
      <div><h3>Gift certificates</h3><p>Gift certificates are non-refundable, cannot be exchanged for cash, and must be redeemed by the expiry date. No expiry extensions are given.</p></div>
      <div><h3>Pricing</h3><p>All prices are subject to change without notice.</p></div>
      <div class="terms-wide"><h3>Satisfaction</h3><p>If you are unhappy or have a problem with your hair, please let us know within 7 working days of your appointment. We do not provide refunds of any nature, but we will do our best to work with you to reach a happy outcome. No consideration will be given for change of mind or ignoring professional advice. Products may be exchanged but cannot be returned once opened unless faulty. Although every effort is made for prevention, we hold no responsibility and are not liable for any adverse reactions caused by medications, or to any product, food or drink offered in the salon, or for any damage to garments or personal possessions.</p></div>
    </div>
  </div>
</section>
'''
    body += footer()
    write('contact.html', body)

def simple(name, title, desc, kicker, h1, lede):
    body = head(name, title, desc) + header('') + page_hero(kicker, h1, lede)
    body += f'''<section class="section"><div class="wrap simple-actions">
  <a class="btn btn-gold" href="{BOOK}">{ic('cal')}Book online</a>
  <a class="btn btn-line" href="index.html">Back to the home page {ic('arrow')}</a>
</div></section>
''' + footer()
    write(name, body)

def extras():
    pages = ['', 'services.html', 'salon.html', 'contact.html']
    urls = ''.join(f'<url><loc>{DOMAIN}{p}</loc></url>' for p in pages)
    write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n')

if __name__ == '__main__':
    index(); services(); salon(); contact()
    simple('thanks.html', 'Thanks for your message | Hair Journey', 'Thanks for getting in touch with Hair Journey, Palmerston. We’ll get back to you as soon as we can.',
           'Message sent', 'Thanks, we’ve got your message', 'We’ll get back to you as soon as we can. Want to lock in a time now? Online booking is the quickest way.')
    simple('404.html', 'Page not found | Hair Journey', 'Sorry, that page couldn’t be found on the Hair Journey website.',
           'Page not found', 'Sorry, that page isn’t here', 'It may have moved when our website was updated. Try the home page, or book online.')
    extras()
    print('built')

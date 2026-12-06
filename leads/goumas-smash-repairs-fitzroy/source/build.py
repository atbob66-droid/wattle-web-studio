#!/usr/bin/env python3
"""Builds site/*.html from shared parts. Run from the lead folder."""
import json
from pathlib import Path
SITE = Path('site')
import shutil
for src, dst in (('Towing-2-Goumas-Accident-Repair-Centre.jpg', 'goumas-tow-truck-nicholson-street.jpg'),
                 ('spray-painting-paint-and-panel-Goumas-smash-repairs-accident-repair-centre.JPG', 'spray-booth-ute-masked.jpg')):
    if not (SITE / 'images' / dst).exists():
        shutil.copy(Path('source/img') / src, SITE / 'images' / dst)
DOMAIN = 'https://www.goumas.com.au/'
TOW = ('03 9417 4448', 'tel:+61394174448')
SHOP = ('03 9417 4459', 'tel:+61394174459')
EMAIL = 'mail@goumas.com.au'
MAPS = 'https://www.google.com/maps/dir/?api=1&destination=340+Nicholson+Street+Fitzroy+VIC+3065'

I = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'truck': '<path d="M2 16V7h11v9M13 10h4l4 4v2h-8"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17.5" cy="17.5" r="1.8"/>',
 'shield': '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8 7.5 9.5 4.3-1.5 7.5-4.9 7.5-9.5V6z"/><path d="m8.8 12 2.2 2.2 4.4-4.4"/>',
 'doc': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'pin': '<path d="M12 21s-6.5-5.8-6.5-11a6.5 6.5 0 0 1 13 0c0 5.2-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
 'mail': '<rect x="3" y="5.5" width="18" height="13" rx="1.5"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
 'spray': '<path d="M8 9h5v12H8zM9.5 9V6h2v3M13 11h2M17 7h.01M19.5 9h.01M17 11h.01M19.5 13h.01M17 15h.01"/>',
 'car': '<path d="M3 16v-3.5L5.5 8h13L21 12.5V16z"/><circle cx="7" cy="16.5" r="1.8"/><circle cx="17" cy="16.5" r="1.8"/><path d="M3 12.5h18"/>',
 'fleet': '<path d="M2 13.5V11l2-3.5h8L14 11v2.5zM10 18.5v-2.5l2-3.5h8l2 3.5v2.5z"/>',
 'star': '<path d="M12 3.5 14.6 9l5.9.6-4.4 4 1.3 5.9L12 16.5 6.6 19.5 7.9 13.6 3.5 9.6 9.4 9z"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'check': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
 'key': '<circle cx="8" cy="14" r="4"/><path d="m11 11 8-8M16 6l2.5 2.5M14 8l2 2"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
}
def ic(n, cls='i'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'

NAV = [('index.html', 'Home'), ('services.html', 'Repairs'), ('towing.html', 'Towing & fleet'),
       ('claims.html', 'Insurance & claims'), ('about.html', 'About'), ('contact.html', 'Contact')]

def head(file, title, desc):
    url = DOMAIN if file == 'index.html' else DOMAIN + file
    ld = ''
    if file == 'index.html':
        data = {"@context": "https://schema.org", "@type": "AutoBodyShop",
                "name": "Goumas Smash Repairs", "alternateName": "Goumas Accident Repair Centre",
                "description": "Family-owned smash repairs, panel beating, spray painting and 24/7 accident towing in Fitzroy, Melbourne. Established in 1960.",
                "url": DOMAIN, "logo": DOMAIN + "images/goumas-logo.png", "image": DOMAIN + "images/og-image.jpg",
                "telephone": "+61 3 9417 4459", "faxNumber": "+61 3 9417 7088", "email": EMAIL,
                "foundingDate": "1960",
                "address": {"@type": "PostalAddress", "streetAddress": "340 Nicholson Street", "addressLocality": "Fitzroy",
                            "addressRegion": "VIC", "postalCode": "3065", "addressCountry": "AU"},
                "contactPoint": [{"@type": "ContactPoint", "contactType": "24/7 accident towing", "telephone": "+61 3 9417 4448", "hoursAvailable": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "00:00", "closes": "23:59"}}],
                "openingHoursSpecification": [
                    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "08:00", "closes": "17:00"},
                    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "12:00"}]}
        ld = f'<script type="application/ld+json">{json.dumps(data)}</script>\n'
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
<meta name="theme-color" content="#26292d">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700&amp;family=Michroma&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="tow-strip"><div class="wrap tow-strip-in"><span class="tow-strip-label">{ic('truck')}24/7 accident towing</span><a href="{TOW[1]}">Call {TOW[0]}</a></div></div>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><img src="images/goumas-logo.png" sizes="210px" alt="Goumas home" width="930" height="78"><span class="brand-sub">Accident Repair Centre · Est. 1960</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{ic('menu')}<span>Menu</span></button>
    <nav id="nav" class="nav" aria-label="Main"><ul>{''.join(f'<li><a href="{h}"' + (' aria-current="page"' if h == file else '') + f'>{t}</a></li>' for h, t in NAV)}</ul></nav>
    <a class="btn btn-red head-call" href="{SHOP[1]}">{ic('phone')}<span>{SHOP[0]}</span></a>
  </div>
</header>
<main id="main">
'''

FOOT = f'''</main>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="images/goumas-logo.png" sizes="180px" alt="Goumas" width="930" height="78" loading="lazy">
      <p>Goumas Smash Repairs · Accident Repair Centre<br>Family owned, established in 1960.</p>
    </div>
    <div>
      <h2 class="foot-h">Call</h2>
      <p><a href="{TOW[1]}">{TOW[0]}</a> 24/7 accident towing<br><a href="{SHOP[1]}">{SHOP[0]}</a> workshop<br>Fax 03 9417 7088</p>
    </div>
    <div>
      <h2 class="foot-h">Visit</h2>
      <p>340 Nicholson Street<br>Fitzroy VIC 3065<br><a href="{MAPS}">Get directions</a></p>
    </div>
    <div>
      <h2 class="foot-h">Open</h2>
      <p>Mon–Fri 8am–5pm<br>Sat 8am–12pm · Sun closed<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>© 2026 Goumas Smash Repairs, Fitzroy VIC</p>
    <nav aria-label="Footer"><a href="services.html">Repairs</a> <a href="towing.html">Towing</a> <a href="claims.html">Claims</a> <a href="contact.html">Contact</a></nav>
  </div>
</footer>
<div class="callbar">
  <a class="callbar-tow" href="{TOW[1]}">{ic('truck')}<span>24/7 tow</span></a>
  <a class="callbar-shop" href="{SHOP[1]}">{ic('phone')}<span>Workshop</span></a>
</div>
<script src="script.js" defer></script>
</body>
</html>
'''

def rule():
    return '<span class="gap-rule" aria-hidden="true"><i></i><i></i></span>'

def page(file, title, desc, body):
    (SITE / file).write_text(head(file, title, desc) + body + FOOT, 'utf-8')

# ---------------- HOME ----------------
cards = [
 ('services.html#paint', 'spray', 'Paint & panel', 'Crash repairs, panel beating, spray painting and paint matching on all makes and models.'),
 ('towing.html', 'truck', '24/7 accident towing', 'Tilt-tray smash recovery, salvage and breakdown towing for cars, light trucks and commercial vehicles.'),
 ('claims.html', 'doc', 'Insurance & claims', 'Free quotes, advice on insurance claims, and no-fault recovery at no extra charge.'),
 ('claims.html#replacement', 'key', 'Replacement cars', 'Replacement cars for approved clients, so an accident doesn’t stop your week.'),
 ('towing.html#fleet', 'fleet', 'Fleet repairs', 'Priority servicing and a quicker turnaround on fleet vehicles.'),
 ('services.html#prestige', 'star', 'Prestige & European', 'Luxury, prestige and European vehicles repaired to original factory specification.'),
]
home = f'''
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow eyebrow-light">{rule()}340 Nicholson St, Fitzroy</p>
      <h1>Smash repairs and panel beating in Fitzroy since 1960</h1>
      <p class="lede">Family owned for over 50 years. We repair all makes and models, help with your insurance claim, and guarantee our work for the life of your vehicle.</p>
      <div class="btns">
        <a class="btn btn-red btn-lg" href="{TOW[1]}">{ic('truck')}24/7 towing {TOW[0]}</a>
        <a class="btn btn-ghost btn-lg" href="contact.html">{ic('doc')}Get a free quote</a>
      </div>
      <p class="hero-meta">{ic('clock')}<span>Workshop <a href="{SHOP[1]}">{SHOP[0]}</a> · Mon–Fri 8am–5pm, Sat 8am–12pm</span></p>
    </div>
    <figure class="hero-photo">
      <img src="images/goumas-tow-truck-nicholson-street.jpg" alt="Goumas grey tilt-tray tow truck parked on Nicholson Street outside the Goumas workshop" width="326" height="245">
      <figcaption>Our tilt-tray on Nicholson Street</figcaption>
    </figure>
    <p class="est" aria-hidden="true"><span>Est.</span>1960</p>
  </div>
</section>

<section class="facts" aria-label="Why Goumas">
  <ul class="wrap facts-list">
    <li>{ic('shield')}<span><strong>Lifetime guarantee</strong> on workmanship and materials</span></li>
    <li>{ic('truck')}<span><strong>24/7 tilt-tray towing</strong> for accidents and breakdowns</span></li>
    <li>{ic('doc')}<span><strong>Free quotes</strong> and help with insurance claims</span></li>
    <li>{ic('car')}<span><strong>Pickup and delivery</strong> of your car, so you can rest easy</span></li>
  </ul>
</section>

<section class="band band-white">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{rule()}Had an accident?</p>
      <h2>From the roadside back to the road</h2>
      <p>One family business looks after the whole job, so you only make one call.</p>
    </div>
    <ol class="steps">
      <li><span class="step-n">01</span><h3>Call us, day or night</h3><p>Ring <a href="{TOW[1]}">{TOW[0]}</a> for 24/7 accident towing. Our tilt-tray trucks move your car safely and damage-free.</p></li>
      <li><span class="step-n">02</span><h3>Free quote and claim help</h3><p>We quote for free and advise you on your insurance claim. If the other driver was at fault, we can recover your costs at no extra charge.</p></li>
      <li><span class="step-n">03</span><h3>Keep moving</h3><p>Replacement cars for approved clients, and we can pick up and deliver your car.</p></li>
      <li><span class="step-n">04</span><h3>Repaired and guaranteed</h3><p>Repaired to manufacturers’ specifications, quality-checked, detailed inside and out, and guaranteed for life.</p></li>
    </ol>
  </div>
</section>

<section class="band band-concrete">
  <div class="wrap">
    <div class="sec-head sec-head-row">
      <div>
        <p class="eyebrow">{rule()}What we do</p>
        <h2>Every part of the repair, under one roof</h2>
      </div>
      <a class="text-link" href="services.html">All repairs and services{ic('arrow')}</a>
    </div>
    <ul class="cards">
      {''.join(f'<li class="card"><a href="{h}">{ic(i, "i card-i")}<h3>{t}</h3><p>{d}</p><span class="card-more">Find out more{ic("arrow")}</span></a></li>' for h, i, t, d in cards)}
    </ul>
  </div>
</section>

<section class="band band-white">
  <div class="wrap split">
    <figure class="framed">
      <img src="images/spray-booth-ute-masked.jpg" alt="A ute masked up in plastic and tape in the Goumas spray booth, ready for painting" width="640" height="480">
    </figure>
    <div class="split-copy">
      <p class="eyebrow">{rule()}Paint and panel</p>
      <h2>Back to how it left the factory</h2>
      <p>We specialise in all forms of crash repair: panel beating, spray painting and paint matching. We work on all makes and models, and we’ll never perform a repair we can’t guarantee.</p>
      <p>Every car is inspected by the team leader throughout the repair, gets a thorough quality-assurance check before it goes back to you, and our detailers make sure it’s sparkling inside and out.</p>
      <a class="btn btn-dark" href="services.html">See our repairs{ic('arrow')}</a>
    </div>
  </div>
</section>

<section class="band band-dark guarantee">
  <div class="wrap guarantee-in">
    {ic('shield', 'i guarantee-i')}
    <div>
      <p class="eyebrow eyebrow-light">{rule()}The Goumas guarantee</p>
      <p class="big-quote">All vehicle repairs come with a lifetime guarantee on the quality of workmanship and materials.</p>
      <p class="muted-light">Approved repairer for leading manufacturers and insurance companies. Ask us how to reduce your excess and minimise your costs.</p>
      <a class="btn btn-red" href="about.html#guarantee">About the guarantee{ic('arrow')}</a>
    </div>
  </div>
</section>

<section class="band band-white visit">
  <div class="wrap visit-grid">
    <div>
      <p class="eyebrow">{rule()}Visit the workshop</p>
      <h2>340 Nicholson Street, Fitzroy</h2>
      <p>Drop in for a free quote, or call ahead and we’ll organise a tow.</p>
      <div class="btns">
        <a class="btn btn-dark" href="{MAPS}">{ic('pin')}Get directions</a>
        <a class="btn btn-outline" href="contact.html">{ic('mail')}Send an enquiry</a>
      </div>
    </div>
    <table class="hours">
      <caption>Workshop hours</caption>
      <tbody>
        <tr><th scope="row">Monday – Friday</th><td>8:00am – 5:00pm</td></tr>
        <tr><th scope="row">Saturday</th><td>8:00am – 12:00pm</td></tr>
        <tr><th scope="row">Sunday</th><td>Closed</td></tr>
        <tr class="hours-tow"><th scope="row">Accident towing</th><td>24 hours, 7 days</td></tr>
      </tbody>
    </table>
  </div>
</section>
'''
page('index.html', 'Goumas Smash Repairs | Panel Beating & 24/7 Towing, Fitzroy',
     'Family-owned smash repairs and panel beating in Fitzroy since 1960. All makes and models, insurance claims, 24/7 accident towing and a lifetime guarantee. Call 03 9417 4459.', home)

def pagehead(eyebrow, h1, lede):
    return f'''
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">{rule()}{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
  </div>
</section>
'''

def cta(h, p):
    return f'''
<section class="band band-red cta">
  <div class="wrap cta-in">
    <div><h2>{h}</h2><p>{p}</p></div>
    <div class="btns">
      <a class="btn btn-white btn-lg" href="{TOW[1]}">{ic('truck')}24/7 towing {TOW[0]}</a>
      <a class="btn btn-ghost btn-lg" href="contact.html">{ic('doc')}Get a free quote</a>
    </div>
  </div>
</section>
'''

# ---------------- SERVICES ----------------
svc_list = ['Free quotes', 'Assistance and advice on insurance claims and procedures', 'Crash repairs', 'Panel beating',
            'Spray painting', 'Rust proofing', 'Custom work', 'Chassis alignment', 'Paint protection', 'Restoration',
            'Car detailing', 'PDR: paintless dent removal', 'Parking sensors installed', 'Windscreen and glass fitting', 'Towing']
services = pagehead('Repairs and services', 'Crash repairs, panel beating and spray painting',
    'Local, European and luxury vehicles, all makes and models. Our team will advise the best way to get your car back on the road with the highest quality repair in the shortest time.') + f'''
<section class="band band-white">
  <div class="wrap split split-top">
    <div class="split-copy">
      <p class="eyebrow">{rule()}Services include</p>
      <h2>Everything from a scratch to a full rebuild</h2>
      <p>We will never perform a repair that we can’t guarantee. Every repair comes with the Goumas lifetime guarantee on workmanship and materials.</p>
      <p>We will pick up and deliver your car, so you can rest easy.</p>
    </div>
    <ul class="ticks">{''.join(f'<li>{ic("check")}{s}</li>' for s in svc_list)}</ul>
  </div>
</section>

<section class="band band-concrete" id="paint">
  <div class="wrap split">
    <figure class="framed">
      <img src="images/spray-booth-ute-masked.jpg" alt="A ute masked up in plastic and tape in the Goumas spray booth, ready for painting" width="640" height="480">
    </figure>
    <div class="split-copy">
      <p class="eyebrow">{rule()}Paint and panel</p>
      <h2>Spray painting, paint matching and panel beating</h2>
      <p>At Goumas, we specialise in all forms of crash repair and panel beating, including spray painting, paint matching and panel beating. We work on all makes and models, and we’ll never perform a repair we can’t guarantee.</p>
      <p>Our highly skilled, professional team are happy to assist and advise the best way to get your vehicle back on the road with the highest quality repairs in the shortest amount of time. We keep up to date with the latest industry tools, techniques and manufacturer guidelines so we can offer you the best car repair experience possible.</p>
    </div>
  </div>
</section>

<section class="band band-dark" id="prestige">
  <div class="wrap prestige">
    <div>
      <p class="eyebrow eyebrow-light">{rule()}Prestige auto specialists</p>
      <h2>Luxury, prestige and European vehicles</h2>
      <p>We specialise in repairing luxury, prestige and European vehicles, and make sure your car is repaired and restored to its original factory specification and standard.</p>
    </div>
    <div class="spec-pair">
      <div class="spec"><h3>Chassis alignment</h3><p>Accurate chassis alignment is crucial for structural integrity, driving stability and your car’s value. Our computerised measuring and aligning system makes sure your car is repaired exactly to manufacturers’ specifications.</p></div>
      <div class="spec"><h3>Factory-spec welding</h3><p>We have the latest welding equipment, which lets us duplicate vehicle welding to the manufacturers’ specifications.</p></div>
    </div>
  </div>
</section>

<section class="band band-white">
  <div class="wrap narrow">
    <p class="eyebrow">{rule()}Always learning</p>
    <h2>Trained for today’s cars</h2>
    <p>We maintain our leading edge with regular training for all our staff, keeping pace with the never-ending changes in paint system technology, chassis alignment, sophisticated engine management and cooling systems, airbag resetting and advanced electronics.</p>
    <p>We’re an approved repairer for leading manufacturers and insurance companies. Need help with the paperwork? See <a href="claims.html">insurance and claims</a>.</p>
  </div>
</section>
''' + cta('Need a repair quote?', 'Quotes are free. Drop in to 340 Nicholson Street or send us the details.')
page('services.html', 'Crash Repairs, Panel Beating & Spray Painting | Goumas Fitzroy',
     'Crash repairs, panel beating, spray painting, paint matching, chassis alignment, PDR, detailing and more for all makes, including prestige and European cars, in Fitzroy.', services)

# ---------------- TOWING ----------------
towing = pagehead('Towing and fleet', '24/7 accident towing and fleet repairs',
    f'Smash recovery, salvage and breakdown towing, any hour of the day. Call <a href="{TOW[1]}">{TOW[0]}</a>.') + f'''
<section class="band band-white">
  <div class="wrap split">
    <figure class="framed framed-small">
      <img src="images/goumas-tow-truck-nicholson-street.jpg" alt="Goumas grey tilt-tray tow truck parked on Nicholson Street outside the Goumas workshop" width="326" height="245">
      <figcaption>A Goumas tilt-tray outside the workshop</figcaption>
    </figure>
    <div class="split-copy">
      <p class="eyebrow">{rule()}Towing</p>
      <h2>Tilt-tray towing, done safely</h2>
      <p>We have extensive experience in smash recovery, salvage and breakdown towing of light trucks, commercial vehicles and passenger vehicles.</p>
      <p>We use tilt-tray tow trucks, the recommended towing vehicles, so every vehicle is transported safely and damage-free.</p>
      <a class="btn btn-red btn-lg" href="{TOW[1]}">{ic('phone')}Call {TOW[0]}, 24/7</a>
    </div>
  </div>
</section>

<section class="band band-concrete">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{rule()}What we tow</p>
      <h2>Smash recovery, salvage and breakdowns</h2>
    </div>
    <ul class="tow-types">
      <li>{ic('car')}<span>Passenger vehicles</span></li>
      <li>{ic('truck')}<span>Light trucks</span></li>
      <li>{ic('fleet')}<span>Commercial vehicles</span></li>
    </ul>
  </div>
</section>

<section class="band band-dark" id="fleet">
  <div class="wrap prestige">
    <div>
      <p class="eyebrow eyebrow-light">{rule()}Fleet</p>
      <h2>Fleet repair specialists</h2>
      <p>We understand how important your fleet vehicles are to the smooth running of your business. That’s why we offer priority servicing and a quicker turnaround on all fleet vehicles.</p>
    </div>
    <div class="spec-pair">
      <div class="spec"><h3>Priority servicing</h3><p>Fleet vehicles get priority in the workshop and a quicker turnaround, so they’re back on the job sooner.</p></div>
      <div class="spec"><h3>Experienced with fleets</h3><p>We’re highly experienced at working with fleet cars, and a recommended repairer for all major insurance companies including NRMA, CGU and RACV.</p></div>
    </div>
  </div>
</section>
''' + cta('Fleet car been in an accident?', 'Come to the fleet repair specialists. We tow, repair and get it back to work.')
page('towing.html', '24/7 Accident Towing & Fleet Repairs | Goumas Fitzroy',
     'Tilt-tray smash recovery, salvage and breakdown towing 24/7 from Goumas in Fitzroy, plus priority fleet repairs with a quicker turnaround. Call 03 9417 4448.', towing)

# ---------------- CLAIMS ----------------
nofault = ['Co-ordinate negotiations to recover the debt', 'Send written claim notification to the other driver',
           'Prepare a quote for repairs to your vehicle', 'Organise an assessment by the other party’s insurance assessor or an independent assessor',
           'Organise legal action to recover costs if necessary', 'Begin repairing your vehicle once admission of liability or a release has been obtained',
           'Process your claim with our Insurance Claims Management service', 'Arrange a rental vehicle and recover the costs if your vehicle is required to earn income']
claims = pagehead('Insurance and claims', 'Help with your insurance claim, at no extra cost',
    'Free quotes, advice on claims and procedures, and recovery of your costs when the other driver was at fault.') + f'''
<section class="band band-white">
  <div class="wrap trio">
    <div class="trio-item">{ic('doc', 'i trio-i')}<h2 class="h3">Free quotes</h2><p>Every repair starts with a free quote. Drop in or <a href="contact.html">send us the details</a>.</p></div>
    <div class="trio-item">{ic('shield', 'i trio-i')}<h2 class="h3">Claim advice</h2><p>Assistance and advice on insurance claims and procedures. We’re an approved repairer for leading manufacturers and insurance companies.</p></div>
    <div class="trio-item">{ic('star', 'i trio-i')}<h2 class="h3">Reduce your excess</h2><p>Minimise your costs. <a href="contact.html">Contact us</a> for more details.</p></div>
  </div>
</section>

<section class="band band-concrete" id="no-fault">
  <div class="wrap split split-top">
    <div class="split-copy">
      <p class="eyebrow">{rule()}No-fault recovery</p>
      <h2>Was the other party at fault?</h2>
      <p>If you think the other party is liable for your repair costs, let Goumas act on your behalf to recover those costs at no extra charge.</p>
      <p>Our staff will categorise claims, establish the likelihood of recovery and negotiate the best possible settlement for you. The Goumas recovery service is flexible and will work with your appointed people to whatever level of involvement you need.</p>
    </div>
    <div class="panel">
      <h3>At no expense to you, Goumas will:</h3>
      <ol class="num-list">{''.join(f'<li>{s}</li>' for s in nofault)}</ol>
    </div>
  </div>
</section>

<section class="band band-white" id="replacement">
  <div class="wrap narrow">
    <p class="eyebrow">{rule()}Replacement cars</p>
    <h2>Keep your life moving after an accident</h2>
    <p>We understand how important your car is to the smooth running of your daily life, and the need for a car after an accident. That’s why we offer replacement cars to approved clients.</p>
    <p>Our aim is to minimise the inconvenience and stress of an accident by replacing your vehicle quickly, so you can concentrate on the more important things.</p>
  </div>
</section>
''' + cta('Not sure where to start with your claim?', 'Call or drop in and we’ll talk you through it.')
page('claims.html', 'Insurance Claims, No-Fault Recovery & Replacement Cars | Goumas',
     'Free quotes, insurance claim advice, no-fault recovery at no extra charge and replacement cars for approved clients from Goumas Smash Repairs, Fitzroy.', claims)

# ---------------- ABOUT ----------------
about = pagehead('About Goumas', 'A Fitzroy family business since 1960',
    'For over 50 years, Goumas have been setting the standard in smash repairs and panel beating for Fitzroy and the surrounding area.') + f'''
<section class="band band-white">
  <div class="wrap split split-top">
    <div class="est-block" aria-hidden="true"><span>Established</span><strong>1960</strong><em>Family owned</em></div>
    <div class="split-copy">
      <p class="eyebrow">{rule()}Quality first</p>
      <h2>Quality repairs matter to us</h2>
      <p>All cars are inspected routinely throughout the repair by the team leader, and a thorough quality-assurance check is completed before your car is returned to you. Our detailers make sure your car is sparkling inside and out.</p>
      <p>With Goumas, you can be assured of a professional repair and a superb paint finish, reinstating your vehicle to its pre-accident condition.</p>
      <p>We maintain our leading edge with regular training for all our staff, keeping pace with the never-ending changes in paint system technology, chassis alignment, sophisticated engine management and cooling systems, airbag resetting and advanced electronics.</p>
    </div>
  </div>
</section>

<section class="band band-dark guarantee" id="guarantee">
  <div class="wrap guarantee-in">
    {ic('shield', 'i guarantee-i')}
    <div>
      <p class="eyebrow eyebrow-light">{rule()}The Goumas guarantee</p>
      <h2 class="big-quote">Guaranteed for the life of your vehicle</h2>
      <p class="muted-light">All vehicle repairs come with a lifetime guarantee on the quality of workmanship and materials. Our repairs restore your car to original manufacturers’ specifications, using only the best quality materials and technology to give you the best repair possible.</p>
      <p class="muted-light">Our technicians strive to fix your vehicle right the first time, and we gladly stand by our lifetime guarantee.</p>
    </div>
  </div>
</section>

<section class="band band-concrete">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">{rule()}What you get</p><h2>One workshop for the whole job</h2></div>
    <ul class="facts-list facts-list-dark">
      <li>{ic('truck')}<span><strong>24/7 towing</strong> with our own tilt-tray trucks</span></li>
      <li>{ic('spray')}<span><strong>Paint and panel</strong> on all makes and models</span></li>
      <li>{ic('doc')}<span><strong>Insurance help</strong> and no-fault recovery</span></li>
      <li>{ic('key')}<span><strong>Replacement cars</strong> for approved clients</span></li>
    </ul>
  </div>
</section>
''' + cta('Let us be your auto repairer of choice', 'Call the workshop or drop in to 340 Nicholson Street, Fitzroy.')
page('about.html', 'About Goumas | Family-Owned Accident Repair Centre Since 1960',
     'Goumas Accident Repair Centre has been setting the standard in smash repairs and panel beating in Fitzroy for over 50 years, with a lifetime guarantee on every repair.', about)

# ---------------- CONTACT ----------------
contact = pagehead('Contact', 'Get a free quote or book a repair',
    'Call, email or send the form and we’ll get back to you. For an accident tow, call any time.') + f'''
<section class="band band-white">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <a class="urgent" href="{TOW[1]}">{ic('truck')}<span><small>24/7 accident towing</small>{TOW[0]}</span></a>
      <ul class="info-list">
        <li>{ic('phone')}<div><h2 class="h4">Workshop</h2><p><a href="{SHOP[1]}">{SHOP[0]}</a><br>Fax 03 9417 7088</p></div></li>
        <li>{ic('mail')}<div><h2 class="h4">Email</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></li>
        <li>{ic('pin')}<div><h2 class="h4">Workshop address</h2><p>Goumas Accident Repair Centre<br>340 Nicholson Street, Fitzroy VIC 3065<br><a href="{MAPS}">Get directions</a></p></div></li>
      </ul>
      <table class="hours">
        <caption>Opening hours</caption>
        <tbody>
          <tr><th scope="row">Monday – Friday</th><td>8:00am – 5:00pm</td></tr>
          <tr><th scope="row">Saturday</th><td>8:00am – 12:00pm</td></tr>
          <tr><th scope="row">Sunday</th><td>Closed</td></tr>
          <tr class="hours-tow"><th scope="row">Accident towing</th><td>24 hours, 7 days</td></tr>
        </tbody>
      </table>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <h2>Send an enquiry</h2>
      <p class="form-note">Need a tow right now? Please call <a href="{TOW[1]}">{TOW[0]}</a> instead.</p>
      <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
      <div class="field-row">
        <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
      </div>
      <div class="field-row">
        <div class="field"><label for="f-need">What do you need?</label>
          <select id="f-need" name="need"><option>Repair quote</option><option>Insurance claim</option><option>No-fault recovery</option><option>Fleet repairs</option><option>Towing (not urgent)</option><option>Something else</option></select></div>
        <div class="field"><label for="f-car">Vehicle make and model</label><input id="f-car" name="vehicle" type="text"></div>
      </div>
      <div class="field"><label for="f-msg">How can we help?</label><textarea id="f-msg" name="message" rows="5"></textarea></div>
      <button class="btn btn-red btn-lg" type="submit">{ic('mail')}Send enquiry</button>
    </form>
  </div>
</section>
'''
page('contact.html', 'Contact Goumas Smash Repairs | 340 Nicholson St, Fitzroy',
     'Contact Goumas Smash Repairs at 340 Nicholson Street, Fitzroy VIC 3065. Workshop 03 9417 4459, 24/7 towing 03 9417 4448, mail@goumas.com.au. Free quotes.', contact)

thanks = pagehead('Thank you', 'Thanks, we’ve got your enquiry',
    f'We’ll be in touch soon. If it’s urgent, call the workshop on <a href="{SHOP[1]}">{SHOP[0]}</a>, or {TOW[0]} for a tow.') + '''
<section class="band band-white"><div class="wrap narrow"><a class="btn btn-dark" href="index.html">Back to the home page</a></div></section>
'''
page('thanks.html', 'Thank You | Goumas Smash Repairs', 'Thanks for contacting Goumas Smash Repairs in Fitzroy. We will be in touch soon.', thanks)

nf = pagehead('Page not found', 'Sorry, that page isn’t here',
    'It may have moved when the site was updated. Try one of these instead.') + f'''
<section class="band band-white"><div class="wrap narrow"><div class="btns"><a class="btn btn-dark" href="index.html">Home</a><a class="btn btn-outline" href="services.html">Repairs</a><a class="btn btn-outline" href="contact.html">Contact</a></div></div></section>
'''
page('404.html', 'Page Not Found | Goumas Smash Repairs', 'This page could not be found on the Goumas Smash Repairs website.', nf)

pages = ['', 'services.html', 'towing.html', 'claims.html', 'about.html', 'contact.html']
(SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{DOMAIN}{p}</loc></url>\n' for p in pages) + '</urlset>\n')
(SITE / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}sitemap.xml\n')
print('built')

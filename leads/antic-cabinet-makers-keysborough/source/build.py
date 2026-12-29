#!/usr/bin/env python3
"""Generate the Antic Cabinet Makers site pages (shared header/footer)."""
import json
from pathlib import Path

OUT = Path('/home/user/wattle-web-studio/leads/antic-cabinet-makers-keysborough/site')
DOM = 'https://www.antic.com.au/'
PHONE, TEL = '(03) 9798 8945', 'tel:+61397988945'
EMAIL = 'sash@antic.com.au'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Antic+Cabinet+Makers+3+Futura+Road+Keysborough+VIC+3173'

I = {
 'phone': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 'mail': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 'pin': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 'clock': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'arrow': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'check': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m8 12.5 2.8 2.8L16.5 9.5"/></svg>',
 'fax': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="9" rx="2"/><path d="M7 15h10v6H7z"/></svg>',
}

_dt = [0]
def dovetail(below, cls=''):
    """Dark tails hanging into the next section. `below` = CSS colour of the next section."""
    _dt[0] += 1
    n = _dt[0]
    return (f'<svg class="dovetail {cls}" style="background:{below}" aria-hidden="true" focusable="false">'
            f'<defs><pattern id="dt{n}" width="64" height="22" patternUnits="userSpaceOnUse">'
            f'<path d="M18 0h28l9 22H9z" fill="currentColor"/></pattern></defs>'
            f'<rect width="100%" height="22" fill="url(#dt{n})"/></svg>')

NAV = [('index.html', 'Home'), ('services.html', 'Kitchens &amp; joinery'), ('gallery.html', 'Gallery'),
       ('about.html', 'About'), ('contact.html', 'Contact')]


def head(fn, title, desc, extra=''):
    url = DOM if fn == 'index.html' else DOM + fn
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
<meta property="og:image" content="{DOM}images/og-image.jpg">
<meta name="theme-color" content="#15110e">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&amp;family=Public+Sans:wght@400;600&amp;display=swap">
<link rel="stylesheet" href="styles.css">{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="Antic Cabinet Makers, home"><img src="images/antic-logo.png" width="360" height="352" alt=""><span><span class="brand-name">Antic Cabinet Makers</span><span class="brand-sub">Keysborough &middot; since 1978</span></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{''.join(f'<li><a href="{h}"' + (' aria-current="page"' if h == fn else '') + f'>{t}</a></li>' for h, t in NAV)}</ul></nav>
    <a class="btn btn-brass head-call" href="{TEL}" aria-label="Call {PHONE}">{I['phone']}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
'''


def foot():
    return f'''</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand"><img src="images/antic-logo.png" width="360" height="352" alt="Antic Cabinet Makers logo" loading="lazy"><div><p class="foot-name">Antic Cabinet Makers Pty Ltd</p><p>Family-run custom kitchens and joinery, made in our Keysborough workshop since 1978.</p></div></div>
      <div><h2>Get in touch</h2><ul><li><a href="{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{MAPS}">3 Futura Road, Keysborough VIC 3173</a></li></ul></div>
      <div><h2>Pages</h2><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
    </div>
    <div class="foot-base"><span>&copy; 2026 Antic Cabinet Makers Pty Ltd</span><span>Custom kitchens, vanities and joinery &middot; Melbourne</span></div>
  </div>
</footer>
<div class="callbar"><a class="btn btn-brass" href="{TEL}">{I['phone']}<span>Call {PHONE}</span></a><a class="btn btn-ghost" href="contact.html">Enquire</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''


def img(name, alt, w, h, cls='', cap=None):
    c = f' class="{cls}"' if cls else ''
    fc = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="frame{(" " + cls) if cls else ""}"><img src="images/{name}.jpg" width="{w}" height="{h}" alt="{alt}">{fc}</figure>'


def page(fn, title, desc, body, extra=''):
    (OUT / fn).write_text(head(fn, title, desc, extra) + body + foot())


CTA = f'''
<section class="cta">
  <div class="wrap cta-in">
    <div>
      <p class="eyebrow">Planning a kitchen or new joinery?</p>
      <h2>Talk it through with Sash.</h2>
      <p>Sasha works closely with every client, from the first design to installation. Call the workshop, send an enquiry, or email {EMAIL.split('@')[0].capitalize()} directly.</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-brass btn-lg" href="{TEL}">{I['phone']}<span>Call {PHONE}</span></a>
      <a class="btn btn-ghost btn-lg" href="contact.html">Send an enquiry</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
  </div>
</section>
'''

# ---------------- index ----------------
ld = {
 "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
 "name": "Antic Cabinet Makers Pty Ltd", "alternateName": "Antic Cabinet Makers",
 "description": "Family-run cabinet makers founded in 1978: fully custom kitchens, bathroom, laundry and dressing-room joinery, from design to installation, made in a CNC-equipped workshop in Keysborough, Melbourne.",
 "url": DOM, "logo": DOM + "images/antic-logo.png", "image": DOM + "images/og-image.jpg",
 "telephone": "+61397988945", "faxNumber": "+61397988051", "email": EMAIL,
 "foundingDate": "1978", "founder": {"@type": "Person", "name": "Bob Antic"},
 "address": {"@type": "PostalAddress", "streetAddress": "3 Futura Road", "addressLocality": "Keysborough",
             "addressRegion": "VIC", "postalCode": "3173", "addressCountry": "AU"},
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
     "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "17:00"}],
 "areaServed": "Melbourne"}
LD = f'\n<script type="application/ld+json">{json.dumps(ld)}</script>'

home = f'''<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-txt">
      <p class="eyebrow">Family-run cabinet makers &middot; Keysborough</p>
      <h1>Custom kitchens and joinery, made to fit <em>your</em> home.</h1>
      <p class="lede">Fully custom built in our own CNC-equipped workshop, so we&rsquo;re never restricted by standard sizes or materials. From design to installation, since 1978.</p>
      <div class="hero-btns"><a class="btn btn-brass btn-lg" href="{TEL}">{I['phone']}<span>Call {PHONE}</span></a><a class="btn btn-ghost btn-lg" href="contact.html">Send an enquiry</a></div>
      <ul class="hero-facts"><li>{I['clock']}<span>Mon&ndash;Fri, 8am&ndash;5pm</span></li><li>{I['pin']}<span>3 Futura Rd, Keysborough</span></li></ul>
    </div>
    <figure class="hero-pic"><img src="images/timber-kitchen-pendant-lights.jpg" width="1000" height="427" alt="Timber veneer kitchen with a long island bench, floating shelves and black pendant lights"><div class="stamp" aria-hidden="true"><small>Since</small><b>1978</b></div></figure>
  </div>
</section>
{dovetail('var(--paper)')}

<section class="section intro">
  <div class="wrap split split-60">
    <div>
      <p class="eyebrow">A family business</p>
      <h2>Family run since 1978, and still at the bench.</h2>
      <p>Antic Cabinet Makers was founded by Bob Antic, who started the business from home four years after arriving in Australia, and still works in it today. His son Sasha began his apprenticeship in 1988, making him a fourth-generation cabinet maker in the Antic family.</p>
      <p>Sasha now runs the business with a team of ten, and works closely with every client to achieve great design and the best use of space, whether it&rsquo;s the kitchen, bathroom, laundry, dressing room or any other room in your home.</p>
      <p><a class="more" href="about.html">Our story {I['arrow']}</a></p>
    </div>
    <div>
      <p class="big-quote">&ldquo;Our numerous referrals from past customers are a testimony to our commitment to deliver on product and service.&rdquo;</p>
      <p class="signature">&mdash; The Antic family</p>
    </div>
  </div>
</section>

<section class="section cream">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">What we make</p><h2>Every piece custom built, every room in the house.</h2><p>Classic or modern, a whole kitchen or a single vanity: we design it with you, make it in our workshop and install it.</p></div>
    <div class="cards">
      <a class="card" href="services.html#kitchens"><img src="images/cream-kitchen-marble-island.jpg" width="1000" height="427" alt="Classic cream kitchen with a marble-topped island, panelled cabinets and pendant lights"><div class="card-body"><h3>Classic kitchens</h3><p>Panelled doors, mouldings and decorative detail, finished the way you want.</p><span class="more">Kitchens {I['arrow']}</span></div></a>
      <a class="card" href="services.html#kitchens"><img src="images/blue-grey-galley-kitchen.jpg" width="1000" height="427" alt="Modern galley kitchen with blue-grey cabinetry, a long island and black glass cooktop"><div class="card-body"><h3>Modern kitchens</h3><p>Clean lines, handleless doors and timber, gloss or stone finishes.</p><span class="more">Kitchens {I['arrow']}</span></div></a>
      <a class="card" href="services.html#bathrooms"><img src="images/curved-vanity-double-basins.jpg" width="640" height="480" alt="Curved bathroom vanity with a dark stone top and two glass vessel basins"><div class="card-body"><h3>Bathrooms &amp; vanities</h3><p>Vanities and storage designed for the space you have.</p><span class="more">Bathrooms {I['arrow']}</span></div></a>
      <a class="card" href="services.html#joinery"><img src="images/wine-cabinet-wall.jpg" width="480" height="640" alt="Floor-to-ceiling timber wine cabinet with lattice bottle racks"><div class="card-body"><h3>Other joinery</h3><p>Laundries, dressing rooms, wine cabinets, entertainment units and more.</p><span class="more">Joinery {I['arrow']}</span></div></a>
    </div>
  </div>
</section>

{dovetail('var(--cream)', 'flip to-char')}
<section class="section dark">
  <div class="wrap split">
    <div class="duo">
      {img('white-gloss-appliance-tower', 'White gloss kitchen with a built-in coffee machine, ovens and a frosted glass pantry door', 480, 640, 'tall')}
      {img('wine-cabinet-detail', 'Detail of a timber wine cabinet with lattice racks and panelled doors', 480, 640, 'tall')}
    </div>
    <div>
      <p class="eyebrow">Our workshop</p>
      <h2>CNC equipped, and not limited to standard sizes.</h2>
      <p>Since 1978 our workshop has grown and is now CNC equipped, controlled by one of the most powerful manufacturing programs available to the cabinet making industry, so we can make anything you bring to us.</p>
      <ul class="ticks">
        <li>{I['check']}<span>Fully custom built joinery, for the ultimate design and the most storage and usability.</span></li>
        <li>{I['check']}<span>Any finish, material or accessory you want, from our extensive range of suppliers.</span></li>
        <li>{I['check']}<span>Help every step of the way, on time and on budget.</span></li>
      </ul>
      <ul class="brands" aria-label="Suppliers we work with"><li>Laminex</li><li>Polytec</li><li>Hafele</li><li>Tesrol Doors</li><li>Grass</li></ul>
    </div>
  </div>
</section>
{dovetail('var(--paper)', 'to-char')}

<section class="section">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">How it works</p><h2>From the first sketch to the final fit.</h2></div>
    <ol class="steps">
      <li><h3>Design</h3><p>We work closely with you to achieve great design and the best use of space for the way you live.</p></li>
      <li><h3>Make</h3><p>Your joinery is custom built in our Keysborough workshop, with the finishes and hardware you choose.</p></li>
      <li><h3>Install</h3><p>We install it and see the job through, helping you reach your goals on time and on budget.</p></li>
    </ol>
  </div>
</section>

<section class="section cream tight">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Recent work</p><h2>A few kitchens from the workshop.</h2></div>
    <div class="mosaic">
      <img class="m1" src="images/hamptons-kitchen-herringbone-floor.jpg" width="640" height="427" alt="White Hamptons-style kitchen with a long island, glass-fronted cabinets and herringbone timber floor">
      <img src="images/timber-island-kitchen.jpg" width="640" height="427" alt="Timber kitchen with an island bench and floating shelves">
      <img src="images/cream-kitchen-marble-cooktop.jpg" width="640" height="426" alt="Cream kitchen with marble splashback, cooktop and panelled drawers">
      <img src="images/white-kitchen-blue-lit-island.jpg" width="1000" height="427" alt="White kitchen island with blue LED strip lighting under the benchtop">
      <img src="images/granite-island-panelled-base.jpg" width="640" height="480" alt="Granite-topped island with a panelled white base on a timber floor">
    </div>
    <p style="margin-top:var(--s4)"><a class="btn btn-line" href="gallery.html">See the full gallery {I['arrow']}</a></p>
  </div>
</section>
{CTA}'''
# wrap mosaic imgs in a div for m1 class handling
home = home.replace('<img class="m1" ', '<div class="m1"><img ', 1).replace('alt="White Hamptons-style kitchen with a long island, glass-fronted cabinets and herringbone timber floor">', 'alt="White Hamptons-style kitchen with a long island, glass-fronted cabinets and herringbone timber floor"></div>', 1)
page('index.html', 'Antic Cabinet Makers | Custom Kitchens &amp; Joinery, Keysborough, Melbourne',
     'Family-run cabinet makers since 1978. Fully custom kitchens, vanities, laundries and joinery, designed, made and installed from our Keysborough workshop. Call (03) 9798 8945.',
     home, LD)

# ---------------- services ----------------
svc = f'''<section class="page-head">
  <div class="wrap"><p class="eyebrow">Kitchens &amp; joinery</p><h1>Custom kitchens, vanities and joinery.</h1><p>All our joinery is fully custom built, so we&rsquo;re not restricted by standard sizes or materials. That means the best design, and the most storage and usability from your space.</p></div>
</section>
{dovetail('var(--paper)')}
<section class="section">
  <div class="wrap">
    <div class="svc" id="kitchens">
      <div class="svc-pics">
        {img('cream-kitchen-pendants', 'Classic cream kitchen with a marble island, panelled cabinets and three pendant lights', 640, 426)}
        {img('panelled-drawers-marble-benchtop', 'Panelled kitchen drawers with cup handles beneath a marble benchtop', 640, 426)}
        {img('white-galley-kitchen', 'White galley kitchen with long benches and tall cabinets', 480, 640)}
      </div>
      <div>
        <p class="eyebrow">Kitchens</p>
        <h2>Classic and modern kitchens.</h2>
        <p>Whether you love panelled doors, mouldings and marble, or clean handleless lines in gloss and timber, your kitchen is designed around your space and the way you cook.</p>
        <ul class="ticks">
          <li>{I['check']}<span>Islands, butler&rsquo;s pantries, appliance towers and open shelving</span></li>
          <li>{I['check']}<span>Any finish, material or accessory you desire</span></li>
          <li>{I['check']}<span>Designed with you, made in our workshop, installed by us</span></li>
        </ul>
        <p><a class="more" href="gallery.html#classic">Classic kitchens in the gallery {I['arrow']}</a><br><a class="more" href="gallery.html#modern">Modern kitchens in the gallery {I['arrow']}</a></p>
      </div>
    </div>
    <div class="svc rev" id="bathrooms">
      <div class="svc-pics">
        {img('double-basin-vanity-teal-shelves', 'Vanity with two round vessel basins, a white top and teal open shelving', 1000, 427)}
        {img('curved-vanity-glass-basins', 'Curved vanity with glass vessel basins and mirrored cabinets', 480, 640)}
        {img('white-vanity-square-basin', 'White floating vanity with a square basin and tall vase of flowers', 1000, 427)}
      </div>
      <div>
        <p class="eyebrow">Bathrooms</p>
        <h2>Bathrooms and vanities.</h2>
        <p>Vanities, shaving cabinets and storage made to the exact size of your bathroom or ensuite, so nothing is wasted and everything has a place.</p>
        <p><a class="more" href="gallery.html#bathrooms">Bathrooms in the gallery {I['arrow']}</a></p>
      </div>
    </div>
    <div class="svc" id="joinery">
      <div class="svc-pics">
        {img('fireplace-shelving-stone-tops', 'Built-in timber shelving and low cabinets with stone tops beside a fireplace', 640, 480)}
        {img('wine-cabinet-wall', 'Floor-to-ceiling timber wine cabinet with lattice racks', 480, 640)}
        {img('tv-unit-black-shelving', 'Entertainment unit with black shelving, a timber panel and stone-topped low cabinet', 480, 640)}
      </div>
      <div>
        <p class="eyebrow">Other joinery</p>
        <h2>Laundries, dressing rooms and more.</h2>
        <p>The same care goes into every room: laundries, dressing rooms, wine cabinets, entertainment units and built-in shelving. If you can describe it, our CNC-equipped workshop can make it.</p>
        <p><a class="more" href="gallery.html#joinery">Other joinery in the gallery {I['arrow']}</a></p>
      </div>
    </div>
  </div>
</section>

{dovetail('var(--paper)', 'flip to-char')}
<section class="section dark">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">How we work</p><h2>We&rsquo;ll help you every step of the way.</h2><p>From design to installation, we&rsquo;ll help you achieve your goals on time and on budget.</p></div>
    <ol class="steps">
      <li><h3>Design</h3><p>Sasha works closely with you on the design and the best use of space.</p></li>
      <li><h3>Make</h3><p>Custom built in our CNC-equipped workshop in Keysborough.</p></li>
      <li><h3>Install</h3><p>Fitted in your home and finished properly.</p></li>
    </ol>
  </div>
</section>
{dovetail('var(--cream)', 'to-char')}
<section class="section cream tight">
  <div class="wrap split">
    <div><p class="eyebrow">Suppliers</p><h2>Any finish, material or accessory.</h2><p>We have an extensive range of suppliers, including:</p></div>
    <ul class="brands" aria-label="Suppliers"><li>Laminex</li><li>Polytec</li><li>Hafele</li><li>Tesrol Doors</li><li>Grass</li></ul>
  </div>
</section>
{CTA}'''
page('services.html', 'Custom Kitchens, Vanities &amp; Joinery | Antic Cabinet Makers, Keysborough',
     'Classic and modern kitchens, bathroom vanities, laundries, dressing rooms, wine cabinets and entertainment units, fully custom built in our Keysborough workshop.', svc)

# ---------------- about ----------------
about = f'''<section class="page-head">
  <div class="wrap"><p class="eyebrow">About us</p><h1>A family of cabinet makers.</h1><p>Antic Cabinet Makers is a family-run business based in Melbourne, founded in 1978 by Bob Antic, who to this day still works in the business.</p></div>
</section>
{dovetail('var(--paper)')}
<section class="section">
  <div class="wrap split top">
    <div>
      <p class="eyebrow">Our story</p>
      <h2>From a home workshop to a team of ten.</h2>
      <ol class="timeline">
        <li><span class="yr">1974</span><div><h3>A new start</h3><p>Bob Antic migrates to Australia.</p></div></li>
        <li><span class="yr">1978</span><div><h3>Antic Cabinet Makers begins</h3><p>Just four years later, Bob starts his own cabinet making business from home.</p></div></li>
        <li><span class="yr" aria-hidden="true">&rarr;</span><div><h3>The first factory</h3><p>The business slowly grows until it can no longer run from home, and Bob buys his first factory.</p></div></li>
        <li><span class="yr">1988</span><div><h3>The next generation</h3><p>Bob&rsquo;s son Sasha begins his apprenticeship, making him a fourth-generation cabinet maker in the Antic family.</p></div></li>
        <li><span class="yr">Today</span><div><h3>Sasha at the helm</h3><p>After many years in the trade, Sasha has taken the reins and runs the business with a team of ten, with Bob still in the workshop.</p></div></li>
      </ol>
    </div>
    <div>
      {img('classic-island-bar-stools', 'Classic white kitchen with a stone-topped island, bar stools and glass-fronted cabinets', 640, 427)}
      <div style="margin-top:var(--s4)">
        <p class="big-quote">Sasha truly enjoys what he does and takes great pride in his work.</p>
        <p>He works closely with all clients to achieve great design and the best use of space, whether it&rsquo;s the kitchen, bathroom, laundry, dressing room or any other room in your home.</p>
      </div>
    </div>
  </div>
</section>
{dovetail('var(--paper)', 'flip to-char')}
<section class="section dark">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Our reputation</p>
      <h2>Built on referrals.</h2>
      <p>We have worked hard to get where we are today, and have an impeccable reputation within the industry and, most importantly, with our customers.</p>
      <p>Our numerous referrals from past customers are a testimony to our commitment to deliver on product and service.</p>
      <p><a class="btn btn-brass" href="gallery.html">See our work {I['arrow']}</a></p>
    </div>
    {img('timber-kitchen-floating-shelves', 'Open-plan timber kitchen with floating shelves, an island and large pendant lights', 640, 427, 'wide')}
  </div>
</section>
{CTA}'''
page('about.html', 'About Us | Antic Cabinet Makers, Family Run Since 1978',
     'Founded by Bob Antic in 1978 and now run by his son Sasha with a team of ten: the story of Antic Cabinet Makers, family-run cabinet makers in Keysborough, Melbourne.', about)

# ---------------- gallery ----------------
G = [
 ('classic', 'Classic kitchens', [
   ('cream-kitchen-marble-island', 'Cream kitchen with a marble-topped island and pendant lights', 1000, 427),
   ('hamptons-kitchen-herringbone-floor', 'Hamptons-style kitchen with herringbone timber floor', 640, 427),
   ('cream-kitchen-double-sink', 'Cream kitchen with a double sink, glass cabinets and freestanding cooker', 640, 427),
   ('cutlery-drawer-stone-benchtop', 'Cutlery drawer with timber inserts under a stone benchtop', 640, 427),
   ('classic-island-bar-stools', 'Classic island with bar stools and open shelving', 640, 427),
   ('cream-kitchen-timber-island-top', 'Cream kitchen with a timber-topped island and lit glass cabinets', 640, 427),
   ('cream-kitchen-open-plan', 'Open-plan cream kitchen with a panelled island', 640, 426),
   ('white-kitchen-gas-cooktop', 'White kitchen with a large freestanding cooker and island sink', 1000, 427),
   ('classic-kitchen-marble-splashback', 'Classic kitchen with a full marble splashback', 640, 426),
   ('cream-kitchen-marble-cooktop', 'Cream kitchen with marble splashback and cooktop', 640, 426),
   ('panelled-drawers-marble-benchtop', 'Panelled drawers with cup handles under marble', 640, 426),
   ('cream-kitchen-pendants', 'Cream kitchen with a marble island and pendant lights', 640, 426),
   ('white-kitchen-granite-benches', 'White kitchen with granite benches and a steel fridge', 640, 480),
   ('granite-island-panelled-base', 'Granite-topped island with a panelled base', 640, 480),
   ('granite-island-kitchen-portrait', 'Granite island in a white kitchen', 480, 640),
   ('granite-island-drawers-microwave', 'Island with deep drawers and a built-in microwave', 640, 480)]),
 ('modern', 'Modern kitchens', [
   ('timber-kitchen-pendant-lights', 'Timber kitchen with black pendant lights', 1000, 427),
   ('blue-grey-galley-kitchen', 'Blue-grey galley kitchen with a long island', 1000, 427),
   ('white-island-grey-timber-legs', 'White island with built-in oven and grey timber legs', 1000, 427),
   ('island-bench-timber-stools', 'White island bench with timber stools', 1000, 427),
   ('white-kitchen-open-shelves', 'White kitchen with open shelves and window splashback', 1000, 427),
   ('white-kitchen-blue-lit-island', 'White island with blue LED lighting', 1000, 427),
   ('timber-kitchen-floating-shelves', 'Timber kitchen with floating shelves', 640, 427),
   ('timber-pantry-wall', 'Floor-to-ceiling timber pantry wall with built-in ovens', 640, 427),
   ('timber-island-kitchen', 'Timber island kitchen with stone benchtops', 640, 427),
   ('white-gloss-appliance-tower', 'White gloss appliance tower with a frosted glass door', 480, 640),
   ('white-galley-kitchen', 'White galley kitchen', 480, 640),
   ('white-kitchen-steel-fridge', 'White kitchen with a built-in steel fridge', 480, 640),
   ('white-island-breakfast-bench', 'White island with a breakfast bench', 480, 640),
   ('walk-in-pantry-shelving', 'Walk-in pantry with shelving', 480, 640),
   ('white-gloss-kitchen-rangehood', 'White gloss kitchen with glass rangehood', 640, 480)]),
 ('bathrooms', 'Bathrooms &amp; vanities', [
   ('curved-vanity-double-basins', 'Curved vanity with two glass vessel basins', 640, 480),
   ('curved-vanity-glass-basins', 'Curved vanity with mirrored cabinets', 480, 640),
   ('ensuite-vanity-freestanding-bath', 'Ensuite vanity beside a freestanding bath', 640, 427),
   ('double-basin-vanity-teal-shelves', 'Double-basin vanity with teal shelving', 1000, 427),
   ('white-vanity-square-basin', 'White floating vanity with a square basin', 1000, 427)]),
 ('joinery', 'Other joinery', [
   ('entertainment-unit-timber-panel', 'Entertainment unit with a timber panel and low cabinets', 640, 480),
   ('fireplace-shelving-stone-tops', 'Fireplace shelving with stone-topped cabinets', 640, 480),
   ('stone-top-low-cabinets', 'Low cabinets with stone tops and floating shelves', 480, 640),
   ('tv-unit-black-shelving', 'TV unit with black shelving', 480, 640),
   ('wine-cabinet-wall', 'Floor-to-ceiling wine cabinet', 480, 640),
   ('wine-cabinet-detail', 'Wine cabinet detail with lattice racks', 480, 640)]),
]
secs = ''
for gid, gt, items in G:
    figs = ''.join(f'<figure><img src="images/{n}.jpg" width="{w}" height="{h}" alt="{a}"><figcaption>{a}</figcaption></figure>' for n, a, w, h in items)
    secs += f'<section class="g-sec" id="{gid}" aria-labelledby="h-{gid}"><h2 id="h-{gid}">{gt} <span>{len(items)} photos</span></h2><div class="masonry">{figs}</div></section>\n'
gal = f'''<section class="page-head">
  <div class="wrap"><p class="eyebrow">Gallery</p><h1>Kitchens and joinery from our workshop.</h1><p>A selection of classic and modern kitchens, vanities and other joinery we have designed, made and installed.</p></div>
</section>
{dovetail('var(--paper)')}
<section class="section">
  <div class="wrap">
    <ul class="g-nav" aria-label="Gallery sections">{''.join(f'<li><a href="#{g}">{t}</a></li>' for g, t, _ in G)}</ul>
    {secs}
  </div>
</section>
{CTA}'''
page('gallery.html', 'Gallery: Kitchens, Vanities &amp; Joinery | Antic Cabinet Makers',
     'Photos of classic and modern kitchens, bathroom vanities, wine cabinets and entertainment units custom built by Antic Cabinet Makers in Keysborough, Melbourne.', gal)

# ---------------- contact ----------------
contact = f'''<section class="page-head">
  <div class="wrap"><p class="eyebrow">Contact</p><h1>Let&rsquo;s talk about your project.</h1><p>Call the workshop, email Sash, or send an enquiry below and we&rsquo;ll get back to you as soon as possible.</p></div>
</section>
{dovetail('var(--paper)')}
<section class="section">
  <div class="wrap contact-grid">
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <h2>Online enquiry</h2>
      <div class="two">
        <div class="field"><label for="f-name">Name <span class="req" aria-hidden="true">*</span></label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field"><label for="f-phone">Phone <span class="req" aria-hidden="true">*</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
      </div>
      <div class="field"><label for="f-email">Email <span class="req" aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-type">What are you planning?</label><select id="f-type" name="project"><option>Kitchen</option><option>Bathroom or vanity</option><option>Laundry</option><option>Dressing room or wardrobe</option><option>Other joinery</option></select></div>
      <div class="field"><label for="f-msg">Your enquiry <span class="req" aria-hidden="true">*</span></label><textarea id="f-msg" name="message" required></textarea></div>
      <p class="form-note"><span class="req" aria-hidden="true">*</span> Required fields</p>
      <button class="btn btn-ox btn-lg" type="submit">Send enquiry</button>
    </form>
    <aside class="details" aria-labelledby="h-details">
      <h2 id="h-details">Antic Cabinet Makers</h2>
      <ul class="dlist">
        <li>{I['phone']}<span><b>Phone</b><a href="{TEL}">{PHONE}</a></span></li>
        <li>{I['mail']}<span><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
        <li>{I['fax']}<span><b>Fax</b>(03) 9798 8051</span></li>
        <li>{I['pin']}<span><b>Workshop</b>3 Futura Road<br>Keysborough VIC 3173<br><a href="{MAPS}">Get directions</a></span></li>
      </ul>
      <h3>Opening hours</h3>
      <table class="hours"><caption class="sr-only" style="position:absolute;left:-9999px">Opening hours</caption><tbody>
        <tr><th scope="row">Monday &ndash; Friday</th><td>8:00am &ndash; 5:00pm</td></tr>
        <tr><th scope="row">Saturday &amp; Sunday</th><td>Closed</td></tr>
      </tbody></table>
      <p style="margin-top:var(--s3)"><a class="btn btn-brass" href="{TEL}">{I['phone']}<span>Call {PHONE}</span></a></p>
    </aside>
  </div>
</section>
'''
page('contact.html', 'Contact Antic Cabinet Makers | 3 Futura Road, Keysborough',
     'Contact Antic Cabinet Makers on (03) 9798 8945 or sash@antic.com.au, or send an online enquiry. Workshop at 3 Futura Road, Keysborough VIC 3173.', contact)

# ---------------- thanks / 404 ----------------
page('thanks.html', 'Thank You | Antic Cabinet Makers',
     'Thanks for your enquiry to Antic Cabinet Makers. We will get back to you as soon as possible.',
     f'''<section class="section notfound center"><div class="wrap narrow"><p class="eyebrow" style="justify-content:center">Enquiry sent</p><h1>Thank you, we&rsquo;ll be in touch.</h1><p>We&rsquo;ve received your enquiry and will get back to you as soon as possible. If it&rsquo;s urgent, call us on <a href="{TEL}">{PHONE}</a>.</p><div class="hero-btns"><a class="btn btn-ox" href="index.html">Back to home</a><a class="btn btn-line" href="gallery.html">Browse the gallery</a></div></div></section>
''')
page('404.html', 'Page Not Found | Antic Cabinet Makers',
     'Sorry, that page could not be found. Visit the Antic Cabinet Makers home page or call (03) 9798 8945.',
     f'''<section class="section notfound center"><div class="wrap narrow"><p class="eyebrow" style="justify-content:center">Error 404</p><h1>Sorry, we couldn&rsquo;t find that page.</h1><p>It may have moved when our website was rebuilt. Try one of these instead, or call us on <a href="{TEL}">{PHONE}</a>.</p><div class="hero-btns"><a class="btn btn-ox" href="index.html">Home</a><a class="btn btn-line" href="services.html">Kitchens &amp; joinery</a><a class="btn btn-line" href="contact.html">Contact</a></div></div></section>
''')

(OUT / 'script.js').write_text("(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');if(!b||!n)return;b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});})();\n")
(OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n')
urls = ['', 'services.html', 'gallery.html', 'about.html', 'contact.html']
(OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{DOM}{u}</loc><lastmod>2026-12-29</lastmod></url>\n' for u in urls) + '</urlset>\n')
print('ok')

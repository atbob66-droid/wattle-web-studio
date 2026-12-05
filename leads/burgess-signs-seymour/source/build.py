#!/usr/bin/env python3
"""Generates leads/burgess-signs-seymour/site/*.html (Juno's build helper; not deployed)."""
import json, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
DOMAIN = 'https://www.burgess-signs.com.au'
PHONE = '(03) 5792 1758'
TEL = 'tel:+61357921758'
EMAIL = 'burgess.signs@bigpond.com'
YEAR = 2026

ICONS = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'brush': '<path d="M14.5 4.5l5 5L10 19l-5 1 1-5z"/><path d="M13 6l5 5"/>',
 'sign': '<rect x="3" y="4" width="18" height="10" rx="1"/><path d="M8 14v6M16 14v6"/>',
 'shop': '<path d="M3 9l2-5h14l2 5"/><path d="M4 9v11h16V9"/><path d="M3 9h18"/><path d="M9 20v-6h6v6"/>',
 'truck': '<path d="M2 6h11v10H2z"/><path d="M13 9h4l3 3v4h-7"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/>',
 'print': '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="1"/><path d="M6 14h12v7H6z"/>',
 'warning': '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.01"/>',
 'award': '<circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/>',
 'pen': '<path d="M3 21l3-1 12-12-2-2L4 18z"/><path d="M14 6l2-2 4 4-2 2"/>',
 'wheel': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2"/><path d="M12 3v7M12 14v7M3 12h7M14 12h7M5.6 5.6l5 5M13.4 13.4l5 5M18.4 5.6l-5 5M10.6 13.4l-5 5"/>',
 'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/>',
 'check': '<path d="M5 12l5 5L20 7"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
def icon(name, wrap=True):
    s = f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'
    return f'<span class="icon">{s}</span>' if wrap else s

IMGS = json.load(open('/tmp/claude-0/imgs.json')) if os.path.exists('/tmp/claude-0/imgs.json') else json.load(open(os.path.join(HERE, 'imgs.json')))
ALT = {}
SIZE = {}
for cat, items in IMGS.items():
    for f, a, sz in items:
        ALT[f] = a; SIZE[f] = sz
def img(f, cls='', lazy=True, alt=None):
    w, h = SIZE[f]
    a = html.escape(alt if alt is not None else ALT[f])
    c = f' class="{cls}"' if cls else ''
    l = ' loading="lazy"' if lazy else ''
    return f'<img src="images/{f}" alt="{a}" width="{w}" height="{h}"{c}{l}>'

NAV = [('index.html', 'Home'), ('services.html', 'Signs &amp; services'), ('restoration.html', 'Restoration'),
       ('gallery.html', 'Our work'), ('about.html', 'About'), ('contact.html', 'Contact')]

def brand(cls='brand', link=True):
    inner = ('<span class="diamond" aria-hidden="true"><b>B</b></span>'
             '<span class="brand-text"><span class="brand-script">Burgess</span><span class="brand-block">SIGNS</span></span>')
    if link:
        return f'<a class="{cls}" href="index.html" aria-label="Burgess Signs, home">{inner}</a>'
    return f'<div class="{cls}">{inner}</div>'

def page(fname, title, desc, body, og_img='carriage-stagecoach.jpg', extra_head=''):
    url = DOMAIN + '/' + ('' if fname == 'index.html' else fname)
    nav = ''.join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == fname else ""}{" class=\"nav-cta\"" if h == "contact.html" else ""}>{t}</a></li>'
        for h, t in NAV)
    t = html.escape(title, quote=True); d = html.escape(desc, quote=True)
    return f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/images/{og_img}">
<meta name="theme-color" content="#c8001e">
<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800;900&family=Source+Sans+3:wght@400;600;700&family=Yellowtail&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span>Open Monday to Friday</span><a href="{TEL}">{icon('phone', False).replace('<svg', '<svg width="14" height="14" style="vertical-align:-2px;fill:none;stroke:currentColor;stroke-width:2"')} {PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
<header class="site-header">
  <div class="wrap head-row">
    {brand()}
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span>Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul>{nav}</ul>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        {brand('brand', link=False)}
        <p style="margin-top:1rem">Traditional signcraft as well as modern, computerised and digital imaging. Established 1973.</p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="{TEL}">Ph/Fax {PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>82 Emily Street, Seymour VIC 3660</li>
          <li>PO Box 178, Seymour VIC 3661</li>
          <li>Open Monday to Friday</li>
        </ul>
      </div>
      <div>
        <h2>Pages</h2>
        <ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
      </div>
    </div>
    <div class="foot-legal">
      <span>&copy; {YEAR} Burgess Signs Pty. Ltd. &middot; ACN 005 834 006 &middot; ABN 85 057 160 373</span>
      <span>Seymour, Victoria</span>
    </div>
  </div>
</footer>
<script src="script.js"></script>
</body>
</html>
'''

def write(fname, s):
    open(os.path.join(SITE, fname), 'w').write(s)

def cta(heading='Got a sign in mind?', text='Our trained staff are happy to talk through your ideas or put together a quote. Give us a call, send an email, or drop in to the workshop on Emily Street.'):
    return f'''<section class="section"><div class="wrap"><div class="cta">
  <div><h2>{heading}</h2><p>{text}</p></div>
  <div class="btn-row"><a class="btn btn-dark" href="{TEL}">{icon('phone', False)} {PHONE}</a><a class="btn btn-primary" href="contact.html">Request a quote {icon('arrow', False)}</a></div>
</div></div></section>'''

# ---------------- index ----------------
WHAT = [
 ('shop', 'Shopfronts &amp; buildings', 'Fascias, shopfronts, windows, awnings, post &amp; panel and 3D lettering.', 'building-funeral-home.jpg', 'gallery.html#buildings'),
 ('truck', 'Vehicles, trailers &amp; floats', 'Fleet signage for cars, utes, trucks, buses, trailers and horse floats, plus pinstriping.', 'truck-prime-mover-stripes.jpg', 'gallery.html#vehicles'),
 ('sign', 'A-boards &amp; menu boards', 'Footpath A-boards, shaped signs, menu and chalk boards for shops and cafés.', 'a-board-bakery-now-open.jpg', 'gallery.html#aboards'),
 ('print', 'Banners &amp; digital printing', 'Banners, posters, logos, decals and signs printed for inside and outside.', 'banner-carols-by-candlelight.jpg', 'gallery.html#buildings'),
 ('award', 'Honour boards &amp; plaques', 'Honour boards in gold leaf and vinyl, bronze and engraved plaques.', 'honour-board-tennis-club.jpg', 'gallery.html#honour'),
 ('shield', 'Military signage', 'A long history of signage for the military, from barracks entrances to unit crests.', 'military-bridges-barracks.jpg', 'gallery.html#military'),
]
what_cards = ''.join(f'''<a class="photo-card" href="{link}">{img(f)}<div><h3>{t}</h3><p>{d}</p><span class="more">See examples &rarr;</span></div></a>''' for ic, t, d, f, link in WHAT)

index_body = f'''
<section class="hero">
  <div class="wrap">
    <div>
      <span class="since">Seymour &middot; Since 1973</span>
      <h1><span class="script">Burgess Signs</span>Traditional signcraft &amp; modern digital printing</h1>
      <p class="lead">We are fully qualified signwriters who combine traditional brush skills with modern digital printing to create signs that suit your special requirements, and reflect the image you wish to present.</p>
      <div class="btn-row"><a class="btn btn-primary" href="contact.html">Request a quote {icon('arrow', False)}</a><a class="btn btn-ghost" href="{TEL}">{icon('phone', False)} Call {PHONE}</a></div>
    </div>
    <div class="hero-photos">
      <figure class="big">{img('carriage-stagecoach.jpg', lazy=False)}</figure>
      <figure>{img('honour-board-fire-brigade.jpg', lazy=False)}</figure>
      <figure>{img('truck-prime-mover-stripes.jpg', lazy=False)}</figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap two-col wide-left">
    <div>
      <p class="eyebrow">Welcome</p>
      <h2>Signs made with pride, at the best possible value</h2>
      <p>Burgess Signs was established in 1973. We take great pride in our work, and our continual aim is to help you design and manufacture signs that reflect the image you wish to present, using high-quality materials, at the best possible value for money.</p>
      <p>From a single A-board to a fleet of trucks, a shopfront or a gold-leaf honour board, our trained staff would be happy to discuss your ideas or put together a quote. Graphic design is part of our skill base too.</p>
      <p class="note"><strong>Compliance:</strong> we comply with all Government regulations. Certificates of compliance and accreditation can be provided on request.</p>
    </div>
    <figure class="framed">{img('banner-hand-painted.jpg')}<figcaption>A large banner being hand-painted in our Seymour workshop.</figcaption></figure>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">What we make</p>
      <h2>A wide variety of signage</h2>
      <p class="lead">Here are some of the main kinds of work we do. See <a href="services.html">signs &amp; services</a> for the full list.</p>
    </div>
    <div class="cards">{what_cards}</div>
  </div>
</section>

<section class="section section-dark">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow" style="color:var(--gold)">Our specialties</p>
      <h2>Work that needs a signwriter&rsquo;s hand</h2>
    </div>
    <div class="special">
      <a class="photo-card" href="restoration.html">{img('carriage-buggy.jpg')}<div><h3>Carriages &amp; jinkers</h3><p>Refurbishment of carriages, jinkers and buggies is a particular specialty of ours.</p><span class="more">Restoration work &rarr;</span></div></a>
      <a class="photo-card" href="restoration.html#honour-boards">{img('honour-board-26-transport-squadron.jpg')}<div><h3>Honour boards &amp; antique signs</h3><p>New honour boards in gold leaf and vinyl, and refurbishment of antique signs and honour boards.</p><span class="more">Honour boards &rarr;</span></div></a>
      <a class="photo-card" href="services.html#military">{img('military-morobe-road.jpg')}<div><h3>Military signage</h3><p>We have a long history with the military&rsquo;s signage needs.</p><span class="more">Military signage &rarr;</span></div></a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Recent and past work</p>
      <h2>From the gallery</h2>
    </div>
    <div class="strip">
      {img('window-solicitor.jpg')}{img('horse-float-burgundy.jpg')}{img('menu-board-bakery.jpg')}{img('building-3d-lettering.jpg')}
    </div>
    <div class="btn-row"><a class="btn btn-dark" href="gallery.html">See more of our work {icon('arrow', False)}</a></div>
  </div>
</section>
{cta()}
'''

ld = {
 "@context": "https://schema.org", "@type": "LocalBusiness",
 "name": "Burgess Signs", "legalName": "Burgess Signs Pty. Ltd.",
 "description": "Fully qualified signwriters in Seymour, Victoria offering traditional brush signwriting and modern digital printing.",
 "url": DOMAIN + "/", "image": DOMAIN + "/images/carriage-stagecoach.jpg", "logo": DOMAIN + "/apple-touch-icon.png",
 "telephone": "+61 3 5792 1758", "faxNumber": "+61 3 5792 1758", "email": EMAIL,
 "foundingDate": "1973", "taxID": "85 057 160 373",
 "address": {"@type": "PostalAddress", "streetAddress": "82 Emily Street", "addressLocality": "Seymour", "addressRegion": "VIC", "postalCode": "3660", "addressCountry": "AU"},
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]}],
}
ld_html = '<script type="application/ld+json">\n' + json.dumps(ld, indent=1) + '\n</script>\n'
write('index.html', page('index.html', 'Burgess Signs | Signwriters in Seymour, VIC since 1973',
  'Burgess Signs, Seymour: fully qualified signwriters since 1973. Traditional brush signwriting, digital printing, vehicle and shop signs, honour boards and carriage restoration.',
  index_body, extra_head=ld_html))

# ---------------- services ----------------
GROUPS = [
 ('sign', 'signs', 'Signs &amp; boards', ['A-boards', 'Metal, corflute, plastic, timber &amp; aluminium signs', 'Post &amp; panel signs', 'Property signs', 'Shaped signs', 'Magnetic signs', 'Menu &amp; chalk boards', 'Interior display signs', 'Three-dimensional laser-cut lettering and/or signs']),
 ('shop', 'buildings', 'Buildings &amp; shopfronts', ['Buildings, fascias, shopfronts, windows and more', 'Shop awnings', 'Corporate &amp; commercial signage', 'Gold leaf']),
 ('truck', 'vehicles', 'Vehicles &amp; fleet', ['Fleet signage: vehicles, trucks, horse floats, trailers, buses', 'Pinstriping &amp; scroll work to vehicles', 'Decals', 'Computer-cut vinyl lettering', 'Adhesive signs']),
 ('print', 'printing', 'Printing &amp; banners', ['Digital printing including banners, posters, logos, decals and signs', 'Digital printing for interior &amp; external use', 'Banners', 'Screen-printing', 'Stencils', 'Sporting events']),
 ('warning', 'safety', 'Safety &amp; traffic', ['Road &amp; traffic signs', 'Safety &amp; warning signs', 'Reflective &amp; fluorescent signs']),
 ('brush', 'traditional', 'Traditional signcraft', ['Traditional signwriting', 'Pictorial artwork', 'Honour boards: gold leaf &amp; vinyl', 'Refurbishment of antique signs &amp; honour boards', 'Refurbishment of carriages, jinkers and more']),
 ('award', 'plaques', 'Plaques', ['Bronze plaques', 'Engraved plaques']),
 ('pen', 'design', 'Design &amp; installation', ['Graphic design', 'Fabrication &amp; installation', 'Powder-coating available']),
]
group_cards = ''.join(f'''<div class="card" id="{gid}">{icon(ic)}<h3>{t}</h3><ul>{''.join(f'<li>{x}</li>' for x in items)}</ul></div>''' for ic, gid, t, items in GROUPS)

services_body = f'''
<section class="page-hero"><div class="wrap">
  <p class="eyebrow">Products &amp; services</p>
  <h1>Signs &amp; services</h1>
  <p class="lead">A wide variety of signage, made in our Seymour workshop with traditional brush skills and modern digital printing. If you don&rsquo;t see what you need, just ask.</p>
</div></section>

<section class="section">
  <div class="wrap">
    <div class="cards">{group_cards}</div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap two-col">
    <figure class="framed">{img('horse-float-in-workshop.jpg')}<figcaption>A horse float being signwritten in the workshop.</figcaption></figure>
    <div>
      <p class="eyebrow">Vehicles, trailers &amp; floats</p>
      <h2>Fleet signage and pinstriping</h2>
      <p>We sign everything from utes and vans to trucks, buses, trailers, boats and horse floats, with computer-cut vinyl lettering and decals, or traditional pinstriping and scroll work painted by hand.</p>
      <div class="btn-row"><a class="btn btn-dark" href="gallery.html#vehicles">See vehicle work {icon('arrow', False)}</a></div>
    </div>
  </div>
</section>

<section class="section" id="military">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Military signage</p>
      <h2>A long history with the military&rsquo;s signage needs</h2>
      <p>Over the years we have made entrance signs, directional signs, unit crests, memorial signs, honour boards and menu boards for military customers.</p>
      <p>We comply with all Government regulations, and certificates of compliance and accreditation can be provided on request.</p>
      <div class="btn-row"><a class="btn btn-dark" href="gallery.html#military">See military work {icon('arrow', False)}</a></div>
    </div>
    <figure class="framed">{img('military-artillery-crest.jpg')}<figcaption>A large Royal Australian Artillery crest sign.</figcaption></figure>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap two-col">
    <figure class="framed">{img('window-solicitor.jpg')}<figcaption>Window lettering for a local solicitor.</figcaption></figure>
    <div>
      <p class="eyebrow">Shops &amp; businesses</p>
      <h2>Shopfronts, windows and A-boards</h2>
      <p>Fascias, awnings, window lettering, gold leaf, post and panel signs, 3D lettering, footpath A-boards and menu boards: signs that help customers find you and reflect the image you want to present.</p>
      <div class="btn-row"><a class="btn btn-dark" href="gallery.html#buildings">See shop &amp; building work {icon('arrow', False)}</a></div>
    </div>
  </div>
</section>
{cta('Not sure what you need?', 'Tell us about your business, vehicle or project and we&rsquo;ll help you work out the right sign. Graphic design is part of our skill base.')}
'''
write('services.html', page('services.html', 'Signs & Services | Burgess Signs, Seymour',
  'Signs, A-boards, shopfronts, vehicle and fleet signage, banners, digital printing, safety signs, plaques, honour boards and graphic design from Burgess Signs, Seymour.',
  services_body, og_img='truck-prime-mover-stripes.jpg'))

# ---------------- restoration ----------------
resto_body = f'''
<section class="page-hero"><div class="wrap">
  <p class="eyebrow">A particular specialty</p>
  <h1>Restoration &amp; heritage work</h1>
  <p class="lead">Refurbishing carriages, jinkers, antique signs and honour boards takes traditional brush skills: careful lettering, lining and gold leaf. It&rsquo;s a particular specialty of ours.</p>
</div></section>

<section class="section">
  <div class="wrap two-col wide-left">
    <div>
      <p class="eyebrow">Carriages &amp; jinkers</p>
      <h2>Carriages, jinkers, buggies and wagons</h2>
      <p>Refurbishment of carriages and jinkers is one of our specialties. Wheels, panels and lettering are painted and lined by hand, the way they were originally done.</p>
      <ul class="tick-list">
        <li>Refurbishment of carriages, jinkers and buggies</li>
        <li>Hand-painted wheels, lining and scroll work</li>
        <li>Traditional signwriting and pictorial artwork on panels</li>
        <li>Gold leaf</li>
      </ul>
    </div>
    <figure class="framed">{img('carriage-stagecoach.jpg')}<figcaption>A restored stagecoach.</figcaption></figure>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <ul class="gallery" aria-label="Carriage and jinker restoration photos">
      {''.join(f'<li><figure><a href="images/{f}" data-lightbox>{img(f)}</a><figcaption>{html.escape(ALT[f])}</figcaption></figure></li>' for f in ['carriage-before-after.jpg', 'carriage-buggy.jpg', 'carriage-farriers-cart.jpg', 'carriage-wheel-painting.jpg', 'carriage-buggy-wheel.jpg', 'carriage-show-wagon.jpg', 'carriage-panel-lettering.jpg', 'pinstriping-by-hand.jpg'])}
    </ul>
  </div>
</section>

<section class="section" id="honour-boards">
  <div class="wrap two-col">
    <figure class="framed">{img('honour-board-fire-brigade.jpg')}<figcaption>Lettering the Whiteheads Creek Fire Brigade honour board.</figcaption></figure>
    <div>
      <p class="eyebrow">Honour boards &amp; antique signs</p>
      <h2>New honour boards, and old ones brought back to life</h2>
      <p>We make new honour boards in gold leaf and vinyl for clubs, schools, brigades and units, add names to existing boards, and refurbish antique signs and honour boards.</p>
      <ul class="tick-list">
        <li>Honour boards: gold leaf &amp; vinyl</li>
        <li>Refurbishment of antique signs &amp; honour boards</li>
        <li>Bronze and engraved plaques</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <ul class="gallery" aria-label="Honour board photos">
      {''.join(f'<li><figure><a href="images/{f}" data-lightbox>{img(f)}</a><figcaption>{html.escape(ALT[f])}</figcaption></figure></li>' for f in ['honour-board-26-transport-squadron.jpg', 'honour-board-tennis-club.jpg', 'honour-board-cabinet.jpg', 'honour-board-champions.jpg', 'honour-board-school-of-artillery.jpg', 'honour-board-staff-award.jpg', 'honour-board-timber.jpg', 'honour-board-life-members.jpg'])}
    </ul>
  </div>
</section>
{cta('Restoring something special?', 'Call or email us about your carriage, jinker, antique sign or honour board, and we&rsquo;ll talk you through it.')}
'''
write('restoration.html', page('restoration.html', 'Carriage, Jinker & Honour Board Restoration | Burgess Signs',
  'Burgess Signs refurbishes carriages, jinkers, antique signs and honour boards in Seymour, with traditional brush signwriting, lining and gold leaf. New honour boards too.',
  resto_body, og_img='carriage-buggy.jpg'))

# ---------------- gallery ----------------
GAL = [
 ('aboards', 'A-boards &amp; menu boards', 'aboards'),
 ('honour', 'Honour boards &amp; plaques', 'honour'),
 ('vehicles', 'Vehicles, trailers, floats &amp; boats', 'vehicles'),
 ('carriages', 'Carriages &amp; jinkers', 'carriages'),
 ('buildings', 'Buildings, windows &amp; banners', 'buildings'),
 ('military', 'Military signage', 'military'),
]
gnav = ''.join(f'<li><a href="#{gid}">{t}</a></li>' for gid, t, c in GAL)
gsecs = ''
for gid, t, c in GAL:
    items = ''.join(f'<li><figure><a href="images/{f}" data-lightbox>{img(f, alt=a)}</a><figcaption>{html.escape(a)}</figcaption></figure></li>' for f, a, sz in IMGS[c])
    gsecs += f'<section class="gallery-section" id="{gid}" aria-labelledby="h-{gid}"><h2 id="h-{gid}">{t}</h2><ul class="gallery">{items}</ul></section>\n'
gallery_body = f'''
<section class="page-hero"><div class="wrap">
  <p class="eyebrow">Gallery</p>
  <h1>Our work</h1>
  <p class="lead">A selection of signs we have made over the years. Tap any photo to see it larger.</p>
</div></section>
<section class="section" style="padding-top:2rem">
  <div class="wrap">
    <nav aria-label="Gallery sections"><ul class="gallery-nav">{gnav}</ul></nav>
    {gsecs}
  </div>
</section>
{cta()}
'''
write('gallery.html', page('gallery.html', 'Our Work: Sign Gallery | Burgess Signs, Seymour',
  'Photos of signs by Burgess Signs: A-boards, menu boards, honour boards, plaques, vehicle and trailer signage, horse floats, carriages, shopfronts, banners and military signs.',
  gallery_body, og_img='horse-float-burgundy.jpg'))

# ---------------- about ----------------
about_body = f'''
<section class="page-hero"><div class="wrap">
  <p class="eyebrow">About us</p>
  <h1>Fully qualified signwriters since 1973</h1>
  <p class="lead">Burgess Signs was established in 1973. We offer both traditional brush skills and modern digital printing, from our workshop at 82 Emily Street, Seymour.</p>
</div></section>

<section class="section">
  <div class="wrap two-col wide-left">
    <div>
      <h2>Brush skills and digital printing</h2>
      <p>We are fully qualified signwriters, and we can offer you both traditional brush skills and modern digital printing to create signs that suit your special requirements.</p>
      <p>We take great pride in our work. Our continual aim is to help you design and manufacture signs that reflect the image you wish to present, using high-quality materials, at the best possible value for money.</p>
      <p>A particular specialty of ours is the refurbishment of carriages and jinkers, and we also have a long history with the military&rsquo;s signage needs. Graphic design is also part of our skill base.</p>
    </div>
    <figure class="framed">{img('pinstriping-by-hand.jpg')}<figcaption>Scroll work painted by hand.</figcaption></figure>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="cards">
      <div class="card">{icon('brush')}<h3>Traditional signcraft</h3><p>Brush signwriting, pinstriping, scroll work, pictorial artwork and gold leaf.</p></div>
      <div class="card">{icon('print')}<h3>Modern &amp; digital</h3><p>Computerised design, computer-cut vinyl and digital printing for inside and outside.</p></div>
      <div class="card">{icon('check')}<h3>Compliance</h3><p>We comply with all Government regulations. Certificates of compliance and accreditation can be provided on request.</p></div>
      <div class="card">{icon('pin')}<h3>Seymour workshop</h3><p>82 Emily Street, Seymour VIC 3660. Open Monday to Friday.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="strip">
      {img('carriage-wheel-painting.jpg')}{img('banner-hand-painted.jpg')}{img('honour-board-fire-brigade.jpg')}{img('horse-float-in-workshop.jpg')}
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap narrow">
    <h2>Company details</h2>
    <ul class="tick-list">
      <li>Burgess Signs Pty. Ltd.</li>
      <li>ACN 005 834 006</li>
      <li>ABN 85 057 160 373</li>
      <li>82 Emily Street, Seymour VIC 3660 (postal: PO Box 178, Seymour VIC 3661)</li>
    </ul>
  </div>
</section>
{cta('Let&rsquo;s talk about your sign', 'Our trained staff would be happy to discuss your ideas or put together a quote.')}
'''
write('about.html', page('about.html', 'About Burgess Signs | Signwriters in Seymour since 1973',
  'About Burgess Signs: fully qualified signwriters in Seymour, Victoria since 1973, offering traditional brush skills, modern digital printing and graphic design.',
  about_body, og_img='pinstriping-by-hand.jpg'))

# ---------------- contact ----------------
contact_body = f'''
<section class="page-hero"><div class="wrap">
  <p class="eyebrow">Get in touch</p>
  <h1>Contact us</h1>
  <p class="lead">Discuss your ideas or request a quote. Call, email, send a message below, or visit the workshop on Emily Street.</p>
</div></section>
<section class="section">
  <div class="wrap contact-grid">
    <div>
      <ul class="contact-list">
        <li>{icon('phone')}<div><strong>Phone / fax</strong><a href="{TEL}">{PHONE}</a></div></li>
        <li>{icon('mail')}<div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{icon('pin')}<div><strong>Workshop</strong>82 Emily Street, Seymour VIC 3660<br><a href="https://www.google.com/maps/search/?api=1&amp;query=82+Emily+Street+Seymour+VIC+3660">Open in Google Maps</a></div></li>
        <li>{icon('mail')}<div><strong>Postal address</strong>PO Box 178, Seymour VIC 3661</div></li>
        <li>{icon('clock')}<div><strong>Hours</strong>Open Monday to Friday</div></li>
      </ul>
      <iframe class="map" title="Map showing Burgess Signs at 82 Emily Street, Seymour" src="https://maps.google.com/maps?q=82%20Emily%20Street%2C%20Seymour%20VIC%203660&amp;z=15&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <h2>Send us a message</h2>
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
      <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="f-type">What kind of sign?</label><select id="f-type" name="sign-type">
        <option>Not sure yet</option><option>Shopfront, building or window</option><option>Vehicle, trailer or horse float</option><option>A-board or menu board</option><option>Banner or digital printing</option><option>Safety, road or traffic signs</option><option>Honour board or plaque</option><option>Carriage, jinker or antique sign restoration</option><option>Something else</option>
      </select></div>
      <div class="field"><label for="f-msg">Tell us about your project</label><textarea id="f-msg" name="message" required></textarea></div>
      <button class="btn btn-primary" type="submit">Send message</button>
      <p class="small">We&rsquo;ll get back to you by email or phone. For anything urgent, please call {PHONE}.</p>
    </form>
  </div>
</section>
'''
write('contact.html', page('contact.html', 'Contact Burgess Signs | 82 Emily Street, Seymour VIC',
  'Contact Burgess Signs in Seymour: phone (03) 5792 1758, email burgess.signs@bigpond.com, or visit 82 Emily Street. Open Monday to Friday. Request a quote online.',
  contact_body))

# ---------------- thanks / 404 ----------------
thanks_body = f'''
<section class="section"><div class="wrap narrow center">
  <div class="diamond big-mark" aria-hidden="true"><b>B</b></div>
  <h1>Thanks, we&rsquo;ve got your message</h1>
  <p class="lead" style="margin-inline:auto">We&rsquo;ll be in touch soon. If it&rsquo;s urgent, please call us on <a href="{TEL}">{PHONE}</a>.</p>
  <div class="btn-row" style="justify-content:center"><a class="btn btn-dark" href="index.html">Back to home</a><a class="btn btn-primary" href="gallery.html">See our work</a></div>
</div></section>
'''
write('thanks.html', page('thanks.html', 'Message sent | Burgess Signs', 'Thanks for contacting Burgess Signs in Seymour. We will be in touch soon.', thanks_body))
nf_body = f'''
<section class="section"><div class="wrap narrow center">
  <div class="diamond big-mark" aria-hidden="true"><b>B</b></div>
  <h1>Sorry, that page isn&rsquo;t here</h1>
  <p class="lead" style="margin-inline:auto">The page you were looking for may have moved. Try one of these instead, or call us on <a href="{TEL}">{PHONE}</a>.</p>
  <div class="btn-row" style="justify-content:center"><a class="btn btn-dark" href="index.html">Home</a><a class="btn btn-primary" href="services.html">Signs &amp; services</a><a class="btn btn-primary" href="contact.html">Contact</a></div>
</div></section>
'''
write('404.html', page('404.html', 'Page not found | Burgess Signs', 'This page could not be found on the Burgess Signs website.', nf_body).replace('href="styles.css"', 'href="/styles.css"').replace('src="script.js"', 'src="/script.js"').replace('href="favicon.png"', 'href="/favicon.png"'))

# sitemap / robots
pages = ['', 'services.html', 'restoration.html', 'gallery.html', 'about.html', 'contact.html']
open(os.path.join(SITE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{DOMAIN}/{p}</loc></url>\n' for p in pages) + '</urlset>\n')
open(os.path.join(SITE, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n')
print('built')

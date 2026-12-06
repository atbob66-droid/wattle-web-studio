#!/usr/bin/env python3
"""Builds site/*.html from shared parts. Run from the lead folder: python3 source/build.py"""
import json
from pathlib import Path

SITE = Path('site')
DOMAIN = 'https://adelaidenorthernfencing.com.au/'
PHONE, TEL = '0402 320 467', 'tel:+61402320467'
EMAIL = 'anfencing@yahoo.com'
GAL = json.load(open('source/gallery.json'))

I = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'mail': '<rect x="3" y="5.5" width="18" height="13" rx="1.5"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
 'pin': '<path d="M12 21s-6.5-5.8-6.5-11a6.5 6.5 0 0 1 13 0c0 5.2-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'check': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
 'badge': '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8 7.5 9.5 4.3-1.5 7.5-4.9 7.5-9.5V6z"/><path d="m8.8 12 2.2 2.2 4.4-4.4"/>',
 'doc': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
 'quote': '<path d="M5 12h4v6H4v-5c0-3 1.5-5 4-6M15 12h4v6h-5v-5c0-3 1.5-5 4-6"/>',
}
# plaque icons drawn inside the orange diamond (their own icon style)
P = {
 'colorbond': '<path d="M14 18v14M19 18v14M24 18v14M29 18v14M34 18v14" />',
 'tubular': '<path d="M14 17v16M19 17v16M24 17v16M29 17v16M34 17v16M12 21h24M12 29h24"/>',
 'gate': '<path d="M15 16v17M33 16v17M15 19h18M15 30h18M21 19v11M27 19v11"/>',
 'pool': '<path d="M13 22c2.2-1.6 4.4-1.6 6.6 0s4.4 1.6 6.6 0 4.4-1.6 6.6 0M13 28c2.2-1.6 4.4-1.6 6.6 0s4.4 1.6 6.6 0 4.4-1.6 6.6 0"/>',
 'repair': '<path d="m28 15 5 5-3 3-5-5zM25 18 15 28l-1 6 6-1 10-10"/>',
 'kit': '<path d="M14 20l10-5 10 5v9l-10 5-10-5zM14 20l10 5 10-5M24 25v9"/>',
 'wall': '<path d="M13 17h22v15H13zM13 22h22M13 27h22M19 17v5M29 17v5M24 22v5M17 27v5M31 27v5"/>',
}


def ic(n, cls='i'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'


def plaque(n):
    return (f'<svg class="plaque" viewBox="0 0 48 48" aria-hidden="true"><path class="plaque-bg" d="M24 2 46 24 24 46 2 24z"/>'
            f'<g class="plaque-ic">{P[n]}</g></svg>')


MARK = ('<svg class="mark" viewBox="0 0 48 48" aria-hidden="true"><path d="M24 2 46 24 24 46 2 24z" fill="#f47920"/>'
        '<g stroke="#17181a" stroke-width="2.6" stroke-linecap="round"><path d="M17 17v14M22 13v22M26 13v22M31 17v14M13 24h22"/></g></svg>')

NAV = [('index.html', 'Home'), ('services.html', 'Fences & gates'), ('gallery.html', 'Our work'),
       ('about.html', 'About Dennis'), ('contact.html', 'Contact')]


def head(file, title, desc):
    url = DOMAIN if file == 'index.html' else DOMAIN + file
    ld = ''
    if file == 'index.html':
        data = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
                "name": "Adelaide Northern Fencing",
                "description": "Colorbond, tubular and pool fencing, made-to-measure gates and fence repairs in Adelaide's northern suburbs. Operating since 2007.",
                "url": DOMAIN, "image": DOMAIN + "images/og-image.jpg", "logo": DOMAIN + "apple-touch-icon.png",
                "telephone": "+61 402 320 467", "email": EMAIL, "founder": {"@type": "Person", "name": "Dennis Vidal"},
                "foundingDate": "2007",
                "address": {"@type": "PostalAddress", "addressLocality": "Craigmore", "addressRegion": "SA",
                            "postalCode": "5114", "addressCountry": "AU"},
                "areaServed": "Adelaide northern suburbs",
                "paymentAccepted": "Cash, Cheque, Electronic transfer",
                "openingHoursSpecification": [
                    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "07:00", "closes": "17:00"},
                    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "09:00", "closes": "17:00"}]}
        ld = f'<script type="application/ld+json">{json.dumps(data)}</script>\n'
    nav = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == file else ""}>{t}</a></li>' for h, t in NAV)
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
<meta name="theme-color" content="#17181a">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800&amp;family=IBM+Plex+Sans:wght@400;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html">{MARK}<span class="brand-txt"><span class="brand-name">Adelaide Northern</span><span class="brand-sub">Fencing</span></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{ic('menu')}<span>Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul>{nav}</ul>
    </nav>
    <a class="btn btn-call head-call" href="{TEL}">{ic('phone')}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
'''


FOOT = f'''</main>
<footer class="site-foot">
  <div class="corrugate" aria-hidden="true"></div>
  <div class="wrap foot-grid">
    <div>
      <p class="foot-brand">{MARK}<span>Adelaide Northern Fencing</span></p>
      <p class="foot-tag">Your security is my priority. Colorbond, tubular and pool fencing and made-to-measure gates in Adelaide&rsquo;s northern suburbs since 2007.</p>
    </div>
    <div>
      <h2 class="foot-h">Contact Dennis</h2>
      <ul class="foot-list">
        <li><a href="{TEL}">{ic('phone')}{PHONE}</a></li>
        <li><a href="mailto:{EMAIL}">{ic('mail')}{EMAIL}</a></li>
        <li>{ic('pin')}Craigmore SA 5114</li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-list foot-nav">{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>Building Licence BLD207161 &middot; ABN 54 775 227 600</p>
    <p>&copy; 2026 Adelaide Northern Fencing</p>
  </div>
</footer>
<div class="call-bar"><a href="{TEL}">{ic('phone')}Call Dennis &middot; {PHONE}</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''


def page(file, title, desc, body):
    (SITE / file).write_text(head(file, title, desc) + body + FOOT)


def img(fn, alt, cls='', w=None, h=None):
    c = f' class="{cls}"' if cls else ''
    return f'<img src="images/{fn}" alt="{alt}"{c}>'


TESTI = [
    ('Debra', 'thank you for coming &amp; fixing the mess the other contractor had made. I wish I called you in the first place. I will be calling you in the future when there is more work.'),
    ('Bill', 'I have seen the fence &amp; it is exactly what I wanted. You did a great job. Thanks again.'),
    ('Penny', 'it was a pleasure to do business with you &amp; I will use you again on the other houses that I am building. I am very happy with the finished product &amp; so glad you were referred to me.'),
]


def quotes():
    return ''.join(f'<figure class="quote"><blockquote><p>&ldquo;Hi Dennis, {t}&rdquo;</p></blockquote><figcaption>{n}</figcaption></figure>' for n, t in TESTI)


CTA = f'''<section class="cta">
  <div class="wrap cta-in">
    <div>
      <h2>Free quotes. No job too small.</h2>
      <p>From one side gate to a full boundary run, call Dennis for a free quote on your fence or gate.</p>
    </div>
    <div class="cta-btns">
      <a class="btn btn-dark" href="{TEL}">{ic('phone')}Call {PHONE}</a>
      <a class="btn btn-ghost-dark" href="contact.html">Ask for a quote online {ic('arrow')}</a>
    </div>
  </div>
</section>
'''

# ---------------- HOME ----------------
home = f'''<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow">Craigmore &middot; Adelaide&rsquo;s northern suburbs &middot; since 2007</p>
      <h1>Fences and gates, built to last.</h1>
      <p class="lead">Colorbond, tubular and pool fencing and made-to-measure gates, installed with quality workmanship and attention to detail. At Adelaide Northern Fencing, your security is our priority.</p>
      <div class="hero-btns">
        <a class="btn btn-call btn-lg" href="{TEL}">{ic('phone')}Call Dennis {PHONE}</a>
        <a class="btn btn-ghost" href="contact.html">Get a free quote {ic('arrow')}</a>
      </div>
      <ul class="hero-facts">
        <li>{ic('check')}Free quotes</li>
        <li>{ic('check')}Laser-level installation</li>
        <li>{ic('check')}Old fence removed &amp; site cleaned up</li>
      </ul>
    </div>
    <div class="hero-sheet" aria-label="Recent jobs">
      <figure>{img('tubular-fence-08.jpg', 'Black tubular fence on white rendered piers along a front garden')}<figcaption>Tubular on rendered piers</figcaption></figure>
      <figure>{img('gate-06.jpg', 'Black tubular sliding gate across a paved driveway')}<figcaption>Driveway slider</figcaption></figure>
      <figure>{img('colorbond-fence-09.jpg', 'New cream Colorbond panel fence along a side boundary')}<figcaption>Colorbond panel fence</figcaption></figure>
      <figure>{img('pool-fence-03.jpg', 'Black tubular pool fence around an in-ground pool')}<figcaption>Pool fencing</figcaption></figure>
    </div>
  </div>
  <div class="corrugate" aria-hidden="true"></div>
</section>

<section class="trust">
  <div class="wrap trust-in">
    <p><strong>Since 2007</strong><span>Local fencing in the north</span></p>
    <p><strong>BLD207161</strong><span>Building licence</span></p>
    <p><strong>Free quotes</strong><span>No job too small</span></p>
    <p><strong>Silicone bronze</strong><span>Welds that won&rsquo;t rust</span></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow eyebrow-dark">What we build</p>
      <h2>Every kind of residential fence and gate</h2>
      <p>We&rsquo;ve installed everything from Colorbond fences and single and double gates to tubular fences, and we do quality fencing repair jobs too.</p>
    </div>
    <div class="svc-grid">
      <a class="svc" href="services.html#colorbond">{plaque('colorbond')}<h3>Colorbond fencing</h3><p>Post &amp; rail and panel fences from 1&nbsp;m to 2.1&nbsp;m high, with a lattice-top option. Colorbond or zinc.</p><span class="more">Colorbond details {ic('arrow')}</span></a>
      <a class="svc" href="services.html#tubular">{plaque('tubular')}<h3>Tubular &amp; pool fencing</h3><p>Made to measure, welded with silicone bronze and powder-coated in any Colorbond colour. Meets Australian Standards for pool fencing.</p><span class="more">Tubular details {ic('arrow')}</span></a>
      <a class="svc" href="services.html#gates">{plaque('gate')}<h3>Gates</h3><p>Sliders, double gates and single access gates, with key locks or standard latches. Industrial gates with pressed spears.</p><span class="more">Gate details {ic('arrow')}</span></a>
    </div>
    <p class="also">Also: retaining walls &middot; Winterlite screens &middot; underfence plinths &middot; fence repairs &middot; insurance jobs &middot; DIY kits</p>
  </div>
</section>

<section class="section section-dark how">
  <div class="wrap how-in">
    <div>
      <p class="eyebrow">How Dennis works</p>
      <h2>Done with pride, and cleaned up after.</h2>
      <p class="how-lead">Our workmanship is done with pride and customer satisfaction is guaranteed. The materials we use are of the highest quality.</p>
    </div>
    <ol class="steps">
      <li><span class="step-n">01</span><div><h3>Laser-level straight</h3><p>Tubular and panel fences are installed with a laser level for perfect alignment.</p></div></li>
      <li><span class="step-n">02</span><div><h3>Welds that won&rsquo;t rust</h3><p>All tubular and pool fences are welded with silicone bronze, then powder-coated in any Colorbond colour.</p></div></li>
      <li><span class="step-n">03</span><div><h3>On time, rain or shine</h3><p>We always turn up to the job on time with a smile, whatever the weather.</p></div></li>
      <li><span class="step-n">04</span><div><h3>We clean up the mess</h3><p>When the job&rsquo;s done we clean up, including removing any old materials from your site.</p></div></li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head sec-head-row">
      <div>
        <p class="eyebrow eyebrow-dark">Our work</p>
        <h2>Fences we&rsquo;ve put up around the north</h2>
      </div>
      <a class="btn btn-outline" href="gallery.html">See all {sum(len(v) for v in GAL.values())} job photos {ic('arrow')}</a>
    </div>
    <div class="strip">
      {img('tubular-fence-01.jpg', 'Black tubular fence across a front yard with a grey gate')}
      {img('colorbond-fence-11.jpg', 'Green Colorbond fence beside a rendered pier')}
      {img('gate-04.jpg', 'Black tubular double gates in front of a garage')}
      {img('lattice-screen-01.jpg', 'Cream lattice screening under a carport')}
      {img('tubular-fence-14.jpg', 'Black tubular fence on rendered piers in front of a townhouse')}
      {img('gate-10.jpg', 'Grey slatted aluminium gate between rendered piers')}
    </div>
  </div>
</section>

<section class="section section-cream">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow eyebrow-dark">What customers wrote</p>
      <h2>&ldquo;I wish I called you in the first place.&rdquo;</h2>
    </div>
    <div class="quotes">{quotes()}</div>
  </div>
</section>
{CTA}'''
page('index.html', 'Adelaide Northern Fencing | Colorbond, Tubular & Pool Fencing, Craigmore SA',
     'Colorbond, tubular and pool fencing, made-to-measure gates and fence repairs in Adelaide\'s northern suburbs since 2007. Free quotes: call Dennis on 0402 320 467.', home)

# ---------------- SERVICES ----------------
def heights(rows):
    return '<table class="spec"><caption class="sr">Heights available</caption><thead><tr><th scope="col">Fence type</th><th scope="col">Heights available</th></tr></thead><tbody>' + ''.join(
        f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows) + '</tbody></table>'


svc = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Fences &amp; gates</p>
    <h1>Colorbond, tubular, pool fencing and gates</h1>
    <p class="lead">Tubular fencing and gates made to measure, Colorbond in a full range of heights, and repairs. Free quotes, and no job too small.</p>
    <nav class="jump" aria-label="On this page"><a href="#colorbond">Colorbond</a><a href="#tubular">Tubular &amp; pool</a><a href="#gates">Gates</a><a href="#more">Walls, repairs &amp; more</a></nav>
  </div>
  <div class="corrugate" aria-hidden="true"></div>
</section>

<section class="section" id="colorbond">
  <div class="wrap svc-block">
    <div class="svc-text">
      {plaque('colorbond')}
      <h2>Colorbond fencing</h2>
      <p>Grown tired of an ageing fence, or want to bring life back to a rusty old one? A Colorbond fence gives your property security and colour, and lifts how the whole place looks from the street.</p>
      <p>We put up Colorbond or zinc post &amp; rail fences and Colorbond panel fences, with a lattice-top option for extra height and privacy.</p>
      {heights([('Colorbond or zinc post &amp; rail', '1500, 1800, 2000 &amp; 2100&nbsp;mm'),
                ('Colorbond panel fence', '1000, 1500, 1800, 2000 &amp; 2100&nbsp;mm'),
                ('Colorbond panel with lattice', '1500, 1800, 2100 &amp; 2300&nbsp;mm')])}
    </div>
    <div class="svc-pics">
      <figure>{img('colorbond-panel-fence-banner.jpg', 'Long cream Colorbond panel fence on a new estate')}<figcaption>Colorbond panel fence</figcaption></figure>
      <figure>{img('colorbond-lattice-fence-banner.jpg', 'Colorbond fence with a lattice top beside a pergola')}<figcaption>Panel fence with lattice</figcaption></figure>
      <figure>{img('colorbond-post-and-rail-banner.jpg', 'Colorbond post and rail fence with a side gate')}<figcaption>Post &amp; rail</figcaption></figure>
    </div>
  </div>
</section>

<section class="section section-cream" id="tubular">
  <div class="wrap svc-block svc-block-flip">
    <div class="svc-text">
      {plaque('tubular')}
      <h2>Tubular &amp; pool fencing</h2>
      <p>Our tubular fencing and gates are made to measure. We use 19&nbsp;mm round tube and 30/30 rails, weld only with silicone bronze, then have it powder-coated to your choice of colour.</p>
      <p>Our tubular fencing meets Australian Standards for pool fencing. There&rsquo;s a wide range of colours and designs to choose from, and we customise every job to suit you.</p>
      {heights([('Tubular &amp; pool fencing', '900, 1200, 1500 &amp; 1800&nbsp;mm'), ('Panel length', 'Up to 2.4&nbsp;m (we don&rsquo;t make them longer)')])}
    </div>
    <div class="svc-pics">
      <figure>{img('tubular-fence-banner.jpg', 'Black tubular fence along a lawn in front of a house')}<figcaption>Tubular fencing</figcaption></figure>
      <figure class="chart">{img('tubular-designs-1.jpg', 'Tubular fence designs: high top, flat top rings, Melrose spear, spear and rings, heritage spear')}{img('tubular-designs-2.jpg', 'Tubular fence designs: flat top, double rail flat top, loop fence, high low, loop spear')}<figcaption>Some of the tubular designs to choose from</figcaption></figure>
    </div>
  </div>
</section>

<section class="section" id="gates">
  <div class="wrap svc-block">
    <div class="svc-text">
      {plaque('gate')}
      <h2>Gates, made to measure</h2>
      <p>We make a large range of gates, from sliders to double gates and single access gates, with key locks or standard latches.</p>
      <p>For extra security we also make industrial tubular panels and gates with pressed spears.</p>
      <ul class="ticks">
        <li>{ic('check')}Sliding driveway gates</li>
        <li>{ic('check')}Double and single access gates</li>
        <li>{ic('check')}Key locks or standard latches</li>
        <li>{ic('check')}Industrial tubular panels &amp; gates with pressed spears</li>
      </ul>
    </div>
    <div class="svc-pics">
      <figure>{img('sliding-gate-banner.jpg', 'Black tubular sliding gate on a wide driveway')}<figcaption>Sliders</figcaption></figure>
      <div class="tall-row">
        {img('side-access-gate-tall.jpg', 'Green Colorbond side access gate')}
        {img('colorbond-lattice-gate-tall.jpg', 'Colorbond gate with lattice top')}
        {img('pool-gate-solid-frame-tall.jpg', 'Solid-frame Colorbond gate')}
        {img('security-door-gate-tall.jpg', 'White tubular security gate at a front porch')}
      </div>
    </div>
  </div>
</section>

<section class="section section-dark" id="more">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">And the rest</p>
      <h2>Walls, screens, repairs and more</h2>
    </div>
    <div class="more-grid">
      <div class="more-item">{plaque('wall')}<h3>Retaining walls</h3><p>We build retaining walls as well as fences.</p></div>
      <div class="more-item">{plaque('colorbond')}<h3>Winterlite &amp; plinths</h3><p>Winterlite screening and underfence plinths.</p></div>
      <div class="more-item">{plaque('repair')}<h3>Repairs &amp; insurance jobs</h3><p>Quality fencing repairs, including insurance work.</p></div>
      <div class="more-item">{plaque('kit')}<h3>DIY kits</h3><p>Doing it yourself? DIY kits are available.</p></div>
    </div>
    <div class="banner-row">
      <figure>{img('retaining-wall-banner.jpg', 'Retaining wall under a new Colorbond fence')}<figcaption>Retaining wall</figcaption></figure>
      <figure>{img('winterlite-screen-banner.jpg', 'Winterlite screen above a carport')}<figcaption>Winterlite</figcaption></figure>
      <figure>{img('underfence-plinths-banner.jpg', 'Concrete underfence plinths below a Colorbond fence')}<figcaption>Underfence plinths</figcaption></figure>
    </div>
    <p class="pay">{ic('doc')}We accept payment by cheque, cash or electronic transfer.</p>
  </div>
</section>
{CTA}'''
page('services.html', 'Colorbond, Tubular & Pool Fencing and Gates | Adelaide Northern Fencing',
     'Colorbond post & rail and panel fences, tubular and pool fencing to Australian Standards, made-to-measure gates, retaining walls and repairs in Adelaide\'s north.', svc)

# ---------------- GALLERY ----------------
CAT = [('colorbond', 'Colorbond fences', 'Colorbond fence'), ('tubular', 'Tubular fences', 'Tubular fence'),
       ('gates', 'Gates', 'Gate'), ('pool', 'Pool fencing', 'Pool fence'), ('screens', 'Lattice &amp; screens', 'Lattice screen')]
ALT = {
 'colorbond': 'Colorbond fence installed by Adelaide Northern Fencing', 'tubular': 'Tubular fence installed by Adelaide Northern Fencing',
 'gates': 'Gate made and installed by Adelaide Northern Fencing', 'pool': 'Pool fence installed by Adelaide Northern Fencing',
 'screens': 'Lattice or slat screening installed by Adelaide Northern Fencing'}
jump = ''.join(f'<a href="#{k}">{t} <span>{len(GAL[k])}</span></a>' for k, t, _ in CAT)
blocks = ''
for n, (k, t, _) in enumerate(CAT):
    tiles = ''.join(f'<li>{img(fn, ALT[k] + f" (photo {i})")}</li>' for i, (fn, _) in enumerate(GAL[k], 1))
    blocks += f'''<section class="gal-sec{' section-cream' if n % 2 else ''}" id="{k}">
  <div class="wrap">
    <h2>{t}</h2>
    <ul class="gal">{tiles}</ul>
  </div>
</section>
'''
gal = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Our work</p>
    <h1>Jobs around Adelaide&rsquo;s north</h1>
    <p class="lead">Real fences and gates we&rsquo;ve installed: Colorbond boundaries, tubular front fences, pool fencing, sliders and screens.</p>
    <nav class="jump" aria-label="Photo groups">{jump}</nav>
  </div>
  <div class="corrugate" aria-hidden="true"></div>
</section>
{blocks}{CTA}'''
page('gallery.html', 'Our Work: Fence & Gate Photos | Adelaide Northern Fencing',
     'Photos of Colorbond fences, tubular and pool fencing, sliding gates and lattice screens installed by Adelaide Northern Fencing around Adelaide\'s northern suburbs.', gal)

# ---------------- ABOUT ----------------
about = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">About</p>
    <h1>Dennis Vidal, fencing the north since 2007</h1>
    <p class="lead">Adelaide Northern Fencing is Dennis Vidal&rsquo;s fencing business, based in Craigmore and building fences and gates around Adelaide&rsquo;s northern suburbs.</p>
  </div>
  <div class="corrugate" aria-hidden="true"></div>
</section>

<section class="section">
  <div class="wrap about-in">
    <div class="prose">
      <h2>Your security is my priority</h2>
      <p>When you buy a home or put up a commercial property, security is one of the first things you think about. Good fences and gates keep your property safe, stand up to the weather and keep out people who shouldn&rsquo;t be there.</p>
      <p>We&rsquo;ll talk you through how your fence or gate will go up, show you the designs to choose from, or customise one to your liking. No fencing or gate job is too big or too small, and every job is built to industry standards.</p>
      <p>Operating since 2007, with quality workmanship and attention to detail, our projects are built to last.</p>
      <ul class="ticks">
        <li>{ic('check')}Installed with a laser level for perfect alignment</li>
        <li>{ic('check')}Tubular and pool fences welded with silicone bronze, so the welds won&rsquo;t rust</li>
        <li>{ic('check')}Powder coating in any Colorbond colour</li>
        <li>{ic('check')}On time, with a smile, rain or shine</li>
        <li>{ic('check')}Clean-up and removal of old materials when the job&rsquo;s done</li>
      </ul>
    </div>
    <aside class="card-facts" aria-label="Business details">
      <h2 class="h-small">At a glance</h2>
      <dl>
        <div><dt>Owner</dt><dd>Dennis Vidal</dd></div>
        <div><dt>Operating since</dt><dd>2007</dd></div>
        <div><dt>Based in</dt><dd>Craigmore SA 5114</dd></div>
        <div><dt>Building licence</dt><dd>BLD207161</dd></div>
        <div><dt>ABN</dt><dd>54 775 227 600</dd></div>
        <div><dt>Payment</dt><dd>Cash, cheque or electronic transfer</dd></div>
      </dl>
      <a class="btn btn-call" href="{TEL}">{ic('phone')}Call {PHONE}</a>
    </aside>
  </div>
</section>

<section class="section section-cream">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow eyebrow-dark">Customers</p>
      <h2>In their own words</h2>
    </div>
    <div class="quotes">{quotes()}</div>
  </div>
</section>
{CTA}'''
page('about.html', 'About Dennis Vidal | Adelaide Northern Fencing, Craigmore SA',
     'Adelaide Northern Fencing is run by Dennis Vidal in Craigmore, building Colorbond, tubular and pool fences and gates since 2007. Building licence BLD207161.', about)

# ---------------- CONTACT ----------------
contact = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Contact</p>
    <h1>Get a free fencing quote</h1>
    <p class="lead">The quickest way is a call to Dennis. Or send the details below and he&rsquo;ll get back to you.</p>
  </div>
  <div class="corrugate" aria-hidden="true"></div>
</section>

<section class="section">
  <div class="wrap contact-in">
    <div class="contact-side">
      <a class="big-phone" href="{TEL}">{ic('phone')}<span><small>Call Dennis</small>{PHONE}</span></a>
      <ul class="c-list">
        <li>{ic('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ic('pin')}Craigmore SA 5114, servicing Adelaide&rsquo;s northern suburbs</li>
        <li>{ic('badge')}Building Licence BLD207161</li>
      </ul>
      <h2 class="h-small">{ic('clock')}Hours</h2>
      <table class="hours">
        <caption class="sr">Opening hours</caption>
        <tbody>
          <tr><th scope="row">Monday &ndash; Thursday</th><td>7:00am &ndash; 5:00pm</td></tr>
          <tr><th scope="row">Friday</th><td>9:00am &ndash; 5:00pm</td></tr>
          <tr><th scope="row">Saturday &ndash; Sunday</th><td>Closed</td></tr>
        </tbody>
      </table>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don&rsquo;t fill this out: <input name="bot-field"></label></p>
      <h2>Quote request</h2>
      <div class="row2">
        <p><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></p>
        <p><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></p>
      </div>
      <div class="row2">
        <p><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></p>
        <p><label for="f-suburb">Suburb</label><input id="f-suburb" name="suburb" autocomplete="address-level2"></p>
      </div>
      <p><label for="f-type">What do you need?</label>
        <select id="f-type" name="job">
          <option>Colorbond fence</option><option>Tubular fence</option><option>Pool fencing</option>
          <option>Gate or slider</option><option>Retaining wall / plinths</option><option>Repair or insurance job</option><option>Something else</option>
        </select></p>
      <p><label for="f-msg">Details (rough length, height, colour&hellip;)</label><textarea id="f-msg" name="message" rows="5"></textarea></p>
      <button class="btn btn-call btn-lg" type="submit">Send quote request</button>
    </form>
  </div>
</section>
'''
page('contact.html', 'Contact & Free Quotes | Adelaide Northern Fencing, Craigmore SA',
     'Call Dennis on 0402 320 467 or email anfencing@yahoo.com for a free quote on Colorbond, tubular or pool fencing and gates in Adelaide\'s northern suburbs.', contact)

simple = lambda h, p: f'''<section class="page-hero page-hero-tall">
  <div class="wrap">
    <h1>{h}</h1>
    <p class="lead">{p}</p>
    <div class="hero-btns"><a class="btn btn-call btn-lg" href="{TEL}">{ic('phone')}Call {PHONE}</a><a class="btn btn-ghost" href="index.html">Back to home {ic('arrow')}</a></div>
  </div>
  <div class="corrugate" aria-hidden="true"></div>
</section>
'''
page('thanks.html', 'Thanks for your enquiry | Adelaide Northern Fencing', 'Thanks for your quote request. Dennis will be in touch soon.',
     simple('Thanks, we&rsquo;ve got your message', 'Dennis will be in touch soon. If it&rsquo;s urgent, give him a call.'))
page('404.html', 'Page not found | Adelaide Northern Fencing', 'Sorry, that page could not be found on the Adelaide Northern Fencing website.',
     simple('Sorry, that page isn&rsquo;t here', 'It may have moved. Try the home page, or call Dennis for a free quote.'))

pages = ['index.html', 'services.html', 'gallery.html', 'about.html', 'contact.html']
(SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{DOMAIN if p == "index.html" else DOMAIN + p}</loc></url>\n' for p in pages) + '</urlset>\n')
(SITE / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}sitemap.xml\n')
(SITE / 'script.js').write_text('''const b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');
if(b&&n){b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);});}
''')
print('built')

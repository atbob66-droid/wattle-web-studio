#!/usr/bin/env python3
"""Generates site/*.html for Playsafe Fencing. Run: python3 source/build.py (from the lead folder)."""
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.playsafefencing.com.au/"
PHONE, PHONE_TEL = "1800 366 999", "tel:1800366999"
BR_PHONE, BR_TEL = "02 9533 2090", "tel:+61295332090"
EMAIL = "info@playsafefencing.com.au"
MAPS = "https://www.google.com/maps/search/?api=1&query=41+Lorraine+Street+Peakhurst+NSW+2210"

I = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
}
def ic(n): return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'

MARK = ('<svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="6" fill="#2d5640"/>'
        '<g fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"><path d="M6 6l7 7-7 7 7 7-7 7M20 6l7 7-7 7 7 7-7 7"/>'
        '<path d="M13 6l7 7-7 7 7 7-7 7M27 6l7 7-7 7 7 7-7 7" stroke-opacity=".55"/></g></svg>')

NAV = [("index.html","Home"),("fencing.html","Fencing"),("supplies.html","Supplies & colours"),
       ("projects.html","Projects"),("about.html","About"),("faq.html","FAQs"),("contact.html","Contact")]

def head(page, title, desc, extra=""):
    url = DOMAIN if page == "index.html" else DOMAIN + page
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
<meta name="theme-color" content="#2d5640">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@800&family=Karla:wght@400;700&display=swap" rel="stylesheet">
<link rel="preload" href="fonts/karla-400-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html">{MARK}<span class="brand-txt"><span class="brand-name">Playsafe Fencing</span><span class="brand-sub">Safety &middot; Security &middot; Service</span></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{ic("menu")}<span>Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul>{"".join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{t}</a></li>' for h, t in NAV)}</ul>
    </nav>
    <a class="btn btn-green head-call" href="{PHONE_TEL}">{ic("phone")}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
'''

def cta(h="Tell us about your fencing project", p="Free quotes for domestic, commercial, industrial and sporting projects. Call us, or send a few details and our team will get back to you as soon as possible."):
    return f'''<section class="cta">
  <div class="wrap cta-in">
    <div><h2>{h}</h2><p>{p}</p></div>
    <div class="btn-row"><a class="btn btn-light btn-lg" href="{PHONE_TEL}">{ic("phone")}Call {PHONE}</a><a class="btn btn-ink btn-lg" href="contact.html#quote">Request a free quote</a></div>
  </div>
</section>
'''

def foot():
    return f'''</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <p class="brand-name">Playsafe Fencing</p>
        <p>Fencing manufacture, supply, installation and hire for homes, industry, government, infrastructure and sport. A family business, trading since 1982.</p>
        <p>Playsafe Fencing Pty Ltd &middot; ABN 78 002 517 115<br>NSW Fencing Installation Licence No. 91049C</p>
      </div>
      <div>
        <h2>Visit</h2>
        <p>Peakhurst branch<br>41 Lorraine Street<br>Peakhurst NSW 2210</p>
        <p>Mon&ndash;Fri 7.00am&ndash;3.00pm<br>Closed public holidays</p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="{PHONE_TEL}">{PHONE}</a></li>
          <li><a href="{BR_TEL}">Branch {BR_PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="contact.html#quote">Request a free quote</a></li>
        </ul>
      </div>
      <div>
        <h2>Explore</h2>
        <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV[1:6])}<li><a href="privacy.html">Privacy policy</a></li></ul>
      </div>
    </div>
    <div class="foot-base"><span>&copy; 2026 Playsafe Fencing Pty Ltd</span><span>Serving Sydney and the greater Sydney region</span></div>
  </div>
</footer>
<nav class="callbar" aria-label="Quick contact"><a class="c1" href="{PHONE_TEL}">{ic("phone")}Call {PHONE}</a><a class="c2" href="contact.html#quote">{ic("doc")}Free quote</a></nav>
<script src="script.js" defer></script>
</body>
</html>
'''

def page_hero(eyebrow, h1, lead, crumb, extra=""):
    return f'''<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / {crumb}</p>
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>{extra}
  </div>
</section>
'''

def fig(src, alt, cap=None, tag=None, c=None, cls=""):
    t = f'<span class="tag" style="--c:{c}">{tag}</span>' if tag else ""
    fc = f'<figcaption>{cap}</figcaption>' if cap else ""
    return f'<figure class="{cls}">{t}<img src="images/{src}.jpg" alt="{alt}">{fc}</figure>'

def write(name, html):
    (SITE / name).write_text(html, encoding="utf-8")

# ------------------------------------------------------------------ HOME
ld = {
 "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
 "name": "Playsafe Fencing Pty Ltd", "alternateName": "Playsafe Fencing",
 "description": "Fencing manufacturer, supplier and installer: chainwire, tubular aluminium and steel, security, Colorbond, welded mesh, gates, sporting enclosures and temporary fencing hire.",
 "url": DOMAIN, "image": DOMAIN + "images/og-image.jpg", "logo": DOMAIN + "apple-touch-icon.png",
 "telephone": "+61 1800 366 999", "email": EMAIL, "foundingDate": "1982",
 "address": {"@type": "PostalAddress", "streetAddress": "41 Lorraine Street", "addressLocality": "Peakhurst", "addressRegion": "NSW", "postalCode": "2210", "addressCountry": "AU"},
 "areaServed": "Sydney metropolitan area and the greater Sydney region",
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "07:00", "closes": "15:00"}],
 "taxID": "78 002 517 115",
}
home = head("index.html",
  "Playsafe Fencing | Fencing Manufacturer, Supplies &amp; Installation, Peakhurst NSW",
  "Chainwire, tubular, security, Colorbond and sporting fencing, made to order, supplied and installed across Sydney since 1982. Peakhurst branch. Free quotes: 1800 366 999.",
  f'<script type="application/ld+json">{json.dumps(ld)}</script>\n')
home += f'''<section class="hero">
  <div class="wrap hero-in">
    <div>
      <p class="eyebrow">Fencing manufacturer &middot; Sydney</p>
      <h1>Safety, security <span>and service.</span></h1>
      <p class="lead">We manufacture, sell and install a large range of fencing products for households, industrial, commercial, government and infrastructure projects, at competitive prices.</p>
      <div class="btn-row">
        <a class="btn btn-green btn-lg" href="{PHONE_TEL}">{ic("phone")}Call {PHONE}</a>
        <a class="btn btn-line btn-lg" href="contact.html#quote">Request a free quote {ic("arrow")}</a>
      </div>
      <ul class="hero-facts">
        <li>{ic("check")}Free quotes</li>
        <li>{ic("check")}Made to your specifications</li>
        <li>{ic("check")}Powder coated in your colour</li>
      </ul>
    </div>
    <figure class="hero-pic">
      <img src="images/tubular-spear-panel-satin-black.jpg" alt="Satin black tubular fence panels with level spear tops set between face-brick piers">
      <figure class="hero-inset"><img src="images/chainwire-black-pvc-manufacture.jpg" alt="Black PVC-coated chainwire being woven on the machine"><figcaption>Black PVC chainwire, woven by Playsafe</figcaption></figure>
      <div class="stamp" aria-hidden="true"><small>Since</small><b>1982</b></div>
    </figure>
  </div>
</section>
<section class="trust" aria-label="Why Playsafe">
  <ul class="wrap">
    <li><b>Since 1982</b>Australian family business, run by Merv and Susan Just since 2001</li>
    <li><b>Licensed</b>NSW Fencing Installation Licence 91049C &middot; Qld Trade Contractor 1183863</li>
    <li><b>NSW Government</b>Pre-qualified Certified Contractor for fencing to NSW Government departments</li>
    <li><b>ISO certified</b>Integrated management system for quality, safety and environment</li>
  </ul>
</section>
<section class="section">
  <div class="wrap">
    <div class="sec-head split">
      <div><p class="eyebrow">Who we fence for</p><h2>From a backyard Colorbond fence to a rail corridor.</h2></div>
      <p class="lead">Our sales staff can help you find the best fencing solution to enhance the style, safety and security of your property, and our project team quotes and installs the big jobs.</p>
    </div>
    <div class="sectors">
      <article class="sector"><img src="images/aluminium-slat-gate-and-panel.jpg" alt="Charcoal aluminium horizontal slat gate and matching fence panel"><div class="sector-b"><h3>Homes</h3><ul><li>Colorbond</li><li>Pool fencing</li><li>Aluminium slats</li><li>Loop top</li><li>Timber</li><li>Hand rails &amp; balustrade</li><li>Pet enclosures</li></ul><a class="textlink" href="fencing.html#tubular">Residential fencing {ic("arrow")}</a></div></article>
      <article class="sector"><img src="images/security-gate-perforated-mesh.jpg" alt="Black crimped spear security gate with perforated mesh infill and electronic lock"><div class="sector-b"><h3>Commercial &amp; industrial</h3><ul><li>Tubular security</li><li>School fencing</li><li>Industrial enclosures</li><li>Industrial gates</li><li>Crimped spear</li><li>Welded mesh</li><li>Bollards</li></ul><a class="textlink" href="fencing.html#security">Security fencing {ic("arrow")}</a></div></article>
      <article class="sector"><img src="images/chainwire-fence-fauna-barrier.jpg" alt="Galvanised chainwire boundary fence with a fauna barrier along a grassy verge"><div class="sector-b"><h3>Construction &amp; infrastructure</h3><ul><li>Chainwire</li><li>Infrastructure fencing</li><li>358 welded mesh</li><li>Temporary fencing</li><li>Palisade</li><li>Razor &amp; barbed wire</li><li>Pedestrian fencing</li></ul><a class="textlink" href="fencing.html#chainwire">Infrastructure fencing {ic("arrow")}</a></div></article>
      <article class="sector"><img src="images/cricket-batting-cage.jpg" alt="Fully enclosed galvanised chainwire cricket batting cage on a sports ground"><div class="sector-b"><h3>Sport</h3><ul><li>Tennis courts</li><li>Cricket nets</li><li>Baseball dugouts</li><li>Golf screens</li><li>All-purpose courts</li><li>Sporting fields</li></ul><a class="textlink" href="fencing.html#sporting">Sporting enclosures {ic("arrow")}</a></div></article>
    </div>
  </div>
</section>
<section class="section dark">
  <div class="wrap">
    <div class="split-f">
      <div>
        <p class="eyebrow">What we do</p>
        <h2>We make it, sell it, install it and hire it.</h2>
        <p class="lead" style="color:#d5dbdb">Playsafe Fencing manufactures, sells, installs and hires fences and fencing materials across the Sydney metropolitan area and the greater Sydney region, and has installed major projects in other states of Australia.</p>
      </div>
      <figure class="pic"><span class="tag" style="--c:#1d1e1f">BS-CB &middot; Satin Black</span><img src="images/tubular-arched-spear-sliding-gate.jpg" alt="Satin black arched spear-top sliding gate across a home driveway"></figure>
    </div>
    <div class="verbs mt">
      <div class="verb"><h3>Made to order</h3><p>Chainwire, tubular steel and aluminium panels, all types of gates, posts and rails, hand rails and balustrading, made to your specifications.</p></div>
      <div class="verb"><h3>Supply</h3><p>Our staff advise, recommend and supply fencing for your domestic or commercial DIY project, and can recommend licensed fencing contractors in your area.</p></div>
      <div class="verb"><h3>Installation</h3><p>Industrial, commercial and sports projects: a free site consultation and safety inspection, then a quote. Specialists in chainwire and tubular security fencing.</p></div>
      <div class="verb"><h3>Hire</h3><p>Temporary fencing panels by the week, month or year, with delivery, installation and pickup included in the quote.</p></div>
    </div>
  </div>
</section>
<section class="section sand">
  <div class="wrap split-f rev">
    <div>
      <p class="eyebrow">Powder coated at Peakhurst</p>
      <h2>Your fence, in the colour you choose.</h2>
      <p>Our make-to-order tubular fencing in aluminium and steel is powder coated at our Peakhurst branch, in all powder-coating colours, to suit your project or match your existing hardware. We also keep most Colorbond posts, rails and sheets in stock.</p>
      <ul class="swatches" aria-label="Popular colours (screen colours are a guide only)">
        <li style="--c:#1d1e1f">BS-CB<span>Night Sky (Satin Black)</span></li>
        <li style="--c:#2f4a3a">EG-CB<span>Cottage Green</span></li>
        <li style="--c:#4e524f">GR-CB<span>Woodland Grey</span></li>
        <li style="--c:#cdbfa2">TC-CB<span>Paperbark</span></li>
        <li style="--c:#e6e3d6">OW-CB<span>Surf Mist</span></li>
        <li style="--c:#a1957f">RS-CB<span>Riversand</span></li>
      </ul>
      <a class="btn btn-ink" href="supplies.html#colours">See the full colour list {ic("arrow")}</a>
    </div>
    <figure class="pic tall"><span class="tag" style="--c:#cdbfa2">TC-CB &middot; Paperbark</span><img src="images/aluminium-louvre-gates-paperbark.jpg" alt="Paperbark-coloured aluminium slat louvre gates and panel beside a brick wall"></figure>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="sec-head split">
      <div><p class="eyebrow">Clients and projects</p><h2>Trusted on some of Sydney&rsquo;s biggest jobs.</h2></div>
      <p>Playsafe Fencing has been awarded numerous large public and private sector contracts, and is a fencing panel member to the NSW Government. A few of our major clients and projects:</p>
    </div>
    <ul class="clients short">
      <li><b>Abigroup Leighton JV</b><span>Western Sydney Orbital M7</span></li>
      <li><b>Lend Lease</b><span>Western Sydney Stadium fencing, Parramatta</span></li>
      <li><b>Sydney Trains</b><span>Rail corridor high security fencing, Lewisham to Summer Hill &amp; Newtown</span></li>
      <li><b>Blue Water JV</b><span>Sydney Desalination Plant, infrastructure security fencing</span></li>
      <li><b>K2RQ Alliance</b><span>Kingsgrove to Revesby Quadruplication rail fencing</span></li>
      <li><b>NSW Public Works</b><span>DET/DEC schools security fencing panel</span></li>
      <li><b>Transport for NSW</b><span>Roseville automatic gates and fencing</span></li>
      <li><b>University of Western Sydney</b><span>Perimeter fencing, Milperra, Parramatta South &amp; Penrith campuses</span></li>
      <li><b>Ku-ring-gai Municipal Council</b><span>Turramurra Golf &amp; Golden Jubilee Park baseball sport barrier screens</span></li>
    </ul>
    <p class="mt"><a class="btn btn-line" href="projects.html">All clients and project photos {ic("arrow")}</a></p>
    <figure class="quote light">
      <blockquote>We completed installing the fence yesterday, there were zero issues with the installation, all materials were there and as per the specifications. Very happy with the quality of the product, will definitely be using Playsafe Fencing again for our next site.</blockquote>
      <figcaption>&mdash; VT, by email to Terry at Playsafe Fencing</figcaption>
    </figure>
  </div>
</section>
<section class="section zinc">
  <div class="wrap visit">
    <div>
      <p class="eyebrow">Visit the showroom</p>
      <h2>Peakhurst branch</h2>
      <p class="lead">Serving the St George and Sutherland shires and all of Sydney. Our Caringbah and Minto sites have merged into Peakhurst, so this is the place to see us.</p>
      <p><b>Finding us:</b> turn off Boundary Road into Stanley Street and follow the road around until it becomes Lorraine Street.</p>
      <div class="btn-row"><a class="btn btn-ink" href="{MAPS}">{ic("pin")}Get directions</a><a class="btn btn-line" href="contact.html">All contact details</a></div>
    </div>
    <div class="card">
      <dl class="dl">
        <div><dt>{ic("pin")}</dt><dd><span class="k">Address</span>41 Lorraine Street, Peakhurst NSW 2210</dd></div>
        <div><dt>{ic("phone")}</dt><dd><span class="k">Phone</span><a href="{PHONE_TEL}">{PHONE}</a> &middot; branch <a href="{BR_TEL}">{BR_PHONE}</a></dd></div>
        <div><dt>{ic("mail")}</dt><dd><span class="k">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
        <div><dt>{ic("clock")}</dt><dd><span class="k">Open</span>Monday to Friday, 7.00am &ndash; 3.00pm<br>Closed on public holidays</dd></div>
      </dl>
    </div>
  </div>
</section>
''' + cta() + foot()
write("index.html", home)

# ------------------------------------------------------------------ FENCING
def prod(id_, eyebrow, h2, body, figs):
    return f'''<section class="prod" id="{id_}">
  <div class="wrap prod-in">
    <div><p class="eyebrow">{eyebrow}</p><h2>{h2}</h2>{body}</div>
    <div class="mosaic">{"".join(figs)}</div>
  </div>
</section>
'''
F = head("fencing.html", "Fencing Types | Tubular, Security, Chainwire, Colorbond &amp; Sporting | Playsafe Fencing",
  "Tubular aluminium and steel, pool, security, chainwire, Colorbond, welded mesh and 358 fencing, gates, enclosures, sporting enclosures and temporary fencing hire in Sydney.")
F += page_hero("Fencing &amp; installation", "Every kind of fence, made to suit the job.",
  "Playsafe Fencing manufactures, supplies, installs and hires fencing for domestic, commercial, industrial, government and sporting projects. Installation is carried out to customer specifications and Australian Standards.",
  "Fencing", '''
    <ul class="jump" aria-label="Jump to a fence type">
      <li><a href="#tubular">Tubular &amp; pool</a></li><li><a href="#security">Security</a></li><li><a href="#chainwire">Chainwire</a></li><li><a href="#colorbond">Colorbond</a></li><li><a href="#mesh">Welded mesh &amp; 358</a></li><li><a href="#gates">Gates</a></li><li><a href="#enclosures">Enclosures</a></li><li><a href="#sporting">Sporting</a></li><li><a href="#pedestrian">Pedestrian</a></li><li><a href="#temporary">Temporary hire</a></li>
    </ul>''')
F += prod("tubular", "Tubular aluminium &amp; steel", "Tubular and pool fencing",
  '''<p>Tubular steel and aluminium are a popular choice for pool fencing and for domestic, commercial and industrial fencing. We manufacture tubular fencing panels and products in steel and aluminium to your specifications.</p>
  <ul class="specs">
    <li><b>Pool fencing</b> manufactured to the Australian Standard for pool fencing, AS1926</li>
    <li><b>Standard panels in stock</b> in flat top and loop top, plus standard square posts in galvanised and popular powder-coat colours</li>
    <li><b>Aluminium slats</b>: horizontal and vertical slat panels, gates, privacy screens and open/close louvres</li>
    <li><b>Powder coated</b> in the colour of your choice at our own facility at Peakhurst</li>
    <li><b>Imported aluminium flat top panels</b> at competitive prices; ask us for details</li>
  </ul>
  <p><a class="textlink" href="supplies.html#colours">Our standard colours ''' + ic("arrow") + '''</a></p>''',
  [fig("tubular-arched-double-gate","Satin black arched tubular double gate with spear tops","Arched double gate","BS-CB &middot; Satin Black","#1d1e1f"),
   fig("aluminium-slat-louvres","Close-up of aluminium slat louvres shown half open and half closed","Aluminium slats, open and closed louvres"),
   fig("aluminium-vertical-slat-panel-grey-ridge","Grey aluminium vertical slat panel beside a garden","Vertical slat panel, Grey Ridge"),
   fig("tubular-flat-top-playground","Grey flat top tubular fence and gate around a public playground","Flat top, public playground"),
   fig("tubular-looptop-panels","White loop top tubular fence panels around a garden bed","Loop top panels")])
F += prod("security", "Commercial &amp; industrial", "Tubular security fencing",
  '''<p>We manufacture and supply industrial and commercial tubular security fencing to suit customer specifications, for school security fencing, rail infrastructure, industrial factories, sporting and community facilities and aged care facilities.</p>
  <h3>Typical specifications</h3>
  <ul class="specs">
    <li>2.1m high x 2.4m wide speartop (40x40x1.6mm rails, 25x25x1.2mm pickets @ 140mm centres)</li>
    <li>2.1 or 2.4m high x 2.4m wide speartop (40x40x2.5mm rails, 25x25x2.0mm pickets @ 125mm centres)</li>
    <li>65x65x2.5mm posts @ 3m long; 65x65x3.0mm posts @ 3.0m &amp; 3.3m long</li>
    <li>Standard 1.3m single and 4.0m double gates; Broadhurst lock housing</li>
  </ul>
  <p>Panels and fittings can be supplied for DIY projects, or we can install the completed fence on your site.</p>''',
  [fig("security-fencing-school-satin-black","Satin black tubular school security fence along a garden bed","School security fencing, satin black","BS-CB &middot; Satin Black","#1d1e1f"),
   fig("security-sliding-double-gates","Black tubular security fence with sliding double gates across a driveway","Sliding double gates"),
   fig("security-heavy-duty-rail","Green crimped spear security fence with heavy duty rail","Crimped spear, heavy duty rail"),
   fig("security-gate-entry","Black crimped spear security gate entry at a building","Crimped spear gate entry"),
   fig("security-flat-top-enclosure","Black flat top tubular industrial enclosure","Flat top industrial enclosure")])
F += prod("chainwire", "Woven by Playsafe", "Chainwire fencing",
  '''<p>Chainwire (also called chainlink, chainmesh, cyclone or diamond mesh) is economical, flexible and see-through: ideal for enclosures, sporting fields, bushland, undulating land and long distances. We manufacture chainwire in standard stock sizes and make it to order for special applications.</p>
  <p><b>Cable design</b> fences use round posts and chainwire held by tie wire and strands of straining wire. <b>Top and bottom rail</b> fences use round posts and rails joined with fittings.</p>
  <h3>Typical fence specifications</h3>
  <ul class="specs">
    <li><b>Sporting field or playground:</b> 1500mm plain top, top and bottom rail, 1500x50x2.5 black PVC chainwire</li>
    <li><b>Internal garage enclosure:</b> 1800mm plain top, top and bottom rail, heavy galvanised chainwire</li>
    <li><b>Boundary / infrastructure:</b> 1800mm plain top, cable design, 3.15mm cable wire</li>
    <li><b>Factory fence:</b> 1800mm + 300mm barbed top, top and bottom rail, 3 rows of barbed wire</li>
    <li><b>Commercial / factory:</b> 1800mm + 300mm barbed top, cable design, 3 rows of barbed wire</li>
  </ul>
  <p>All with 32nb intermediate posts, 50nb corner posts and 1.57mm tie wire. Supplied for DIY or installed on your site. <a href="supplies.html#chainwire-rolls">Chainwire roll sizes</a>.</p>''',
  [fig("chainwire-fence-1200-black","Black PVC chainwire fence with top and bottom rails along a park","1200 high, black, top and bottom rails"),
   fig("chainwire-fence-galv-rails","Galvanised chainwire fence with rails and a gate beside a car park","1800 high galvanised, rails"),
   fig("chainwire-fence-cable-barbed","Black chainwire cable design fence with barbed wire on Y posts","Cable design with barbed top"),
   fig("chainwire-fence-black-shade","Black chainwire fence with barbed top and black shade cloth on a retaining wall","Barbed top with black shade cloth"),
   fig("chainwire-fence-insulation-panel","Galvanised chainwire fence with an insulation panel beside rail lines","Insulation panel")])
F += prod("colorbond", "Genuine Colorbond steel", "Colorbond fencing",
  '''<p>Colorbond fencing is cost effective, low maintenance, weatherproof and fireproof, with a high level of privacy and a big range of colours. We stock and resell genuine Colorbond steel fencing components supplied by Metroll and BlueScope Lysaght. Not all coloured steel fencing is genuine Colorbond, and ours is.</p>
  <h3>Choose your profile</h3>
  <ul class="specs">
    <li><b>Old style (MetTrim):</b> the traditional profile, long flat valleys followed by short peaks</li>
    <li><b>New style (MetZag):</b> a zigzag sheet that looks the same from either side</li>
    <li><b>MetLine:</b> the same both sides, with a pattern like a traditional timber lapped fence</li>
  </ul>
  <p>Standard Metroll panels are 2400 wide x 1800 high, and standard heights are 1500, 1800 and 2100. Our Metroll Colorbond fences have a ten-year warranty guaranteed by BlueScope. Colorbond can be a DIY project too.</p>''',
  [fig("colorbond-old-style-grey-ridge","Grey Colorbond old style fence beside a brick house and conifer","Old style, Grey Ridge","GR-CB &middot; Woodland Grey","#4e524f"),
   fig("colorbond-fence-complete","Long green-grey Colorbond fence along a new kerb","Completed boundary fence"),
   fig("colorbond-fence-carpark","Cream Colorbond fence and gate along a car park","Fence and gate, car park")])
F += prod("mesh", "Anti-climb", "Welded mesh and 358 security mesh",
  '''<p>We supply and install welded mesh and welded mesh fencing. Welded mesh varies with the gauge of the wire and the aperture between the wires. Some panels are pool safe, others are designed for high security anti-climb use, and some have rolled edges top and bottom for safety. Welded mesh is also used for enclosures and internal partitioning.</p>
  <div class="note"><p><b>358 security mesh</b> is made from 4mm wire with a 71mm x 9mm aperture. It is difficult to climb, difficult to cut with hand tools and difficult to pass items through, giving high security with low visual impact on the surrounding landscape.</p></div>''',
  [fig("welded-mesh-358-gate","Black 358 welded security mesh double gate with automatic opener","358 welded mesh gate"),
   fig("welded-mesh-fencing","Galvanised welded mesh fence along a footpath","Welded mesh fencing"),
   fig("welded-mesh-bike-enclosure","Welded mesh bike enclosure under cover","Welded mesh bike enclosure")])
F += prod("gates", "Swing &amp; sliding", "Gates",
  '''<p>We manufacture all types of gates, to match any of our fences: tubular, slat, chainwire, welded mesh and security gates, single, double and sliding, for homes, schools, playgrounds and industrial sites.</p>
  <p>Ask us about gate hardware and fittings, including locks and latches from major suppliers.</p>''',
  [fig("gate-security-mesh-willow","Green security gate with mesh infill at a garden entry","Security gate with mesh, Willow","WW-CB &middot; Willow","#6f7a5d"),
   fig("gate-school-security-mesh","Black school security single gate with mesh infill","School security single gate"),
   fig("gate-playground-satin-black","Satin black security double gates at a playground","Playground gates, satin black"),
   fig("gate-welded-mesh","Welded mesh double gate across a sports field entry","Welded mesh gate")])
F += prod("enclosures", "Industrial, commercial &amp; domestic", "Enclosures and partitions",
  '''<p>We manufacture, supply and install enclosures and partitions for a broad range of uses. Enclosures are often built as barriers around high-risk equipment such as water and services equipment, and as dog or cat runs that let animals enjoy the outdoors safely.</p>
  <p>Internal partitions are security enclosures in warehouses, factories or garages. Chainwire partitions are often used for pallet racking safety, partitioning and secure storage.</p>''',
  [fig("enclosure-utility-screen","Gull grey aluminium slat utility screen around services equipment","Utility screen slats","GG-CB &middot; Gull Grey","#a8aba7"),
   fig("enclosure-fire-hydrant","Black chainwire enclosure around a red fire hydrant booster","Fire hydrant enclosure"),
   fig("enclosure-bike-cage","Galvanised mesh bike storage enclosure","Bike enclosure"),
   fig("enclosure-galvanised-utility","Galvanised steel utility enclosure with gates","Galvanised steel utility enclosure")])
F += prod("sporting", "Courts, nets &amp; screens", "Sporting enclosures",
  '''<p>We manufacture, supply and install fencing, barriers and enclosures for a wide range of sports: tennis courts, futsal and all-purpose courts, sporting field enclosures, golf screens, football screens and cricket and baseball enclosures. We also install and repair them.</p>
  <ul class="specs"><li>Tennis courts and all-purpose courts</li><li>Cricket practice nets and fully enclosed batting cages</li><li>Baseball dugouts, batting cages and screens</li><li>Golf and sport barrier screens</li><li>Timber arris rail fences for parks and ovals</li></ul>''',
  [fig("baseball-screen-galvanised","Tall galvanised chainwire baseball screens on a diamond","Baseball screens, galvanised"),
   fig("cricket-practice-nets","Green PVC chainwire cricket practice nets with synthetic pitches","Cricket practice nets, green PVC"),
   fig("baseball-dugout-and-screen","Baseball dugout with roof and black chainwire screen","Baseball dugout and screen"),
   fig("futsal-courts","Futsal courts enclosed in black chainwire fencing","Futsal courts"),
   fig("timber-arris-fence","Timber arris rail fence along a park path","Timber arris fence")])
F += prod("pedestrian", "Roads &amp; footpaths", "Pedestrian fencing",
  '''<p>Pedestrian fencing is a safety barrier that directs pedestrian traffic and improves safety. It has an anti-climb design and staggered pickets so motorists and pedestrians approaching from opposite sides can see each other, and the panels are engineered to withstand impact loads. Designs are generally specified by the roads and transport authority.</p>''',
  [fig("pedestrian-fencing","Black pedestrian safety fencing along a footpath beside a road","Pedestrian fencing"),
   fig("park-safety-handrails","Galvanised safety handrail along a bush walking track","Park safety handrails")])
F += prod("temporary", "Sell, hire &amp; install", "Temporary fencing",
  '''<p>We manufacture, supply and hire temporary fencing panels. Our hire panels are 1890mm high by 3000mm wide and adapt to most sites.</p>
  <ul class="specs">
    <li><b>Type 2 system (for sale):</b> chainwire panels with metal feet</li>
    <li><b>Type 3 system (for hire):</b> chainwire panels with concrete bases</li>
    <li><b>Hire by the week, month or year</b>; quotes include delivery, installation and pickup</li>
    <li><b>In-ground temporary fencing</b> installed too</li>
  </ul>
  <div class="note"><p>Panels covered in shade cloth should be reinforced with additional bracing.</p></div>''',
  [fig("temporary-fencing-panels","Temporary chainwire fence panels with green shade cloth around a site","Temporary panels with shade cloth"),
   fig("temporary-fencing-inground","In-ground temporary chainwire fencing along a building site","In-ground temporary fencing"),
   fig("temporary-fence-panels","Temporary fence panels on bases beside a footpath","Temporary fence panels")])
F += cta("Not sure which fence you need?", "Tell us what the fence is for and where it's going. Our staff can discuss and recommend fencing alternatives to suit your security and safety needs.") + foot()
write("fencing.html", F)

# ------------------------------------------------------------------ SUPPLIES
colours = [("BG","Black Gloss",""),("BS-CB","Night Sky / Eclipse (Satin Black)",""),("BW-CB*","Picton Green / Brushwood",""),("BY-CB*","Boundary / Bowral Brown",""),("CH","Charcoal",""),("DE-CB","Dune / Seedpod / Birch",""),("DN-CB*","Domain / Primrose",""),("EG-CB*","Cottage Green / Evergreen / Caulfield Green",""),("ES-CB*","Estate / Ironbark",""),("G","Galvanised",""),("GG-CB","Snowgum / Gull Grey / Shale Grey",""),("GH-CB","Haze / Armour Grey / Windspray",""),("GR-CB*","Woodland Grey / Grey Ridge / Slate Grey",""),("GS-CB","Grey Stone",""),("HE-CB","Hedge / Ocean Green",""),("HG-CB","Heritage Green",""),("HV-CB","Harvest / Wheat",""),("IS-CB","Dark Ash / Ironstone / Blue Rock",""),("MB-CB","Bluestone / Mountain Blue / Deep Ocean",""),("MC-CB","Plateau / Mocha / Jasper",""),("ML-CB","Bush Plum / Merlot / Loft",""),("MM-CB","Monument / Shadow / Coke",""),("MW-CB*","Pale Eucalypt / Meadow / Mist Green",""),("OW-CB","Surf Mist / Frost / Off White",""),("PW","Pearl White",""),("RH-CB","Headland / Autumn Red / Colonial Red",""),("RO-CB","Manor Red / Red Oak / Heritage Red",""),("RS-CB*","Riversand / Beige / Stone",""),("SB-CB","Sandhurst / Sandbank / Sandstone",""),("SS-CB*","Evening Haze / Summershade / Mossvale Sand",""),("TC-CB*","Paperbark / Terrace / Merino",""),("TT-CB","Bushland / Teatree / Gunmetal Green",""),("WC-CB","Weathered Copper / Coppice",""),("WW-CB*","Wilderness / Willow / Rivergum Green","")]
rows = "".join(f'<tr><td><code>{c}</c' + f'ode></td><td>{n}</td><td>{"<span class=star>Usually in stock</span>" if c.endswith("*") else ("Colorbond" if "CB" in c else "Powder coat")}</td></tr>' for c, n, _ in colours)
S = head("supplies.html", "Fencing Supplies, Chainwire, Wire, Timber &amp; Colours | Playsafe Fencing Peakhurst",
  "Chainwire rolls, wire, barbed and razor wire, posts, rails and panels, timber, hardware and Colorbond components, plus our powder-coat and Colorbond colour list. Peakhurst NSW.")
S += page_hero("Materials &amp; supplies", "Fencing materials for trade and DIY.",
  "We stock posts, rails, panels, hardware and fittings for most styles of fencing, and deliver to all areas around Sydney and the greater Sydney area. Call ahead to check stock.",
  "Supplies &amp; colours", '''
    <ul class="jump" aria-label="Jump to a section">
      <li><a href="#chainwire-rolls">Chainwire rolls</a></li><li><a href="#wire">Wire</a></li><li><a href="#posts">Posts, rails &amp; panels</a></li><li><a href="#timber">Timber</a></li><li><a href="#hardware">Hardware</a></li><li><a href="#colours">Colours</a></li>
    </ul>''')
S += prod("chainwire-rolls", "Made by Playsafe", "Chainwire rolls",
  '''<p>Chainwire is a woven fabric of galvanised or PVC-coated steel wire (usually black or green), woven into a zigzag to form the diamond pattern and wound into rolls. We manufacture standard stock sizes and make to order.</p>
  <ul class="specs">
    <li><b>Wire gauge:</b> 2.24mm to 4.00mm. Thinner wire for light duty or temporary use; heavy duty jobs like cricket nets need thicker wire</li>
    <li><b>Finish:</b> heavily galvanised, or black or green PVC coated</li>
    <li><b>Ends:</b> knuckled both ends, or knuckled one end and barbed the other</li>
    <li><b>Height:</b> 450mm to 3600mm (normally 300mm steps between 600 and 2400mm)</li>
    <li><b>Diamond size (aperture):</b> standard 50mm, from 25mm to 60mm</li>
    <li><b>Roll length:</b> 8m, 10m or 15m. Taller, heavier rolls are shorter to limit their weight</li>
  </ul>''',
  [fig("chainwire-black-pvc-manufacture","Black PVC chainwire coming off the weaving machine","Black PVC chainwire on the machine"),
   fig("chainwire-galvanised-barbed-end","Rolled galvanised chainwire with barbed ends","Galvanised, barbed end"),
   fig("chainwire-galvanised-knuckled-end","Rolled galvanised chainwire with knuckled ends","Galvanised, knuckled end")])
S += prod("wire", "Sold by the kilo &amp; the roll", "Wire and wire products",
  '''<h3>Wire (by the kilogram, 15kg minimum)</h3>
  <ul class="specs"><li>1.57mm heavy galvanised, green and black PVC (tie wire)</li><li>2.24mm standard galvanised</li><li>2.50mm heavy galvanised, green and black PVC</li><li>3.15mm heavy galvanised, green and black PVC (cable straining wire)</li><li>4.00mm heavy galvanised</li></ul>
  <h3>Coils, barbed and razor wire</h3>
  <ul class="specs"><li>1.57mm tie wire coils: 150m and 500m heavy galvanised; 100m and 200m green and black PVC</li><li>PVC barbed wire, made by Playsafe: 200m green rolls in stock; 200m black on special order</li><li>500m rolls galvanised barbed wire</li><li>Razor wire: flat looped, concertina and single unclipped</li></ul>''',
  [fig("wire-galvanised","Coils of galvanised wire","Galvanised wire"),
   fig("wire-black-pvc","Coils of black PVC coated wire","Black PVC wire"),
   fig("wire-barbed","Rolls of galvanised barbed wire","Barbed wire")])
S += f'''<section class="prod" id="posts">
  <div class="wrap prod-in">
    <div><p class="eyebrow">Made to size</p><h2>Posts, rails and panels</h2>
      <p>We supply round tube posts and rails, and square tubular steel and aluminium posts, in standard sizes and cut to size. Call us to discuss a full fencing system or just the posts, rails, panels or fittings.</p>
      <ul class="specs"><li><b>Round pipe:</b> 25nb to 80nb as standard for posts and rails (pipe posts and rail from 25nb to 100nb stocked for chainwire)</li><li><b>Square posts:</b> 50mm and 65mm square as standard</li><li><b>Colorbond:</b> genuine Metroll posts, rails and sheets in popular colours</li></ul>
    </div>
    <div id="hardware"><p class="eyebrow">Locks, latches &amp; fittings</p><h2>Hardware and fittings</h2>
      <p>We stock a wide range of fencing hardware and fittings from major suppliers such as Downee RMD, D&amp;D Technologies, Vater Elgate and more. Aluminium and galvanised steel products can be finished in a range of popular colours to suit your fence.</p>
      <div class="note"><p>Standard flat top aluminium panels in Satin Black and Colorbond panels in most popular colours and styles are kept in stock. Other styles and sizes vary, so it's wise to call and check.</p></div>
    </div>
  </div>
</section>
<section class="prod" id="timber">
  <div class="wrap prod-in">
    <div><p class="eyebrow">Hardwood &amp; treated pine</p><h2>Timber fencing</h2>
      <p>We supply and stock hardwood and treated pine timber fencing products and fittings. Typical fences: standard 1800mm paling fence in hardwood or treated pine, 1800mm lapped, and 1800mm lapped and capped.</p>
      <ul class="specs">
        <li><b>Timber posts</b> (wet sawn, in-ground): 2400 and 3000 high in 100x100, 125x75 and 150x50mm</li>
        <li><b>Morticed posts</b> 2400 high: 150x50mm for 2 rail 1.5m or 3 rail 1.8m fences; 125x75mm for 3 rail 1.8m and lapped and capped fences</li>
        <li><b>Steel posts</b> 50x50mm or 65x65mm in standard lengths</li>
        <li><b>Rougher header</b> rails 70x45mm x 4800mm (kiln dried); posts (H4) 90x90mm in 1500, 1800 and 2100mm</li>
        <li><b>Palings</b> 100x16mm in 1500, 1800 and 2100mm, chipped or unchipped</li>
        <li><b>Pickets</b> 70x20mm in Acorn, Windsor and Colonial styles</li>
        <li><b>Sleepers</b> H4 in-ground, 2400 and 3000 long in 150x50 and 200x50mm</li>
        <li><b>Treated pine capping</b> in 5400mm lengths; Z brackets and timber rail brackets</li>
      </ul>
    </div>
    <div class="mosaic">{fig("timber-arris-fence-2","Timber arris rail fence with black chainwire infill along a car park","Timber arris rail fence")}{fig("aluminium-gate-panel-domain","Cream aluminium gate and panel beside a timber cottage","Aluminium gate and panel, Domain")}{fig("aluminium-slat-privacy-screen","Off-white aluminium slat privacy screen","Slat privacy screen, Off White")}</div>
  </div>
</section>
<section class="section sand" id="colours">
  <div class="wrap">
    <div class="sec-head split">
      <div><p class="eyebrow">Colorbond &amp; powder coat</p><h2>Colours</h2></div>
      <div><p>We keep a large range of Colorbond posts, rails and sheets in stock. Codes ending in CB are Colorbond colours; those marked <span class="star">usually in stock</span> are the most common and are normally on the shelf. Other colours may be in stock or ordered especially for your project, and not every Colorbond roofing colour comes in the fencing range.</p>
      <p>Our make-to-order tubular fencing in aluminium and steel is powder coated at Peakhurst, and we paint the popular colours below regularly. Ask the branch about lead times. Colours vary on different screens, so check the <a href="https://colorbond.com/colours">Colorbond colour website</a> or see a sample.</p></div>
    </div>
    <div class="tbl-wrap"><table class="tbl"><caption class="muted" style="text-align:left;padding:.6rem .9rem">Colour codes used on Playsafe quotes and orders</caption><thead><tr><th scope="col">Code</th><th scope="col">Colour</th><th scope="col">Notes</th></tr></thead><tbody>{rows}</tbody></table></div>
  </div>
</section>
''' + cta("Need materials for a DIY job?", "Call ahead and we'll check stock, cut to size and have it ready. We deliver to all areas around Sydney.") + foot()
write("supplies.html", S)

# ------------------------------------------------------------------ PROJECTS
clients = [("Abigroup Leighton JV","Western Sydney Orbital M7"),("ADCO","PLC Pymble Ladies College, The Centenary Project"),("Arenco","South Sydney Freight Line fencing"),("AW Edwards","Epping to Chatswood Rail Line"),("Blue Water JV","Sydney Desalination Plant, infrastructure security fencing"),("Bulkwater Alliance","Cotter Dam, construction fencing"),("Camden Council","Birriwa Reserve fencing"),("Campbelltown City Council","Fencing panel"),("City of Botany Bay Council","Sydney Airport fencing"),("Delfin Lend Lease","ADI St Marys redevelopment, chainwire marsupial containment fencing"),("DEC, Department of Communities","School fencing, boundary and maintenance"),("ETTT Alliance","Epping to Thornleigh Third Track rail corridor fencing"),("Gartner Rose","Train station upgrades at Liverpool and Newtown"),("Fulton Hogan Constructions","Majura Parkway road fencing"),("Integral Energy","Hoxton Park Substation, high security fencing"),("Hansen Yuncken","Endeavour Energy Unanderra"),("John Holland","Holsworthy Army Base SOWA; Desalination Plant Kurnell"),("Lend Lease","Western Sydney Stadium fencing, Parramatta"),("K2RQ Alliance","Kingsgrove to Revesby Quadruplication rail fencing"),("Ku-ring-gai Municipal Council","Turramurra Golf &amp; Golden Jubilee Park baseball sport barrier screens"),("NSW Public Works","DET/DEC schools security fencing panel"),("NSRU Alliance","North Strathfield Rail Underpass fencing"),("Richard Crookes Constructions","Glenmore Park, Lewisham and The Ponds schools fencing"),("University of Western Sydney","Perimeter fencing, Milperra, Parramatta South &amp; Penrith campuses"),("RTA","Sydney fencing maintenance panel"),("SunWater","Burdekin Haughton barrier fencing"),("Strathfield Council","Sports ground fencing"),("Sydney Trains","Rail corridor high security fencing, Lewisham to Summer Hill &amp; Newtown"),("Sydney Water","Canal fencing"),("TAFE NSW","Security fencing, Randwick and Enmore"),("Transport for NSW","Roseville automatic gates and fencing"),("Transurban","M2 corridor, industrial and residential fencing"),("Wyong Shire Council","Bateau Bay sport barrier baseball screens &amp; park fencing")]
def gal(title, link, items):
    lis = "".join(f'<li>{fig(s, a, c, cls="big" if n == 0 else "")}</li>'.replace('<li><figure class="big">', '<li class="big"><figure>') for n, (s, a, c) in enumerate(items))
    return f'<section class="gal-group"><div class="wrap"><div class="gal-head"><h2>{title}</h2><a class="textlink" href="{link}">About this fencing {ic("arrow")}</a></div><ul class="gal">{lis}</ul></div></section>\n'
P = head("projects.html", "Projects &amp; Clients | Fencing Photos | Playsafe Fencing Sydney",
  "Photos of Playsafe Fencing jobs, from homes and schools to rail corridors and sports grounds, and some of our major clients: Sydney Trains, Lend Lease, John Holland, TAFE NSW and more.")
P += page_hero("Clients &amp; projects", "Fences we&rsquo;ve made and installed.",
  "From a home's front gate to the Western Sydney Orbital, here is a selection of our work and some of the organisations we have fenced for.", "Projects")
P += gal("Tubular &amp; aluminium", "fencing.html#tubular", [
  ("tubular-spear-panel-satin-black","Satin black level spear tubular panels between brick piers","Level spear panel infill, satin black"),
  ("tubular-arched-spear-sliding-gate","Satin black arched spear sliding gate across a driveway","Arched spear sliding gate"),
  ("tubular-arched-entry-gate","Black arched tubular entry gate in a front garden","Arched entry gate"),
  ("aluminium-horizontal-slats-satin-black","Satin black aluminium horizontal slats with a garden plant","Horizontal slats, satin black"),
  ("utility-screen-slats-gull-grey","Gull grey utility screen slats around equipment","Utility screen slats, Gull Grey"),
  ("aluminium-horizontal-slats","Charcoal aluminium horizontal slat gate between rendered piers","Aluminium horizontal slats"),
  ("tubular-looptop-gate","Black loop top tubular gate at a station entry","Loop top gate"),
  ("tubular-arched-double-gate","Satin black arched tubular double gate","Arched double gate"),
  ("aluminium-gate-panel-domain","Cream aluminium gate and panel beside a timber cottage","Aluminium gate and panel, Domain")])
P += gal("Security &amp; schools", "fencing.html#security", [
  ("security-fencing-rail-corridor","Black tubular security fence on a brick wall along a rail corridor footpath","Security fencing, rail corridor"),
  ("security-crimped-spear","Black crimped spear security fence beside a building","Crimped spear"),
  ("security-gate-perforated-mesh","Black security gate with perforated mesh and electronic lock","Single gate with perforated mesh"),
  ("security-sliding-double-gates","Black security fence with sliding double gates","Sliding double gates"),
  ("security-heavy-duty-rail","Green crimped spear security fence with heavy duty rail","Crimped spear, heavy duty rail")])
P += gal("Chainwire &amp; infrastructure", "fencing.html#chainwire", [
  ("chainwire-fence-fauna-barrier","Galvanised chainwire fence with fauna barrier along a verge","1500 high, top rail, fauna barrier"),
  ("chainwire-fence-galv-boundary","Galvanised chainwire boundary fence down a slope","Galvanised boundary fence"),
  ("chainwire-fence-black-rails","Black chainwire fence with top and bottom rails beside a car park","Black, top and bottom rails"),
  ("gate-chainwire-sliding","Galvanised chainwire sliding gate across a driveway","Chainwire sliding gate"),
  ("chainwire-fence-insulation-panel","Galvanised chainwire fence with an insulation panel beside rail lines","Insulation panel")])
P += gal("Sport", "fencing.html#sporting", [
  ("cricket-batting-cage","Fully enclosed galvanised chainwire cricket batting cage","Cricket batting cage, fully enclosed"),
  ("tennis-courts","Tennis courts with tall chainwire fencing","Tennis courts"),
  ("cricket-field-enclosure","White picket cricket field enclosure","Cricket field enclosure"),
  ("baseball-dugout","Baseball dugout with chainwire front","Baseball dugout"),
  ("baseball-screens","Tall black chainwire baseball screens","Baseball screens"),
  ("futsal-courts","Futsal courts with black chainwire fencing","Futsal courts"),
  ("baseball-dugout-and-screen","Baseball dugout with roof and black chainwire screen","Baseball dugout and screen"),
  ("cricket-practice-nets","Green PVC chainwire cricket practice nets","Cricket practice nets"),
  ("timber-arris-fence","Timber arris rail fence along a park path","Timber arris fence")])
P += gal("Enclosures, mesh &amp; temporary", "fencing.html#enclosures", [
  ("enclosure-fire-hydrant","Black chainwire fire hydrant enclosure","Fire hydrant enclosure"),
  ("enclosure-storage-cage","Chainwire storage cage inside a warehouse","Chainwire storage cage"),
  ("enclosure-industrial","Black tubular industrial enclosure around pipework","Industrial enclosure"),
  ("colorbond-fence-boundary","Pale Colorbond fence with shrubs","Colorbond boundary fence"),
  ("temporary-fencing-panels","Temporary fence panels with shade cloth","Temporary fencing panels")])
P += f'''<section class="section">
  <div class="wrap">
    <div class="sec-head split"><div><p class="eyebrow">Major clients</p><h2>Some of our major clients and projects</h2></div><p>Playsafe Fencing is pre-qualified as a Certified Contractor for fencing to NSW Government departments, and has worked for builders, councils, utilities and transport authorities across NSW and beyond.</p></div>
    <ul class="clients">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in clients)}</ul>
  </div>
</section>
''' + cta("Tendering or planning a project?", "Our project estimators quote installation of industrial, commercial and sports fencing, with a free site consultation and safety inspection first.") + foot()
write("projects.html", P)

# ------------------------------------------------------------------ ABOUT
A = head("about.html", "About Playsafe Fencing | Family Business Since 1982, Licences &amp; Accreditation",
  "Playsafe Fencing is a privately owned Australian family business, trading since 1982 and run by Merv and Susan Just since 2001. History, licences, insurances, accreditations and memberships.")
A += page_hero("About us", "An Australian family fencing business since 1982.",
  "Playsafe Fencing Pty Ltd is privately owned, and has traded successfully as a fencing manufacturer and installation company since it was incorporated in 1982. Today it is run by Merv and Susan Just, who acquired the company in November 2001.", "About")
A += f'''<section class="section">
  <div class="wrap split-f">
    <div>
      <p class="eyebrow">Our history</p>
      <h2>More than a century of chainwire behind us.</h2>
      <ol class="timeline">
        <li><b>1902</b><p>Scottwire Industries, owned by the Scott family, begins manufacturing chainwire and wire products in Sydney. Playsafe later acquired Scottwire and brought its operations into the business.</p></li>
        <li><b>1982</b><p>Playsafe Fencing is incorporated, trading as a fencing manufacturer and installer.</p></li>
        <li><b>2001</b><p>Merv and Susan Just acquire the company in November.</p></li>
        <li><b>2003</b><p>All Steel Fencing Pty Ltd merges with Playsafe Fencing in March, to provide quality products and services to the fencing installation industry.</p></li>
        <li><b>2006</b><p>Playsafe buys Peak Fencing Supplies in June, growing in Sydney&rsquo;s south and south-east and adding tubular, timber, metal privacy fencing and powder coating.</p></li>
        <li><b>2010</b><p>Milperra operations move to a modern factory at Minto in June.</p></li>
        <li><b>Today</b><p>Our Caringbah (2018) and Minto (2025) sites have merged into our Peakhurst branch at 41 Lorraine Street.</p></li>
      </ol>
    </div>
    <figure class="pic tall sticky"><img src="images/chainwire-black-pvc-manufacture.jpg" alt="Black PVC chainwire being woven on a Playsafe machine"><figcaption class="muted">Chainwire has been part of the business since Scottwire&rsquo;s first rolls in 1902.</figcaption></figure>
  </div>
</section>
<section class="section zinc">
  <div class="wrap">
    <div class="sec-head split"><div><p class="eyebrow">Quality, safety &amp; environment</p><h2>An integrated, certified management system</h2></div><p>Playsafe Fencing has an Integrated Management System for Quality, Workplace Health and Safety and Environment, certified under ISO and Australian Standards.</p></div>
    <div class="badges">
      <div class="badge"><b>ISO 9001 Quality</b><p>Committed to quality in our products and services. We have been awarded numerous large public and private sector contracts that require adopting the principal contractor&rsquo;s QA system.</p></div>
      <div class="badge"><b>ISO 14001 Environment</b><p>Where possible we recycle all metal, paper and electronic waste, and manage our resources to reduce energy needs and emissions, in our operations and on site.</p></div>
      <div class="badge"><b>AS/NZS 4801 Safety</b><p>All contractors, fencing employees and project managers have completed construction industry OH&amp;S induction, and Rail Industry Worker safety induction where required. Risk assessments and safe work practices on every site.</p></div>
    </div>
    <p class="mt">We hold pre-qualifications as a Certified Contractor for fencing to NSW Government departments, and registrations with CM3, BNG Conserve, 3D Safety and Contractor Insurance Management System (CIMS). Playsafe Fencing complies with the Code for the Tendering and Performance of Building Work 2016.</p>
  </div>
</section>
<section class="section">
  <div class="wrap facts2">
    <div>
      <p class="eyebrow">Licences</p>
      <h2>Licences and memberships</h2>
      <p>We hold a current company licence for fencing in New South Wales, South Australia and Queensland, and provide qualified supervisors on site where required.</p>
      <ul class="kv"><li><span>NSW Fencing Installation Licence</span><span>91049C</span></li><li><span>Queensland Trade Contractor Licence</span><span>1183863</span></li><li><span>ABN</span><span>78 002 517 115</span></li></ul>
      <h3 class="mt">Memberships &amp; associations</h3>
      <ul class="specs"><li>Australasian Wire Industry Association Inc &ndash; Member</li><li>Australasian Fence Industry Association / Chain Link Fencing Association of Australia &ndash; Member</li><li>Sports Contractors Association Ltd &ndash; National Corporate Member</li></ul>
    </div>
    <div>
      <p class="eyebrow">Insurance &amp; employment</p>
      <h2>Fully insured</h2>
      <p>We hold Workers Compensation, Public and Product Liability, Motor Vehicle Fleet and Contract Works insurance. All employees are covered for superannuation.</p>
      <ul class="kv"><li><span>Workers Compensation</span><span>GIO Insurance</span></li><li><span>Public &amp; Product Liability</span><span>CGU Insurance</span></li><li><span>Motor Vehicle Fleet</span><span>Global Transport</span></li><li><span>Contract Works</span><span>Lloyds Insurance</span></li><li><span>Long Service Payment Corp</span><span>E240011</span></li><li><span>ACIRT Employer Registration</span><span>2504591</span></li><li><span>U-Plus Industry Insurance Policy</span><span>106387-1</span></li></ul>
      <p class="mt">Need copies of our current insurance certificates? <a href="mailto:{EMAIL}">Email us</a>.</p>
      <h3 class="mt">Business ethics</h3>
      <p>Our employees and contractors are committed to working ethically: carrying out their work in a lawful and ethical manner, and treating our customers fairly and courteously.</p>
    </div>
  </div>
</section>
''' + cta() + foot()
write("about.html", A)

# ------------------------------------------------------------------ FAQ
faqs = [
 ("General fencing questions", [
  ("How do I choose my fence?", "The type or style of your fence depends on its purpose: the reason you need a fence."),
  ("Why do I need a fence?", "Most people put up fences for the safety, security or style of a property: better privacy, less noise, better security, keeping children or pets safe, a safety barrier around a pool, dividing neighbouring properties, a safe storage area, or dividing a space of any kind."),
  ("How high should my fence be?", "Fences generally range from 900mm to 3600mm high, depending on what they're for. A safety barrier around a pool generally needs to be 1200mm high; a tennis court fence could be 3000mm or 3600mm high. A fence between homes is normally 1500 to 1800mm high, and a school security fence is normally 2100mm high."),
  ("What materials should I choose?", "It's a combination of the look you'd like, the purpose of the fence, legal requirements and your budget. Pool fences are governed by the Australian Standards, which can limit the look or materials. In fire-prone areas your council may require Colorbond because it is fireproof. Around a tennis court, chainwire gives a high boundary that keeps balls in and lets spectators watch. For a school, a 2100mm tubular picket fence is a durable, long-lasting and highly secure option."),
  ("Where should my fence go?", "Think about the legal boundary of the property, obstacles like rocks and cliff edges, existing side fences or gates, and access to the fenced area."),
 ]),
 ("How Playsafe Fencing can help", [
  ("Do you make non-standard or custom fencing?", "Yes. We make to order to suit a specific location, including non-standard panels with different heights and lengths, raked panels, panels sloped on one side and any odd-shaped panel needed to fit a space."),
  ("Do you have standard fence panels in stock?", "Yes. We stock standard flat top aluminium panels in Satin Black, and Colorbond fence panels in most popular colours and styles. We stock other styles and sizes too, but it's wise to call and check what's available."),
  ("Do you give a warranty?", "Yes. For complete customer satisfaction, we provide a warranty on our manufactured items and our installation. Our Metroll Colorbond fences have a ten-year warranty guaranteed by BlueScope. Contact us for details."),
  ("How do I request a quote?", "Phone us, email us or use the quote form. Include a description of your project, and the location and postcode if you need installation. It helps us get back to you promptly."),
  ("How can I pay?", "Pay in person at the branch by card on the EFTPOS terminal. Credit card payments attract a processing fee; debit cards have no fee but can only be used in person. If you can't pay in person, we need written authorisation from the card holder."),
 ]),
 ("Chainwire, Colorbond &amp; tubular", [
  ("What's the difference between chain-link fabric and chainwire mesh?", "There is no difference: they're the same thing. Chainwire mesh is also known as cyclone mesh, cyclone wire, tennis court mesh, chain wire or chain mesh."),
  ("What size is a Colorbond panel?", "A standard Metroll Colorbond panel is 2400 wide and 1800 high: 2 posts 2400 high, 2 rails 2370 long and 3 sheets 1790 high by 830 wide. Standard heights are 1500, 1800 and 2100."),
  ("Do you have Colorbond fencing in stock?", "Yes, a wide range of standard colours and sizes of sheets, rails and posts. Special orders and odd sizes are made to order. Not every Colorbond colour is available in the fencing range: see our <a href=\"supplies.html#colours\">colour list</a>."),
  ("Can I install Colorbond fencing myself?", "Yes, Colorbond can be a DIY project. We can supply everything you need and talk you through it."),
  ("Do you make tubular steel fencing?", "Yes. Tubular steel fencing is made exactly to size for your project, in a big range of designs, and powder coated in a wide range of colours. It suits offices, factories, childcare centres, schools and swimming pools."),
 ]),
]
Q = head("faq.html", "Fencing FAQs | Heights, Materials, Colorbond &amp; Chainwire | Playsafe Fencing",
  "Answers to common fencing questions: how high a fence should be, which materials to choose, Colorbond panel sizes, custom panels, warranty, quotes and payment.")
Q += page_hero("FAQs", "Fencing questions, answered.", "Straight answers to the questions we hear most at the counter. Can't see yours? Give us a call.", "FAQs")
Q += '<section class="section"><div class="wrap faq">' + "".join(
  f'<h2>{g}</h2>' + "".join(f'<details><summary>{q}</summary><div class="a"><p>{a}</p></div></details>' for q, a in items) for g, items in faqs) + '</div></section>\n'
Q += cta() + foot()
write("faq.html", Q)

# ------------------------------------------------------------------ CONTACT
C = head("contact.html", "Contact Playsafe Fencing | 41 Lorraine Street, Peakhurst NSW | 1800 366 999",
  "Call 1800 366 999, email info@playsafefencing.com.au or visit our Peakhurst branch at 41 Lorraine Street, Monday to Friday 7am to 3pm. Request a free fencing quote online.")
C += page_hero("Contact", "Talk to our friendly team.", "Call, email or drop into the Peakhurst showroom. For a quote, send us a description of your project and our team will attend to your request as soon as possible.", "Contact")
C += f'''<section class="section">
  <div class="wrap visit">
    <div class="card" id="quote">
      <h2>Request a free quote</h2>
      <p class="muted">Include a description of your project. If you need installation, tell us the location and postcode.</p>
      <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
        <div class="row2">
          <div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
          <div><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        </div>
        <div><label for="f-type">What do you need?</label><select id="f-type" name="type"><option>Supply only (materials)</option><option>Supply and installation</option><option>Temporary fencing hire</option><option>Not sure yet</option></select></div>
        <div><label for="f-loc">Project location and postcode</label><input id="f-loc" name="location" autocomplete="postal-code"><p class="hint">Needed if you'd like installation.</p></div>
        <div><label for="f-msg">Your project description</label><textarea id="f-msg" name="message" required></textarea><p class="hint">E.g. type of fence, approximate length and height, colour, gates.</p></div>
        <div><button class="btn btn-green btn-lg" type="submit">Send my quote request</button></div>
      </form>
    </div>
    <div>
      <p class="eyebrow">Get in touch</p>
      <h2>Peakhurst branch &amp; showroom</h2>
      <dl class="dl">
        <div><dt>{ic("phone")}</dt><dd><span class="k">Phone</span><a href="{PHONE_TEL}">{PHONE}</a><br>Branch: <a href="{BR_TEL}">{BR_PHONE}</a></dd></div>
        <div><dt>{ic("mail")}</dt><dd><span class="k">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
        <div><dt>{ic("pin")}</dt><dd><span class="k">Showroom</span>41 Lorraine Street, Peakhurst NSW 2210<br><a href="{MAPS}">Get directions</a></dd></div>
      </dl>
      <h3 class="mt">Opening hours</h3>
      <table class="hours"><tbody><tr><th scope="row">Monday &ndash; Friday</th><td>7.00am &ndash; 3.00pm</td></tr><tr><th scope="row">Saturday &amp; Sunday</th><td>Closed</td></tr><tr><th scope="row">Public holidays</th><td>Closed</td></tr></tbody></table>
      <div class="note mt"><p><b>Finding us:</b> turn off Boundary Road into Stanley Street and follow the road around until it becomes Lorraine Street.</p><p>Our Caringbah site merged with Peakhurst on 4/9/18, and our Minto site on 1/7/25.</p></div>
    </div>
  </div>
</section>
''' + foot()
write("contact.html", C)

# ------------------------------------------------------------------ PRIVACY (condensed from their own policy)
PV = head("privacy.html", "Privacy Policy | Playsafe Fencing Pty Ltd", "How Playsafe Fencing Pty Ltd collects, uses and protects your personal information under the Privacy Act 1988.")
PV += page_hero("Privacy", "Privacy policy", "Playsafe Fencing Pty Ltd is committed to providing the best possible customer service and respects the personal information of our customers, staff, business partners and suppliers. We are bound by the Privacy Act 1988.", "Privacy policy")
PV += f'''<section class="section"><div class="wrap narrow">
<h2>Collection of your personal information</h2><p>We collect personal information needed to conduct our business. This may include your name, address and contact details such as phone and email. We do not usually collect sensitive personal information. If you no longer wish to receive marketing material, tell us and we will remove your details from our marketing database.</p>
<h2>Security and quality of your personal information</h2><p>We may work with other companies that provide services on our behalf, such as customer support, processing transactions or deliveries. They receive only the personal information they need to deliver that service, and we take reasonable steps to make sure they are bound by confidentiality and privacy obligations.</p>
<h2>Use of your personal information</h2><p>We use personal information to identify you, to provide the services you need, for direct marketing of our products and services and to keep you informed of new products. We also collect non-identifying information online (such as browser type, pages viewed and referring website), used only internally to understand visitor traffic and trends.</p>
<h2>Card payments</h2><p>Card payments in person use the EFTPOS terminal with your security information. If you can't pay in person, we need written authorisation from the card holder and identification of the card holder and the person collecting the order. Credit card payments attract a processing fee; debit cards attract no fee but can only be used in person.</p>
<h2>Accessing your personal information</h2><p>You have a right to access your personal information, subject to exceptions allowed by law. You may need to put your request in writing for security reasons. We may charge a fee for searching for and providing access to your information.</p>
<h2>Changes and contact</h2><p>We may amend this policy at any time. For questions about privacy, contact us during business hours, Monday to Friday, on <a href="{PHONE_TEL}">{PHONE}</a> or <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
''' + foot()
write("privacy.html", PV)

# ------------------------------------------------------------------ THANKS / 404
T = head("thanks.html", "Thanks for your enquiry | Playsafe Fencing", "Thanks for contacting Playsafe Fencing. Our team will get back to you as soon as possible.")
T += f'''<section class="section"><div class="wrap narrow center"><p class="eyebrow" style="justify-content:center">Message received</p><h1>Thanks, we&rsquo;ve got your request.</h1><p class="lead" style="margin-inline:auto">Our friendly team will attend to your request as soon as possible. If it&rsquo;s urgent, call us on <a href="{PHONE_TEL}">{PHONE}</a> (Monday to Friday, 7.00am to 3.00pm).</p><div class="btn-row" style="justify-content:center"><a class="btn btn-green" href="index.html">Back to home</a><a class="btn btn-line" href="fencing.html">Browse fencing</a></div></div></section>
''' + foot()
write("thanks.html", T)
N = head("404.html", "Page not found | Playsafe Fencing", "Sorry, that page can't be found. Browse Playsafe Fencing's fencing types and supplies, or call 1800 366 999.")
N += f'''<section class="section"><div class="wrap narrow center"><p class="err-num" aria-hidden="true">404</p><h1>That page has gone over the fence.</h1><p class="lead" style="margin-inline:auto">The page you&rsquo;re after isn&rsquo;t here. Try one of these, or call <a href="{PHONE_TEL}">{PHONE}</a>.</p><div class="btn-row" style="justify-content:center"><a class="btn btn-green" href="index.html">Home</a><a class="btn btn-line" href="fencing.html">Fencing</a><a class="btn btn-line" href="contact.html">Contact</a></div></div></section>
''' + foot()
write("404.html", N)
print("built")

# restore original jpgs so scripts/optimise_images.py can be re-run after every rebuild
import shutil
for f in (SITE.parent / "source" / "originals").glob("*.jpg"):
    if not (SITE / "images" / f.name).exists():
        shutil.copy(f, SITE / "images" / f.name)

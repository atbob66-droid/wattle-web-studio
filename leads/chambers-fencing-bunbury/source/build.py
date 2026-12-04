#!/usr/bin/env python3
"""Generates leads/chambers-fencing-bunbury/site/*.html (static output; nothing here is needed on the live site).
Run: python3 leads/chambers-fencing-bunbury/source/build.py"""
import os, re, json, html
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "site")
DOMAIN = "https://www.bunburyfencing.com.au/"
NAME = "Chambers Fencing"
PHONE, PHONE_TEL = "0427 236 760", "+61427236760"
EMAIL = "chambersfencing@bigpond.com"
ADDR = "223 Picton Highway, Bunbury WA"
HOURS = "Monday – Friday, 7am – 6pm"
AREAS = ["Bunbury", "Busselton", "Dunsborough", "Margaret River", "Capel", "Collie", "Harvey", "Waroona", "Donnybrook", "Balingup", "Manjimup"]
YEAR = 2026

def esc(s): return html.escape(s, quote=True)

def img(rel, alt, cls="", lazy=True):
    with Image.open(os.path.join(SITE, rel)) as im: w, h = im.size
    return (f'<img src="{rel}" alt="{esc(alt)}" width="{w}" height="{h}"'
            f'{" loading=\"lazy\"" if lazy else ""}{f" class=\"{cls}\"" if cls else ""}>')

def svg(path, size=24, sw=1.8):
    return (f'<svg aria-hidden="true" viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" '
            f'stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{path}</svg>')

I = {
 "phone": svg('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>', 20, 2),
 "mail": svg('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>', 20, 2),
 "pin": svg('<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>', 20, 2),
 "clock": svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', 20, 2),
 "arrow": svg('<path d="M5 12h14M13 6l6 6-6 6"/>', 18, 2.2),
 "check": svg('<path d="m5 12 5 5L20 7"/>', 20, 2.4),
 "fence": svg('<path d="M4 21V6l2-3 2 3v15M10 21V6l2-3 2 3v15M16 21V6l2-3 2 3v15"/><path d="M2 10h20M2 16h20"/>', 30),
 "storm": svg('<path d="M17.5 17H7a5 5 0 1 1 1.1-9.9A6 6 0 0 1 19.5 9 4 4 0 0 1 17.5 17z"/><path d="m12 13-2 4h3l-2 4"/>', 30),
 "shield": svg('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>', 30),
 "gate": svg('<path d="M3 21V4M21 21V4"/><path d="M3 8h18M3 17h18"/><path d="M7 8v9M11 8v9M15 8v9M19 8v9"/>', 30),
 "hazard": svg('<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/>', 30),
 "wall": svg('<rect x="2" y="6" width="20" height="14" rx="1"/><path d="M2 13h20M8 6v7M16 6v7M12 13v7"/>', 30),
 "quote": svg('<path d="M3 21c3 0 7-1 7-8V5H3v8h4c0 4-2 6-4 6zM14 21c3 0 7-1 7-8V5h-7v8h4c0 4-2 6-4 6z"/>', 30),
}

NAV = [("index.html", "Home"), ("fencing.html", "Fencing"), ("colorbond-fencing.html", "Colorbond"),
       ("hardifence.html", "Hardifence & timber"), ("storm-damage.html", "Storm damage"),
       ("faq.html", "FAQ"), ("about.html", "About"), ("contact.html", "Contact")]

def head(page, title, desc, og_image="images/colorbond-fence-limestone-base.jpg", extra=""):
    url = DOMAIN + ("" if page == "index.html" else page)
    return f"""<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}{og_image}">
<meta property="og:locale" content="en_AU">
<meta name="theme-color" content="#1f4d2b">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&family=Nunito+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra}</head>
"""

def header(page):
    items = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == page else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="index.html"><img src="images/chambers-fencing-logo.png" alt="Chambers Fencing home" width="276" height="63"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span class="menu-label">Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul>{items}</ul>
      <a class="btn btn-primary nav-call" href="tel:{PHONE_TEL}">{I['phone']} Call Robin {PHONE}</a>
    </nav>
  </div>
</header>
<main id="main">
"""

def footer():
    links = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f"""</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-name">Chambers Fencing</p>
      <p>Supplying and installing fencing and gates throughout Bunbury and the South West of WA since 2003. Free, no-obligation quotes.</p>
      <p class="small-light">Servicing {", ".join(AREAS[:-1])} and {AREAS[-1]}.</p>
    </div>
    <div>
      <h2 class="footer-h">Contact</h2>
      <ul class="footer-contact">
        <li>{I['phone']} <span>Robin <a href="tel:{PHONE_TEL}">{PHONE}</a></span></li>
        <li>{I['mail']} <a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{I['pin']} <span>{ADDR}</span></li>
        <li>{I['clock']} <span>{HOURS}</span></li>
      </ul>
    </div>
    <div>
      <h2 class="footer-h">Explore</h2>
      <ul class="footer-links">{links}</ul>
    </div>
  </div>
  <div class="wrap footer-base">
    <p>&copy; {YEAR} Chambers Fencing. All rights reserved.</p>
    <p>Fencing contractors, Bunbury &amp; South West WA</p>
  </div>
</footer>
<div class="call-bar"><a href="tel:{PHONE_TEL}">{I['phone']} Call Robin</a><a href="contact.html">{I['mail']} Free quote</a></div>
<script src="script.js" defer></script>
</body>
</html>
"""

def page_hero(eyebrow, h1, lead, image=None, alt=""):
    pic = f'<div class="ph-img">{img(image, alt, lazy=False)}</div>' if image else ""
    return f"""<section class="page-hero{' has-img' if image else ''}">
  <div class="wrap ph-in">
    <div>
      <p class="eyebrow">{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </div>
    {pic}
  </div>
</section>
"""

def cta(title="Get a free, no-obligation quote", text="Call Robin to talk about your fence, or send us the details and we’ll get back to you."):
    return f"""<section class="cta">
  <div class="wrap cta-in">
    <div>
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-light" href="tel:{PHONE_TEL}">{I['phone']} {PHONE}</a>
      <a class="btn btn-outline-light" href="contact.html">Request a quote {I['arrow']}</a>
    </div>
  </div>
</section>
"""

def write(name, content):
    with open(os.path.join(SITE, name), "w", encoding="utf-8") as fh: fh.write(content)

def photo_card(rel, title, text):
    return f"""<article class="pcard">
  {img(rel, title)}
  <div class="pcard-body"><h3>{title}</h3><p>{text}</p></div>
</article>"""

TESTIMONIALS = [
 ("Emily Manifis", "Amazing customer service, came out for a quote the same day I called and received it that night. The fence was installed the next day! Certainly doing a lot better than other local competitors! Will be using them again! Very happy customers."),
 ("Joan Last-Kelly", "Robin, Clancy and Bert did a great job. Different types of fence and a possum skyway! Professional finish."),
]

def quotes_html(light=False):
    return "".join(f"""<figure class="quote{' quote-light' if light else ''}">
      {I['quote']}
      <blockquote><p>“{t}”</p></blockquote>
      <figcaption>{n}</figcaption>
    </figure>""" for n, t in TESTIMONIALS)

# ------------------------------------------------------------------ pages
def build_index():
    services = [
     ("fence", "Colorbond fencing", "Genuine Colorbond® fencing and gates in 14 designer colours, with steel plinths and extension panels.", "colorbond-fencing.html"),
     ("wall", "Hardifence & timber", "Post-less Hardifence for sandy and sloping sites, plus pinelap and picket fences.", "hardifence.html"),
     ("gate", "Gates, pool & security", "Custom metal gates, tubular pool fencing, chainmesh, aluminium slats and louvres.", "fencing.html"),
     ("storm", "Storm damage & insurance", "Quick response repairs and temporary fencing for insurance claims.", "storm-damage.html"),
     ("hazard", "Asbestos fence removal", "WorkSafe certified to remove and dispose of old Super Six asbestos fences.", "storm-damage.html#asbestos"),
     ("shield", "Department of Housing contractor", "Trusted with Department of Housing fences across the Lower South West.", "about.html"),
    ]
    sv = "".join(f"""<a class="svc" href="{h}"><span class="svc-ic">{I[ic]}</span><h3>{t}</h3><p>{d}</p><span class="svc-more">Find out more {I['arrow']}</span></a>""" for ic, t, d, h in services)
    gallery = [("colorbond-fence-limestone-base.jpg", "Colorbond fence on a limestone base"), ("tubular-metal-fence-heritage-home.jpg", "Tubular metal front fence"),
               ("pinelap-timber-fence-large.jpg", "Stained pinelap timber fence"), ("colorbond-fence-dark-green.jpg", "Dark green Colorbond fence"),
               ("timber-picket-fence-paved.jpg", "Timber picket fence"), ("hardifence-sloping-site.jpg", "Hardifence on a sloping site"),
               ("custom-metal-driveway-gates.jpg", "Decorative metal driveway gates"), ("slat-gate-colorbond.jpg", "Slat gate in a Colorbond fence")]
    gal = "".join(f'<a class="g-item" href="images/{f}" data-lightbox="home" data-caption="{esc(a)}">{img("images/" + f, a)}</a>' for f, a in gallery)
    jsonld = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": NAME, "url": DOMAIN,
              "logo": DOMAIN + "images/chambers-fencing-logo.png", "image": DOMAIN + "images/colorbond-fence-limestone-base.jpg",
              "telephone": "+61 427 236 760", "email": EMAIL,
              "address": {"@type": "PostalAddress", "streetAddress": "223 Picton Highway", "addressLocality": "Bunbury", "addressRegion": "WA", "addressCountry": "AU"},
              "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "18:00"}],
              "areaServed": AREAS, "foundingDate": "2003", "paymentAccepted": "Credit card"}
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>\n'
    body = f"""<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow eyebrow-light">Bunbury fencing contractors · since 2003</p>
      <h1>Strong, good-looking fences for Bunbury &amp; the South West</h1>
      <p class="lead">Chambers Fencing supplies and installs Colorbond®, Hardifence, timber, pool and security fencing and custom gates, from Waroona to Margaret River. Free quotes, on time and on budget.</p>
      <div class="hero-actions">
        <a class="btn btn-light" href="tel:{PHONE_TEL}">{I['phone']} Call Robin {PHONE}</a>
        <a class="btn btn-outline-light" href="contact.html">Get a free quote {I['arrow']}</a>
      </div>
    </div>
    <div class="hero-pics">
      <figure class="hp1">{img("images/colorbond-fence-limestone-base.jpg", "Charcoal Colorbond fence on a limestone base", lazy=False)}</figure>
      <figure class="hp2">{img("images/tubular-metal-fence-heritage-home.jpg", "Tubular metal fence in front of a heritage home", lazy=False)}</figure>
      <figure class="hp3">{img("images/stained-timber-fence.jpg", "Stained timber fence", lazy=False)}</figure>
    </div>
  </div>
</section>

<section class="trust" aria-label="Why choose Chambers Fencing">
  <ul class="wrap trust-in">
    <li>{I['check']} <span><strong>Since 2003</strong> Fencing across South West WA</span></li>
    <li>{I['check']} <span><strong>Free quotes</strong> No obligation, no pressure</span></li>
    <li>{I['check']} <span><strong>Genuine materials</strong> Only genuine Colorbond® and Hardie products</span></li>
    <li>{I['check']} <span><strong>Asbestos removal</strong> WorkSafe certified</span></li>
  </ul>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">What we do</p>
      <h2>Every type of fence, gate and repair</h2>
      <p>We can help you choose a style of fence that meets your needs and budget, then turn up on time and get it done.</p>
    </div>
    <div class="svcs">{sv}</div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap split">
    <div>
      <p class="eyebrow">How it works</p>
      <h2>Simple from quote to finished fence</h2>
      <ol class="steps">
        <li><strong>Free measure and quote.</strong> We come out, talk through the options and give you an obligation-free quote.</li>
        <li><strong>Confirm in writing.</strong> Once you let us know in writing that you’d like to go ahead, we schedule your install, typically within 2–3 weeks.</li>
        <li><strong>Installed on time.</strong> We complete the job within the time frames given, and clean up afterwards.</li>
        <li><strong>Easy invoicing.</strong> We can split the invoice 50/50 with your neighbour if it helps, and we have mobile credit card facilities.</li>
      </ol>
      <p class="guarantee">“No pressure. On time. On budget. That’s our guarantee.”</p>
    </div>
    <div class="split-media">{img("images/colorbond-fence-garden-retaining.jpg", "Colorbond fence with garden retaining")}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head row-head">
      <div><p class="eyebrow">Fence styles</p><h2>Colorbond, timber, metal and more</h2></div>
      <a class="text-link" href="fencing.html">All fencing types {I['arrow']}</a>
    </div>
    <div class="gallery">{gal}</div>
  </div>
</section>

<section class="section section-dark">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow eyebrow-light">Happy customers</p><h2>What our customers say</h2></div>
    <div class="quotes">{quotes_html()}</div>
  </div>
</section>

<section class="section">
  <div class="wrap narrow center">
    <p class="eyebrow">Where we work</p>
    <h2>Servicing Bunbury and the South West</h2>
    <ul class="areas">{''.join(f'<li>{a}</li>' for a in AREAS)}</ul>
  </div>
</section>
{cta()}"""
    write("index.html", head("index.html", "Chambers Fencing | Fencing Contractors in Bunbury & South West WA",
        "Colorbond, Hardifence, timber, pool and security fencing and custom gates in Bunbury, Busselton and the South West since 2003. Free quotes: call Robin 0427 236 760.", extra=ld)
        + header("index.html") + body + footer())

def build_fencing():
    types = [
     ("colorbond-fence-cream.jpg", "Colorbond fencing", "Comes in a great range of colours, so you will easily find something to complement your home, such as your steel roof, gutters or garage door. <a href=\"colorbond-fencing.html\">More about Colorbond</a>."),
     ("hardifence-grey-capped.jpg", "Hardifence", "7mm thick interlocking sheets with a metal capping, designed to be buried into sandy soils, eliminating gaps under the fence on level and sloping sites. <a href=\"hardifence.html\">More about Hardifence</a>."),
     ("tubular-metal-front-fence.jpg", "Tubular pool fencing", "Available in a range of powder-coated colours, styles and heights, with matching gates. Loop-top decorative rings and spears can make a feature of the fence."),
         ("timber-picket-fence.jpg", "Timber picket", "Any style or height of picket fence made to your specifications. Posts, rails and pickets are treated pine, with Windsor, Saxon, flat or arrow tops."),
     ("pinelap-fence-metal-capping.jpg", "Pinelap", "Installed using 125 × 75 treated pine posts at 2400 spacing, three 100 × 38 rails, with 150 × 19 palings tek-screwed on."),
     ("chainmesh-security-fence.jpg", "Chainmesh security fencing", "Chain wire or cyclone mesh from 900mm to 3.6m high, plain galvanised or coated in black or green. A cost-effective way to secure commercial premises, pets and livestock, tennis courts and storage enclosures. Matching gates up to 6m wide, with barbed or razor wire if required."),
     ("slat-gate-colorbond.jpg", "Aluminium slats and louvres", "Aluminium slats won’t rot, warp or need repainting, in powder-coated colours or wood-grain finishes. Louvres let in light and keep the sun out while giving you privacy, for screens, gates and sun shades."),
     ("custom-metal-driveway-gates.jpg", "Custom-built metal gates", "We custom build decorative metal gates to suit your fencing and your property, from pedestrian gates to wide driveway gates."),
     ("colorbond-extension-panels.jpg", "Extendable privacy panels", "Panels and lattice can be added to the top of a fence for more privacy, especially where neighbouring properties are elevated."),
    ]
    cards = "".join(photo_card("images/" + f, t, d) for f, t, d in types)
    more = [("Semi-frameless pool fencing", "Semi-frameless glass panels between aluminium or stainless steel posts for a modern look, or frameless glass for a seamless look."),
            ("PVC fencing", "PVC picket-style fencing will never rot, rust, peel, flake or splinter. It is non-toxic, impervious to termites and cleans easily."),
            ("Aluminium pickets", "A long-term investment that never splits or warps and never needs repainting to keep it looking good."),
            ("Retaining walls", "We build small limestone and concrete retaining walls for uneven soil heights, using post and panel or limestone blocks."),
            ("Core drilling", "We core drill post holes in existing limestone and concrete retaining walls."),
            ("Temporary fencing", "We supply and install ATF temporary fencing in Bunbury and throughout the South West."),
            ("Fence removal", "Old fences removed and disposed of, including asbestos fences. We can also clear green waste and small trees from the fence line.")]
    mo = "".join(f'<div class="mini"><h3>{t}</h3><p>{d}</p></div>' for t, d in more)
    body = page_hero("Fencing", "Fencing installation, any way you want it",
        "Colorbond on a limestone wall? Pinelap between brickwork? Whatever you need, we can do it, on time and on budget.",
        "images/pinelap-timber-fence-large.jpg", "Stained pinelap timber fence") + f"""
<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Fence types</p><h2>What we supply and install</h2></div>
    <div class="pgrid">{cards}</div>
  </div>
</section>
<section class="section section-alt">
  <div class="wrap">
    <div class="section-head"><h2>We also do</h2></div>
    <div class="minis">{mo}</div>
  </div>
</section>
<section class="section">
  <div class="wrap narrow">
    <h2>Good to know</h2>
    <ul class="ticks">
      <li>{I['check']} <span><strong>Dividing fences:</strong> fences between neighbours in WA are covered by the Dividing Fences Act 1961. We can split the invoice 50/50 with your neighbour.</span></li>
      <li>{I['check']} <span><strong>Pool barriers:</strong> in WA, all private swimming and spa pools holding more than 300mm of water must have a compliant barrier that restricts access by young children.</span></li>
      <li>{I['check']} <span><strong>Slat gaps:</strong> some councils specify gaps for new boundary slat fencing, so please check with your local council before you start.</span></li>
    </ul>
  </div>
</section>
{cta()}"""
    write("fencing.html", head("fencing.html", "Fencing Types & Gates | Chambers Fencing Bunbury",
        "Colorbond, Hardifence, pool, picket, pinelap, chainmesh, aluminium slat and PVC fencing, custom gates and small retaining walls in Bunbury and the South West.",
        og_image="images/pinelap-timber-fence-large.jpg") + header("fencing.html") + body + footer())

def build_colorbond():
    feats = [
     ("colorbond-fence-limestone-base.jpg", "Things to consider", "Potential wind effects on your fence, especially in coastal areas; the soil type, as sandy soils or clay affect how posts are secured; and sloping or uneven sites. We’ll work through all of these with you."),
     ("colorbond-fence-cream.jpg", "Make sure it’s Colorbond®", "Not all coloured metal fencing is Colorbond. We only use genuine Colorbond fencing. Fencing made from COLORBOND® steel has a subtle laser engraving on the panels."),
     ("colorbond-fence-dark-green.jpg", "Complement your home", "With its clean, streamlined design, Colorbond fencing looks great from every angle, and the colour range makes it easy to match your roof, gutters, fascias and garage door."),
     ("colorbond-fence-grey-plinth.jpg", "Plinths", "Powder-coated, heavy-duty Z-shaped steel plinths fit between the posts under the bottom rail for uneven soil heights: one plinth is 150mm, two are 270mm. Three (400mm) can be used, but we recommend 50/50 posts for extra strength."),
     ("colorbond-fence-garden-retaining.jpg", "Low maintenance", "Keep the bottom clear of soil and debris and give the fence a wash down every now and then. BlueScope provides a 10 year warranty on Colorbond steel sheets, posts and rails."),
     ("colorbond-fence-pale-eucalypt.jpg", "14 designer colours", "Colorbond fencing comes in 14 colours across the Classic and Australian Contemporary ranges, including Basalt®, Wallaby®, Gully®, Cove®, Mangrove® and Terrain®."),
    ]
    cards = "".join(photo_card("images/" + f, t, d) for f, t, d in feats)
    why = [("Made to last", "Won’t rot, won’t be eaten by termites and won’t burn. Testing by the CSIRO and the Bushfire CRC shows a steel fence can help protect your property during a bushfire."),
           ("Private and secure", "No vertical gaps for prying eyes, and no easy foot or hand holds for climbing. Add lattice panels on top for extra height."),
           ("Stops diggers", "Matching steel plinths go below ground level under the bottom rail, a great barrier to stop dogs and wildlife digging out, and they can retain up to 300mm of soil."),
           ("Built for our weather", "A Zincalume base for corrosion resistance and a multi-layer finish with a baked-on top coat to handle harsh conditions. Steel is also 100% recyclable.")]
    wy = "".join(f'<div class="mini"><h3>{t}</h3><p>{d}</p></div>' for t, d in why)
    body = page_hero("Colorbond fencing", "Genuine Colorbond® fencing in Bunbury",
        "We supply and install genuine Colorbond® fencing and gates in Greater Bunbury, Busselton and the South West, with the knowledge and experience to build a strong, secure fence.",
        "images/colorbond-fence-lattice-top.jpg", "Cream Colorbond fence with lattice top") + f"""
<section class="section">
  <div class="wrap">
    <div class="pgrid">{cards}</div>
  </div>
</section>
<section class="section section-alt">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Why Colorbond</p><h2>Practical advantages of a steel fence</h2></div>
    <div class="minis minis-4">{wy}</div>
    <p class="myth"><strong>Myth:</strong> “Animals and wildlife can dig under Colorbond!” <strong>Not so.</strong> Our Colorbond fencing can be fitted with matching steel plinths that make an excellent barrier.</p>
  </div>
</section>
<section class="section">
  <div class="wrap narrow">
    <div class="quotes quotes-1">{quotes_html(light=True)}</div>
  </div>
</section>
{cta("Choosing a colour?", "Call Robin to talk through colours, heights and plinths, and get a free quote.")}"""
    write("colorbond-fencing.html", head("colorbond-fencing.html", "Colorbond Fencing Bunbury | Chambers Fencing",
        "Genuine Colorbond® fencing and gates in 14 colours, installed in Bunbury, Busselton and the South West. Steel plinths, extension panels and free quotes.",
        og_image="images/colorbond-fence-lattice-top.jpg") + header("colorbond-fencing.html") + body + footer())

def build_hardifence():
    feats = [
     ("hardifence-sloping-site.jpg", "Free-standing fence", "Hardifence is a post-less, highly durable, free-standing fence: 7mm thick interlocking sheets with a metal capping, ideal for sloping sites and sandy soils."),
     ("hardifence-garden-boundary.jpg", "Seamless interlocking", "Each sheet has an overlap on one edge and an underlap on the other for seamless interlocking. Buried into sandy soil, it leaves no gaps underneath."),
     ("hardifence-grey-capped.jpg", "Keeps the dog in", "Being buried, it’s a barrier to weeds growing under the fence and great for stopping the most enthusiastic dog from getting out."),
     ("hardifence-easylock.jpg", "HardieFence EasyLock®", "A consistent look on both sides, with no protruding bolts, sharp edges or nails, and it can be painted on site in any exterior colour, so each neighbour can choose their own."),
    ]
    cards = "".join(photo_card("images/" + f, t, d) for f, t, d in feats)
    timber = [("pinelap-fence-metal-capping.jpg", "Pinelap with metal capping", "Treated pine posts, rails and palings, finished with a metal capping."),
              ("timber-picket-fence.jpg", "Picket fences", "Beautiful picket fences in any style or height, with Windsor, Saxon, flat or arrow tops."),
              ("stained-timber-fence.jpg", "Stained timber fencing", "Classic timber fencing for warmth and privacy.")]
    tc = "".join(photo_card("images/" + f, t, d) for f, t, d in timber)
    body = page_hero("Hardifence & timber", "Hardifence fencing in Bunbury",
        "A post-less, free-standing fence that’s ideal for the sandy soils and sloping blocks of the South West.",
        "images/hardifence-close-up.jpg", "Close-up of Hardifence sheets") + f"""
<section class="section">
  <div class="wrap">
    <div class="pgrid pgrid-2">{cards}</div>
  </div>
</section>
<section class="section section-alt">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Hardifence or Super Six?</p>
      <h2>How to tell the difference</h2>
      <p>They may look similar, but they are not! Super Six has 7 ridges and is usually bolted; modern Hardifence has 5 ridges and no bolts.</p>
      <p>Super Six (asbestos fencing) stopped being made in the mid-1980s and was replaced with Hardifence, which uses wood pulp fibre instead of asbestos fibres.</p>
      <p>Removing old Super Six fencing is a specialist job for qualified contractors only. We are WorkSafe qualified to remove and dispose of it safely.</p>
      <a class="btn btn-primary" href="storm-damage.html#asbestos">Asbestos fence removal {I['arrow']}</a>
    </div>
    <div class="split-media">{img("images/old-super-six-asbestos-fence.jpg", "Old Super Six asbestos cement fence")}</div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Timber fencing</p><h2>Pinelap, pickets and stained timber</h2></div>
    <div class="pgrid">{tc}</div>
  </div>
</section>
{cta()}"""
    write("hardifence.html", head("hardifence.html", "Hardifence & Timber Fencing Bunbury | Chambers Fencing",
        "Hardifence (HardieFence EasyLock) for sandy and sloping sites, pinelap and timber picket fencing in Bunbury and the South West. Super Six removal.",
        og_image="images/hardifence-sloping-site.jpg") + header("hardifence.html") + body + footer())

def build_storm():
    body = page_hero("Storm damage & removals", "Storm-damaged fences and insurance claims",
        "We repair all storm-damaged fences and gates, plus any other fence repair, urgent or not.",
        "images/colorbond-fence-green.jpg", "Green Colorbond fence") + f"""
<section class="section">
  <div class="wrap split">
    <div>
      <h2>Fencing insurance claims</h2>
      <p>When it comes to storm damage insurance work and claims, we have years of experience handling claims.</p>
      <p>We are especially geared up to respond quickly to customers who need immediate help, such as temporary fencing.</p>
      <p>We are the contractors for Programmed Facility Management, handling all of the Department of Housing fences for the Lower South West of WA. We have never been refused insurance work, because we stay honest and competitive.</p>
      <p><strong>Replacing an old Super Six fence?</strong> Most insurance companies seem happy for it to be replaced with Colorbond, which is less likely to be damaged in a storm. It’s always best to check with your insurer first.</p>
      <div class="btn-row"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{I['phone']} Call Robin {PHONE}</a><a class="btn btn-ghost" href="contact.html">Send the details</a></div>
    </div>
    <div class="card-box">
      <h3>Areas we cover for insurance work, repairs and new fences</h3>
      <ul class="areas areas-left">{''.join(f'<li>{a}</li>' for a in AREAS)}</ul>
    </div>
  </div>
</section>
<section class="section section-alt" id="asbestos">
  <div class="wrap split">
    <div class="split-media">{img("images/old-super-six-asbestos-fence.jpg", "Old Super Six asbestos fence ready for removal")}</div>
    <div>
      <p class="eyebrow">Fence removal</p>
      <h2>Asbestos fence removal</h2>
      <p>We are WorkSafe certified to remove asbestos fences in and around the South West of WA. We safely remove and dispose of asbestos in line with Western Australian legislation and WorkSafe regulations.</p>
      <p>We can remove any existing fencing, whether asbestos, Hardi, Super Six or timber, and we supply obligation-free removal quotes.</p>
      <p>The WA Department of Health publishes guidance on identifying and managing asbestos cement fences in residential settings. If you’re not sure what your fence is made of, ask us.</p>
    </div>
  </div>
</section>
{cta("Fence damaged?", "Just ring and we’ll do our best to get to you as soon as possible.")}"""
    write("storm-damage.html", head("storm-damage.html", "Storm Damage, Insurance Claims & Asbestos Fence Removal | Chambers Fencing",
        "Storm-damaged fence and gate repairs, insurance claims, temporary fencing and WorkSafe-certified asbestos fence removal in Bunbury and the South West.",
        og_image="images/colorbond-fence-green.jpg") + header("storm-damage.html") + body + footer())

def build_faq():
    faqs = [
     ("Old Super Six asbestos fences: can you safely remove them?", "Yes. We are qualified asbestos removalists and can remove and discard your old fence in a safe, hazard-free way, in line with WorkSafe regulations, and dispose of it according to West Australian regulations. We supply obligation-free removal quotes."),
     ("Can I extend the height of my Colorbond fence?", "Yes. For privacy it is sometimes necessary to go higher than a standard 2.1 metre Colorbond fence, especially where neighbouring properties are elevated. We can adjust your fence to suit, and lattice-style panels can be added to the top."),
     ("Do you do storm damage?", "Yes. Just ring and we will do our best to get to you as soon as possible."),
     ("My fence needs a small limestone wall to retain the dirt. Can you organise this?", "Yes. We build small limestone and concrete retaining walls, at extra cost."),
     ("Can animals get under a Colorbond fence?", "Not if it has plinths. We supply matching steel plinth panels that fit to the base of the Colorbond fence and go well into the ground, which helps stop animals digging out."),
     ("My fence needs post holes drilled into an existing limestone wall. Do you do that?", "Yes. We core drill for fences in limestone and concrete retaining walls, at extra cost."),
     ("Will my insurer let me replace an old Super Six fence with Colorbond?", "Most insurance companies seem happy with this, as Colorbond is less likely to be damaged in a storm. It’s always best to check with your insurance company first."),
     ("What about trees and bushes in the fence line?", "We can remove most green waste and small trees up to a certain size. For large trees we can organise an arborist to remove them, plus stump grinding."),
     ("Does Colorbond fencing burn in a fire?", "No. Colorbond fencing will not burn or act as fuel, although the paint coating can be damaged. Research by the Bushfire CRC and the CSIRO shows steel fences can help protect your home by creating a barrier in a bushfire."),
     ("How long until my fence is installed?", "Once we have your written confirmation to go ahead with the quote, we schedule a date for your new fence, typically 2–3 weeks away, and complete the job within the time frames given."),
     ("Can the invoice be split with my neighbour?", "Yes. We can issue the invoice 50/50 with your neighbour if it helps. We also have mobile credit card facilities."),
    ]
    items = "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    body = page_hero("FAQ", "Frequently asked fencing questions",
        "Answers to the questions we get asked most. Can’t see yours? Give Robin a call.") + f"""
<section class="section">
  <div class="wrap narrow">{items}</div>
</section>
{cta()}"""
    write("faq.html", head("faq.html", "Fencing FAQ | Chambers Fencing Bunbury",
        "Answers about asbestos fence removal, Colorbond heights and plinths, storm damage, retaining walls, insurance and bushfire, from Bunbury fencing contractors.",
        extra=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n') + header("faq.html") + body + footer())

def build_about():
    body = page_hero("About us", "Bunbury fencing contractors since 2003",
        "Since 2003, Chambers Fencing has been supplying and installing most types of fencing throughout the South West of WA.",
        "images/timber-picket-fence-paved.jpg", "Timber picket fence along a paved path") + f"""
<section class="section">
  <div class="wrap split">
    <div>
      <h2>Committed to top quality service</h2>
      <p>We install new fences and gates, repair storm-damaged fences and gates, and handle any fence repair or removal, for homes, businesses and the public sector.</p>
      <p>We are a Department of Housing contractor for the entire South West of WA, covering all types of fencing installation, repairs and licensed asbestos removal, and we are the contractors for Programmed Facility Management for Department of Housing fences in the Lower South West.</p>
      <p>We are committed to providing the best service for your project: obligation-free quotes, turning up on time, mobile credit card facilities and expert advice. We can help you choose any style of fence that meets your needs and budget.</p>
      <p>We use only genuine Colorbond® and Hardie fencing products.</p>
    </div>
    <div class="facts">
      <div class="fact"><strong>2003</strong><span>Fencing in the South West since</span></div>
      <div class="fact"><strong>14</strong><span>Colorbond® colours to choose from</span></div>
      <div class="fact"><strong>11</strong><span>Towns and regions serviced</span></div>
      <div class="fact"><strong>50/50</strong><span>Invoices split with your neighbour</span></div>
    </div>
  </div>
</section>
<section class="section section-alt">
  <div class="wrap">
    <div class="section-head"><h2>What our customers say</h2></div>
    <div class="quotes">{quotes_html(light=True)}</div>
  </div>
</section>
{cta()}"""
    write("about.html", head("about.html", "About Chambers Fencing | Bunbury Fencing Since 2003",
        "Chambers Fencing has supplied and installed fencing throughout South West WA since 2003. Department of Housing contractor; genuine Colorbond and Hardie products.",
        og_image="images/timber-picket-fence-paved.jpg") + header("about.html") + body + footer())

def build_contact():
    body = page_hero("Contact", "Get a free quote",
        "Call Robin, send an email, or fill in the form and we’ll get back to you.") + f"""
<section class="section">
  <div class="wrap contact">
    <div>
      <h2>Contact details</h2>
      <ul class="clist">
        <li>{I['phone']} <span><strong>Phone Robin</strong><a href="tel:{PHONE_TEL}">{PHONE}</a></span></li>
        <li>{I['mail']} <span><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
        <li>{I['pin']} <span><strong>Location</strong>{ADDR}</span></li>
        <li>{I['clock']} <span><strong>Hours</strong>{HOURS}</span></li>
      </ul>
      <h3>Areas we service</h3>
      <p>{", ".join(AREAS[:-1])} and the {AREAS[-1]} region.</p>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <h2>Request a quote</h2>
      <div class="f2">
        <p><label for="f-name">Name <span aria-hidden="true">*</span></label><input id="f-name" name="name" autocomplete="name" required></p>
        <p><label for="f-phone">Phone <span aria-hidden="true">*</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></p>
      </div>
      <div class="f2">
        <p><label for="f-email">Email <span aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></p>
        <p><label for="f-sub">Suburb</label><input id="f-sub" name="suburb" autocomplete="address-level2"></p>
      </div>
      <p><label for="f-type">What do you need?</label>
        <select id="f-type" name="job-type">
          <option>New Colorbond fence</option><option>Hardifence</option><option>Timber or picket fence</option>
          <option>Pool fencing</option><option>Gates</option><option>Security or chainmesh fencing</option>
          <option>Storm damage or insurance repair</option><option>Asbestos fence removal</option><option>Something else</option>
        </select></p>
      <p><label for="f-msg">Message <span aria-hidden="true">*</span></label><textarea id="f-msg" name="message" rows="6" required placeholder="Approximate length, height, colour and anything else we should know"></textarea></p>
      <p class="small">* required</p>
      <button class="btn btn-primary" type="submit">Send request {I['arrow']}</button>
    </form>
  </div>
</section>"""
    write("contact.html", head("contact.html", "Contact Chambers Fencing | Free Fencing Quotes Bunbury",
        "Call Robin on 0427 236 760 or email chambersfencing@bigpond.com for a free fencing quote in Bunbury and the South West. Mon–Fri 7am–6pm.")
        + header("contact.html") + body + footer())

def build_simple():
    t = page_hero("Thank you", "Thanks, we’ve got your message", "We’ll be in touch soon. If it’s urgent, please give Robin a call.") + f"""
<section class="section"><div class="wrap narrow center"><p><a class="btn btn-primary" href="tel:{PHONE_TEL}">{I['phone']} {PHONE}</a> <a class="btn btn-ghost" href="index.html">Back to home</a></p></div></section>"""
    write("thanks.html", head("thanks.html", "Thank you | Chambers Fencing", "Thanks for contacting Chambers Fencing. We’ll be in touch soon.") + header("thanks.html") + t + footer())
    nf = page_hero("Page not found", "Sorry, we can’t find that page", "It may have moved when our website was updated.") + f"""
<section class="section"><div class="wrap narrow center"><p><a class="btn btn-primary" href="/index.html">Home page</a> <a class="btn btn-ghost" href="/fencing.html">Fencing types</a> <a class="btn btn-ghost" href="/contact.html">Contact us</a></p></div></section>"""
    page = head("404.html", "Page not found | Chambers Fencing", "The page you were looking for could not be found.") + header("404.html") + nf + footer()
    page = re.sub(r'(href|src)="(?!https?:|/|#|tel:|mailto:)([^"]+)"', r'\1="/\2"', page)
    write("404.html", page)

def build_meta():
    pages = ["", "fencing.html", "colorbond-fencing.html", "hardifence.html", "storm-damage.html", "faq.html", "about.html", "contact.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{DOMAIN}{u}</loc></url>\n" for u in pages) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
    red = {"fencing-contractors-bunbury.html": "fencing.html", "colorbond-fencing-bunbury.html": "colorbond-fencing.html",
           "hardifence-bunbury.html": "hardifence.html", "history-of-colorbond.html": "colorbond-fencing.html",
           "frequently-asked-questions.html": "faq.html", "fencing-insurance-claims.html": "storm-damage.html", "contact-us.html": "contact.html"}
    write("_redirects", "".join(f"/{a}  /{b}  301\n" for a, b in red.items()))

if __name__ == "__main__":
    build_index(); build_fencing(); build_colorbond(); build_hardifence(); build_storm(); build_faq(); build_about(); build_contact(); build_simple(); build_meta()
    print("built")

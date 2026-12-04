#!/usr/bin/env python3
"""Generates leads/igm-constructions-bunbury/site/*.html (static output, no build tools needed on the live site).
Run: python3 leads/igm-constructions-bunbury/source/build.py"""
import os, json, html
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "site")
DOMAIN = "https://www.igmconstructions.com.au/"
NAME = "IGM Constructions"
PHONE, PHONE_TEL = "08 9795 1077", "+61897951077"
MOB, MOB_TEL = "0419 924 396", "+61419924396"
FAX = "08 9795 1099"
EMAIL = "igmconst@bigpond.com"
YEAR = 2026

import sys
sys.path.insert(0, HERE)
from projects import P  # project data (titles, photos, alt text)

def esc(s): return html.escape(s, quote=True)

def dims(rel):
    with Image.open(os.path.join(SITE, rel)) as im: return im.size

ICON = {
 "phone": '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "mobile": '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 18h2"/></svg>',
 "mail": '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
 "pin": '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "home": '<svg aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/></svg>',
 "sofa": '<svg aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 11V8a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v3"/><path d="M2 13a2 2 0 0 1 4 0v2h12v-2a2 2 0 0 1 4 0v5H2z"/><path d="M5 18v2M19 18v2"/></svg>',
 "building": '<svg aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"/><path d="M5 21V7l7-4v18"/><path d="M19 21V11l-7-4"/><path d="M8 9v.01M8 12v.01M8 15v.01M8 18v.01"/></svg>',
 "award": '<svg aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="6"/><path d="M15.5 13.3 17 22l-5-3-5 3 1.5-8.7"/></svg>',
 "arrow": '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
}

NAV = [("index.html", "Home"), ("about.html", "Our Story"), ("services.html", "Services"),
       ("residential.html", "Residential"), ("commercial.html", "Commercial"),
       ("awards.html", "Awards"), ("contact.html", "Contact")]

def head(page, title, desc, og_image="images/hero-port-geographe-dusk.jpg", extra=""):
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
<meta name="theme-color" content="#1d2125">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra}</head>
"""

def header(page):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == page else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="index.html"><img src="images/igm-constructions-logo.png" alt="IGM Constructions home" width="160" height="63"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span class="menu-label">Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul>{items}</ul>
      <a class="btn btn-red nav-call" href="tel:{PHONE_TEL}">{ICON['phone']} {PHONE}</a>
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
    <div class="footer-brand">
      <img src="images/igm-constructions-logo.png" alt="IGM Constructions" width="160" height="63" loading="lazy">
      <p>A quality builder with a personal touch. Custom homes and commercial building throughout the South West of WA since 1981.</p>
    </div>
    <div>
      <h2 class="footer-h">Contact</h2>
      <ul class="footer-contact">
        <li>{ICON['phone']} <span>Office <a href="tel:{PHONE_TEL}">{PHONE}</a></span></li>
        <li>{ICON['mobile']} <span>Mobile <a href="tel:{MOB_TEL}">{MOB}</a></span></li>
        <li>{ICON['mail']} <a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ICON['pin']} <span>PO Box 283, Bunbury WA 6231</span></li>
      </ul>
    </div>
    <div>
      <h2 class="footer-h">Explore</h2>
      <ul class="footer-links">{links}</ul>
    </div>
  </div>
  <div class="wrap footer-base">
    <p>&copy; {YEAR} IGM Constructions. All rights reserved.</p>
    <p>Builders in Bunbury and the South West of Western Australia</p>
  </div>
</footer>
<div class="call-bar"><a href="tel:{PHONE_TEL}">{ICON['phone']} Call {PHONE}</a><a href="contact.html">{ICON['mail']} Enquire</a></div>
<script src="script.js" defer></script>
</body>
</html>
"""

def page_hero(eyebrow, h1, lead, img=None):
    style = f' style="--bg:url(\'{img}\')"' if img else ""
    cls = "page-hero has-img" if img else "page-hero"
    return f"""<section class="{cls}"{style}>
  <div class="wrap">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>
"""

def cta(title="Talk to us about your project", text="Whether you have finished drawings or just an idea, Rob and Laura would love to hear about it."):
    return f"""<section class="cta">
  <div class="wrap cta-in">
    <div>
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-red" href="tel:{PHONE_TEL}">{ICON['phone']} {PHONE}</a>
      <a class="btn btn-ghost" href="contact.html">Send an enquiry {ICON['arrow']}</a>
    </div>
  </div>
</section>
"""

def img(rel, alt, cls="", lazy=True, sizes=None):
    w, h = dims(rel)
    return f'<img src="{rel}" alt="{esc(alt)}" width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}{f" class=\"{cls}\"" if cls else ""}>'

def pimg(key, name):
    return f"images/projects/{key}-{name}-sm.jpg"

def project_card(key):
    title, cat, imgs = P[key]
    page = "residential.html" if cat == "residential" else "commercial.html"
    raw, name, alt = imgs[0]
    return f"""<a class="proj-card" href="{page}#{key}">
  {img(pimg(key, name), alt)}
  <span class="proj-card-txt"><span class="tag">{cat.title()}</span><span class="proj-name">{title}</span></span>
</a>"""

def gallery(key, heading_level=2):
    title, cat, imgs = P[key]
    tiles = []
    for i, (raw, name, alt) in enumerate(imgs):
        full = f"images/projects/{key}-{name}.jpg"
        cls = "g-item g-wide" if i == 0 and len(imgs) % 4 == 1 else "g-item"
        tiles.append(f'<a class="{cls}" href="{full}" data-lightbox="{key}" data-caption="{esc(title)}: {esc(alt)}">{img(pimg(key, name), alt)}</a>')
    return f"""<section class="project" id="{key}" aria-labelledby="{key}-h">
  <div class="project-head">
    <h{heading_level} id="{key}-h">{title}</h{heading_level}>
    <span class="count">{len(imgs)} photos</span>
  </div>
  <div class="gallery">
    {''.join(tiles)}
  </div>
</section>
"""

def write(name, content):
    with open(os.path.join(SITE, name), "w", encoding="utf-8") as f: f.write(content)

TESTIMONIALS = [
 ("We engaged IGM to assist us with the design and development of our building project. They were simply magnificent from the conception to the final delivery and beyond. The main thing with IGM was their relaxed manner and assistance with our project and best of all, no surprises. We are, in fact, presently using IGM to do our next project! I couldn’t recommend them highly enough.", "Ben Talbot"),
 ("Bunbury Cemetery Board have always found Rob and the team at IGM to have excellent communication, design and building advice. They provide very high building standards with an excellent finish. This together with a high standard of work ethics and their respectful attitude while in our sensitive work place is why the Bunbury Cemetery Board welcomes IGM and their trade persons on site without hesitation.", "Bunbury Cemetery Board"),
]

AWARDS = [
 ("Silver Trowel", "Binningup Residence"),
 ("Excellence in Concrete", "Binningup Residence"),
 ("Best Steel Building", None),
 ("Framed Construction", "Under $400,000"),
 ("Contract Homes", "$500,001 to $750,000"),
]
BADGES = ["2009", "2010", "2011", "2012", "2013", "2014", "2015", "2017"]

def badge_row(limit=None):
    out = []
    for y in BADGES[:limit] if limit else BADGES:
        out.append(f'<li>{img(f"images/awards/mba-{y}.jpg", f"Master Builders WA Bankwest Building Excellence Awards {y}, South West winner", lazy=False)}</li>')
    return f'<ul class="badges">{"".join(out)}</ul>'

# ---------------------------------------------------------------- index
def build_index():
    jsonld = {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
        "name": NAME, "url": DOMAIN,
        "logo": DOMAIN + "images/igm-constructions-logo.png",
        "image": DOMAIN + "images/hero-port-geographe-dusk.jpg",
        "telephone": "+61 8 9795 1077", "faxNumber": "+61 8 9795 1099", "email": EMAIL,
        "foundingDate": "1981",
        "founder": {"@type": "Person", "name": "Gino Maratea"},
        "address": {"@type": "PostalAddress", "postOfficeBoxNumber": "283", "addressLocality": "Bunbury",
                    "addressRegion": "WA", "postalCode": "6231", "addressCountry": "AU"},
        "areaServed": "South West, Western Australia",
        "description": "Multi award-winning builder of custom design-and-build homes and commercial projects in Bunbury and the South West of WA since 1981.",
    }
    ld = '<script type="application/ld+json">' + json.dumps(jsonld, indent=1, ensure_ascii=False) + "</script>\n"
    feat = "".join(project_card(k) for k in ["koombana-bay", "gelorup", "ferguson-valley", "binningup", "collie-ridge-resort", "bunbury-city-glass"])
    quotes = "".join(f'<figure class="quote"><blockquote><p>{esc(q)}</p></blockquote><figcaption>{esc(a)}</figcaption></figure>' for q, a in TESTIMONIALS)
    s = head("index.html", "IGM Constructions | Custom Home & Commercial Builders, Bunbury WA",
             "Multi award-winning Bunbury builders since 1981. Custom design-and-build homes, interior decoration and commercial building across the South West of WA. Call 08 9795 1077.",
             extra=ld)
    s += header("index.html")
    s += f"""<section class="hero">
  {img("images/hero-port-geographe-dusk.jpg", "Two-storey Port Geographe home built by IGM Constructions, lit up at dusk", "hero-img", lazy=False)}
  <div class="wrap hero-in">
    <p class="eyebrow">Bunbury &amp; the South West &middot; Since 1981</p>
    <h1>A quality builder with a personal touch</h1>
    <p class="lead">Custom design-and-build homes and commercial projects throughout the South West of WA. Founded by Gino Maratea in 1981, IGM Constructions is now in the capable hands of Rob and Laura Maratea.</p>
    <div class="hero-actions">
      <a class="btn btn-red" href="residential.html">See our homes {ICON['arrow']}</a>
      <a class="btn btn-ghost" href="contact.html">Talk about your project</a>
    </div>
  </div>
</section>
<section class="facts" aria-label="About IGM at a glance">
  <ul class="wrap facts-in">
    <li><strong>1981</strong><span>Established by Gino Maratea</span></li>
    <li><strong>2 generations</strong><span>of master builders</span></li>
    <li><strong>Multi award-winning</strong><span>Master Builders South West</span></li>
    <li><strong>Homes &amp; commercial</strong><span>Same attention to detail</span></li>
  </ul>
</section>
<section class="section">
  <div class="wrap split">
    <div class="split-txt">
      <p class="eyebrow dark">Who we are</p>
      <h2>Your building vision, made real</h2>
      <p>IGM Constructions have built a reputation for quality and excellence in custom design-and-build projects throughout the South West.</p>
      <p>We bring a personal touch to the business of making your building vision a reality. From the moment you bring your drawings to us, right through to handing you the keys, we provide the one-on-one service and hands-on involvement it takes to make your project stand out.</p>
      <a class="text-link" href="about.html">Read our story {ICON['arrow']}</a>
    </div>
    <div class="split-img">{img(pimg("gelorup", "alfresco-lounge"), "Covered alfresco deck with timber-lined ceiling at the Gelorup Residence")}</div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow dark">What we do</p>
      <h2>Design, build and interior decoration</h2>
    </div>
    <div class="cards3">
      <a class="svc-card" href="services.html"><span class="svc-ic">{ICON['home']}</span><h3>Custom homes</h3><p>A design-and-build process tailored to you, starting from whatever stage of documentation you’re already at.</p><span class="more">Our process {ICON['arrow']}</span></a>
      <a class="svc-card" href="services.html#interiors"><span class="svc-ic">{ICON['sofa']}</span><h3>Interior decoration</h3><p>Laura helps bring every detail to life, from furniture and art to colour selection and tiles.</p><span class="more">Interiors {ICON['arrow']}</span></a>
      <a class="svc-card" href="commercial.html"><span class="svc-ic">{ICON['building']}</span><h3>Commercial building</h3><p>From a commercial complex to a residential bungalow, the same attention to detail in every project.</p><span class="more">Commercial work {ICON['arrow']}</span></a>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head row">
      <div><p class="eyebrow dark">Portfolio</p><h2>Recent projects</h2></div>
      <a class="text-link" href="residential.html">View all projects {ICON['arrow']}</a>
    </div>
    <div class="proj-grid">{feat}</div>
  </div>
</section>
<section class="mission">
  <div class="wrap">
    <p class="mission-q">“Our mission is to provide our clients with a great building experience as well as quality and excellence.”</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head row">
      <div><p class="eyebrow dark">Recognition</p><h2>Award-winning building</h2></div>
      <a class="text-link" href="awards.html">See our awards {ICON['arrow']}</a>
    </div>
    {badge_row()}
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow dark">Kind words</p><h2>What our customers have to say</h2></div>
    <div class="quotes">{quotes}</div>
  </div>
</section>
"""
    s += cta() + footer()
    write("index.html", s)

# ---------------------------------------------------------------- about
def build_about():
    s = head("about.html", "Our Story & Team | IGM Constructions, Bunbury Builders Since 1981",
             "IGM Constructions was founded by Gino Maratea in 1981 and is now run by Rob and Laura Maratea: two generations of master builders in Bunbury and the South West.",
             og_image="images/projects/binningup-living-views.jpg")
    s += header("about.html")
    s += page_hero("Our story", "Building in the South West since 1981",
                   "IGM Constructions was established in 1981 and has built a reputation for quality and excellence in building and design.",
                   "images/binningup-bedroom-wide.jpg")
    s += f"""<section class="section">
  <div class="wrap split">
    <div class="split-txt">
      <h2>Two generations of master builders</h2>
      <p>Founded by Gino Maratea in 1981, IGM Constructions is now in the capable hands of Rob and Laura Maratea. We are a multi award-winning building company with two generations of master builders behind us.</p>
      <ul class="ticks">
        <li>We build a personal, one-on-one relationship with our clients to make sure the dreams and aspirations for their new home become a reality.</li>
        <li>From a commercial complex to a residential bungalow, IGM guarantees the same attention to detail in every project.</li>
        <li>We are passionate about building and focused on excellence.</li>
      </ul>
    </div>
    <div class="split-img">{img(pimg("binningup", "living-views"), "Living area with wall-to-wall windows at the award-winning Binningup Residence")}</div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow dark">The team</p><h2>Meet Rob and Laura</h2></div>
    <div class="team">
      <article class="person">
        <div class="person-top"><span class="mono" aria-hidden="true">RM</span><div><h3>Robert Maratea</h3><p class="role">Builder</p></div></div>
        <p>Rob Maratea is a second-generation builder. His passion lies in creating and building homes perfectly matched to each client’s wants and needs, and his favourite part of that process is working with the client and being hands-on at every stage of the build.</p>
        <p>Rob is highly approachable and knowledgeable about every element of the build. He has the ability to bring all the trades together to work as a team towards the final goal.</p>
      </article>
      <article class="person">
        <div class="person-top"><span class="mono" aria-hidden="true">LM</span><div><h3>Laura Maratea</h3><p class="role">Interior decoration</p></div></div>
        <p>Laura Maratea has developed a passion for interior decoration over a number of years.</p>
        <p>She loves sourcing great products, from furniture, art works and special trinkets to colour selection and tiles, to help clients bring every detail of their dream home to life. Helping clients decorate their dream home gives her great joy.</p>
      </article>
    </div>
    <p class="team-note">With their combined skills, Rob and Laura have created a business with a reputation for quality and excellence in building and design. Together they are passionate about building and focused on excellence.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow dark">Our clients</p><h2>Trusted by South West businesses</h2></div>
    <p class="narrow">Alongside custom homes, our commercial clients have included Collie Ridge Resort, Bunbury Nissan, Carwash Bunbury and Bunbury City Glass.</p>
    <div class="proj-grid three">{''.join(project_card(k) for k in ["collie-ridge-resort", "bunbury-nissan", "carwash-bunbury"])}</div>
  </div>
</section>
"""
    s += cta() + footer()
    write("about.html", s)

# ---------------------------------------------------------------- services
def build_services():
    steps = [
        ("Research", "Our process begins with research. Do you have kids? Is this your forever house? What do you need? The answers let us design a house suited to your lifestyle and needs."),
        ("Concept", "From there we present you with a concept, sketching out a vision of the finished house."),
        ("Design", "We design the house that you need, starting from whatever stage of documentation you’re already at. Already have drawings? Bring them to us."),
        ("Build", "We turn those designs into reality, with the one-on-one service and hands-on involvement it takes to make your project stand out."),
        ("Interior decoration", "Laura helps you choose the finishing touches: furniture, art works and special trinkets, colour selection and tiles."),
        ("Moving in", "Right through to handing you the keys, and the joys of moving in."),
    ]
    li = "".join(f'<li class="step"><span class="step-n" aria-hidden="true">{i+1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(steps))
    s = head("services.html", "Process & Services | Design, Build & Interiors | IGM Constructions",
             "Design, build and interior decoration with a process tailored to you, plus commercial building. IGM Constructions, Bunbury builders serving the South West of WA.",
             og_image="images/projects/koombana-bay-kitchen.jpg")
    s += header("services.html")
    s += page_hero("Process &amp; services", "Design, build and interior decoration",
                   "We will take you through a process tailored to your needs, from the stage of documentation you’re already at, right through to bringing your dream home to life and the joys of moving in.",
                   "images/projects/koombana-bay-living-kitchen.jpg")
    s += f"""<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow dark">How it works</p><h2>Our process</h2></div>
    <ol class="steps">{li}</ol>
  </div>
</section>
<section class="mission">
  <div class="wrap">
    <p class="mission-q">“For us, the most important part of this process is developing the friendship between builder and client, because we know that way you will get a better build.”</p>
  </div>
</section>
<section class="section" id="interiors">
  <div class="wrap split">
    <div class="split-img">{img(pimg("koombana-bay", "living-dining"), "Dining and living room with fireplace at the Koombana Bay Residence")}</div>
    <div class="split-txt">
      <p class="eyebrow dark">Interiors</p>
      <h2>Every detail of your dream home</h2>
      <p>Laura Maratea has a passion for interior decoration. She loves sourcing great products, from furniture, art works and special trinkets to colour selection and tiles, to help clients bring every detail of their dream home to life.</p>
      <a class="text-link" href="about.html">Meet the team {ICON['arrow']}</a>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap split">
    <div class="split-txt">
      <p class="eyebrow dark">Commercial</p>
      <h2>Commercial building</h2>
      <p>From a commercial complex to a residential bungalow, IGM guarantees the same attention to detail in every project. Our commercial work includes resort accommodation, a car dealership, a car wash and a glass showroom and factory.</p>
      <ul class="ticks">
        <li>Collie Ridge Resort</li><li>Bunbury Nissan</li><li>Carwash Bunbury</li><li>Bunbury City Glass</li>
      </ul>
      <a class="text-link" href="commercial.html">See our commercial projects {ICON['arrow']}</a>
    </div>
    <div class="split-img">{img(pimg("collie-ridge-resort", "overview"), "Collie Ridge Resort accommodation units built by IGM Constructions")}</div>
  </div>
</section>
"""
    s += cta("Already have drawings?", "Bring them to us. Wherever you are in the process, we’ll take it from there to handing you the keys.") + footer()
    write("services.html", s)

# ---------------------------------------------------------------- portfolio pages
def build_portfolio(cat):
    keys = [k for k, v in P.items() if v[1] == cat]
    other = "commercial.html" if cat == "residential" else "residential.html"
    chips = "".join(f'<li><a href="#{k}">{P[k][0]}</a></li>' for k in keys)
    if cat == "residential":
        title = "Residential Projects | Custom Homes in Bunbury & the South West | IGM Constructions"
        desc = "Photos of custom homes built by IGM Constructions in Koombana Bay, Ferguson Valley, Gelorup, Binningup, Busselton, Port Geographe and Bunbury."
        hero = page_hero("Portfolio", "Residential projects", "Custom homes across Bunbury and the South West, from coastal Binningup to the Ferguson Valley. Tap any photo to see it larger.", "images/projects/gelorup-pool.jpg")
        og = "images/projects/koombana-bay-front-facade.jpg"
    else:
        title = "Commercial Projects | Commercial Builders Bunbury | IGM Constructions"
        desc = "Commercial building by IGM Constructions: Collie Ridge Resort, Bunbury Nissan, Carwash Bunbury and Bunbury City Glass."
        hero = page_hero("Portfolio", "Commercial projects", "The same attention to detail we bring to every home, applied to resorts, showrooms and workplaces across the South West. Tap any photo to see it larger.", "images/projects/carwash-bunbury-dusk-wide.jpg")
        og = "images/projects/collie-ridge-resort-overview.jpg"
    s = head(f"{cat}.html", title, desc, og_image=og)
    s += header(f"{cat}.html") + hero
    s += f"""<section class="section">
  <div class="wrap">
    <nav class="tabs" aria-label="Portfolio type">
      <a href="residential.html"{' aria-current="page"' if cat == 'residential' else ''}>Residential</a>
      <a href="commercial.html"{' aria-current="page"' if cat == 'commercial' else ''}>Commercial</a>
    </nav>
    <nav aria-label="Jump to a project"><ul class="chips">{chips}</ul></nav>
    {''.join(gallery(k) for k in keys)}
  </div>
</section>
"""
    s += cta() + footer()
    write(f"{cat}.html", s)

# ---------------------------------------------------------------- awards
def build_awards():
    cards = "".join(
        f'<li class="award"><span class="award-ic">{ICON["award"]}</span><span class="winner">Winner</span><h3>{t}</h3>{f"<p>{esc(d)}</p>" if d else ""}</li>'
        for t, d in AWARDS)
    s = head("awards.html", "Awards | Multi Award-Winning Builder Bunbury | IGM Constructions",
             "IGM Constructions is a multi award-winning South West builder, with Master Builders WA Building Excellence Award wins including the Silver Trowel for the Binningup Residence.",
             og_image="images/projects/binningup-exterior.jpg")
    s += header("awards.html")
    s += page_hero("Recognition", "Awards", "IGM Constructions is a multi award-winning building company. Our wins include:")
    s += f"""<section class="section tight">
  <div class="wrap">
    <ul class="awards">{cards}</ul>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head"><h2>Master Builders South West winner</h2>
    <p class="narrow">Winner badges from the Master Builders WA &ndash; Bankwest Building Excellence Awards (South West).</p></div>
    {badge_row()}
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head row">
      <div><p class="eyebrow dark">Silver Trowel &amp; Excellence in Concrete</p><h2>The Binningup Residence</h2></div>
      <a class="text-link" href="residential.html#binningup">See all photos {ICON['arrow']}</a>
    </div>
    <div class="trio">
      {img(pimg("binningup", "exterior"), "Binningup Residence exterior with balconies above the dunes")}
      {img(pimg("binningup", "lounge-fireplace"), "Binningup Residence lounge with fireplace")}
      {img(pimg("binningup", "dining-stairs"), "Binningup Residence dining area and concrete staircase")}
    </div>
  </div>
</section>
"""
    s += cta() + footer()
    write("awards.html", s)

# ---------------------------------------------------------------- contact
def build_contact():
    s = head("contact.html", "Contact IGM Constructions | Builders in Bunbury WA | 08 9795 1077",
             "Contact IGM Constructions in Bunbury: call 08 9795 1077 or 0419 924 396, email igmconst@bigpond.com, or send an enquiry about your new home or commercial project.")
    s += header("contact.html")
    s += page_hero("Get in touch", "Contact us", "Thank you for your interest in IGM Constructions. For more information or to talk about your project, contact us on the details below or send us an enquiry.")
    s += f"""<section class="section tight">
  <div class="wrap contact-grid">
    <div class="contact-cards">
      <a class="c-card" href="tel:{PHONE_TEL}">{ICON['phone']}<span><span class="c-label">Office</span><span class="c-val">{PHONE}</span></span></a>
      <a class="c-card" href="tel:{MOB_TEL}">{ICON['mobile']}<span><span class="c-label">Mobile</span><span class="c-val">{MOB}</span></span></a>
      <a class="c-card" href="mailto:{EMAIL}">{ICON['mail']}<span><span class="c-label">Email</span><span class="c-val">{EMAIL}</span></span></a>
      <div class="c-card">{ICON['pin']}<span><span class="c-label">Postal address</span><span class="c-val">PO Box 283, Bunbury WA 6231</span></span></div>
      <p class="c-note">Fax: {FAX}<br>We build throughout Bunbury and the South West of Western Australia.</p>
    </div>
    <div class="form-wrap">
      <h2>Send an enquiry</h2>
      <p>Tell us a little about your project and we’ll get back to you.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field" class="form">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field-row">
          <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="f-type">Project type</label>
            <select id="f-type" name="project-type">
              <option>New custom home</option><option>Commercial building</option><option>Interior decoration</option><option>Something else</option>
            </select></div>
          <div class="field"><label for="f-where">Location of the build</label><input id="f-where" name="location" type="text" placeholder="e.g. Bunbury"></div>
        </div>
        <div class="field"><label for="f-msg">About your project</label><textarea id="f-msg" name="message" rows="6" required></textarea></div>
        <button class="btn btn-red" type="submit">Send enquiry</button>
      </form>
    </div>
  </div>
</section>
"""
    s += footer()
    write("contact.html", s)

def build_simple():
    s = head("thanks.html", "Thank You | IGM Constructions", "Thanks for contacting IGM Constructions. We'll be in touch soon about your project.")
    s += header("thanks.html")
    s += f"""<section class="page-hero center"><div class="wrap">
  <p class="eyebrow">Message sent</p>
  <h1>Thank you</h1>
  <p class="lead">Thanks for getting in touch. We’ll get back to you about your project soon. If it’s urgent, call us on <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
  <p><a class="btn btn-red" href="index.html">Back to home</a></p>
</div></section>
"""
    s += footer(); write("thanks.html", s)
    s = head("404.html", "Page Not Found | IGM Constructions", "Sorry, that page couldn't be found. Browse IGM Constructions' homes, commercial projects and contact details.")
    s += header("404.html")
    s += f"""<section class="page-hero center"><div class="wrap">
  <p class="eyebrow">Error 404</p>
  <h1>Page not found</h1>
  <p class="lead">Sorry, we couldn’t find that page. It may have moved when our website was updated.</p>
  <p class="hero-actions centered"><a class="btn btn-red" href="index.html">Home</a> <a class="btn btn-ghost" href="residential.html">Our projects</a> <a class="btn btn-ghost" href="contact.html">Contact us</a></p>
</div></section>
"""
    s += footer(); write("404.html", s)

def build_meta():
    pages = ["", "about.html", "services.html", "residential.html", "commercial.html", "awards.html", "contact.html"]
    urls = "".join(f"  <url><loc>{DOMAIN}{p}</loc></url>\n" for p in pages)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
    # keep old WordPress links working once live on Netlify
    redirects = {"/team/": "/about.html", "/our-story/": "/about.html", "/services/": "/services.html",
                 "/awards/": "/awards.html", "/portfolio/": "/residential.html",
                 "/portfolio-residential/": "/residential.html", "/portfolio-commercial/": "/commercial.html",
                 "/contact/": "/contact.html"}
    lines = [f"{a}  {b}  301" for a, b in redirects.items()]
    for k, v in P.items():
        lines.append(f"/portfolio_page/{OLD.get(k, k)}/  /{v[1]}.html  301")
    write("_redirects", "\n".join(lines) + "\n")

OLD = {"koombana-bay": "koombana-bay-residence", "ferguson-valley": "ferguson-valley-residence",
       "tree-street": "tree-street-residence", "gelorup": "gelorup-residence", "port-geographe": "port-geograph",
       "grand-canals": "grand-canals-by", "busselton": "busselton-property", "binningup": "binningup-property"}

if __name__ == "__main__":
    build_index(); build_about(); build_services(); build_portfolio("residential"); build_portfolio("commercial")
    build_awards(); build_contact(); build_simple(); build_meta()
    print("built")

#!/usr/bin/env python3
"""Generate the Charm City static site (output is plain HTML; this script is not deployed)."""
import json, sys
from pathlib import Path

OUT = Path(sys.argv[1])
DOMAIN = "https://www.charmcitycarpetsandpests.com.au"
NAME = "Charm City Carpet Care &amp; Pest Control"
PHONE = ("07 4153 5400", "+61741535400")
OFFMOB = ("0414 535 415", "+61414535415")
LAURIE = ("0414 856 778", "+61414856778")
EMAIL = "admin@charmcity.com.au"
YEAR = 2026

NAV = [
    ("index.html", "Home", "/"),
    ("pest-control-bundaberg.html", "Pest Control", "/pest-control-bundaberg"),
    ("termite-management-bundaberg.html", "Termites", "/termite-management-bundaberg"),
    ("carpet-cleaning-bundaberg.html", "Carpet Cleaning", "/carpet-cleaning-bundaberg"),
    ("about-charm-city-carpet-care-pest-control-bundaberg.html", "About", "/about-charm-city-carpet-care-pest-control-bundaberg"),
    ("testimonials.html", "Testimonials", "/testimonials"),
    ("contact.html", "Contact", "/contact"),
]

ICON = {
    "phone": '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    "mail": '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
    "pin": '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "check": '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>',
    "shield": '<svg aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "home": '<svg aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/></svg>',
    "users": '<svg aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/></svg>',
    "key": '<svg aria-hidden="true" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6M15.5 7.5l3 3L22 7l-3-3"/></svg>',
    "quote": '<svg aria-hidden="true" viewBox="0 0 24 24" width="34" height="34" fill="currentColor"><path d="M10 7H6a3 3 0 0 0-3 3v4h5v5H3M21 7h-4a3 3 0 0 0-3 3v4h5v5h-5" opacity=".0"/><path d="M4.6 17.8C3.5 16.6 3 15.4 3 13.4c0-3.5 2.5-6.6 6-8.2l.9 1.3C6.6 8.3 6 10.6 6.3 12c1.6-.1 3.6.5 3.6 2.9a3 3 0 0 1-3 3c-.9 0-1.8-.4-2.3-.1zm10 0c-1.1-1.2-1.6-2.4-1.6-4.4 0-3.5 2.5-6.6 6-8.2l.9 1.3c-3.3 1.8-3.9 4.1-3.6 5.5 1.6-.1 3.6.5 3.6 2.9a3 3 0 0 1-3 3c-.9 0-1.8-.4-2.3-.1z"/></svg>',
}


def tel(p, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a href="tel:{p[1]}"{c}>{p[0]}</a>'


def header(cur):
    items = "".join(
        f'<li><a href="{f}"{" aria-current=\"page\"" if f == cur else ""}>{label}</a></li>' for f, label, _ in NAV
    )
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap topbar-in">
  <span>Family owned &middot; serving Bundaberg since 1989</span>
  <span class="topbar-links">{ICON["phone"]} {tel(PHONE)} <span class="sep">|</span> {ICON["mail"]} <a href="mailto:{EMAIL}">{EMAIL}</a></span>
</div></div>
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="index.html"><img src="images/charm-city-logo.png" alt="Charm City carpet care &amp; pest control" width="351" height="82"></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span class="menu-label">Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul>{items}</ul>
      <a class="btn btn-call nav-call" href="tel:{PHONE[1]}">{ICON["phone"]} {PHONE[0]}</a>
    </nav>
  </div>
</header>'''


def footer():
    links = "".join(f'<li><a href="{f}">{label}</a></li>' for f, label, _ in NAV[1:])
    return f'''<section class="cta-band">
  <div class="wrap cta-in">
    <div><h2>Need pests gone or carpets fresh again?</h2>
    <p>Give Katie a call at the office, or send us a few details and we&rsquo;ll be in touch shortly.</p></div>
    <div class="cta-actions"><a class="btn btn-light" href="tel:{PHONE[1]}">{ICON["phone"]} {PHONE[0]}</a><a class="btn btn-outline-light" href="contact.html">Send an enquiry</a></div>
  </div>
</section>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="f-name">{NAME}</p>
      <p>Carpet, tile &amp; upholstery steam cleaning, pest control and termite management for Bundaberg and surrounding areas.</p>
    </div>
    <div>
      <h2 class="f-h">Services</h2>
      <ul class="f-list">{links}</ul>
    </div>
    <div>
      <h2 class="f-h">Contact</h2>
      <ul class="f-list">
        <li>Office: {tel(PHONE)}</li>
        <li>Office mobile: {tel(OFFMOB)}</li>
        <li>Laurie: {tel(LAURIE)}</li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>40 Sextant Drive, Innes Park QLD 4670</li>
      </ul>
    </div>
  </div>
  <div class="wrap f-bottom"><p>&copy; {YEAR} {NAME} &middot; ABN 12 542 208 371</p></div>
</footer>
<a class="mobile-call" href="tel:{PHONE[1]}">{ICON["phone"]} Call {PHONE[0]}</a>
<script src="script.js" defer></script>'''


def page(fname, title, desc, body, path, extra_head="", og_image="images/laurie-and-team-with-trailer.jpg"):
    html = f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}/{og_image}">
<meta name="theme-color" content="#006b3a">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">{extra_head}
</head>
<body>
{header(fname)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
    (OUT / fname).write_text(html, "utf-8")


def page_hero(kicker, h1, lead, img=None, alt=""):
    pic = f'<div class="ph-img"><img src="images/{img}" alt="{alt}" width="1200" height="800"></div>' if img else ""
    return f'''<section class="page-hero{' has-img' if img else ''}"><div class="wrap ph-in">
  <div class="ph-text"><p class="kicker">{kicker}</p><h1>{h1}</h1><p class="lead">{lead}</p>
  <div class="hero-actions"><a class="btn btn-primary" href="tel:{PHONE[1]}">{ICON["phone"]} Call {PHONE[0]}</a><a class="btn btn-ghost" href="contact.html">Send an enquiry</a></div></div>
  {pic}
</div></section>'''


T_KATE_SHORT = ("Ascot Real Estate have been using Charm City for over 10 years! We have always been impressed at the service &amp; high quality of work provided&hellip;", "Kate Young", "Property Manager, Ascot Real Estate")
T_KAREN_SHORT = ("My husband and I have used Charm City Carpet Care and Pest Control at both our home and our business for years. I would and DO recommend them to anyone!!", "Karen Christiansen", "Optical Superstore Bundaberg")


def quote_card(q, who, role, cls=""):
    return f'<figure class="quote {cls}">{ICON["quote"]}<blockquote><p>&ldquo;{q}&rdquo;</p></blockquote><figcaption><strong>{who}</strong><span>{role}</span></figcaption></figure>'


def quotes_strip():
    return f'''<section class="section quotes-band"><div class="wrap">
  <div class="section-head center"><p class="kicker">What our customers say</p><h2>Trusted by Bundaberg homes and businesses</h2></div>
  <div class="grid-2">{quote_card(*T_KATE_SHORT)}{quote_card(*T_KAREN_SHORT)}</div>
  <p class="center more-link"><a href="testimonials.html">Read more testimonials &rarr;</a></p>
</div></section>'''


# ---------------- HOME ----------------
jsonld = {
    "@context": "https://schema.org",
    "@type": "LocalBusiness",
    "name": "Charm City Carpet Care & Pest Control",
    "url": DOMAIN + "/",
    "logo": DOMAIN + "/images/charm-city-logo.png",
    "image": DOMAIN + "/images/laurie-and-team-with-trailer.jpg",
    "telephone": "+61 7 4153 5400",
    "email": EMAIL,
    "foundingDate": "1989",
    "address": {"@type": "PostalAddress", "streetAddress": "40 Sextant Drive", "addressLocality": "Innes Park",
                "addressRegion": "QLD", "postalCode": "4670", "addressCountry": "AU"},
    "areaServed": "Bundaberg and surrounding areas",
    "description": "Family-owned carpet, tile and upholstery steam cleaning, pest control and termite management in Bundaberg since 1989.",
}
home = f'''<section class="hero"><div class="wrap hero-in">
  <div class="hero-text">
    <p class="kicker">Bundaberg &middot; family business since 1989</p>
    <h1>Carpet cleaning, pest control &amp; termite management in Bundaberg</h1>
    <p class="lead">Hot-vapour steam cleaning for carpets, tiles, upholstery and mattresses, plus guaranteed pest control and thorough termite inspections &mdash; from one trusted local family team.</p>
    <div class="hero-actions"><a class="btn btn-primary" href="tel:{PHONE[1]}">{ICON["phone"]} Call {PHONE[0]}</a><a class="btn btn-ghost" href="contact.html">Send an enquiry</a></div>
    <ul class="ticks">
      <li>{ICON["check"]} Licensed pest technicians</li>
      <li>{ICON["check"]} All pest control services guaranteed</li>
      <li>{ICON["check"]} Rental move-out packages</li>
    </ul>
  </div>
  <div class="hero-img"><img src="images/laurie-and-team-with-trailer.jpg" alt="Two Charm City team members standing beside the green Charm City trailer" width="583" height="480" fetchpriority="high"></div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head center"><p class="kicker">What we do</p><h2>Three services, one local team</h2></div>
  <div class="cards">
    <a class="card" href="pest-control-bundaberg.html">
      <img src="images/pest-control-treatment-kitchen.jpg" alt="Technician spraying a pest treatment along a kitchen floor" width="484" height="480" loading="lazy">
      <div class="card-body"><h3>Pest control</h3><p>Cockroaches, spiders, ants, silverfish, fleas, rodents and other household pests &mdash; treated by licensed technicians.</p><span class="card-link">Pest control &rarr;</span></div>
    </a>
    <a class="card" href="termite-management-bundaberg.html">
      <img src="images/termatrac-termite-inspection.jpg" alt="Laurie using a Termatrac device to inspect a wall for termites" width="1400" height="1318" loading="lazy">
      <div class="card-body"><h3>Termite management</h3><p>Thorough inspections with the Termatrac device, written reports and proven treatment and baiting systems.</p><span class="card-link">Termite management &rarr;</span></div>
    </a>
    <a class="card" href="carpet-cleaning-bundaberg.html">
      <img src="images/upholstery-steam-cleaning.jpg" alt="Steam cleaning a suede lounge suite" width="1400" height="1050" loading="lazy">
      <div class="card-body"><h3>Carpet &amp; steam cleaning</h3><p>Carpets, tiles and hard floors, upholstery and mattresses brought back to life with hot-vapour steam.</p><span class="card-link">Carpet cleaning &rarr;</span></div>
    </a>
  </div>
</div></section>

<section class="section alt"><div class="wrap split">
  <div class="split-img"><img src="images/boss-500-hot-vapour-steam-cleaner.jpg" alt="The Boss 500 Hot Vapour steam cleaning unit mounted in the Charm City vehicle" width="634" height="480" loading="lazy"></div>
  <div class="split-text">
    <p class="kicker">Home of the Boss 500</p>
    <h2>Australian-made &ldquo;Hot Vapour&rdquo; steam cleaning</h2>
    <p>Charm City is home of the Australian-made Boss 500 &ldquo;Hot Vapour&rdquo; steam cleaning system &mdash; the most up-to-date cleaning process on the market, so your carpets are left hygienically clean and fresh.</p>
    <p>Our experienced operators also provide steam cleaning for:</p>
    <ul class="check-list">
      <li>{ICON["check"]} Tiles &amp; hard floors</li>
      <li>{ICON["check"]} Upholstery</li>
      <li>{ICON["check"]} Mattresses</li>
    </ul>
    <a class="btn btn-primary" href="carpet-cleaning-bundaberg.html">About our steam cleaning</a>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="features">
    <div class="feature">{ICON["shield"]}<h3>Guaranteed pest control</h3><p>We guarantee all of our pest control services and offer tips to help reduce the chance of bad infestations on your property.</p></div>
    <div class="feature">{ICON["home"]}<h3>Termite peace of mind</h3><p>Laurie is a licensed operator providing a thorough inspection and management process, so termites are stopped in their tracks.</p></div>
    <div class="feature">{ICON["key"]}<h3>Rental move-out packages</h3><p>Moving out of a rental? We offer package deals on carpet cleaning, flea treatments and pest control.</p></div>
    <div class="feature">{ICON["users"]}<h3>Local and family run</h3><p>Laurie and Katie Stephenson carry on the business Katie&rsquo;s parents built, serving generations of Bundaberg families.</p></div>
  </div>
</div></section>

{quotes_strip()}
'''
page("index.html", "Charm City Carpet Care &amp; Pest Control | Bundaberg Carpet Cleaning, Pest &amp; Termite Control",
     "Family-owned carpet steam cleaning, pest control and termite management in Bundaberg since 1989. Licensed technicians, guaranteed pest control. Call 07 4153 5400.",
     home, "/", extra_head='\n<script type="application/ld+json">' + json.dumps(jsonld, indent=1) + "</script>")

# ---------------- PEST CONTROL ----------------
pests = ["Cockroaches", "Spiders (including redbacks)", "Ants", "Silverfish", "Fleas", "Rodents", "Other household pests"]
pest_items = "".join(f"<li>{ICON['check']} {p}</li>" for p in pests)
pest = page_hero("Pest control", "Bundaberg pest control services",
                 "Whether it&rsquo;s a standard silverfish and cockroach spray or a more serious problem with fleas, redback spiders, rodents or ants, our licensed technicians have you covered.",
                 "pest-control-treatment-kitchen.jpg", "Charm City technician treating a kitchen for pests") + f'''
<section class="section"><div class="wrap split rev">
  <div class="split-text">
    <h2>The latest products, used responsibly</h2>
    <p>To make sure we&rsquo;re offering the very best service, our licensed technicians keep up with all the latest products and techniques available from our suppliers. Our priority is to use products that are both highly effective yet safe and environmentally responsible.</p>
    <p>Charm City Carpet Care &amp; Pest Control <strong>guarantees all of our pest control services</strong>, and we&rsquo;ll offer suggestions on how you can reduce the likelihood of bad infestations occurring on your property.</p>
    <p>Our technicians are happy to discuss treatment options and can supply literature to help you understand treatment processes for difficult problems like flea eradication.</p>
  </div>
  <div class="panel">
    <h3>We successfully treat</h3>
    <ul class="check-list big">{pest_items}</ul>
  </div>
</div></section>
<section class="section alt"><div class="wrap split">
  <div class="split-text">
    <p class="kicker">Rentals &amp; move-outs</p>
    <h2>Package deals for rental move-outs</h2>
    <p>If rental move-out services are required, we offer package deals on carpet cleaning, flea treatments and pest control &mdash; one booking, one team.</p>
    <a class="btn btn-primary" href="contact.html">Ask about a package</a>
  </div>
  <div class="panel soft">
    <h3>Also on termites?</h3>
    <p>Termite management is a major part of our service. Laurie is a licensed operator providing thorough inspections and treatment.</p>
    <a class="text-link" href="termite-management-bundaberg.html">Termite management &rarr;</a>
  </div>
</div></section>
{quotes_strip()}
'''
page("pest-control-bundaberg.html", "Pest Control Bundaberg | Charm City Carpet Care &amp; Pest Control",
     "Guaranteed pest control in Bundaberg for cockroaches, spiders, ants, silverfish, fleas and rodents. Licensed technicians, safe and responsible products.",
     pest, "/pest-control-bundaberg")

# ---------------- TERMITES ----------------
products = [
    ("Termidor", "A non-repellent chemical termite treatment added to the soil surrounding existing structures."),
    ("Altis", "An anti-termite reticulation system for perimeter and under-slab applications."),
    ("Exterra", "A high-quality and environmentally friendly interception and baiting system."),
    ("Homeguard", "A pre-construction system that stops, kills and repels termites."),
    ("Termx Replenishment System", "A specially designed pipe system used to apply termiticide under pressure to saturate the soil surrounding a structure."),
]
prod = "".join(f'<div class="product"><h3>{n}</h3><p>{d}</p></div>' for n, d in products)
term = page_hero("Termite management", "Bundaberg termite inspections &amp; management",
                 "If your home is under attack by these tiny homewreckers, you can have peace of mind that they&rsquo;ll be stopped in their tracks. Laurie is a licensed operator providing a thorough inspection and management process.",
                 "termatrac-termite-inspection.jpg", "Laurie inspecting a wall with a Termatrac device") + f'''
<section class="section"><div class="wrap narrow">
  <h2>It starts with a proper inspection</h2>
  <p>The most important part of any successful termite treatment is the termite inspection. <strong>Don&rsquo;t accept any quote without a termite inspection report being issued.</strong></p>
  <p>Every home is different, and every termite infestation is different &mdash; so each home needs to be fully inspected before we know what we&rsquo;re dealing with and what treatment is required.</p>
  <p>With annual inspections, Charm City Carpet Care &amp; Pest Control can give you peace of mind, and we can also advise you on how to stop termites attacking your home.</p>
  <div class="callout">{ICON["shield"]}<div><h3>We use Termatrac on every inspection</h3><p>Termatrac is a hand-held device that detects movement, moisture and temperature within the walls of your home, allowing us to give you the most accurate inspection report.</p></div></div>
</div></section>
<section class="section alt"><div class="wrap">
  <div class="section-head center"><p class="kicker">Products</p><h2>Accredited professional termite products</h2><p>Charm City Carpet Care &amp; Pest Control is accredited to use the following professional products:</p></div>
  <div class="products">{prod}</div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head center"><p class="kicker">Real jobs</p><h2>What termite damage looks like</h2><p>Photos of termite damage found on local inspections.</p></div>
  <div class="gallery">
    <img src="images/termite-damage-5.jpg" alt="Termite damage eating through painted timber framing" width="1400" height="804" loading="lazy">
    <img src="images/termite-damage-4.jpg" alt="Wall lining eaten away by termites" width="1400" height="804" loading="lazy">
    <img src="images/termite-damage-1.jpg" alt="Termite mud leads breaking through a ceiling cornice" width="1400" height="804" loading="lazy">
    <img src="images/termite-damage-3.jpg" alt="Termite-damaged timber post against a brick wall" width="1400" height="804" loading="lazy">
  </div>
</div></section>
'''
page("termite-management-bundaberg.html", "Termite Inspections &amp; Management Bundaberg | Charm City",
     "Licensed termite inspections and management in Bundaberg using the Termatrac device, with Termidor, Altis, Exterra, Homeguard and Termx systems.",
     term, "/termite-management-bundaberg", og_image="images/termatrac-termite-inspection.jpg")

# ---------------- CARPET ----------------
carpet = page_hero("Carpet &amp; steam cleaning", "Bundaberg carpet steam cleaning",
                   "We pride ourselves on the quality of our steam cleaning. Our fleet of self-powered machines is spearheaded by our &ldquo;Hot Vapour&rdquo; unit, removing ground-in dirt and stains like never before.",
                   "carpet-steam-cleaning.jpg", "Steam cleaning wand drawing a clean stripe across a carpet") + f'''
<section class="section"><div class="wrap">
  <div class="svc-rows">
    <div class="svc-row">
      <img src="images/boss-500-hot-vapour-steam-cleaner.jpg" alt="Boss 500 Hot Vapour steam cleaning unit" width="634" height="480" loading="lazy">
      <div><h2>Carpet steam cleaning</h2><p>Charm City is home of the Australian-made Boss 500 &ldquo;Hot Vapour&rdquo; steam cleaning system. All our machines are self-powered, and the latest &ldquo;Hot Vapour&rdquo; technology lifts ground-in dirt and stains, so we&rsquo;re even more confident of customer satisfaction on the hardest-to-clean jobs. Your carpets are left hygienically clean and fresh.</p></div>
    </div>
    <div class="svc-row">
      <img src="images/outdoor-tile-cleaning.jpg" alt="Steam cleaning outdoor patio tiles" width="640" height="425" loading="lazy">
      <div><h2>Tile &amp; hard floor steam cleaning</h2><p>With ceramic floor tiles so popular, our hard floor steam cleaning unit lets you watch your tiles and grout come back to life as our experienced operators remove the built-up grime &mdash; indoors and out.</p></div>
    </div>
    <div class="svc-row">
      <img src="images/upholstery-steam-cleaning.jpg" alt="Steam cleaning a fabric lounge" width="1400" height="1050" loading="lazy">
      <div><h2>Upholstery &amp; mattresses</h2><p>Lounge suites and dining chairs can get a new lease on life with our steam cleaning treatment. To complement this, we also provide fabric protection to prolong the life of your furniture. We steam clean mattresses too.</p></div>
    </div>
  </div>
</div></section>
<section class="section alt"><div class="wrap split">
  <div class="split-text">
    <p class="kicker">Rentals &amp; move-outs</p>
    <h2>Moving out? Bundle it.</h2>
    <p>We offer package deals on carpet cleaning, flea treatments and pest control for rental move-outs.</p>
    <a class="btn btn-primary" href="contact.html">Ask about a package</a>
  </div>
  {quote_card("We are always very happy with how clean and new the carpets look after John and Laurie do their &lsquo;thing&rsquo; &hellip; and the result we got from the indoor/outdoor tile cleaner was nothing short of incredible &ndash; I didn&rsquo;t realise I had white tile grout!!", "Karen Christiansen", "Business Owner, Optical Superstore Bundaberg")}
</div></section>
'''
page("carpet-cleaning-bundaberg.html", "Carpet, Tile &amp; Upholstery Steam Cleaning Bundaberg | Charm City",
     "Hot-vapour carpet steam cleaning in Bundaberg with the Australian-made Boss 500, plus tile and hard floor, upholstery and mattress cleaning and fabric protection.",
     carpet, "/carpet-cleaning-bundaberg", og_image="images/carpet-steam-cleaning.jpg")

# ---------------- ABOUT ----------------
team = [("Laurie Stephenson", "Carpet Cleaning Specialist, Pest Technician &amp; Termite Specialist"),
        ("Katie Stephenson", "Administration"),
        ("Jye Garland", "Carpet Cleaning Specialist &amp; Pest Technician"),
        ("Peter Stephenson", "Carpet Cleaning Specialist &amp; Pest Technician")]
team_html = "".join(
    f'<div class="person"><span class="avatar" aria-hidden="true">{"".join(w[0] for w in n.split())}</span><h3>{n}</h3><p>{r}</p></div>'
    for n, r in team)
about = page_hero("About us", "A Bundaberg family business since 1989",
                  "At Charm City Carpet Care &amp; Pest Control, we&rsquo;re proud to continue a family tradition that has been serving the Bundaberg community since 1989.",
                  "laurie-and-team-with-trailer.jpg", "Charm City team members beside the company trailer") + f'''
<section class="section"><div class="wrap narrow prose">
  <h2>Laurie and Katie Stephenson</h2>
  <p>We&rsquo;re Laurie and Katie Stephenson, the current owners of the business. In 2008 we took over from Katie&rsquo;s parents, John and Christine Anear, who built the company from a small local cleaning service into one of Bundaberg&rsquo;s longest-running carpet cleaning and pest control businesses. Their commitment to quality service and strong relationships within the community created the foundation we proudly continue today.</p>
  <p>Having grown up around the business, we understand the importance of reliability, honest advice and delivering results our customers can trust. Our goal is to maintain the strong reputation the business has built over the years while continuing to improve and expand the services we offer to homes and businesses across Bundaberg and surrounding areas.</p>
  <p><strong>Laurie</strong> specialises in pest control and is particularly passionate about termite management. Protecting homes and businesses from termite damage is something he takes very seriously, and he is committed to staying up to date with the latest techniques, products and industry standards so our customers receive the best protection possible.</p>
  <p><strong>Katie</strong> manages the administration and day-to-day running of the business, making sure everything runs smoothly and that every customer receives friendly, professional service from the moment they contact us.</p>
  <p>We&rsquo;re also supported by our valued team members, <strong>Jye and Peter</strong>, who specialise in carpet cleaning and pest control. Their experience, attention to detail and commitment to quality help ensure every job is completed to the high standards our customers expect.</p>
  <p>As a family business, we value the trust our customers place in us. Many of the people we work for have been with Charm City for years, and we&rsquo;re grateful to continue serving multiple generations of families in the Bundaberg community.</p>
  <p class="pull">Together, we&rsquo;re committed to keeping Charm City at the top of its game by providing reliable service, expert advice and results our customers can depend on.</p>
</div></section>
<section class="section alt"><div class="wrap">
  <div class="section-head center"><p class="kicker">The team</p><h2>Who you&rsquo;ll deal with</h2></div>
  <div class="team">{team_html}</div>
</div></section>
'''
page("about-charm-city-carpet-care-pest-control-bundaberg.html", "About Us | Charm City Carpet Care &amp; Pest Control Bundaberg",
     "Meet Laurie and Katie Stephenson and the Charm City team, continuing a Bundaberg family carpet cleaning and pest control business that began in 1989.",
     about, "/about-charm-city-carpet-care-pest-control-bundaberg")

# ---------------- TESTIMONIALS ----------------
tq = [
    ("Ascot Real Estate have been using Charm City for over 10 years! Staff, tenants and landlords have always been impressed at the service and high quality of work provided, not to mention their loyalty over the years!", "Kate Young", "Property Manager, Ascot Real Estate"),
    ("We use them because they are the best.", "Micaela Cameron", "Office Manager, Bundaberg City Realty"),
    ("My husband and I have used Charm City Carpet Care and Pest Control at both our home and our business for years. We are always very happy with how clean and new the carpets look after John and Laurie do their &lsquo;thing&rsquo;, we haven&rsquo;t had a problem with pests since they&rsquo;ve started doing our pest control several years ago, and the result we got from the indoor/outdoor tile cleaner was nothing short of incredible &ndash; I didn&rsquo;t realise I had white tile grout!! I would and DO recommend them to anyone!!", "Karen Christiansen", "Business Owner, Optical Superstore Bundaberg"),
    ("When it comes to carpet care and pest control, there&rsquo;s one local business we rely on &ndash; Charm City Carpet Care &amp; Pest Control. We have been using their services for over 7 years. They are trustworthy, reliable and 100% professional, there is no job too big or small. Recently we had a wasp nest in our entertainment area and within an hour of phoning them, they had taken care of the nest. I would confidently recommend them to any family or business knowing that you will be happy with the results.", "Jodie Herwig", "Home owner"),
]
testi = page_hero("Testimonials", "What our customers say",
                  "Real estate agents, local businesses and Bundaberg families who&rsquo;ve trusted Charm City for years.") + f'''
<section class="section"><div class="wrap">
  <div class="quote-grid">{"".join(quote_card(*t) for t in tq)}</div>
</div></section>
'''
page("testimonials.html", "Testimonials | Charm City Carpet Care &amp; Pest Control Bundaberg",
     "Read what Bundaberg real estate agents, businesses and home owners say about Charm City Carpet Care & Pest Control.",
     testi, "/testimonials")

# ---------------- CONTACT ----------------
contact = page_hero("Contact", "Contact Charm City",
                    "Call the office, Laurie&rsquo;s mobile, or send us an enquiry below and one of our team will be in touch shortly.") + f'''
<section class="section"><div class="wrap contact-grid">
  <div class="contact-info">
    <h2>Get in touch</h2>
    <ul class="contact-list">
      <li>{ICON["phone"]}<div><span class="lbl">Office</span>{tel(PHONE, "big")}</div></li>
      <li>{ICON["phone"]}<div><span class="lbl">Office mobile</span>{tel(OFFMOB, "big")}</div></li>
      <li>{ICON["phone"]}<div><span class="lbl">Laurie&rsquo;s mobile</span>{tel(LAURIE, "big")}</div></li>
      <li>{ICON["mail"]}<div><span class="lbl">Email</span><a class="big" href="mailto:{EMAIL}">{EMAIL}</a></div></li>
      <li>{ICON["pin"]}<div><span class="lbl">Address</span>40 Sextant Drive<br>Innes Park QLD 4670</div></li>
    </ul>
    <p class="muted">Servicing Bundaberg and surrounding areas.</p>
  </div>
  <div class="form-card">
    <h2>Send us an enquiry</h2>
    <p>Please complete the required fields and one of our team members will be in touch shortly.</p>
    <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <div class="field"><label for="f-name">Full name <span aria-hidden="true">*</span></label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
      <div class="field"><label for="f-email">Email address <span aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="f-service">Service</label><select id="f-service" name="service">
        <option>Pest control</option><option>Termite inspection / management</option><option>Carpet cleaning</option><option>Tile &amp; hard floor cleaning</option><option>Upholstery / mattress cleaning</option><option>Rental move-out package</option><option>Something else</option></select></div>
      <div class="field"><label for="f-msg">Your enquiry <span aria-hidden="true">*</span></label><textarea id="f-msg" name="message" rows="5" required></textarea></div>
      <button class="btn btn-primary" type="submit">Send enquiry</button>
    </form>
  </div>
</div></section>
<section class="map-band"><div class="wrap">
  <iframe title="Map showing 40 Sextant Drive, Innes Park QLD" src="https://www.google.com/maps?q=40+Sextant+Drive,+Innes+Park+QLD+4670&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
</div></section>
'''
page("contact.html", "Contact Us | Charm City Carpet Care &amp; Pest Control Bundaberg",
     "Contact Charm City Carpet Care & Pest Control in Innes Park, Bundaberg. Office 07 4153 5400, email admin@charmcity.com.au, or send an enquiry online.",
     contact, "/contact")

# ---------------- THANKS / 404 ----------------
thanks = f'''<section class="section simple"><div class="wrap narrow center">
  <span class="big-icon">{ICON["check"]}</span>
  <h1>Thanks &mdash; your enquiry is on its way</h1>
  <p class="lead">One of our team will be in touch shortly. If it&rsquo;s urgent, give the office a call on {tel(PHONE)}.</p>
  <a class="btn btn-primary" href="index.html">Back to home</a>
</div></section>'''
page("thanks.html", "Thank You | Charm City Carpet Care &amp; Pest Control",
     "Thanks for contacting Charm City Carpet Care & Pest Control. We'll be in touch shortly.", thanks, "/thanks")

nf = f'''<section class="section simple"><div class="wrap narrow center">
  <p class="kicker">Error 404</p>
  <h1>Sorry, we can&rsquo;t find that page</h1>
  <p class="lead">It may have moved when our website was updated. Try one of these instead:</p>
  <ul class="pill-links">{"".join(f'<li><a href="/{f}">{l}</a></li>' for f, l, _ in NAV)}</ul>
</div></section>'''
page("404.html", "Page Not Found | Charm City Carpet Care &amp; Pest Control",
     "The page you were looking for couldn't be found. Find Charm City's pest control, termite and carpet cleaning pages here.", nf, "/404")

# ---------------- sitemap / robots ----------------
urls = "".join(f"  <url><loc>{DOMAIN}{p}</loc></url>\n" for _, _, p in NAV)
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
print("built")

# 404 can be served at any depth: make its asset/nav links root-absolute
import re as _re
p404 = OUT / "404.html"
s = p404.read_text("utf-8")
s = _re.sub(r'(href|src)="(?!/|https?:|tel:|mailto:|#)([^"]+)"', r'\1="/\2"', s)
p404.write_text(s, "utf-8")

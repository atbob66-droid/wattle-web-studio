"""Builds leads/karamfiles-builders-manjimup/site/*.html from their real content.
Run: python3 build.py ../site   (images, styles.css and script.js live in site/)
"""
import json, sys, os

SITE = sys.argv[1]
DOMAIN = "https://www.kbhomes.com.au/"
OFFICE = "(08) 9777 1900"; OFFICE_TEL = "tel:+61897771900"
SAM = "0418 919 168"; SAM_TEL = "tel:+61418919168"
FRAN = "0417 963 133"; FRAN_TEL = "tel:+61417963133"
EMAIL = "info@kbhomes.com.au"
MAPS = "https://www.google.com/maps/search/?api=1&query=Karamfiles+Builders+122+Giblett+Street+Manjimup+WA+6258"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800&family=Source+Serif+4:wght@400;600&display=swap">')
AREA = ["Manjimup", "Pemberton", "Bridgetown", "Boyup Brook", "Nannup", "Donnybrook", "Northcliffe", "Walpole"]

def I(name):
    p = {
      "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
      "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
      "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
      "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
      "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
      "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
      "home": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
      "reno": '<path d="M3 20h18"/><path d="M5 20V9l6-4 6 4v3"/><path d="m14 20 6-6-2-2-6 6v2z"/>',
      "office": '<rect x="4" y="3" width="11" height="18"/><path d="M15 9h5v12h-5"/><path d="M7 7h2M7 11h2M7 15h2M11 7h1M11 11h1M11 15h1"/>',
      "shed": '<path d="M2 11 12 5l10 6"/><path d="M4 10v10h16V10"/><path d="M8 20v-7h8v7M8 16h8"/>',
      "tool": '<path d="M14.5 5.5a4 4 0 0 0 4.9 4.9L21 12l-9 9-3-3 9-9-1.6-1.6a4 4 0 0 0-4.9-4.9l2.3 2.3-1.4 1.4z"/><path d="m3 21 4-4"/>',
      "plan": '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M3 10h8v11M11 14h10M15 3v7"/>',
      "clip": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 10h6M9 14h6M9 18h3"/>',
      "truck": '<path d="M2 7h11v9H2zM13 10h5l3 3v3h-8"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
      "therm": '<rect x="3" y="5" width="18" height="12" rx="2"/><circle cx="12" cy="11" r="3.2"/><path d="M8 21h8M12 17v4"/>',
      "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
      "award": '<circle cx="12" cy="9" r="6"/><path d="m8.5 13.5-1.5 7.5 5-3 5 3-1.5-7.5"/>',
      "check": '<path d="m5 12 4.5 4.5L19 7"/>',
      "map": '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
    }[name]
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'

def RIPPLE(cls="ripple"):
    rings = "".join(f'<ellipse cx="400" cy="300" rx="{60+i*58}" ry="{34+i*33}"/>' for i in range(9))
    return f'<svg class="{cls}" viewBox="0 0 800 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">{rings}</svg>'

BADGE = ('<span class="badge" aria-hidden="true"><svg viewBox="0 0 120 72"><ellipse cx="60" cy="36" rx="57" ry="33"/><ellipse class="in" cx="60" cy="36" rx="51" ry="28"/></svg>'
         '<span class="b-txt"><small>Est.</small>1948</span></span>')

NAV = [("index.html", "Home"), ("services.html", "Services"), ("projects.html", "Projects"), ("about.html", "About"), ("contact.html", "Contact")]

def img(src, alt, w=630, h=473, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<img src="images/{src}" alt="{alt}" width="{w}" height="{h}"{c}>'

def page(fn, title, desc, body, current=None, og_img="images/summer-daze-colorbond-two-storey.jpg", jsonld=None):
    url = DOMAIN + ("" if fn == "index.html" else fn)
    nav = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></li>' for h, t in NAV)
    ld = f'<script type="application/ld+json">{json.dumps(jsonld)}</script>\n' if jsonld else ""
    area = ", ".join(AREA[:-1]) + " and " + AREA[-1]
    html = f'''<!doctype html>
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
<meta property="og:image" content="{DOMAIN}{og_img}">
<meta property="og:locale" content="en_AU">
<meta name="theme-color" content="#002D56">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="Karamfiles Builders, home"><img src="images/kb-logo.png" alt="" width="144" height="78" class="logo"><span class="brand-txt">Karamfiles Builders<small>Manjimup &middot; Est. 1948</small></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{I("menu")}<span>Menu</span></button>
    <nav id="nav" class="nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="btn btn-blue head-cta" href="{OFFICE_TEL}">{I("phone")}{OFFICE}</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  {RIPPLE("ripple foot-ripple")}
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-about">
        <p class="foot-brand"><img src="images/kb-logo.png" alt="" width="144" height="78" class="logo"><span>Karamfiles Builders</span></p>
        <p>Southwest master country builders. Three generations of the Karamfiles family, building in the South West of Western Australia since 1948.</p>
        <p class="foot-area">Servicing {area}, and all towns in between.</p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul class="foot-list">
          <li>{I("phone")}<span>Office <a href="{OFFICE_TEL}">{OFFICE}</a></span></li>
          <li>{I("phone")}<span>Sam <a href="{SAM_TEL}">{SAM}</a></span></li>
          <li>{I("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{I("pin")}<span>122 Giblett Street, Manjimup WA<br>PO Box 107, Manjimup WA 6258</span></li>
        </ul>
      </div>
      <div>
        <h2>Showroom hours</h2>
        <p class="foot-hours">Monday to Friday<br>8.30am &ndash; 5.00pm</p>
        <p class="foot-small">Outside those hours, call to arrange an appointment.</p>
        <h2 class="foot-h2b">Pages</h2>
        <ul class="foot-links">{nav}</ul>
      </div>
    </div>
    <p class="foot-legal">&copy; 2026 Karamfiles Builders, Manjimup WA. Members of Master Builders WA and the Housing Industry Association.</p>
  </div>
</footer>
<div class="callbar" aria-label="Quick contact">
  <a href="{OFFICE_TEL}" class="cb-call">{I("phone")}Call the office</a>
  <a href="contact.html#enquire" class="cb-quote">{I("mail")}Enquire</a>
</div>
<script src="script.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(SITE, fn), "w") as f:
        f.write(html)

def cta_band(h="Let&rsquo;s talk about your project", p="Call the office or Sam direct, drop into the showroom on Giblett Street, or send us the details and we&rsquo;ll get back to you."):
    return f'''<section class="cta-band">
  {RIPPLE()}
  <div class="wrap cta-in">
    <div>
      <h2>{h}</h2>
      <p>{p}</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-light" href="{OFFICE_TEL}">{I("phone")}Office {OFFICE}</a>
      <a class="btn btn-ghost" href="{SAM_TEL}">{I("phone")}Sam {SAM}</a>
      <a class="text-link light" href="contact.html#enquire">Send an enquiry {I("arrow")}</a>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- index
JSONLD = {
  "@context": "https://schema.org", "@type": "GeneralContractor",
  "name": "Karamfiles Builders", "url": DOMAIN,
  "logo": DOMAIN + "images/kb-logo.png", "image": DOMAIN + "images/summer-daze-colorbond-two-storey.jpg",
  "description": "Family builder in Manjimup, WA since 1948: new homes, commercial developments, industrial and farm sheds, renovations, maintenance, design and drafting.",
  "telephone": "+61 8 9777 1900", "email": EMAIL, "foundingDate": "1948",
  "address": {"@type": "PostalAddress", "streetAddress": "122 Giblett Street", "addressLocality": "Manjimup", "addressRegion": "WA", "postalCode": "6258", "addressCountry": "AU"},
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:30", "closes": "17:00"}],
  "areaServed": [{"@type": "City", "name": t + ", WA"} for t in AREA + ["Boyup Brook"] if t != "Boyup Brook"] ,
  "memberOf": [{"@type": "Organization", "name": "Master Builders Association of Western Australia"}, {"@type": "Organization", "name": "Housing Industry Association"}],
}
JSONLD["areaServed"] = [{"@type": "City", "name": t + ", WA"} for t in AREA]

SERVICES_SHORT = [
  ("home", "New homes", "Framed, veneered, double brick, rammed earth and pole homes, built to your own plans or ours.", "services.html#new-homes"),
  ("reno", "Renovations &amp; additions", "Keep the home you love and add the space you need. From tired cottage to modern family home.", "services.html#renovations"),
  ("office", "Commercial developments", "Concept, design and construct: steel, tilt panel, masonry or timber frame.", "services.html#commercial"),
  ("shed", "Industrial &amp; farm sheds", "Machinery sheds, workshops, hangars and warehouses, built by a registered builder.", "services.html#sheds"),
  ("tool", "Maintenance &amp; repairs", "White ant damage, sagging ceilings, re-roofing, leaks, cracking and insurance work.", "services.html#maintenance"),
  ("plan", "Design &amp; drafting", "In-house design and drafting, free of charge when you build with Karamfiles Builders.", "services.html#design"),
]

cards = "".join(f'''<li><a class="svc-card" href="{u}">{I(ic)}<h3>{t}</h3><p>{d}</p><span class="more">More {I("arrow")}</span></a></li>''' for ic, t, d, u in SERVICES_SHORT)
towns = "".join(f"<li>{t}</li>" for t in AREA)

index = f'''<section class="hero">
  {RIPPLE()}
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow light">Manjimup &middot; Lower South West WA &middot; since 1948</p>
      <h1>The southwest&rsquo;s master country builders.</h1>
      <p class="lede">New homes, commercial buildings, farm sheds, renovations and maintenance, from Donnybrook to Walpole and Boyup Brook to Nannup. Three generations of the Karamfiles family, building in the South West since 1948.</p>
      <div class="hero-actions">
        <a class="btn btn-light btn-lg" href="{OFFICE_TEL}">{I("phone")}Call {OFFICE}</a>
        <a class="btn btn-ghost btn-lg" href="contact.html#enquire">Discuss your project</a>
      </div>
      <p class="hero-small">Or call Sam Karamfiles direct on <a href="{SAM_TEL}">{SAM}</a></p>
    </div>
    <figure class="hero-photo">
      {img("summer-daze-colorbond-two-storey.jpg", "Two-storey Colorbond-clad home with a glass-fronted upper balcony, built by Karamfiles Builders", cls="hero-img")}
      {BADGE}
      <figcaption>&ldquo;Summer Daze&rdquo; &middot; Colorbond-clad two-storey home</figcaption>
    </figure>
  </div>
</section>

<section class="facts" aria-label="Karamfiles Builders at a glance">
  <ul class="wrap facts-in">
    <li><strong>1948</strong><span>Family business founded in Manjimup</span></li>
    <li><strong>3 generations</strong><span>Peter, Paul and now Sam Karamfiles</span></li>
    <li><strong>MBA &amp; HIA</strong><span>Award winners 1994 to 2012</span></li>
    <li><strong>In-house team</strong><span>Carpenters, labourers, apprentices and our own machinery</span></li>
  </ul>
</section>

<section class="section intro">
  <div class="wrap split">
    <div class="split-copy">
      <p class="eyebrow">How we build</p>
      <h2>We don&rsquo;t keep you off site.</h2>
      <p>Karamfiles Builders take responsibility for achieving your project goals while keeping you involved along the way. Resolving issues personally is how we differ from the average &ldquo;sausage factory&rdquo; home builder. We don&rsquo;t keep you off site to hide anything, and we don&rsquo;t make you apply in writing for a supervised inspection of your own investment.</p>
      <p>Our reputation is built on the highest standard of work and on clients having a personal say. It may be an old-fashioned approach, but three generations on, the formula works.</p>
      <ul class="ticks">
        <li>{I("check")}A full construction service from concept to final completion</li>
        <li>{I("check")}Competitive construction times, with our own in-house trades</li>
        <li>{I("check")}House proud, right down to clean, tidy building sites</li>
      </ul>
    </div>
    <div class="split-media stack">
      {img("crew-fixing-cladding.jpg", "Karamfiles Builders carpenters fixing weatherboard cladding to a new home", cls="stack-a")}
      {img("crew-slab-finishing.jpg", "A Karamfiles Builders tradesman power-floating a fresh concrete slab", cls="stack-b")}
    </div>
  </div>
</section>

<section class="section services-home">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">What we build</p>
      <h2>One local builder for the whole job</h2>
      <p>From the first concept drawing to handing over the keys, plus the maintenance that keeps a building sound for decades.</p>
    </div>
    <ul class="svc-grid">{cards}</ul>
    <p class="svc-also">Also: concept and project management, in-house trades and equipment hire, thermal imaging building diagnostics and energy-efficient design. <a class="text-link" href="services.html">All services {I("arrow")}</a></p>
  </div>
</section>

<section class="section showcase">
  <div class="wrap">
    <div class="sec-head row">
      <div>
        <p class="eyebrow">Recent work</p>
        <h2>Homes and buildings across the South West</h2>
      </div>
      <a class="btn btn-blue" href="projects.html">See the projects {I("arrow")}</a>
    </div>
    <div class="mosaic">
      <figure class="m1">{img("royal-rise-verandah-home.jpg", "Weatherboard home with a wide timber verandah and white balustrades")}<figcaption>Royal Rise</figcaption></figure>
      <figure class="m2">{img("family-lifestyle-home.jpg", "Brick and cedar-clad family home with a raked roofline and large windows")}<figcaption>Family Lifestyle</figcaption></figure>
      <figure class="m3">{img("family-lifestyle-kitchen.jpg", "Open kitchen with stone benchtop, island seating and timber dining table")}<figcaption>Family Lifestyle &middot; kitchen</figcaption></figure>
      <figure class="m4">{img("fontys-pool-winery.jpg", "Fonty&rsquo;s Pool winery cellar door building with lawn and gardens")}<figcaption>Fonty&rsquo;s Pool winery &amp; cellar door</figcaption></figure>
      <figure class="m5">{img("forrest-hideaway-home.jpg", "Timber-clad home with gabled entry surrounded by garden")}<figcaption>Forrest Hideaway</figcaption></figure>
    </div>
  </div>
</section>

<section class="section awards">
  <div class="wrap split rev">
    <div class="split-media">
      <figure class="framed">{img("awards-night-sam-franzine.jpg", "Sam and Franzine Karamfiles holding building industry awards", 720, 325)}<figcaption>Sam &amp; Franzine Karamfiles with MBA awards</figcaption></figure>
    </div>
    <div class="split-copy">
      <p class="eyebrow">Award-winning</p>
      <h2>One of the most highly awarded builders in the Lower Southwest</h2>
      <p>Industry awards are recognition of the quality of the homes and buildings we put up, and of the service behind them.</p>
      <ul class="award-list">
        <li><span>2012</span>HIA-CSR Australian Business Partner of the Year &mdash; Franzine Karamfiles</li>
        <li><span>2009</span>HIA Professional Builder of the Year (WA), small&ndash;medium builder</li>
        <li><span>2008&ndash;09</span>MBA Framed Home of the Year, overall outright winner</li>
        <li><span>2005&ndash;09</span>HIA Excellence in Service Award, small builder, five years running</li>
      </ul>
      <a class="text-link" href="about.html#awards">The full wall of fame {I("arrow")}</a>
    </div>
  </div>
</section>

<section class="section area">
  <div class="wrap area-in">
    <div>
      <p class="eyebrow">Where we build</p>
      <h2>Donnybrook to Walpole, Boyup Brook to Nannup</h2>
      <p>Building in the lower South West brings its own hurdles: no power or water on site, hard access and a shortage of skilled trades. We&rsquo;ve overcome them with our own in-house tradespeople, trucks, earthmoving machinery, power generation and water cartage.</p>
      <a class="text-link" href="{MAPS}" rel="noopener" target="_blank">{I("map")}Directions to our Manjimup showroom</a>
    </div>
    <ul class="towns" aria-label="Towns we service">{towns}<li>and all towns in between</li></ul>
  </div>
</section>
{cta_band()}'''

page("index.html", "Karamfiles Builders | Manjimup builders since 1948 | South West WA",
     "Family builders in Manjimup since 1948: new homes, commercial buildings, farm sheds, renovations and maintenance from Donnybrook to Walpole. Call (08) 9777 1900.",
     index, "index.html", jsonld=JSONLD)

# ---------------------------------------------------------------- services
def svc(id_, eyebrow, h, body, media="", alt=False):
    cls = "svc-sec" + (" alt" if alt else "") + ("" if media else " no-media")
    m = f'<div class="svc-media">{media}</div>' if media else ""
    return f'''<section class="{cls}" id="{id_}">
  <div class="wrap svc-in">
    <div class="svc-copy">
      <p class="eyebrow">{eyebrow}</p>
      <h2>{h}</h2>
      {body}
    </div>
    {m}
  </div>
</section>'''

def ul(items, cls="ticks"):
    return f'<ul class="{cls}">' + "".join(f'<li>{I("check")}{x}</li>' for x in items) + "</ul>"

def fig(src, alt, cap, w=630, h=473):
    return f'<figure class="framed">{img(src, alt, w, h)}<figcaption>{cap}</figcaption></figure>'

jump = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in [("new-homes", "New homes"), ("renovations", "Renovations"), ("commercial", "Commercial"), ("sheds", "Sheds"), ("maintenance", "Maintenance"), ("design", "Design &amp; drafting"), ("project-management", "Project management"), ("in-house", "In-house services"), ("thermography", "Thermal imaging"), ("green", "Energy-efficient homes")])

services = f'''<section class="page-hero">
  {RIPPLE()}
  <div class="wrap">
    <p class="eyebrow light">Services</p>
    <h1>Everything from the first drawing to the final clean</h1>
    <p class="lede">A full construction service from concept to completion, backed by our own tradesmen, apprentices, machinery and a loyal network of South West subcontractors.</p>
  </div>
</section>
<nav class="jump" aria-label="Services on this page"><ul class="wrap">{jump}</ul></nav>
''' + svc("new-homes", "New home construction", "Your home, built to your specifications",
  f'''<p>Karamfiles Builders are your local new home builders. With experience, local knowledge and skill, our team can build your dream home or investment property to your individual specifications.</p>
  <p>Our construction methods include:</p>
  {ul(["Timber and steel framed homes", "Brick veneer and double brick (masonry)", "Stabilised (rammed) earth", "Pole homes", "An array of alternative materials and claddings"])}
  <p>Our construction times are competitive and we offer a full construction service, from project concept to final completion.</p>
  <a class="text-link" href="projects.html">See our homes {I("arrow")}</a>''',
  fig("summer-daze-living-water-view.jpg", "Living room with floor-to-ceiling windows looking out over water and bush", "&ldquo;Summer Daze&rdquo; &middot; living area with a view")) \
+ svc("renovations", "Renovations and additions", "Keep the home you love, add what you need",
  f'''<p>We have helped many clients keep their original home while upgrading and updating the structure. With the right planning and experienced tradesmen, the transformation can be stunning.</p>
  <div class="note"><h3>Award-winning transformation</h3><p>One home was turned from a small, tired cottage into a modern, large family home. The owners wanted to keep the original structure while adding rooms and entertaining areas to the side and rear. The result is a fresh, modern home with room for guests and an impressive alfresco deck.</p></div>
  <p>We also have a portable ensuite (subject to availability), so your family can stay at home while the bathroom is being renovated.</p>''',
  fig("family-lifestyle-alfresco.jpg", "Covered alfresco area with timber posts and glass doors opening onto a paved terrace", "Alfresco entertaining area"), alt=True) \
+ svc("commercial", "Commercial developments", "Concept, design and construct",
  f'''<p>Karamfiles Builders have the expertise to build your commercial development, with a complete concept, design and build service.</p>
  <p>Commercial construction methods include structural steel, pre-cast tilt panel concrete, traditional masonry or timber framing, with many alternative claddings.</p>
  <p>Past work includes the Manjimup Fire &amp; Emergency Services complex, the Mirco Bros. Manjimup Trading Company showroom and warehouse, the Manjimup Senior High School canteen and Fonty&rsquo;s Pool winery and cellar door.</p>
  <a class="text-link" href="projects.html#past-projects">Summary of past projects {I("arrow")}</a>''',
  fig("fontys-pool-winery-entry.jpg", "Entrance walkway to the Fonty&rsquo;s Pool winery building, lined with wine barrels and flowers", "Fonty&rsquo;s Pool winery &amp; cellar door")) \
+ svc("sheds", "Industrial and farm sheds", "Room for the trucks, the harvester and the produce",
  f'''<p>Whether you need to house trucks, harvesters and tractors, run your business or store your produce, we build clear-span steel sheds, workshops and garages, aircraft hangars, and warehouse and storage facilities.</p>
  <h3>Why choose KB to build your shed?</h3>
  {ul(["We bring our expertise, time management and all the tradespeople needed to complete the whole project.", "A professional registered builder who finishes the job on time and on budget.", "Your local builder, here for the long haul.", "A full pre-contract quotation to complete your project to your specification."])}''',
  "", alt=True) \
+ svc("maintenance", "Maintenance services", "Fixing the problems older buildings bring",
  f'''<p>Our in-house team of skilled tradesmen can tackle most residential and commercial maintenance issues. We&rsquo;re experienced in fixing all of the most common problems facing owners of older homes:</p>
  {ul(["White ant damaged timber replacement", "Re-propping sagging ceilings", "Re-roofing, both tile and metal roofs", "Water leak detection and water damage repairs", "Door and window easing", "Paving settlement re-alignment", "Plaster cracking repairs", "General maintenance, repairs and insurance work"], "ticks cols")}
  <p>Contact us for advice and an obligation-free quotation.</p>''',
  "") \
+ svc("design", "Design, drafting, drawings &amp; documentation", "In-house design, free when you build with us",
  f'''<p>Karamfiles Builders offer an in-house design and drafting service, <strong>free of charge to clients who build with Karamfiles Builders</strong>.</p>
  <p>Sam Karamfiles has designed many individual houses and provided concept drawings for clients for more than 30 years. He is a &ldquo;Green Smart Professional&rdquo;, which helps in designing solar passive, energy-efficient homes, and was one of the first builders in WA to adopt the Chief Architect drawing software.</p>
  <p>KB also has close ties with a number of leading architects and designers, which gives you plenty of options when designing your project.</p>''',
  fig("forrest-hideaway-living.jpg", "Open-plan living and dining room with raked ceiling, wood heater and timber floors", "&ldquo;Forrest Hideaway&rdquo; &middot; open-plan living"), alt=True) \
+ svc("project-management", "Concept and project management", "From concept to practical completion",
  f'''<p>Many clients don&rsquo;t have the time, patience or contacts to manage a large building project. Our team of tradesmen, apprentices and loyal subcontractors means KB can take on any size project.</p>
  <div class="cases">
    <div class="case"><h3>Manjimup Fire &amp; Emergency Services facility</h3><p>Sam was engaged by the Shire of Manjimup as designer, builder and overall project manager: demolishing the old fire station, building the appliance shed and offices and fitting out the whole facility. Completed on time and on budget.</p></div>
    <div class="case"><h3>Margerison Cottages upgrade, Manjimup</h3><p>For the Dunreath Cottages Committee we drew up the concept, then renovated the dated, cramped units into modern, spacious homes with safety rails, wider doorways and kitchens suited to elderly residents.</p></div>
    <div class="case"><h3>Mirco Bros. Manjimup Trading Company</h3><p>Full project management of a large showroom and warehouse while the owners ran their business from Perth, on a cost-plus agreement that gave them full transparency of spending and a fixed project-management margin.</p></div>
  </div>''', "") \
+ svc("in-house", "In-house services", "Our own trades, trucks and machinery",
  f'''<p>As well as building, we offer services related to construction using our own trucks, earthmoving machinery, skid steer loader and attachments, excavator and elevated work platforms.</p>
  {ul(["Design, drawing and documentation", "Full construction service", "Project management", "Material supplies", "Concrete laying and retaining walls", "Structural and fit-out carpentry", "Gyprock wall fixing", "Ceramic tiling", "Roof sheeting and insulation", "Paving and fencing", "Shed erection and structural steel", "Skid steer work, tip truck and tilt tray", "8.5m elevated work platform", "Portable power generation"], "ticks cols")}''',
  fig("earthmoving.jpg", "Bulldozer clearing a bush block for a new building site", "Site works with our own machinery", 720, 293), alt=True) \
+ svc("thermography", "Building diagnostics &amp; thermography", "Thermal imaging that finds the problem first",
  f'''<p>Infrared thermography is the most economical way to find construction faults and show them clearly. We use a thermal camera to:</p>
  {ul(["Detect hidden leaks and dampness in wall cavities", "Find insulation failures and heat loss in ceilings and walls", "Check repair quality and long-term construction damage", "Help prevent mould, decay and condensation", "Support warranty claims with documented images"])}
  <p>In one case the camera found a leaking toilet cistern concealed in a wall cavity, before the wall was pulled apart, after earlier contractors had checked the roof. Call Sam on <a href="{SAM_TEL}">{SAM}</a> to discuss how thermal imaging can help.</p>''',
  fig("thermal-image.jpg", "Thermal camera image showing colder damp patches in a wall in blue and purple", "Blue and purple show dampness in a wall cavity", 720, 246)) \
+ svc("green", "Sustainable living in the South West", "Homes that don&rsquo;t need much energy to run",
  f'''<p>The lower South West is classified as climate Zone 6, where reaching a 5-star energy rating is harder than anywhere else in Australia. The fundamentals we design and build around:</p>
  {ul(["Living spaces facing north, with larger windows to let in the low winter sun", "Hard floor surfaces that store and release heat", "Shading to the north to keep out high summer sun", "Small windows and openings to the south", "Insulate, insulate, insulate: underfloor, walls, ceilings and roof", "Rainwater tanks, grey water systems and solar power"])}
  <p>Energy-efficient homes are not a compromise; they should be the goal. Come into the office to talk about designing and building for modern green living.</p>''',
  "", alt=True) \
+ cta_band("Tell us what you&rsquo;re planning", "New home, shed, renovation or repair: call the office, call Sam, or send the details and we&rsquo;ll be in touch.")

page("services.html", "Building services: homes, sheds, renovations | Karamfiles Builders Manjimup",
     "New homes, commercial developments, farm sheds, renovations, maintenance, free in-house design and drafting, project management and thermal imaging across the South West of WA.",
     services, "services.html", og_img="images/summer-daze-living-water-view.jpg")

# ---------------------------------------------------------------- projects
G = [
  ("summer-daze-colorbond-two-storey.jpg", "Summer Daze", "Two-storey Colorbond-clad home with a big glazed gable and wraparound balcony"),
  ("summer-daze-living-water-view.jpg", "Summer Daze", "Upstairs living area with full-height windows over the water"),
  ("summer-daze-kitchen.jpg", "Summer Daze", "Kitchen beneath a raked ceiling and glazed gable"),
  ("family-lifestyle-home.jpg", "Family Lifestyle", "Limestone-look block and cedar-clad home with raked roof"),
  ("family-lifestyle-kitchen.jpg", "Family Lifestyle", "Kitchen with stone benchtops, island seating and pendant lights"),
  ("family-lifestyle-alfresco.jpg", "Family Lifestyle", "Alfresco area with timber posts and paved terrace"),
  ("royal-rise-verandah-home.jpg", "Royal Rise", "Weatherboard home with a deep wraparound verandah"),
  ("forrest-hideaway-home.jpg", "Forrest Hideaway", "Timber-clad home with gabled entry and garden"),
  ("forrest-hideaway-living.jpg", "Forrest Hideaway", "Open-plan living with raked ceiling and wood heater"),
  ("mediterranean-marvel-home.jpg", "Mediterranean Marvel", "Brick home with tiled roof and front lawn in flower"),
  ("brick-family-home.jpg", "Family home", "Rendered brick home with arched entry and tiled roof"),
  ("doll-house-two-storey.jpg", "Doll House", "Two-storey weatherboard home with dormer windows, nearing completion"),
  ("tall-timbers-cottage.jpg", "Tall Timbers", "Colorbond-clad cottage on steel stumps among tall timber"),
  ("golden-years-living.jpg", "Golden Years", "Living room with open fireplace, timber floors and bay windows"),
  ("fontys-pool-winery.jpg", "Nectar of the Gods", "Fonty&rsquo;s Pool winery and cellar door building"),
  ("fontys-pool-winery-entry.jpg", "Nectar of the Gods", "Barrel-lined entry walk to the Fonty&rsquo;s Pool cellar door"),
]
gal = "".join(f'<li><figure>{img(s, a)}<figcaption><strong>{t}</strong>{a}</figcaption></figure></li>' for s, t, a in G)
B = [
  ("lakeside-tranquility-pole-frame.jpg", "Lakeside Tranquility", "Timber pole home framed up among karri and jarrah"),
  ("crew-fixing-cladding.jpg", "On the tools", "Fixing weatherboard cladding over the wall wrap"),
  ("crew-slab-finishing.jpg", "On the tools", "Power-floating a new concrete slab"),
  ("crew-fixing-ceiling.jpg", "On the tools", "Fixing ceilings inside a new home"),
]
bld = "".join(f'<li><figure>{img(s, a)}<figcaption><strong>{t}</strong>{a}</figcaption></figure></li>' for s, t, a in B)
PAST = ["Karana Flats (4 units)", "Warren Court Flats (24 units)", "Parkview Apartments (15 units)", "Jacaranda Heights Apartments (10 two-storey units)", "Garden Place (18 strata-titled units)", "Manjimup Country Club", "Warren District Hospital Nurses Quarters", "Warren District Hospital Children&rsquo;s Ward", "Boyup Brook Aged Persons Home (stage 3)", "Bridgetown Geegeelup Village Aged Persons Home (stage 3)", "Tone River Resort upgrade and renovation", "Manjimup Shire Offices complex", "Manjimup Shire Works Depot offices and work sheds (2000m&sup2;)", "Manjimup Shire Function Room, Council Chambers &amp; Amenities", "Weld River Gauging Station &amp; dam wall", "Rae Park ablution block and change room complex", "Manjimup Church of England", "Manjimup Baptist Church", "Pemberton Community Centre and Sporting Complex (2500m&sup2;)", "Bankwest Manjimup upgrade and renovation", "Commonwealth Bank managers&rsquo; residences (Manjimup, Bridgetown &amp; Pemberton)", "Walpole Fire Station", "Cutts Transport depot development", "Manjimup Shopping Complex", "Mirco Bros. Manjimup Trading Company showroom and warehouse (3050m&sup2;)", "Manjimup Dental Centre complex", "Muir Ford office development and upgrade", "Homeswest single dwellings (over 200)", "Homeswest multi-unit developments (15 complexes)", "Homeswest purpose-built mobility units", "Sutton and Margerison Cottages aged persons housing, Manjimup", "Boronia Cottages aged persons housing, Manjimup", "Manjimup Courthouse redevelopment", "Park Village Estate, Manjimup", "Windy Harbour ablution development", "Beedelup Falls Tourist Park, Pemberton", "Pemberton public toilet block and coach shelter", "Manjimup Tyre Mart redevelopment", "Moonya Lodge renovation, upgrade and secure wing (stages 1&ndash;3)", "Disabilities residence, Shire of Nannup", "Northcliffe Town Hall upgrade", "Fonty&rsquo;s Pool Farms winery and cellar door", "Bridgetown Senior High School darkroom", "Manjimup Fire &amp; Emergency Services complex", "Manjimup Airport hangar development", "Manjimup Senior High School canteen redevelopment", "Numerous industrial and rural buildings", "Hundreds of private homes"]
past = "".join(f"<li>{p}</li>" for p in PAST)

projects = f'''<section class="page-hero">
  {RIPPLE()}
  <div class="wrap">
    <p class="eyebrow light">Projects</p>
    <h1>Built by Karamfiles Builders</h1>
    <p class="lede">A selection of homes, commercial buildings and work in progress from across the lower South West, shown with the project names we gave them.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Finished work</p><h2>Homes and commercial buildings</h2></div>
    <ul class="gallery">{gal}</ul>
  </div>
</section>
<section class="section tinted">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Work in progress</p><h2>Our own team on the tools</h2><p>Carpenters, labourers, apprentices and concreters from our in-house construction team, so fewer parts of your build are sub-contracted out.</p></div>
    <ul class="gallery four">{bld}</ul>
  </div>
</section>
<section class="section past" id="past-projects">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Work around the South West</p><h2>Summary of past projects</h2><p>Commercial, community and residential work by Karamfiles Builders over the years.</p></div>
    <ul class="past-list">{past}</ul>
  </div>
</section>
{cta_band("Planning something similar?")}'''

page("projects.html", "Projects: homes and commercial buildings | Karamfiles Builders",
     "Homes, commercial buildings and work in progress by Karamfiles Builders across Manjimup and the lower South West of WA, plus a summary of past projects.",
     projects, "projects.html", og_img="images/family-lifestyle-home.jpg")

# ---------------------------------------------------------------- about
TL = [
  ("1936", "Peter Karamfiles arrives in the Boyup Brook and Bridgetown area from Macedonia, cutting sleepers and doing building work to bring his family to Australia. He brings carpentry and stonemasonry skills learned in his home country."),
  ("1948", "Peter starts his own building business. When his family arrives in January 1949, his son Paul joins him building farmhouses and tobacco kilns around Manjimup, riding to sites with their tools strapped to their backs in hessian bags."),
  ("1950s", "Peter&rsquo;s sons George and Jim join the business. After Peter passes away in 1959, the brothers carry on as Karamfiles Brothers, the original &ldquo;K.B.&rdquo;"),
  ("1969", "Paul Karamfiles gains his Builders Registration on 12 December 1969. His workshop on the South West Highway makes wall frames, door frames, doors and windows in-house, and he trains many young locals as apprentice carpenters."),
  ("1982", "Sam joins his father after finishing his studies. They trade as Paul Karamfiles &amp; Son for a dozen years."),
  ("1994", "Paul hands the business to Sam, who earns his own Builders Registration and renames it Karamfiles Builders, keeping the K.B. initials, with a focus on modern technology, customer service and modern construction methods."),
]
tl = "".join(f'<li><span class="yr">{y}</span><p>{t}</p></li>' for y, t in TL)

AW = [
  ("2012", ["HIA-CSR Australian Business Partner of the Year: Franzine Karamfiles (national winner, after winning the WA award)"]),
  ("2010", ["MBA Bankwest Best Customer Service Award, outright winner", "MBA 4HR Employer Trainer of the Year, outright winner"]),
  ("2009", ["HIA Professional Builder of the Year, small&ndash;medium builder, outright winner", "Brikmakers Custom Built Home Award ($250,001&ndash;$300,000), outright winner", "HIA-NAB Excellence in Service Award, small builder (5th consecutive year)", "Apprenticeship Company Apprentice of the Year, Carpentry &amp; Joinery: Davin Bachos", "MBA / Bankwest Best Contract Home ($230,001&ndash;$280,000), overall winner", "MBA / Bankwest Excellence in Carpentry, internal and external, overall winner", "MBA / Bankwest Silver Trowel Award, best brickwork in the South West region", "MBA / Bankwest Framed Home of the Year, overall outright winner", "MBA / Bankwest Excellence in Service Award, small builder, outright winner"]),
  ("2008", ["HIA / ANZ Excellence in Service Award, small builder, outright winner", "HIA / Colorbond Most Innovative Use of Steel, overall outright winner", "MBA / AG Trusses Framed Home of the Year, overall outright winner", "MBA / SW Regional College of TAFE Employer/Trainer of the Year"]),
  ("2007", ["South West TAFE Apprentice of the Year, overall outright winner", "SW Regional College of TAFE Employer/Trainer of the Year", "HIA / ANZ Excellence in Service Award, small builder, outright winner"]),
  ("2006", ["HIA / ANZ Excellence in Service Award, small builder, outright winner", "South West Small Business Awards: Entrepreneurship Award", "MBA / Skill Hire / BCTIF Apprentice of the Year, runner-up", "MBA / SW Regional College of TAFE Employer/Trainer of the Year", "MBA Building Excellence Award, Contract Home ($275,000&ndash;$300,000)"]),
  ("2005", ["MBA Excellence in Service Award, smaller builder, outright winner", "MBA Building Excellence Award, Additions and Alterations, outright winner", "MBA / James Hardie Award, Excellence in Fibre Cement"]),
  ("2002", ["MBA / Department of Housing and Works, Most Affordable Family Housing, outright winner", "MBA / Alinta Gas Contract Home ($200,000), outright winner"]),
  ("2000", ["MBA / Western Power Contract Home ($200,000 and over), outright winner", "MBA / Cullity&rsquo;s Award, Best Kitchen Cupboards, outright winner"]),
  ("1999", ["MBA / Western Power Commercial/Professional, outright winner"]),
  ("1998", ["MBA / Western Power Contract Home ($100,000&ndash;$150,000), outright winner"]),
  ("1997", ["MBA / James Hardie Award, Excellence in Fibre Cement, outright winner", "MBA Podium Award, Excellence in Steel Construction, outright winner", "MBA / Western Power Best Commercial Development, outright winner"]),
  ("1994", ["MBA / Commonwealth Bank Country Home of the Year, outright winner", "MBA / Commonwealth Bank Additions and Alterations, outright winner", "MBA / Bunnings Award, Excellence in Timber, outright winner"]),
]
aw = "".join(f'<li><span class="yr">{y}</span><ul>' + "".join(f"<li>{x}</li>" for x in xs) + "</ul></li>" for y, xs in AW)

about = f'''<section class="page-hero">
  {RIPPLE()}
  <div class="wrap">
    <p class="eyebrow light">About KB</p>
    <h1>Three generations of South West builders</h1>
    <p class="lede">Karamfiles Builders is the longest-standing registered local country builder in the South West: a family business based in Manjimup, established in 1948.</p>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div class="split-copy">
      <p class="eyebrow">The family today</p>
      <h2>Sam &amp; Franzine Karamfiles</h2>
      <p>Registered builder Sam Karamfiles runs the business with his wife and business partner Franzine. Sam joined his father Paul in 1982 and took over the business in 1994, keeping the traditions and reputation built by his grandfather and father alive in the South West of Western Australia.</p>
      <p>Through our own tradesmen and a loyal network of established subcontractors and suppliers, our jobs roll over quickly. Our in-house team of carpenters, labourers and grano workers means we don&rsquo;t have to sub-contract many parts of the build.</p>
      <p>Franzine was named the 2012 HIA-CSR Australian Business Partner of the Year for her dedication to the business, juggling a family and her commitment to seeing Karamfiles Builders grow.</p>
    </div>
    <div class="split-media">
      <figure class="framed">{img("sam-and-franzine-karamfiles.jpg", "Sam and Franzine Karamfiles", 720, 277)}<figcaption>Sam &amp; Franzine Karamfiles</figcaption></figure>
      <figure class="framed">{img("kb-showroom.jpg", "Inside the Karamfiles Builders showroom on Giblett Street, Manjimup", 720, 228)}<figcaption>Our showroom on Giblett Street, Manjimup</figcaption></figure>
    </div>
  </div>
</section>
<section class="section history">
  {RIPPLE()}
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow light">Our history</p><h2>From hessian tool bags to 3D design</h2><p>The family business spans three generations: Peter Karamfiles senior, his sons George, Paul and Jim, and his grandson Sam.</p></div>
    <ol class="timeline">{tl}</ol>
    <p class="tl-note">Sofia Karamfiles, Paul&rsquo;s wife, worked in the business too: cleaning completed houses and often providing meals for the workers while raising their two children. That commitment from the whole family is behind the business&rsquo;s long life.</p>
  </div>
</section>
<section class="section" id="awards">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Awards</p><h2>Wall of fame</h2><p>Master Builders Association and Housing Industry Association award winners in 1994, 1997, 1998, 1999, 2000, 2002, 2005, 2006, 2007, 2008, 2009, 2010, 2011 and 2012.</p></div>
    <div class="awards-grid">
      <ol class="aw-list">{aw}</ol>
      <div class="aw-photo"><figure class="framed">{img("awards-wall.jpg", "Framed building industry awards hanging on the Karamfiles Builders office wall", 720, 392)}<figcaption>The awards wall in our office</figcaption></figure><figure class="framed">{img("kb-team-on-frame.jpg", "The Karamfiles Builders team standing on the timber frame of a new building", 720, 301)}<figcaption>The KB team on site</figcaption></figure></div>
    </div>
  </div>
</section>
<section class="section tinted">
  <div class="wrap split top">
    <div class="split-copy">
      <p class="eyebrow">Apprenticeships</p>
      <h2>Training the next generation of tradespeople</h2>
      <p>Karamfiles Builders are dedicated to employing and training young people in the local community. Following in his father&rsquo;s footsteps, Sam directly indentures young apprentice carpenters, and apprentices and trainees form a large part of the KB construction workforce.</p>
      <p>Sam has been named MBA Trainer of the Year, and KB apprentices have won South West TAFE and MBA Apprentice of the Year awards. We&rsquo;re also happy to take work experience students and trainees, on site and in the office.</p>
    </div>
    <div class="split-copy">
      <p class="eyebrow">Memberships &amp; community</p>
      <h2>Proud members and supporters</h2>
      {ul(["Master Builders Association of Western Australia", "Housing Industry Association", "Priority Access Employer"])}
      <p>Over the years KB has sponsored and supported local clubs, schools and events, including the Imperials, Deanmill and Tigers football clubs, Warren Little Athletics, the Manjimup Speedway Club, the Manjimup Cherry Festival and student awards at Manjimup schools.</p>
    </div>
  </div>
</section>
{cta_band()}'''

page("about.html", "About us: a Manjimup building family since 1948 | Karamfiles Builders",
     "Three generations of the Karamfiles family have built in the South West of WA since 1948. Our history, our awards wall, apprenticeships and memberships.",
     about, "about.html", og_img="images/sam-and-franzine-karamfiles.jpg")

# ---------------------------------------------------------------- contact
contact = f'''<section class="page-hero">
  {RIPPLE()}
  <div class="wrap">
    <p class="eyebrow light">Contact</p>
    <h1>Talk to Sam about your building plans</h1>
    <p class="lede">Call, email or visit our showroom on the main street of Manjimup.</p>
  </div>
</section>
<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <h2>Get in touch</h2>
      <ul class="c-list">
        <li>{I("phone")}<div><span class="lbl">Office phone / fax</span><a href="{OFFICE_TEL}">{OFFICE}</a></div></li>
        <li>{I("phone")}<div><span class="lbl">Sam Karamfiles, mobile</span><a href="{SAM_TEL}">{SAM}</a></div></li>
        <li>{I("phone")}<div><span class="lbl">Franzine Karamfiles, mobile</span><a href="{FRAN_TEL}">{FRAN}</a></div></li>
        <li>{I("mail")}<div><span class="lbl">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{I("pin")}<div><span class="lbl">Showroom</span>122 Giblett Street, Manjimup WA<br><a class="small-link" href="{MAPS}" rel="noopener" target="_blank">Get directions</a></div></li>
        <li>{I("mail")}<div><span class="lbl">Postal address</span>PO Box 107, Manjimup WA 6258</div></li>
      </ul>
      <div class="hours">
        <h3>{I("clock")}Showroom hours</h3>
        <table><tr><th scope="row">Monday &ndash; Friday</th><td>8.30am &ndash; 5.00pm</td></tr><tr><th scope="row">Outside these hours</th><td>By appointment</td></tr></table>
        <p>To meet outside showroom hours, please call to arrange an appointment.</p>
      </div>
    </div>
    <div class="form-card" id="enquire">
      <h2>Send an enquiry</h2>
      <p>Tell us a little about your project and we&rsquo;ll get back to you.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don&rsquo;t fill this out: <input name="bot-field"></label></p>
        <div class="f-row"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="f-2">
          <div class="f-row"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
          <div class="f-row"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
        </div>
        <div class="f-2">
          <div class="f-row"><label for="f-type">Type of project</label><select id="f-type" name="project">
            <option>New home</option><option>Renovation or addition</option><option>Commercial building</option><option>Industrial or farm shed</option><option>Maintenance or repairs</option><option>Design and drafting</option><option>Thermal imaging</option><option>Something else</option></select></div>
          <div class="f-row"><label for="f-town">Town or site location</label><input id="f-town" name="location" type="text"></div>
        </div>
        <div class="f-row"><label for="f-msg">About your project</label><textarea id="f-msg" name="message" rows="5" required></textarea></div>
        <button class="btn btn-blue btn-lg" type="submit">Send enquiry {I("arrow")}</button>
      </form>
    </div>
  </div>
</section>'''

page("contact.html", "Contact Karamfiles Builders | 122 Giblett Street, Manjimup WA",
     "Call Karamfiles Builders on (08) 9777 1900 or Sam on 0418 919 168, email info@kbhomes.com.au, or visit the showroom at 122 Giblett Street, Manjimup.",
     contact, "contact.html")

thanks = f'''<section class="page-hero short">
  {RIPPLE()}
  <div class="wrap">
    <p class="eyebrow light">Thank you</p>
    <h1>Thanks, your enquiry is on its way</h1>
    <p class="lede">We&rsquo;ll be in touch soon. If it&rsquo;s urgent, call the office on <a href="{OFFICE_TEL}">{OFFICE}</a> or Sam on <a href="{SAM_TEL}">{SAM}</a>.</p>
    <p><a class="btn btn-light" href="index.html">Back to the home page</a></p>
  </div>
</section>'''
page("thanks.html", "Thank you | Karamfiles Builders", "Thanks for contacting Karamfiles Builders in Manjimup. We'll be in touch soon.", thanks)

nf = f'''<section class="page-hero short">
  {RIPPLE()}
  <div class="wrap">
    <p class="eyebrow light">Page not found</p>
    <h1>Sorry, that page isn&rsquo;t here</h1>
    <p class="lede">It may have moved when our website was updated. Try one of these instead, or call the office on <a href="{OFFICE_TEL}">{OFFICE}</a>.</p>
    <p class="nf-links"><a class="btn btn-light" href="index.html">Home</a> <a class="btn btn-ghost" href="services.html">Services</a> <a class="btn btn-ghost" href="projects.html">Projects</a> <a class="btn btn-ghost" href="contact.html">Contact</a></p>
  </div>
</section>'''
page("404.html", "Page not found | Karamfiles Builders", "This page could not be found. Visit the Karamfiles Builders home page or contact us in Manjimup.", nf)

with open(os.path.join(SITE, "sitemap.xml"), "w") as f:
    urls = "".join(f"<url><loc>{DOMAIN}{'' if p == 'index.html' else p}</loc></url>" for p in ["index.html", "services.html", "projects.html", "about.html", "contact.html"])
    f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
with open(os.path.join(SITE, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
print("built")

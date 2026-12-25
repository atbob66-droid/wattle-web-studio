#!/usr/bin/env python3
"""RETIRED 2026-12-25: site/ is now the source (images optimised, fonts self-hosted, CSS + contact page edited by hand). Do NOT re-run; it would overwrite those changes.
Generates leads/metcalfe-constructions-hervey-bay/site/*.html (static output; nothing here is needed on the live site).
Run: python3 leads/metcalfe-constructions-hervey-bay/source/build.py
Project data comes from source/projects.json (parsed from their current project pages)."""
import os, re, json, html
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "site")
DOMAIN = "https://www.metcalfeconstructions.com.au/"
NAME = "Metcalfe Constructions"
PHONE, PHONE_TEL = "07 4128 2423", "+61741282423"
MOB, MOB_TEL = "0408 062 685", "+61408062685"
FAX = "07 4191 4978"
EMAIL = "info@metcalfeconstructions.com.au"
ABN = "62 113 331 598"
LIC = "QBCC Act Licence No. 1072636"
ADDR1, ADDR2 = "Shop 7 Metcalfe Place, 47–49 Islander Road", "Pialba QLD 4655"
HOURS = "Monday – Friday, 5am – 5pm"
YEAR = 2026

def esc(s): return html.escape(s, quote=True)

def dims(rel):
    with Image.open(os.path.join(SITE, rel)) as im: return im.size

def img(rel, alt, cls="", lazy=True):
    w, h = dims(rel)
    return (f'<img src="{rel}" alt="{esc(alt)}" width="{w}" height="{h}"'
            f'{" loading=\"lazy\"" if lazy else ""}{f" class=\"{cls}\"" if cls else ""}>')

def svg(path, size=24, sw=1.8):
    return (f'<svg aria-hidden="true" viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" '
            f'stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{path}</svg>')

I = {
 "phone": svg('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>', 20, 2),
 "mobile": svg('<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 18h2"/>', 20, 2),
 "mail": svg('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>', 20, 2),
 "pin": svg('<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>', 20, 2),
 "clock": svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', 20, 2),
 "arrow": svg('<path d="M5 12h14M13 6l6 6-6 6"/>', 18, 2.2),
 "back": svg('<path d="M19 12H5M11 6l-6 6 6 6"/>', 18, 2.2),
 "check": svg('<path d="m5 12 5 5L20 7"/>', 20, 2.4),
 "home": svg('<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/>', 30),
 "units": svg('<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2M10 21v-3h4v3"/>', 30),
 "shop": svg('<path d="M3 9 4.5 4h15L21 9"/><path d="M3 9h18v2a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0z"/><path d="M5 13v8h14v-8"/><path d="M10 21v-5h4v5"/>', 30),
 "medical": svg('<rect x="3" y="6" width="18" height="15" rx="1"/><path d="M8 6V3h8v3"/><path d="M12 10v7M8.5 13.5h7"/>', 30),
 "school": svg('<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5"/><path d="M22 9v6"/>', 30),
 "church": svg('<path d="M12 2v4M10 4h4"/><path d="m6 11 6-5 6 5"/><path d="M6 11v10h12V11"/><path d="M3 21h18"/><path d="M10 21v-4a2 2 0 0 1 4 0v4"/>', 30),
}

NAV = [("index.html", "Home"), ("about.html", "About us"), ("services.html", "What we build"),
       ("projects.html", "Projects"), ("testimonials.html", "Testimonials"),
       ("careers.html", "Careers"), ("contact.html", "Contact")]

# ---------------------------------------------------------------- projects
CATS = [
 ("residential", "New homes", "home", "Custom homes across Hervey Bay and the Fraser Coast, from lowset brick homes to beachfront architecture."),
 ("multi_residential", "Multi-residential", "units", "Townhouses, units and apartments."),
 ("commercial", "Commercial & retail", "shop", "Tilt-slab stores and warehouses, showrooms, extensions and fit-outs."),
 ("medical", "Medical", "medical", "New medical centres, renovations and fit-outs."),
 ("educational", "Educational", "school", "Classrooms, halls, libraries, science and administration buildings for schools and the university."),
 ("public_civil", "Public & community", "church", "Churches, halls and public structures for councils and congregations."),
]
CAT = {c[0]: c for c in CATS}

TITLE_FIX = {"Riverside Christain College": "Riverside Christian College", "Golf Cresent Craignish": "Golf Crescent Residence",
             "Esplanade Burrum Heads": "Burrum Heads Residence", "Senorita Parade": "Senorita Parade Residence",
             "Asian Style Pavilion": "Asian-Style Pavilion Home", "Pole Home": "Pole Home, Dundowran",
             "Dimmey’s Store Maryborough": "Dimmeys Store Maryborough"}
# private homes: show suburb only, no owner names
RES_SUBURB = {"beachfront": "Urangan", "burrum_heads": "Burrum Heads", "golf_cresent": "Craignish", "herbert_street": "Urangan",
              "hughes_road": "Wondunna", "mary_river": "Maryborough", "polehouse": "Dundowran", "senorita_parade": "Urangan",
              "tortworth_court": "Dundowran"}
TEXT_FIX = [("Designed by Metcalfe construction this", "Designed by Metcalfe Constructions, this"), ("This building is cladding with", "This building is clad in"), ("through out", "throughout"), ("compliment the", "complement the"), ("summarized", "summarised"),
            ("Christain", "Christian"), ("Cresent", "Crescent"), ("m2", "m²"), (" .. ", "… "), ("  ", " ")]
SHOW_FACTS = ["Project", "Client", "Location", "Architect", "Design", "Design and Construct", "Engineer", "Engineers", "Landscaping", "Completed"]
FULL_FIX = {"riversidelib": "Riverside Christian College: Science & Library Buildings",
            "stjamesgla": "St James Lutheran College: Two-Storey GLA Building"}
FEATURED = ["beachfront", "riverside", "urraween", "hbpc", "mary_river", "kalang"]

def fix(t):
    for a, b in TEXT_FIX: t = t.replace(a, b)
    return t.strip()

def slugify(s):
    s = s.lower().replace("’", "").replace("'", "").replace("&", "and")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def load_projects():
    raw = json.load(open(os.path.join(HERE, "projects.json")))
    P = [p for p in raw if p["facts"]]
    names = {}
    for p in P:
        p["title"] = TITLE_FIX.get(p["title"], fix(p["title"]))
        names.setdefault(p["title"], []).append(p)
    for p in P:
        f = {k: fix(v) for k, v in p["facts"]}
        f = {k: v for k, v in f.items() if v and v != "?"}
        if p["cat"] == "residential":
            f.pop("Client", None); f["Location"] = RES_SUBURB[p["key"]]
        if f.get("Project"):
            f["Project"] = f["Project"].rstrip(".")
            f["Project"] = f["Project"][0].upper() + f["Project"][1:]
        p["f"] = f
        p["sub"] = f.get("Project", "")
        if len(names[p["title"]]) > 1:
            short = re.sub(r"^Construction of (new )?", "", p["sub"])
            p["full"] = f"{p['title']}: {short}"
        else:
            p["full"] = p["title"]
        p["full"] = FULL_FIX.get(p["key"], p["full"])
        p["slug"] = "project-" + slugify(p["full"])[:60].strip("-") + ".html"
        p["photos"] = sorted([fn for fn in os.listdir(os.path.join(SITE, "images/projects")) if re.match(re.escape(p["key"]) + r"-\d+\.jpg$", fn)],
                             key=lambda s: int(re.search(r"-(\d+)\.jpg", s).group(1)))
        p["desc"] = [fix(d) for d in p["desc"]]
        loc = f.get("Location", "")
        p["place"] = loc
    return P

P = load_projects()
BYKEY = {p["key"]: p for p in P}

def thumb(p):
    return f"images/projects/{p['photos'][0]}" if p["photos"] else None

def project_card(p, h="h3"):
    t = thumb(p)
    pic = img(t, f"{p['full']}, built by Metcalfe Constructions") if t else f'<span class="card-noimg">{I[CAT[p["cat"]][2]]}</span>'
    meta = " · ".join(x for x in [p["place"], p["f"].get("Completed", "")] if x)
    return f"""<a class="pcard" href="{p['slug']}">
  <span class="pcard-img">{pic}</span>
  <span class="pcard-body">
    <span class="pcard-cat">{CAT[p['cat']][1]}</span>
    <{h} class="pcard-title">{esc(p['full'])}</{h}>
    <span class="pcard-meta">{esc(meta)}</span>
  </span>
</a>"""

# ---------------------------------------------------------------- layout
def head(page, title, desc, og_image="images/projects/beachfront-1.jpg", extra=""):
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
<meta name="theme-color" content="#660033">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra}</head>
"""

def header(page):
    active = "projects.html" if page.startswith("project-") else page
    items = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar">
  <div class="wrap topbar-in">
    <span>{I['clock']} Office hours {HOURS}</span>
    <a href="mailto:{EMAIL}">{I['mail']} {EMAIL}</a>
  </div>
</div>
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="index.html"><img src="images/metcalfe-constructions-logo.png" alt="Metcalfe Constructions home" width="142" height="104"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span class="menu-label">Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul>{items}</ul>
      <a class="btn btn-primary nav-call" href="tel:{PHONE_TEL}">{I['phone']} {PHONE}</a>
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
      <p class="footer-name">Metcalfe Constructions</p>
      <p>Great buildings start with solid foundations and so did we. Building quality across the Wide Bay and Brisbane since 1978.</p>
      <p class="footer-legal">Metcalfe Homes Pty Ltd<br>ABN {ABN}<br>{LIC}</p>
    </div>
    <div>
      <h2 class="footer-h">Contact</h2>
      <ul class="footer-contact">
        <li>{I['phone']} <span>Phone <a href="tel:{PHONE_TEL}">{PHONE}</a></span></li>
        <li>{I['mobile']} <span>Mobile <a href="tel:{MOB_TEL}">{MOB}</a></span></li>
        <li>{I['mail']} <a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{I['pin']} <span>{ADDR1}<br>{ADDR2}</span></li>
        <li>{I['clock']} <span>{HOURS}</span></li>
      </ul>
    </div>
    <div>
      <h2 class="footer-h">Explore</h2>
      <ul class="footer-links">{links}</ul>
    </div>
  </div>
  <div class="wrap footer-base">
    <p>&copy; {YEAR} Metcalfe Homes Pty Ltd trading as Metcalfe Constructions.</p>
    <p>Builders in Hervey Bay, Maryborough, the Wide Bay and Brisbane</p>
  </div>
</footer>
<div class="call-bar"><a href="tel:{PHONE_TEL}">{I['phone']} Call us</a><a href="contact.html">{I['mail']} Enquire</a></div>
<script src="script.js" defer></script>
</body>
</html>
"""

def page_hero(eyebrow, h1, lead):
    return f"""<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>
"""

def cta(title="Planning a build? Let’s talk.", text="Whether it’s a new home, a medical centre or a school building, the Metcalfe team would be glad to hear about your project."):
    return f"""<section class="cta">
  <div class="wrap cta-in">
    <div>
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-light" href="tel:{PHONE_TEL}">{I['phone']} {PHONE}</a>
      <a class="btn btn-outline-light" href="contact.html">Send an enquiry {I['arrow']}</a>
    </div>
  </div>
</section>
"""

def write(name, content):
    with open(os.path.join(SITE, name), "w", encoding="utf-8") as fh: fh.write(content)

# ---------------------------------------------------------------- pages
TESTIMONIALS = [
 ("St Mary’s Catholic College", "Joy Massingham, Principal", [
  "Metcalfe Constructions have completed the last three major building contracts and will be working on our next renovation project.",
  "At all times we have appreciated their honesty, integrity and flexibility. Their high standard of workmanship and willingness to be of assistance and offer advice means we will continue to enjoy an ongoing professional relationship."]),
 ("Hervey Bay Presbyterian Church", "Rev. John T. Roth, Minister and Moderator", [
  "In the construction of the new Hall extension and existing Church refurbishment, Metcalfe Constructions provided excellent co-operation, competitive pricing, quality work and trouble free construction, together with first-class on-site supervision completing the whole project within budget and on time.",
  "Follow up warranty fixes were uncontentious and handled expeditiously without complaint. The congregation is elated with the new building and will be happy to again engage Metcalfe Constructions."]),
 ("Home owners, Beach Front Residence, Urangan", "Quentin & June Turner-Smith", [
  "My wife and I spent years planning it; months designing it; this was to be our home, modern, sculptured, beautiful to live in and practical. We knew what we wanted, and we were not prepared to accept anything but a first rate job. We wanted to be on-site, any time, to inspect anything; and we wanted building schedules to be kept, and construction completed on time.",
  "Despite our demands and time consuming questions, Peter Metcalfe of Metcalfe Homes was prepared to accept our terms and build our home for us; and we are pleased to say that he and his team built from the ground to completion, with alacrity, integrity, good humour, good grace and professionalism.",
  "In the course of the construction, the staff of Metcalfe Homes always considered us, the customer, to be right, and used their considerable expertise to expedite any alteration or change of detail that we required.",
  "We have found that Metcalfe Homes fulfils their construction obligations before and after completion, without question, diligently, and as required.",
  "We could not speak more highly of our experience with this company which has been a pleasant and positive one. Our personal contact details are available from the company should a potential client of theirs wish to contact us."]),
]

def build_index():
    mosaic = [("beachfront-1.jpg", "Beach Front Residence on the Esplanade, Urangan"),
              ("riverside-1.jpg", "Riverside Christian College multipurpose hall, Maryborough"),
              ("urraween-1.jpg", "Urraween Medical Centre, Hervey Bay")]
    tiles = "".join(f'<figure class="m{i}">{img("images/projects/" + f, a, lazy=False)}</figure>' for i, (f, a) in enumerate(mosaic))
    sectors = "".join(f"""<a class="sector" href="projects.html#{k}">
      <span class="sector-ic">{I[ic]}</span>
      <h3>{t}</h3>
      <p>{d}</p>
      <span class="sector-n">{sum(1 for p in P if p['cat'] == k)} project{'s' if sum(1 for p in P if p['cat'] == k) != 1 else ''} {I['arrow']}</span>
    </a>""" for k, t, ic, d in CATS)
    feats = "".join(project_card(BYKEY[k]) for k in FEATURED)
    q1, q2 = TESTIMONIALS[0], TESTIMONIALS[1]
    jsonld = {
        "@context": "https://schema.org", "@type": "GeneralContractor", "name": NAME,
        "legalName": "Metcalfe Homes Pty Ltd", "url": DOMAIN, "logo": DOMAIN + "images/metcalfe-constructions-logo.png",
        "image": DOMAIN + "images/projects/beachfront-1.jpg", "telephone": "+61 7 4128 2423", "email": EMAIL,
        "faxNumber": "+61 7 4191 4978", "foundingDate": "1978", "taxID": "ABN " + ABN,
        "address": {"@type": "PostalAddress", "streetAddress": "Shop 7 Metcalfe Place, 47-49 Islander Road",
                    "addressLocality": "Pialba", "addressRegion": "QLD", "postalCode": "4655", "addressCountry": "AU"},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "05:00", "closes": "17:00"}],
        "areaServed": ["Hervey Bay", "Maryborough", "Wide Bay", "Fraser Coast", "Brisbane"],
        "founder": {"@type": "Person", "name": "Peter Metcalfe"},
    }
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>\n'
    body = f"""<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow eyebrow-light">Hervey Bay builders · since 1978</p>
      <h1>Great buildings start with solid foundations. So did we.</h1>
      <p class="lead">Metcalfe Constructions is a family building company trusted across the Wide Bay and Brisbane for new homes and for commercial, medical, educational and community projects of up to $5 million.</p>
      <div class="hero-actions">
        <a class="btn btn-light" href="projects.html">See our projects {I['arrow']}</a>
        <a class="btn btn-outline-light" href="tel:{PHONE_TEL}">{I['phone']} {PHONE}</a>
      </div>
    </div>
    <div class="mosaic">{tiles}</div>
  </div>
</section>

<section class="trust" aria-label="Why Metcalfe Constructions">
  <ul class="wrap trust-in">
    <li>{I['check']} <span><strong>Building quality since 1978</strong> Founded by Peter Metcalfe</span></li>
    <li>{I['check']} <span><strong>Family owned</strong> Run by Peter and sons Ben, Brad and Wade</span></li>
    <li>{I['check']} <span><strong>QBCC licensed</strong> Licence No. 1072636</span></li>
    <li>{I['check']} <span><strong>HIA member</strong> Housing Industry Association</span></li>
  </ul>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">What we build</p>
      <h2>One builder for homes, businesses, schools and the community</h2>
      <p>From full project management of a new family home to tilt-slab warehouses, medical centres and multi-storey school buildings, we look after projects from feasibility and budgeting through to supervision and practical completion.</p>
    </div>
    <div class="sectors">{sectors}</div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head row-head">
      <div>
        <p class="eyebrow">Recent work</p>
        <h2>Featured projects</h2>
      </div>
      <a class="text-link" href="projects.html">All {len(P)} projects {I['arrow']}</a>
    </div>
    <div class="pgrid">{feats}</div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="split-media">
      {img("images/team/metcalfe-family.jpg", "Peter Metcalfe with his sons Ben, Brad and Wade", cls="native")}
    </div>
    <div>
      <p class="eyebrow">Who we are</p>
      <h2>A family business, now in its second generation</h2>
      <p>Peter Metcalfe started the company as a sole trader in 1978. Today his sons Ben, Brad and Wade, each with skills that complement the others, are taking it to further heights, with a permanent branch office in Brisbane alongside our Hervey Bay base.</p>
      <p>We have built our business on gaining the trust and confidence of our clients by making sure their expectations and our delivery are consistent. The large number of repeat clients and referrals shows it.</p>
      <blockquote class="pull">“We believe the simple formula of quality work and client satisfaction is the way to building client loyalty.”</blockquote>
      <a class="btn btn-primary" href="about.html">Meet the team {I['arrow']}</a>
    </div>
  </div>
</section>

<section class="section section-dark">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow eyebrow-light">What our clients say</p>
      <h2>Repeat clients, on time and on budget</h2>
    </div>
    <div class="quotes">
      <figure class="quote"><blockquote><p>{q1[2][1]}</p></blockquote><figcaption><strong>{q1[1]}</strong>{q1[0]}</figcaption></figure>
      <figure class="quote"><blockquote><p>{q2[2][0]}</p></blockquote><figcaption><strong>{q2[1]}</strong>{q2[0]}</figcaption></figure>
    </div>
    <p class="center"><a class="btn btn-outline-light" href="testimonials.html">Read more testimonials {I['arrow']}</a></p>
  </div>
</section>
{cta()}"""
    write("index.html", head("index.html", "Metcalfe Constructions | Builders in Hervey Bay & the Wide Bay since 1978",
        "Family-owned Hervey Bay builder since 1978. New homes plus commercial, medical, educational and community buildings across the Wide Bay and Brisbane.", extra=ld)
        + header("index.html") + body + footer())

def build_about():
    team = [
     ("peter", "Peter Metcalfe", "Managing Director", [
      "As managing director and founder, Peter oversees all operations and guides the direction of the company.",
      "A registered builder and carpenter and joiner, Peter has decades of experience in residential and commercial building. He is recognised for his vast experience in construction, his keen eye for detail and his unwavering commitment to the very highest levels of professionalism and integrity.",
      "Peter continues to make sure Metcalfe Constructions uses this expertise to deliver a superior built product while still meeting the financial expectations of each client."]),
     ("ben", "Ben Metcalfe", "Senior Project Manager", [
      "Ben started with the company as an apprentice in 1994 and quickly moved through the company, learning all aspects of the business. In 2008 he gained his builder’s registration.",
      "His strong understanding of construction methods, together with his helpful and co-operative manner, has contributed to numerous successful and harmonious completions. Ben also assists in the strategic direction of the business.",
      "Ben holds a Low Rise Queensland Building Licence and other formal qualifications including a Carpentry and Joinery Trade Certificate, a Passive Fire, Joint and Penetration Sealing Licence and a Site Supervisor Open Licence."]),
     ("wade", "Wade Metcalfe", "Project Manager, Brisbane", [
      "Wade has experience in all aspects of construction across residential, multi-storey conversions, corporate fit-outs, commercial construction and educational facilities.",
      "Wade’s main responsibility is supervising projects from inception to completion in the Brisbane area, and developing and maintaining relationships with key clients.",
      "He is a trade-qualified carpenter and joiner with other qualifications including WH&amp;S Asbestos Removal, an MR driver’s licence, a First Aid Certificate and a Site Supervisor Open Licence."]),
     ("brad", "Brad Metcalfe", "Site Foreman and Supervisor", [
      "After proving himself as a licensed drainer, Brad returned to Hervey Bay in 2003 and began his apprenticeship as a carpenter. In 2006, after graduating, he was recognised for his leadership in the building industry and nominated for Queensland’s Apprentice of the Year.",
      "From small domestic renovations to large commercial construction projects, Brad brings practical experience in residential and commercial construction, specialising in tilt panel and structural steel.",
      "He is a trade-qualified carpenter and joiner, a licensed rigger and licensed drainer, and holds a Site Supervisor Open Licence."]),
    ]
    cards = "".join(f"""<article class="person">
      {img(f"images/team/{k}-metcalfe.jpg", f"{n}, {r}")}
      <div><h3>{n}</h3><p class="role">{r}</p>{''.join(f'<p>{x}</p>' for x in ps)}</div>
    </article>""" for k, n, r, ps in team)
    values = [("Commitment", "We are resilient and determined to maintain our industry and client reputation. We dedicate our time, experience and united efforts to follow through on each aspect of every project."),
              ("Caring", "We take the time to support and develop our teams, respect every individual’s contribution and feel proud of the projects we deliver for our clients and the community."),
              ("Integrity", "We speak honestly. Our dealings with all people are defined by our need to act ethically and truthfully."),
              ("Reputation", "Our reputation has been built over decades of quality construction, nurturing business relationships and ethical standards. We see the value in this and uphold it through our daily interactions."),
              ("Quality and value", "Our experienced teams work collaboratively with each other, our clients and our suppliers to deliver high quality projects within agreed budgets and timeframes."),
              ("Vision", "Effective strategic planning and long-term partnerships with our clients, suppliers and team members ensure the ongoing stability and success of our business."),
              ("Safety", "Safety, health and the environment are critically important to us, so we place a strong emphasis on leading practices in environmental, health and safety, and quality management on every project. This lets us deliver high quality outcomes safely, on time and on budget.")]
    vals = "".join(f'<div class="value"><h3>{t}</h3><p>{d}</p></div>' for t, d in values)
    body = page_hero("About us", "Building quality since 1978",
        "Established by Peter Metcalfe as a sole trader in 1978, Metcalfe Constructions has grown into a diverse operator across the building sector, now led by the next generation of the family.") + f"""
<section class="section">
  <div class="wrap split">
    <div>
      <h2>Who we are</h2>
      <p>Ben, Brad and Wade Metcalfe are each specialists in the building industry. Between them they manage a wide variety of projects, from feasibility, budgeting and estimating to contract administration, supervision and practical completion.</p>
      <p>Our main focus has always been the Wide Bay area, and Metcalfe Constructions now also has a permanent branch office in Brisbane. We have completed major projects for corporate, educational, medical and government clients and business partners.</p>
      <p>We take pride in the close working relationships we build with clients, architects and consultants, with a focus on quality, innovation and value-added methods. We run a dedicated apprentice program to keep a skilled workforce for the future, and we are a proud member of the Housing Industry Association.</p>
      <p class="badge-line">{img("images/hia-member.png", "Member of the Housing Industry Association (HIA)")}</p>
    </div>
    <div class="split-media">
      {img("images/metcalfe-constructions-sign.jpg", "Metcalfe Constructions sign at our Pialba office")}
      {img("images/team/metcalfe-family.jpg", "Peter Metcalfe with his sons Ben, Brad and Wade", cls="native")}
    </div>
  </div>
</section>

<section class="section section-alt" id="team">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Key people</p><h2>The Metcalfe team</h2></div>
    <div class="people">{cards}</div>
  </div>
</section>

<section class="section" id="values">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Our values</p><h2>How we work</h2></div>
    <div class="values">{vals}</div>
  </div>
</section>

<section class="section section-alt" id="community">
  <div class="wrap narrow">
    <p class="eyebrow">Community</p>
    <h2>Proud to support our community</h2>
    <p>Metcalfe Constructions is involved in the wider community through its support of several programs. We commit significant funds each year and have built strong relationships with many local fundraising groups. Groups we have supported include:</p>
    <ul class="ticks">
      <li>{I['check']} Hervey Bay Rugby League Seagulls (A Grade sponsorship)</li>
      <li>{I['check']} Dunga Derby</li>
      <li>{I['check']} Australian Red Cross</li>
      <li>{I['check']} Rhema FM radio</li>
    </ul>
    <h3>Our suppliers</h3>
    <p>Product availability and reliability are essential to finishing a project on time and within budget. Some of the suppliers who help us do that are Beaumont Tiles, Bradnam’s, Bunnings, Byrne Bros, G James, Haymans, Neumann Steel, Samios, Stramit, Stratco and USG Boral.</p>
  </div>
</section>
{cta()}"""
    write("about.html", head("about.html", "About Metcalfe Constructions | Family builders since 1978",
        "Meet the Metcalfe family: founder Peter and sons Ben, Brad and Wade. Our story, values and community support, building across the Wide Bay since 1978.",
        og_image="images/team/metcalfe-family.jpg") + header("about.html") + body + footer())

def build_services():
    sectors = [
     ("residential", ["Houses", "Multi-storey units and apartments", "Townhouses", "Alterations to existing homes"]),
     ("commercial", ["Office parks and infrastructure", "Base building refurbishment and fit-out", "Multi-storey conversion, extension and fit-out", "Heritage restoration", "Bank, trading and dealing room operations"]),
     ("medical", ["Medical centres", "Radiology"]),
     ("educational", ["Child care", "University and high school lecture, theatre and administration facilities", "Sports facilities"]),
     ("public_civil", ["Public areas", "Community centres", "Churches"]),
     ("industrial", ["Industrial office parks and infrastructure", "Special-purpose handling facilities"]),
    ]
    titles = {"residential": ("Residential", "home"), "commercial": ("Commercial & retail", "shop"), "medical": ("Medical", "medical"),
              "educational": ("Institutional & educational", "school"), "public_civil": ("Public & civil", "church"), "industrial": ("Industrial & environmental", "units")}
    cards = "".join(f"""<div class="svc">
      <span class="sector-ic">{I[titles[k][1]]}</span>
      <h3>{titles[k][0]}</h3>
      <ul>{''.join(f'<li>{x}</li>' for x in items)}</ul>
    </div>""" for k, items in sectors)
    prelim = ["Plans designed to N3 wind category", "Structural engineer design", "Soil test", "Water tank and stormwater design",
              "Hydraulics design", "Statutory fees", "Construction insurance"]
    body = page_hero("What we build", "Construction expertise for every kind of project",
        "New construction, fit-out, refurbishment and heritage restoration across the residential, commercial, industrial and retail sectors.") + f"""
<section class="section">
  <div class="wrap split">
    <div>
      <h2>Projects that set the benchmark</h2>
      <p>Metcalfe Constructions brings substantial construction expertise to every project, gained from completing major projects in new construction, fit-out, refurbishment and heritage restoration.</p>
      <p>We are widely recognised for delivering projects that set benchmarks for quality in construction and finishes. Our highly experienced team has proven itself with strong working relationships and solid technical skills.</p>
      <p>We aim to build long-term relationships with our clients, which is why so much of our work comes from repeat business and referrals.</p>
    </div>
    <div class="split-media">
      {img("images/projects/riversidelib-1.jpg", "Riverside Christian College science and library buildings, Maryborough")}
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Market sectors</p><h2>Who we build for</h2></div>
    <div class="svcs">{cards}</div>
    <p class="center"><a class="btn btn-primary" href="projects.html">See projects in each sector {I['arrow']}</a></p>
  </div>
</section>

<section class="section" id="new-homes">
  <div class="wrap split">
    <div>
      <p class="eyebrow">For home owners</p>
      <h2>Building your new home</h2>
      <p>Metcalfe Constructions has extensive experience building new homes for both developers and individuals.</p>
      <p>We know that building a new home can be one of the biggest decisions in life, so we are more than happy to help you through the project with quality service and excellent workmanship. From full project management to simply bringing years of home-building expertise to your plans, we can build the home you want.</p>
      <h3>Standard inclusions</h3>
      <p>When you’re buying a home, affordability and lifestyle go hand in hand, so every Metcalfe home comes with a detailed standard inclusions list, from engineering and site work through to kitchens, tiling, painting and a final clean. These preliminaries are always looked after by us:</p>
      <ul class="ticks">{''.join(f'<li>{I["check"]} {x}</li>' for x in prelim)}</ul>
      <p>Ask us for the full, current inclusions list for your build.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="contact.html">Discuss your plans {I['arrow']}</a>
        <a class="btn btn-ghost" href="projects.html#residential">Recent homes</a>
      </div>
    </div>
    <div class="split-media stack">
      {img("images/projects/tortworth_court-1.jpg", "Tortworth Court Residence, Dundowran")}
      {img("images/new-home-inclusions.jpg", "Living room and timber staircase in a Metcalfe-built home")}
    </div>
  </div>
</section>
{cta()}"""
    write("services.html", head("services.html", "What We Build | Homes, Commercial, Medical & Schools | Metcalfe Constructions",
        "New homes, commercial and retail, medical centres, schools, churches and industrial buildings. Construction, fit-out, refurbishment and heritage restoration.",
        og_image="images/projects/riversidelib-1.jpg") + header("services.html") + body + footer())

def build_projects():
    chips = "".join(f'<li><a href="#{k}">{t} <span>{sum(1 for p in P if p["cat"] == k)}</span></a></li>' for k, t, *_ in CATS)
    secs = ""
    for k, t, ic, d in CATS:
        ps = [p for p in P if p["cat"] == k]
        secs += f"""<section class="psec" id="{k}" aria-labelledby="h-{k}">
      <div class="psec-head"><span class="sector-ic">{I[ic]}</span><div><h2 id="h-{k}">{t}</h2><p>{d}</p></div></div>
      <div class="pgrid">{''.join(project_card(p) for p in ps)}</div>
    </section>"""
    body = page_hero("Our projects", "Expertise behind every project",
        f"A selection of {len(P)} projects we have completed across Hervey Bay, Maryborough, the Wide Bay and Brisbane. Choose a project for photos and details.") + f"""
<nav class="chips-wrap" aria-label="Project sectors"><ul class="wrap chips">{chips}</ul></nav>
<div class="section"><div class="wrap">{secs}</div></div>
{cta("Want to know more about a project?", "Get in touch for more information about any of our projects, or to talk about yours.")}"""
    write("projects.html", head("projects.html", "Our Projects | Metcalfe Constructions, Hervey Bay",
        "Homes, commercial buildings, medical centres, schools and churches built by Metcalfe Constructions across Hervey Bay, Maryborough and the Wide Bay.")
        + header("projects.html") + body + footer())

def build_project_pages():
    for k, *_ in CATS:
        ps = [p for p in P if p["cat"] == k]
        for i, p in enumerate(ps):
            facts = "".join(f"<div><dt>{'Design' if fk == 'Design and Construct' else fk.rstrip('s') if fk == 'Engineers' else fk}</dt><dd>{esc(p['f'][fk])}</dd></div>"
                            for fk in SHOW_FACTS if fk in p["f"])
            desc = ""
            in_list = False
            for d in p["desc"]:
                if d.startswith("li:"):
                    if not in_list: desc += '<ul class="dash">'; in_list = True
                    desc += f"<li>{esc(d[3:])}</li>"
                else:
                    if in_list: desc += "</ul>"; in_list = False
                    desc += f"<p>{esc(d)}</p>"
            if in_list: desc += "</ul>"
            if not desc:
                desc = f"<p>{esc(p['sub'])}, completed by Metcalfe Constructions in {esc(p['place'])}.</p>"
            if p["photos"]:
                tiles = "".join(
                    f'<a class="g-item{" g-wide" if j == 0 else ""}" href="images/projects/{fn}" data-lightbox="{p["key"]}" data-caption="{esc(p["full"])}">'
                    f'{img("images/projects/" + fn, f"{p["full"]}, photo {j + 1}", lazy=j > 0)}</a>'
                    for j, fn in enumerate(p["photos"]))
                gallery = f'<section class="section section-tight" aria-labelledby="ph"><div class="wrap"><h2 id="ph" class="h-small">Photos <span>({len(p["photos"])}, tap to enlarge)</span></h2><div class="gallery">{tiles}</div></div></section>'
            else:
                gallery = ""
            prev_p, next_p = ps[i - 1] if i > 0 else None, ps[i + 1] if i < len(ps) - 1 else None
            pn = '<nav class="pn wrap" aria-label="More projects">'
            pn += f'<a href="{prev_p["slug"]}">{I["back"]} <span><small>Previous</small>{esc(prev_p["full"])}</span></a>' if prev_p else "<span></span>"
            pn += f'<a class="pn-next" href="{next_p["slug"]}"><span><small>Next</small>{esc(next_p["full"])}</span> {I["arrow"]}</a>' if next_p else "<span></span>"
            pn += "</nav>"
            first = f'images/projects/{p["photos"][0]}' if p["photos"] else "images/projects/beachfront-1.jpg"
            body = f"""<section class="page-hero proj-hero">
  <div class="wrap">
    <p class="crumbs"><a href="projects.html">Projects</a> <span aria-hidden="true">/</span> <a href="projects.html#{k}">{CAT[k][1]}</a></p>
    <h1>{esc(p['full'])}</h1>
    <p class="lead">{esc(p['sub'])}{', ' + esc(p['place']) if p['place'] else ''}</p>
  </div>
</section>
<section class="section section-tight">
  <div class="wrap proj">
    <div class="proj-text">{desc}</div>
    <aside class="proj-facts" aria-label="Project details"><h2 class="h-small">Project details</h2><dl>{facts}</dl></aside>
  </div>
</section>
{gallery}
{pn}
{cta("Planning something similar?", "Talk to the Metcalfe team about your project. We’d be glad to help.")}"""
            sec = CAT[k][1].lower()
            desc_meta = f"{p['full']}: {p['sub'].lower() if p['sub'] else sec} in {p['place'] or 'the Wide Bay'}, built by Metcalfe Constructions, Hervey Bay builders since 1978."
            write(p["slug"], head(p["slug"], f"{p['full']} | {CAT[k][1]} | Metcalfe Constructions", desc_meta, og_image=first)
                  + header(p["slug"]) + body + footer())

def build_testimonials():
    qs = "".join(f"""<figure class="quote quote-light">
      <blockquote>{''.join(f'<p>{x}</p>' for x in ps)}</blockquote>
      <figcaption><strong>{who}</strong>{org}</figcaption>
    </figure>""" for org, who, ps in TESTIMONIALS)
    body = page_hero("Testimonials", "What our clients say",
        "Schools, churches and home owners on what it’s like to build with Metcalfe Constructions.") + f"""
<section class="section">
  <div class="wrap narrow quotes-col">{qs}
    <p class="center"><a class="btn btn-ghost" href="{BYKEY['beachfront']['slug']}">See the Beach Front Residence {I['arrow']}</a>
    <a class="btn btn-ghost" href="{BYKEY['hbpc']['slug']}">See the Presbyterian Church project {I['arrow']}</a></p>
  </div>
</section>
{cta()}"""
    write("testimonials.html", head("testimonials.html", "Testimonials | Metcalfe Constructions",
        "What St Mary’s Catholic College, Hervey Bay Presbyterian Church and home owners say about building with Metcalfe Constructions.")
        + header("testimonials.html") + body + footer())

def build_careers():
    body = page_hero("Careers", "Working with us",
        "At Metcalfe Constructions we recognise that our staff are our most valuable asset.") + f"""
<section class="section">
  <div class="wrap split">
    <div>
      <p>Our people are central to building relationships with our clients and partners, and to the continued success of the company.</p>
      <p>We offer staff opportunities for career and professional development, including external and on-the-job training, and we dedicate considerable resources to our apprenticeship programs.</p>
      <p>Our workplace grew out of a family culture of honesty, integrity, compassion and commitment to staff, clients and workplace partners. We understand the importance of family and embrace a family-friendly attitude and policy.</p>
      <p>We are committed to a safe and productive workplace, so everyone can perform at their best. Construction is an exciting, challenging and highly rewarding industry, and we are always looking to strengthen our diverse team.</p>
    </div>
    <div class="card-box">
      <h2>Interested in joining the team?</h2>
      <p>We are always looking for talented, motivated and hard-working people who take pride in their achievements and those of their team. As an equal opportunity employer, we are dedicated to helping you build an excellent career.</p>
      <p>Email your resume to <a href="mailto:{EMAIL}?subject=Job%20enquiry">{EMAIL}</a> with the position you’re interested in, your relevant qualifications and your availability.</p>
      <p>Or call the office on <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
      <a class="btn btn-primary" href="mailto:{EMAIL}?subject=Job%20enquiry">{I['mail']} Email your resume</a>
    </div>
  </div>
</section>
{cta()}"""
    write("careers.html", head("careers.html", "Careers & Apprenticeships | Metcalfe Constructions",
        "Work with Metcalfe Constructions in Hervey Bay: career development, on-the-job training and apprenticeship programs in a family-friendly company.")
        + header("careers.html") + body + footer())

def build_contact():
    body = page_hero("Contact us", "Let’s talk about your project",
        "Call, email or send the form below and we’ll get back to you.") + f"""
<section class="section">
  <div class="wrap contact">
    <div class="contact-info">
      <h2>Get in touch</h2>
      <ul class="clist">
        <li>{I['phone']} <span><strong>Phone</strong><a href="tel:{PHONE_TEL}">{PHONE}</a></span></li>
        <li>{I['mobile']} <span><strong>Mobile</strong><a href="tel:{MOB_TEL}">{MOB}</a></span></li>
        <li>{I['mail']} <span><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
        <li>{I['pin']} <span><strong>Office</strong>{ADDR1}<br>{ADDR2}</span></li>
        <li>{I['clock']} <span><strong>Office hours</strong>{HOURS}</span></li>
      </ul>
      <p class="small">Fax: {FAX}<br>Metcalfe Homes Pty Ltd · ABN {ABN}<br>{LIC}</p>
      <p class="small">We also have a permanent branch office in Brisbane.</p>
      <p class="small">Tendering on one of our projects? Please call or email the office.</p>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <h2>Send an enquiry</h2>
      <div class="f2">
        <p><label for="f-name">Name <span aria-hidden="true">*</span></label><input id="f-name" name="name" autocomplete="name" required></p>
        <p><label for="f-phone">Phone <span aria-hidden="true">*</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></p>
      </div>
      <div class="f2">
        <p><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></p>
        <p><label for="f-town">Suburb or town</label><input id="f-town" name="suburb" autocomplete="address-level2"></p>
      </div>
      <p><label for="f-type">What is it about?</label>
        <select id="f-type" name="enquiry-type">
          <option>A new home</option><option>Commercial or retail</option><option>Medical</option>
          <option>Educational</option><option>Church or community</option><option>Alterations or fit-out</option><option>Other</option>
        </select></p>
      <p><label for="f-contact">Preferred contact method</label>
        <select id="f-contact" name="preferred-contact"><option>Phone</option><option>Email</option></select></p>
      <p><label for="f-msg">Your message <span aria-hidden="true">*</span></label><textarea id="f-msg" name="message" rows="6" required></textarea></p>
      <p class="small">* required</p>
      <button class="btn btn-primary" type="submit">Send enquiry {I['arrow']}</button>
    </form>
  </div>
</section>"""
    write("contact.html", head("contact.html", "Contact Metcalfe Constructions | Pialba, Hervey Bay",
        "Contact Metcalfe Constructions: phone 07 4128 2423, email info@metcalfeconstructions.com.au, 47–49 Islander Road, Pialba QLD. Office hours Mon–Fri 5am–5pm.")
        + header("contact.html") + body + footer())

def build_simple():
    thanks = page_hero("Thank you", "Thanks, we’ve got your message", "We’ll be in touch soon. If it’s urgent, please give us a call.") + f"""
<section class="section"><div class="wrap narrow center">
  <p><a class="btn btn-primary" href="tel:{PHONE_TEL}">{I['phone']} {PHONE}</a> <a class="btn btn-ghost" href="index.html">Back to home</a></p>
</div></section>"""
    write("thanks.html", head("thanks.html", "Thank you | Metcalfe Constructions", "Thanks for contacting Metcalfe Constructions. We’ll be in touch soon.")
          + header("thanks.html") + thanks + footer())
    nf = page_hero("Page not found", "Sorry, we can’t find that page", "It may have moved when our website was updated.") + f"""
<section class="section"><div class="wrap narrow center">
  <p><a class="btn btn-primary" href="/index.html">Go to the home page</a> <a class="btn btn-ghost" href="/projects.html">See our projects</a> <a class="btn btn-ghost" href="/contact.html">Contact us</a></p>
</div></section>"""
    # 404 is served from any path, so it uses root-relative URLs
    page = head("404.html", "Page not found | Metcalfe Constructions", "The page you were looking for could not be found.") + header("404.html") + nf + footer()
    page = re.sub(r'(href|src)="(?!https?:|/|#|tel:|mailto:)([^"]+)"', r'\1="/\2"', page)
    write("404.html", page)

def build_meta():
    pages = ["", "about.html", "services.html", "projects.html", "testimonials.html", "careers.html", "contact.html"] + [p["slug"] for p in P]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{DOMAIN}{u}</loc></url>\n" for u in pages) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
    red = ["/index.html  /  301"] if False else []
    m = {"who_we_are": "about.html", "key_people": "about.html#team", "our_values": "about.html#values", "community": "about.html#community",
         "our_suppliers": "about.html#community", "what_we_do": "services.html", "market_sectors": "services.html", "home_owner": "services.html#new-homes",
         "inclusions": "services.html#new-homes", "our_projects": "projects.html", "working_with_us": "careers.html", "job_enquiry": "careers.html",
         "contact_us": "contact.html", "site_map": "index.html", "privacy_policy": "contact.html", "terms_of_use": "contact.html"}
    for old, new in m.items(): red.append(f"/{old}.html  /{new}  301")
    for k, *_ in CATS:
        for suf in ["", "_2", "_3", "_4"]:
            red.append(f"/projects/{k}{suf}.html  /projects.html#{k}  301")
    for p in P:
        red.append(f"/projects/{p['cat']}/{p['key']}/project_page.html  /{p['slug']}  301")
    red.append("/projects/*  /projects.html  301")
    write("_redirects", "\n".join(red) + "\n")

if __name__ == "__main__":
    build_index(); build_about(); build_services(); build_projects(); build_project_pages()
    build_testimonials(); build_careers(); build_contact(); build_simple(); build_meta()
    print("built", len(P), "project pages")

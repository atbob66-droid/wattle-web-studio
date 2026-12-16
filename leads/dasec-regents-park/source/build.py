#!/usr/bin/env python3
"""Builds leads/dasec-regents-park/site/*.html from content below (Juno's build helper; not deployed)."""
import json, html
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parent / "site"
DOMAIN = "https://dasec.com.au/"
DOCS = "https://dasec.com.au/wp-content/themes/theme45542/document-services/"
PHONE, TEL = "(02) 9645 2500", "tel:+61296452500"
VIC, VICTEL = "0412 443 683", "tel:+61412443683"
EMAIL = "info@dasec.com.au"
MAPS = "https://www.google.com/maps/search/?api=1&query=3+Gunya+Street+Regents+Park+NSW+2143"
e = html.escape

# ---------- icons (one family: 24px, 1.8 stroke, round) ----------
I = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "pdf": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M12 11v6M9 14l3 3 3-3"/>',
 "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3 17.8V21h3.2l6.3-6.3a4 4 0 0 0 5.2-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M2 12h3M19 12h3M4.9 19.1 7 17M17 7l2.1-2.1"/>',
 "school": '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5M22 9v6"/>',
 "check": '<path d="m5 12 5 5 9-10"/>',
 "truck": '<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
 "map": '<path d="m3 6 6-2 6 2 6-2v14l-6 2-6-2-6 2z"/><path d="M9 4v14M15 6v14"/>',
 "fax": '<path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="9" rx="2"/><path d="M7 15h10v6H7z"/>',
 "needle": '<path d="M12 2v14"/><path d="M10.5 16h3l-1.5 6z"/><circle cx="12" cy="5" r="1.2"/>',
}
def ic(n, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'

SEAM = '<div class="seam" aria-hidden="true"></div>'

NAV = [("index.html", "Home"), ("machines.html", "Machines"), ("industries.html", "Industries"),
       ("service.html", "Service &amp; parts"), ("about.html", "About"), ("contact.html", "Contact")]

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
<meta name="theme-color" content="#1b2229">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&amp;family=IBM+Plex+Sans:wght@400;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="Dasec, home"><img src="images/dasec-logo.png" alt="" width="128" height="40"><span class="brand-sub">Industrial sewing, cutting &amp; welding</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{"".join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{t}</a></li>' for h, t in NAV)}</ul></nav>
    <a class="btn btn-red head-cta" href="{TEL}" aria-label="Call {PHONE}">{ic("phone")}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
'''

def foot():
    return f'''</main>
<footer class="site-foot">
  <div class="seam seam-light" aria-hidden="true"></div>
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="images/dasec-logo.png" alt="Dasec" width="128" height="40" loading="lazy">
      <p>Dasec Pty Limited. Sole distributor and accredited specialist for Dürkopp Adler in the Oceania region. Sales, service and original spare parts since 1964.</p>
    </div>
    <div>
      <h2 class="foot-h">Head office</h2>
      <p><a href="{MAPS}" rel="noopener">3 Gunya Street<br>Regents Park NSW 2143</a></p>
      <p>Mon–Fri 8am–5pm</p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list">
        <li><a href="{TEL}">{ic("phone")}{PHONE}</a></li>
        <li><a href="mailto:{EMAIL}">{ic("mail")}{EMAIL}</a></li>
        <li>{ic("fax")}Fax (02) 9644 4711</li>
        <li><a href="{VICTEL}">{ic("phone")}Victoria {VIC}</a></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-list foot-pages">{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV[1:])}<li><a href="terms.html">Terms &amp; conditions</a></li></ul>
    </div>
  </div>
  <div class="wrap foot-base"><p>© 2026 Dasec Pty Limited · <span class="nowrap">ABN 36 000 754 825</span></p></div>
</footer>
<div class="callbar"><a href="{TEL}">{ic("phone")}Call {PHONE}</a><a href="contact.html?type=service#enquiry">{ic("wrench")}Book a service</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''

def img(src, alt, w, h, cls="", eager=False, sizes=None):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    s = ""
    f = SITE / src
    if not f.exists() and f.with_suffix(".webp").exists():
        src = str(Path(src).with_suffix(".webp"))
    return f'<img src="{src}" alt="{e(alt)}" width="{w}" height="{h}"{c} {load}{s}>'

def page_hero(kicker, h1, lead, crumbs=None):
    return f'''<section class="page-hero"><div class="wrap">
<p class="kicker">{kicker}</p>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
</div>{SEAM}</section>
'''

def cta_band(title="Talk to a specialist", text="Tell us what you make and what you sew, cut or weld. We’ll recommend the right machine, and look after it once it’s on your floor."):
    return f'''<section class="cta-band"><div class="wrap cta-in">
<div><h2>{title}</h2><p>{text}</p></div>
<div class="cta-btns"><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a><a class="btn btn-ghost btn-lg" href="contact.html#enquiry">{ic("mail")}<span>Send an enquiry</span></a></div>
</div></section>
'''

# ---------- products ----------
P = json.load(open(HERE / "products2.json", encoding="utf-8"))
# descriptions from the text of their industry pages (name line, then description line)
import glob as _g
DESC = {}
for _f in _g.glob(str(HERE / "notes" / "services-view_*.md")):
    _ls = Path(_f).read_text(encoding="utf-8").split("IMAGES:")[0].splitlines()
    if "Category" not in " ".join(_ls):
        continue
    _i = [n for n, l in enumerate(_ls) if "Category" in l][0] + 2
    while _i + 1 < len(_ls):
        if _ls[_i].strip():
            DESC.setdefault(_ls[_i].strip(), _ls[_i + 1].strip())
        _i += 2
for _k, _v in P.items():
    if not _v.get("desc") and _k in DESC:
        _v["desc"] = DESC[_k]
# merges / fixes
P["Dürkopp Adler 867-70-M"]["ind"] += P.pop("Dürkopp Adler 867-70")["ind"]
P["SMRE SM-200-SA"]["ind"] += P.pop("SMRE SM-200")["ind"]
g911 = P.pop("Dürkopp Adler 911")["ind"]
P["Dürkopp Adler 911-210"]["ind"] += g911
P["Dürkopp Adler 911-211"]["ind"] += g911
P["SMRE SM-375-TA"] = P.pop("SMRE SM-375")
P["SMRE SM-375-TA"]["slug"] = "smre-sm-375"
P["Dürkopp Adler 867-M Premium"]["pdf"] = []      # their link is a 404
P["Dürkopp Adler 867-M AE"]["pdf"] = []           # their link points at the 867-70 brochure
P["Dürkopp Adler 911-210"]["desc"] = "M-Type high-performance CNC-controlled pattern sewer with the M-Type 867 sewing head"
P["Dürkopp Adler 911-211"]["desc"] = "M-Type high-performance CNC-controlled pattern sewer with the M-Type H867 sewing head"
P["Dürkopp Adler 550-867"]["desc"] = "Workstation for documented sewing of side impact airbag (SIAB) seams"
P["Habraken Dürkopp Adler HM866"]["thumb"] = None  # their page reuses the HM820 cover
P["ZEMAT Boxmat Pro"]["thumb"] = None              # their page reuses the Boxmat 2 cover
P["ZEMAT Tarpa Pro"]["thumb"] = None               # their page reuses the Tarpa cover
for k, v in P.items():
    v["ind"] = sorted(set(v["ind"]))
    if v.get("desc"):
        v["desc"] = v["desc"].replace("linier", "linear").replace("cyliner", "cylinder").replace("upto", "up to").replace("box making a machine", "box making machine")

FAMILIES = [
 ("m-type", "Dürkopp Adler M-Type", "Triple-feed machines for medium to heavy-duty sewing: car seats, upholstery, technical textiles, footwear.",
  ["Dürkopp Adler 867", "Dürkopp Adler 867-M", "Dürkopp Adler 867-M Premium", "Dürkopp Adler 867-M AE", "Dürkopp Adler 867-70-M",
   "Dürkopp Adler H867", "Dürkopp Adler H867-70", "Dürkopp Adler 667", "Dürkopp Adler 669", "Dürkopp Adler 868", "Dürkopp Adler 869",
   "Dürkopp Adler 1767", "Dürkopp Adler 887-M", "Dürkopp Adler 888-M", "Dürkopp Adler 878 Premium"]),
 ("h-type", "Dürkopp Adler H-Type &amp; Habraken", "Extreme heavy-duty and decorative stitching, with clearance up to 1000 mm.",
  ["Dürkopp Adler 967", "Dürkopp Adler 969", "Habraken Dürkopp Adler HM866", "Habraken Dürkopp Adler HM820-867 / 868"]),
 ("automatic", "CNC &amp; automatic sewing units", "Pattern sewers, airbag workstations, pocket setters, bartackers, buttonholers and robotic cells.",
  ["Dürkopp Adler 911-210", "Dürkopp Adler 911-211", "Dürkopp Adler 550-867", "Dürkopp Adler 512", "Dürkopp Adler 581",
   "Dürkopp Adler 755", "Dürkopp Adler 806N", "Dürkopp Adler 610", "Dürkopp Adler 630", "Dürkopp Adler 650", "KSL"]),
 ("lockstitch", "Lockstitch &amp; zigzag", "High-speed lockstitch machines and zigzag machines for light to medium weights.",
  ["Dürkopp Adler 281", "Dürkopp Adler 261", "Dürkopp Adler 525i", "Dürkopp Adler 527i"]),
 ("cutting", "SMRE digital cutting", "Static-bed and conveyor cutting plotters, composite cutters and waterjet cutting.",
  ["SMRE SM-375-TA", "SMRE SM-380-TA", "SMRE SM-381-TA", "SMRE SM-330", "SMRE SM-400", "SMRE SM-805-WJ"]),
 ("welding", "SMRE welding &amp; linear sewing", "Hot air, ultrasonic and multi-technology welding stations and automatic linear sewing.",
  ["SMRE SM-100", "SMRE SM-200-SA", "SMRE SM-210", "SMRE SM-216", "SMRE SM-321"]),
 ("zemat", "ZEMAT welding &amp; box making", "Impulse and high-frequency welders, plus box-making and roller die-cutting machines.",
  ["ZEMAT Pulsa Suprim", "ZEMAT Crystal", "ZEMAT Tarpa", "ZEMAT Tarpa Pro", "ZEMAT Rollmat", "ZEMAT Boxmat Pro", "ZEMAT Boxmat 2"]),
]
assert sorted(sum((f[3] for f in FAMILIES), [])) == sorted(P), set(P) ^ set(sum((f[3] for f in FAMILIES), []))

INDUSTRIES = [
 ("apparel", "Apparel", "Stay ahead in the competitive apparel industry with manufacturing solutions designed to improve quality and increase production efficiency, while keeping workmanship consistent."),
 ("automotive", "Automotive", "Increase efficiency, consistency and quality across your automotive manufacturing operation. Precision, repeatability and improved productivity, including documented airbag seams."),
 ("bedding", "Bedding", "Meet the growing demands of the bedding industry with solutions that improve quality, efficiency and production capacity, with consistent results and less waste."),
 ("blinds-and-awnings", "Blinds &amp; awnings", "Take blinds and awnings production to the next level with cutting, welding and sewing built for precision and reliability: better workflow, less material waste."),
 ("box-makers", "Box makers", "Improve production efficiency and product consistency with box-making and die-cutting machines that streamline operations, reduce waste and increase output."),
 ("composites", "Composites", "Precision cutting of dry and prepreg composite fabrics, and heavy-duty sewing for consistent, high-quality results."),
 ("enviromental-protection", "Environmental protection", "Produce specialised environmental products with greater accuracy, consistency and productivity, with welding, cutting and heavy-duty sewing."),
 ("filtration", "Filtration", "Produce high-performance filtration products with greater accuracy and efficiency, from welding stations to CNC and robotic sewing units."),
 ("footwear", "Footwear", "Machines designed specifically for footwear: post-bed and flat-bed shoe stitching, pattern sewing and digital cutting, for consistent quality and more capacity."),
 ("leather-industries", "Leather industries", "Advanced cutting, sewing and automation for leather goods: better productivity, less waste and consistently premium results."),
 ("marine", "Marine", "Navigate ahead of the competition with manufacturing solutions designed specifically for the marine industry: marine products made with greater precision, efficiency and consistency."),
 ("medical", "Medical manufacturing", "Technology solutions and technical support for healthcare product manufacturers, including Solid State and traditional HF welding technologies."),
 ("safety", "Safety", "When safety is your product, there’s no room for compromise. Reproducible safety seams, cargo restraints and protective products made with precision and confidence."),
 ("shade-systems", "Shade systems", "Transform the way you manufacture shade systems with solutions designed to maximise productivity and quality, and deliver custom shade structures efficiently with outstanding results."),
 ("transport", "Transport", "Keep your transport manufacturing moving forward: produce transport seating, upholstery and specialised products more efficiently and consistently."),
 ("upholstery", "Upholstery", "Improve productivity and quality with upholstery manufacturing solutions designed for precision, efficiency and consistency, across a wide range of upholstery applications."),
 ("yacht-sails", "Yacht sails", "Stay competitive with advanced manufacturing solutions designed for precision yacht sail production, improving efficiency, consistency and overall performance."),
]

def pdf_url(p):
    if not p["pdf"]:
        return None
    u = p["pdf"][0].replace("http://localhost/dasec/", "https://dasec.com.au/").replace("http://", "https://").replace(" ", "%20")
    return u

def mcard(name):
    p = P[name]
    brand, _, model = name.partition(" ") if not name.startswith(("Dürkopp", "Habraken")) else (None, None, None)
    if name.startswith("Habraken Dürkopp Adler"):
        brand, model = "Habraken · Dürkopp Adler", name.replace("Habraken Dürkopp Adler ", "")
    elif name.startswith("Dürkopp Adler"):
        brand, model = "Dürkopp Adler", name.replace("Dürkopp Adler ", "")
    elif name == "KSL":
        brand, model = "KSL", "CNC units"
    else:
        brand, model = name.split(" ", 1)
    th = p.get("thumb")
    w, h = p["size"]
    pic = img(th, "", w, h, "cover") if th else f'<div class="cover cover-none" aria-hidden="true"><span>{e(brand)}</span></div>'
    u = pdf_url(p)
    dl = (f'<a class="dl" href="{u}" rel="noopener">{ic("pdf")}<span>Brochure (PDF)<span class="sr-only">: {e(name)}</span></span></a>' if u
          else f'<a class="dl dl-ask" href="contact.html?type=machine#enquiry">{ic("mail")}<span>Ask for a brochure</span></a>')
    return f'''<article class="mcard" id="{p["slug"]}">{pic}<div class="mcard-body"><p class="mbrand">{brand}</p><h3 class="mmodel">{e(model)}</h3><p class="mdesc">{e(p["desc"])}</p>{dl}</div></article>'''

def chip(name):
    p = P[name]
    short = name.replace("Dürkopp Adler ", "DA ").replace("Habraken DA ", "Habraken ")
    short = short.replace("Habraken Dürkopp Adler ", "Habraken ")
    return f'<li><a href="machines.html#{p["slug"]}">{e(short)}</a></li>'

# ---------- pages ----------
pages = {}

FEATURED = [
 ("images/durkopp-adler-h867-m-type.jpg", 900, 600, "Dürkopp Adler M-Type H867 sewing machine on a blue background", "Dürkopp Adler", "M-Type", "The triple-feed platform for medium to heavy-duty sewing, in ECO, CLASSIC and PREMIUM versions.", "machines.html#m-type-story"),
 ("images/durkopp-adler-281.jpg", 900, 600, "Dürkopp Adler 281 high-speed lockstitch machine", "Dürkopp Adler", "281", "Premium high-speed lockstitch with integrated DAC direct drive and full automatic functions.", "machines.html#durkopp-adler-281"),
 ("images/durkopp-adler-911-210.jpg", 1200, 797, "Dürkopp Adler 911-210 CNC pattern sewer with a large material clamp", "Dürkopp Adler", "911", "CNC pattern sewing with M-Type heads, for sewing areas up to 600 × 550 mm.", "machines.html#durkopp-adler-911-210"),
 ("images/smre-sm-375-ta-cutting-table.jpg", 900, 600, "SMRE SM-375-TA digital cutting table cutting red fabric", "SMRE", "SM-375-TA", "Multi-tool digital static-bed cutting plotter for an almost endless range of technical fabrics.", "machines.html#smre-sm-375"),
 ("images/zemat-pulsa-suprim.jpg", 900, 600, "ZEMAT Pulsa Suprim impulse welding machine in red and white", "ZEMAT", "Pulsa Suprim", "Fully automatic impulse heat welder with standard weld lengths up to 6.0 m.", "machines.html#zemat-pulsa-suprim"),
 ("images/durkopp-adler-550-867-workstation.jpg", 1240, 827, "Dürkopp Adler 550-867 airbag seam workstation with monitor and thread stand", "Dürkopp Adler", "550-867", "Documented sewing of side impact airbag seams, with full product traceability.", "machines.html#durkopp-adler-550-867"),
]

home = head("index.html", "Dasec | Industrial Sewing Machines Sydney · Dürkopp Adler Specialist",
            "Dasec, Regents Park NSW: sole Oceania distributor and accredited Dürkopp Adler specialist. Industrial sewing, cutting and welding machines, service and spare parts since 1964.",
            '<script type="application/ld+json">' + json.dumps({
              "@context": "https://schema.org", "@type": "LocalBusiness", "name": "Dasec Pty Limited", "alternateName": "Dasec",
              "description": "Industrial sewing, cutting and welding machines: sales, service, spare parts and training. Sole distributor and accredited specialist for Dürkopp Adler in the Oceania region.",
              "url": DOMAIN, "image": DOMAIN + "images/og-image.jpg", "logo": DOMAIN + "images/dasec-logo.png",
              "telephone": "+61 2 9645 2500", "faxNumber": "+61 2 9644 4711", "email": EMAIL,
              "address": {"@type": "PostalAddress", "streetAddress": "3 Gunya Street", "addressLocality": "Regents Park", "addressRegion": "NSW", "postalCode": "2143", "addressCountry": "AU"},
              "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "17:00"}],
              "foundingDate": "1964", "taxID": "36000754825",
              "areaServed": ["Australia", "New Zealand", "Fiji"]}, ensure_ascii=False) + '</script>\n')
home += f'''<section class="hero"><div class="wrap hero-in">
<div class="hero-copy">
<p class="kicker kicker-light">Since 1964 · Regents Park, Sydney</p>
<h1>Industrial sewing, cutting &amp; welding machines, sold and serviced by specialists</h1>
<p class="lead">As the only accredited Dürkopp Adler specialist in the region and sole distributor in Oceania, we supply the right machine for your application, then keep it running.</p>
<div class="hero-btns"><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a><a class="btn btn-ghost btn-lg" href="contact.html?type=service#enquiry">{ic("wrench")}<span>Book a service</span></a></div>
</div>
<figure class="hero-photo">{img("images/m-type-sewing-red-leather.jpg", "Close-up of a Dürkopp Adler M-Type sewing a contrast topstitch seam on red leather", 1200, 797, eager=True, sizes="(max-width: 900px) 100vw, 640px")}
<figcaption class="plate"><span class="rivets" aria-hidden="true"></span><strong>M-Type</strong>Triple feed · Made in Germany</figcaption></figure>
</div>{SEAM}</section>

<section class="facts"><div class="wrap"><ul class="fact-row">
<li><strong>1964</strong><span>Doors opened in Sydney</span></li>
<li><strong>40+ yrs</strong><span>Importing and supporting Dürkopp Adler</span></li>
<li><strong>On-site</strong><span>&amp; in-house service, preventative maintenance</span></li>
<li><strong>Original</strong><span>Dürkopp Adler spare parts</span></li>
</ul></div></section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="kicker">Featured machines</p><h2>World-leading equipment, supported here</h2>
<p class="muted">Dürkopp Adler from Bielefeld, SMRE cutting and welding from Italy, ZEMAT welding and box making, and more. Brochures for every machine are on the machines page.</p></div>
<div class="feat-grid">
{"".join(f'<a class="feat" href="{href}"><span class="feat-pic">{img(src, alt, w, h, sizes="(max-width: 700px) 100vw, 380px")}</span><span class="feat-body"><span class="mbrand">{brand}</span><span class="feat-model">{model}</span><span class="feat-desc">{desc}</span><span class="more">Details {ic("arrow")}</span></span></a>' for src, w, h, alt, brand, model, desc, href in FEATURED)}
</div>
<p class="center"><a class="btn btn-blue" href="machines.html">{ic("arrow")}<span>See all 50+ machines</span></a></p>
</div></section>

<section class="section bg-blue"><div class="wrap ind-wrap">
<div class="section-head"><p class="kicker kicker-light">Choose your industry</p><h2>We understand your industry, not just our machines</h2>
<p>A proven track record across apparel, automotive, marine, safety, transport and more. Pick yours to see the machines we recommend.</p></div>
<ol class="ind-list">{"".join(f'<li><a href="industries.html#{k}"><span class="num">{i+1:02d}</span>{t}{ic("arrow")}</a></li>' for i, (k, t, _) in enumerate(INDUSTRIES))}</ol>
</div></section>

<section class="section"><div class="wrap split">
<figure class="split-pic">{img("images/smre-control-panel.jpg", "Operator control panel on an SMRE automatic machine in a production hall", 664, 1000, sizes="(max-width: 900px) 100vw, 420px")}</figure>
<div>
<p class="kicker">Service &amp; support</p>
<h2>Keep production running</h2>
<p>Over the past 50 years we have built a reputation for world-class sales and service support. We support you both on-site and in-house, and carry out preventative maintenance so your equipment stays in top condition and at peak performance.</p>
<p>Our people are among the best in the industry and are always available, so you can focus on running your business with minimal interruption.</p>
<div class="svc-pair">
<a class="svc-link" href="contact.html?type=service#enquiry">{ic("wrench", "i i-lg")}<span><strong>Book a service, repair or maintenance</strong>Tell us the model and serial number and what’s wrong.</span></a>
<a class="svc-link" href="service.html#spare-parts">{ic("gear", "i i-lg")}<span><strong>Original spare parts</strong>The industry leader in Dürkopp Adler spare parts.</span></a>
</div>
</div>
</div></section>

<section class="section bg-paper"><div class="wrap heritage">
<div>
<p class="kicker">The Dürkopp Adler brand</p>
<h2>From Bielefeld, 1867, to Regents Park</h2>
<p>Dürkopp designed his first sewing machine in 1861, and Adler became a byword for special sewing machines. Since 1990 the two factories have worked together as Dürkopp Adler in Bielefeld, Germany, with a worldwide network of subsidiaries and authorised dealers.</p>
<p class="pull">Proudly imported, distributed and supported by Dasec for over 40 years.</p>
<a class="textlink" href="about.html#durkopp-adler">The full story {ic("arrow")}</a>
</div>
<div class="brands">
<h3 class="brands-h">Brands we supply</h3>
<ul class="brand-tags"><li>Dürkopp Adler</li><li>M-Type</li><li>H-Type</li><li>SMRE</li><li>ZEMAT</li><li>KSL</li><li>Habraken</li><li>Strobel</li><li>Groz-Beckert</li><li>Minerva</li><li>Beisler</li><li>SunStar</li></ul>
</div>
</div></section>

<section class="section"><div class="wrap visit">
<div>
<p class="kicker">Our location</p>
<h2>3 Gunya Street, Regents Park</h2>
<p>Our head office is in Sydney’s west, with a Victorian office on {VIC}, with specialist partners in South East Queensland, North Queensland, South Australia, Western Australia, New Zealand and Fiji.</p>
<ul class="info-list">
<li>{ic("clock")}<span>Monday to Friday, 8am–5pm</span></li>
<li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
<li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
</ul>
<a class="btn btn-blue" href="{MAPS}" rel="noopener">{ic("map")}<span>Get directions</span></a>
</div>
<figure class="visit-pic">{img("images/smre-cutting-tables-factory.jpg", "Rows of SMRE automatic cutting and welding tables in a large production hall", 1200, 800, sizes="(max-width: 900px) 100vw, 560px")}</figure>
</div></section>
''' + cta_band() + foot()
pages["index.html"] = home

# ---------- machines ----------
m = head("machines.html", "Industrial Sewing, Cutting &amp; Welding Machines | Dasec",
         "Dürkopp Adler M-Type, H-Type and CNC sewing units, SMRE cutting and welding, ZEMAT welders and box makers. Download brochures or ask Dasec for the right machine.")
m += page_hero("Machines", "Sewing, cutting &amp; welding machines",
               "More than 50 machines from Dürkopp Adler, SMRE, ZEMAT, KSL and Habraken. Download a brochure, or call us and we’ll help you choose the right one for your application.")
m += '<nav class="jump" aria-label="Machine families"><div class="wrap"><ul>' + "".join(f'<li><a href="#{k}">{t.replace("Dürkopp Adler ", "")}</a></li>' for k, t, _, _ in FAMILIES) + '</ul></div></nav>\n'
m += f'''<section class="section story" id="m-type-story"><div class="wrap split split-wide">
<div>
<p class="kicker">Dürkopp Adler M-Type</p>
<h2>A new productivity standard for medium to heavy-duty sewing</h2>
<p>Whether you make car seats, upholstered furniture or safety-sensitive products in technical textiles, there’s an M-Type model for the job: flat-bed, long-arm, post-bed, cylinder-arm, footwear and CNC versions, all on the same platform.</p>
<ul class="ticks">
<li>{ic("check")}<span><strong>Four versions:</strong> ECO, CLASSIC Silver line, CLASSIC Gold line and PREMIUM. You only pay for what you really need.</span></li>
<li>{ic("check")}<span><strong>Service friendly:</strong> 30% fewer mechanical parts than similar machines, and only 5 standard tools to adjust the whole machine with the Dürkopp Adler setting pin.</span></li>
<li>{ic("check")}<span><strong>Shared modules:</strong> a low-cost stock of spare parts and easy maintenance, now and in future.</span></li>
</ul>
<p>The M-Type is the No.1 selling triple feed machine in the world. <a class="textlink" href="contact.html?type=machine#enquiry">Ask us about a free trial</a> <span class="small">(conditions apply).</span></p>
</div>
<div class="story-pics">
{img("images/durkopp-adler-667-strap.jpg", "Dürkopp Adler M-Type 667 sewing an orange and black strap", 1200, 797, "sp-a", sizes="(max-width: 900px) 100vw, 520px")}
{img("images/durkopp-adler-867-m-premium.jpg", "Dürkopp Adler 867-M PREMIUM with its touch-screen control panel", 1079, 630, "sp-b", sizes="(max-width: 900px) 50vw, 260px")}
{img("images/durkopp-adler-669-cylinder-arm.jpg", "Dürkopp Adler 669 cylinder-arm M-Type machine", 1200, 797, "sp-c", sizes="(max-width: 900px) 50vw, 260px")}
</div>
</div></section>
'''
for k, t, d, names in FAMILIES:
    m += f'''<section class="section fam" id="{k}"><div class="wrap">
<div class="fam-head"><p class="kicker">{len(names)} machines</p><h2>{t}</h2><p class="muted">{d}</p></div>
<div class="mgrid">{"".join(mcard(n) for n in names)}</div>
'''
    if k == "automatic":
        m += f'''<div class="spot">
<figure>{img("images/durkopp-adler-550-867-seat-cover.jpg", "A car seat cover being sewn on the Dürkopp Adler 550-867 airbag seam workstation", 709, 472, sizes="(max-width: 900px) 100vw, 480px")}</figure>
<div><h3>550-867: documented airbag seams</h3>
<p>An in-seat airbag places critical demands on the seat cover: the seam must last a normal lifetime, yet tear when the airbag deploys. Built on more than a decade of side impact airbag (SIAB) workstation experience, the 550-867 monitors every critical aspect of the seam and records the data for product tracking.</p>
<p>Sewing stays much the same as on a standard DA 867, so the learning curve for operators is low. It includes a dedicated PLC, an industrial panel PC, full network support for traceability and hardware protection against unauthorised settings.</p></div>
</div>
'''
    if k == "cutting":
        m += f'''<div class="spot">
<figure>{img("images/smre-sm-375-ta-cutting-table.jpg", "SMRE SM-375-TA cutting table with red fabric spread on the vacuum work top", 900, 600, sizes="(max-width: 900px) 100vw, 480px")}</figure>
<div><h3>SM-375-TA: many fabrics, one machine</h3>
<p>Different fabrics need different cutting technologies. The SM-375-TA installs them individually or together, with automatic setting of cutting parameters, a powerful vacuum work top and full automatic cycles: it pulls fabric off the roll, cross-cuts, spreads and cuts to your CAD pattern.</p>
<p>Built for blinds, pergolas, banners and signs, shade sails, pool covers, tents and shelters, tarpaulins, inflatables, industrial doors, fire-retardant curtains and wind-break barriers.</p></div>
</div>
'''
    m += '</div></section>\n'
m += cta_band("Not sure which machine you need?", "Tell us what you make, your materials and your volumes. Our team will recommend the right machine and show you solutions that work.") + foot()
pages["machines.html"] = m

# ---------- industries ----------
ind_map = {k: [] for k, _, _ in INDUSTRIES}
order = sum((f[3] for f in FAMILIES), [])
for n in order:
    for k in P[n]["ind"]:
        ind_map[k].append(n)
ip = head("industries.html", "Industries We Supply | Upholstery, Automotive, Marine &amp; More | Dasec",
          "Machines for apparel, automotive, bedding, blinds and awnings, composites, filtration, footwear, leather, marine, safety, shade, transport, upholstery and sails.")
ip += page_hero("Industries", "Machines matched to what you make",
                "Our knowledge goes beyond our machines: we understand your industry and can show you solutions that work. Find yours below.")
ip += '<section class="section"><div class="wrap ind-layout">\n<nav class="ind-index" aria-label="Industries"><p class="ind-index-h">Jump to</p><ul>' + "".join(f'<li><a href="#{k}">{t}</a></li>' for k, t, _ in INDUSTRIES) + '</ul></nav>\n<div class="ind-blocks">'
for i, (k, t, d) in enumerate(INDUSTRIES):
    names = ind_map[k]
    ms = (f'<p class="ind-mlabel">Machines we recommend</p><ul class="chips">{"".join(chip(n) for n in names)}</ul>' if names
          else f'<p class="ind-mlabel">Talk to us about Solid State and HF welding for your products. <a class="textlink" href="contact.html?type=machine#enquiry">Send an enquiry {ic("arrow")}</a></p>')
    ip += f'<article class="ind-block" id="{k}"><p class="num">{i+1:02d}</p><div><h2>{t}</h2><p>{d}</p>{ms}</div></article>\n'
ip += '</div></div></section>\n' + cta_band() + foot()
pages["industries.html"] = ip

# ---------- service ----------
SPARES = [("H867", "DASEC%20Durkopp%20Adler%20H867%20spare%20parts.pdf"), ("867", "DASEC%20Durkopp%20Adler%20867%20spare%20parts.pdf"),
          ("888-M", "DASEC%20Durkopp%20Adler%20888-M%20spare%20parts.pdf"), ("669", "DASEC%20Durkopp%20Adler%20669%20spare%20parts.pdf"),
          ("1767", "DASEC%20Durkopp%20Adler%201767%20spare%20parts.pdf"), ("867-M", "DASEC%20Durkopp%20Adler%20867-M%20spare%20parts.pdf"),
          ("867-70-M (long arm)", "DASEC%20Durkopp%20Adler%20867-70-M_Long_arm%20spare%20parts.pdf"), ("281", "DASEC%20Durkopp%20Adler%20281%20spare%20parts.pdf"),
          ("520i series", "DASEC%20Durkopp%20Adler%20520i%20series%20spare%20parts.pdf"), ("327 / 367", "DASEC%20Durkopp%20Adler%20327_367%20spare%20parts.pdf"),
          ("667", "DASEC%20Durkopp%20Adler%20667%20spare%20parts.pdf")]
s = head("service.html", "Service, Repairs &amp; Dürkopp Adler Spare Parts | Dasec Sydney",
         "On-site and in-house service, repairs and preventative maintenance for industrial sewing machines, original Dürkopp Adler spare parts and operator training. Dasec, Regents Park.")
s += page_hero("Service &amp; parts", "Service, repairs, spare parts and training",
               "World-class sales and service support, on-site or in-house, with original Dürkopp Adler parts and people who know these machines inside out.")
s += f'''<section class="section"><div class="wrap split split-wide">
<div>
<p class="kicker">Service &amp; repairs</p>
<h2>On-site and in-house support</h2>
<p>We are passionate about our products and offer support both on-site and in-house. We also carry out preventative maintenance so your equipment is kept in top condition and at peak performance.</p>
<p>Our technicians also give reasonable telephone and remote support for fault diagnosis. If the fault needs hands-on work, we’ll book a service technician to fix it.</p>
<div class="steps">
<p class="steps-h">To book a service, have ready:</p>
<ol>
<li><span class="num">1</span><span><strong>Model number</strong> and sub-class, from the machine’s nameplate</span></li>
<li><span class="num">2</span><span><strong>Serial number</strong></span></li>
<li><span class="num">3</span><span><strong>A short description</strong> of the fault or the service you need</span></li>
</ol>
</div>
<div class="hero-btns"><a class="btn btn-red" href="contact.html?type=service#enquiry">{ic("wrench")}<span>Book a service</span></a><a class="btn btn-blue-line" href="{TEL}">{ic("phone")}<span>{PHONE}</span></a></div>
</div>
<figure class="split-pic tall">{img("images/durkopp-adler-911-211.jpg", "Dürkopp Adler 911-211 CNC pattern sewer with H867 sewing head and touch-screen", 1200, 797, sizes="(max-width: 900px) 100vw, 520px")}</figure>
</div></section>

<section class="section bg-paper" id="spare-parts"><div class="wrap">
<div class="split split-wide parts-top">
<div>
<p class="kicker">Spare parts</p>
<h2>Original Dürkopp Adler spare parts</h2>
<p>Dasec is the industry leader in the supply of Dürkopp Adler spare parts. Our spare parts team focuses on high availability and long-term supply of the parts you need, with speedy delivery and clear information on what’s in stock.</p>
<p>Only original Dürkopp Adler spare parts guarantee optimum quality and performance. The difference shows in heavy-duty use.</p>
</div>
<div class="plate-box"><span class="rivets" aria-hidden="true"></span>
<h3>Spare parts support</h3>
<ul class="info-list">
<li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
<li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
</ul>
<p class="small">Quote the model, sub-class and part number from the parts list if you have it.</p>
</div>
</div>
<h3 class="list-h">Download a spare parts list (PDF)</h3>
<ul class="pdf-list">{"".join(f'<li><a href="{DOCS}{f}" rel="noopener">{ic("pdf")}<span><span class="mbrand">Dürkopp Adler</span>{m_}</span></a></li>' for m_, f in SPARES)}</ul>
</div></section>

<section class="section"><div class="wrap split split-wide reverse">
<figure class="split-pic">{img("images/durkopp-adler-h867.jpg", "Dürkopp Adler M-Type H867 flat-bed sewing machine", 1200, 797, sizes="(max-width: 900px) 100vw, 520px")}</figure>
<div>
<p class="kicker">Training &amp; education</p>
<h2>People at the cutting edge</h2>
<p>We connect with leading brands and experts so our people receive the latest training across every part of the business: internal knowledge sharing, on-the-job operator training, in-house workshops and education days.</p>
<p>Where it’s needed, installation and operator training are listed on your quotation, so your staff learn to use the equipment properly from day one.</p>
<ul class="ticks">
<li>{ic("check")}<span>Installation of new equipment at your site</span></li>
<li>{ic("check")}<span>Operator training on your own materials</span></li>
<li>{ic("check")}<span>Machine set-up and testing with your samples and threads before delivery</span></li>
</ul>
</div>
</div></section>
''' + cta_band("Machine down?", "Call us and we’ll help diagnose the fault over the phone, or book a technician to come to you.") + foot()
pages["service.html"] = s

# ---------- about ----------
TIMELINE = [
 ("1861", "Dürkopp designs his first sewing machine."),
 ("1867", "Dürkopp and Schmidt start their own company in Bielefeld, Germany."),
 ("1880", "19 Bielefeld companies are making sewing machines, sold all over Europe."),
 ("c.1900", "Dürkopp moves into bicycles, then cars and trucks. Koch &amp; Co concentrates on industrial sewing, and its Adler brand becomes known worldwide for special sewing machines."),
 ("1920", "Kochs Adler Nähmaschinenwerke stops making bicycles to concentrate on special sewing machines."),
 ("1960s", "Dürkoppwerke also focuses on industrial sewing machines and conveyor systems."),
 ("1964", "Dasec opens its doors in Sydney."),
 ("1990", "The two rival factories merge as Dürkopp Adler AG in Bielefeld-Oldentrup."),
 ("Today", "Dürkopp Adler has 11 subsidiaries, 2 joint ventures and more than 80 authorised dealers worldwide. Dasec has imported, distributed and supported it for over 40 years."),
]
a = head("about.html", "About Dasec | Dürkopp Adler Specialist Since 1964",
         "Dasec Pty Limited has served Australia’s industrial and technical sewing industry since 1964. Sole Oceania distributor of Dürkopp Adler, with a dedicated sales and service team.")
a += page_hero("About us", "Unmatched service in industrial sewing since 1964",
               "Dasec has grown to be Australia’s leading provider of innovative manufacturing solutions in automated sewing, cutting and welding technology.")
a += f'''<section class="section"><div class="wrap split split-wide">
<div>
<p class="kicker">Who we are</p>
<h2>We understand your industry</h2>
<p>Dasec Pty Limited has a long history of unmatched service in automated industrial sewing and the heavy-duty sewing industry. Our knowledge goes beyond understanding our machines and products: we understand your industry and can demonstrate solutions that work.</p>
<p>As a highly accredited Dürkopp Adler specialist and the sole distributor in the Oceania region, we can meet your needs with this market-leading range. Our team is committed to finding the right solution for your specific needs, and to making sure the machinery we supply stands the test of time.</p>
<p>Our customers appreciate our service because we’re passionate and stop at nothing to make sure they get the right product to help their business become more efficient and successful.</p>
</div>
<figure class="md"><span class="rivets" aria-hidden="true"></span>{img("images/sam-caudo-managing-director.jpg", "Sam Caudo, Managing Director of Dasec, beside a Dürkopp Adler machine", 250, 184)}<figcaption><strong>Sam Caudo</strong>Managing Director</figcaption></figure>
</div></section>

<section class="section bg-paper"><div class="wrap three">
<div><p class="kicker">Capabilities</p><h3>Over 50 years of experience</h3><p>When you partner with Dasec you gain over 50 years of experience in sewing, cutting and welding technology, with a proven track record in apparel, medical, automotive, leather, transport, blinds and awnings, marine and safety. Customers have cut manufacturing costs, achieved greater economies of scale and simplified their processes with the equipment and solutions we supplied.</p></div>
<div><p class="kicker">Our team</p><h3>Experts in automated machinery</h3><p>A dedicated sales and service team makes sure you get the highest level of support before, during and after a purchase. Our technical team specialises in the products we distribute and knows everything there is to know about them, guiding you every step of the way.</p></div>
<div><p class="kicker">Training</p><h3>Always learning</h3><p>Our people are regularly involved in training and product development across the technical sewing industry, so the team is always across the latest technologies and how to apply them. Our ultimate passion is helping customers succeed and watching their businesses thrive.</p></div>
</div></section>

<section class="section" id="durkopp-adler"><div class="wrap">
<div class="section-head"><p class="kicker">The Dürkopp Adler brand</p><h2>Two Bielefeld rivals, one world-class name</h2>
<p class="muted">In the mid-1800s the industrial revolution turned Bielefeld into a major textiles centre. Imported sewing machines were expensive and hard to service, so two mechanics, Baer and Koch, started the city’s first sewing machine factory. Koch’s company, and the mechanic Dürkopp who once worked there, became the two names behind Dürkopp Adler.</p></div>
<ol class="timeline">{"".join(f'<li{" class=\"tl-dasec\"" if y == "1964" else ""}><span class="tl-year">{y}</span><p>{t}</p></li>' for y, t in TIMELINE)}</ol>
<p class="pull center-text">Dürkopp Adler AG, Bielefeld, Germany: proudly imported, distributed and supported by Dasec Pty Limited for over 40 years.</p>
</div></section>

<section class="section bg-blue"><div class="wrap split split-wide">
<div>
<p class="kicker kicker-light">Where we are</p>
<h2>Sydney head office, partners across the region</h2>
<p>Our head office is at 3 Gunya Street, Regents Park NSW, with a Victorian office and specialist partners further afield.</p>
</div>
<ul class="partner-list">
<li><strong>Head office</strong>Regents Park, NSW · <a href="{TEL}">{PHONE}</a></li>
<li><strong>Victorian office</strong><a href="{VICTEL}">{VIC}</a></li>
<li><strong>Specialist partners</strong>South East Queensland · North Queensland · South Australia · Western Australia · New Zealand · Fiji Islands</li>
</ul>
</div></section>
''' + cta_band() + foot()
pages["about.html"] = a

# ---------- contact ----------
c = head("contact.html", "Contact Dasec | Regents Park NSW · (02) 9645 2500",
         "Call Dasec on (02) 9645 2500, email info@dasec.com.au or visit 3 Gunya Street, Regents Park NSW 2143. Book a service, order spare parts or ask about a machine.")
c += page_hero("Contact", "Talk to Dasec",
               "Ask about a machine, book a service or order spare parts. Call us, email, or send the form and we’ll get back to you.")
c += f'''<section class="section"><div class="wrap contact-grid">
<div class="contact-info">
<div class="plate-box"><span class="rivets" aria-hidden="true"></span>
<h2 class="h3">Head office</h2>
<ul class="info-list">
<li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
<li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>{ic("fax")}<span>Fax (02) 9644 4711</span></li>
<li>{ic("pin")}<span>3 Gunya Street<br>Regents Park NSW 2143</span></li>
<li>{ic("clock")}<span>Monday to Friday, 8am–5pm<br>Saturday and Sunday closed</span></li>
</ul>
<a class="btn btn-blue" href="{MAPS}" rel="noopener">{ic("map")}<span>Get directions</span></a>
</div>
<div class="plate-box"><span class="rivets" aria-hidden="true"></span>
<h2 class="h3">Victorian office</h2>
<ul class="info-list"><li>{ic("phone")}<a href="{VICTEL}">{VIC}</a></li></ul>
<h2 class="h3">Specialist partners</h2>
<p>South East Queensland, North Queensland, South Australia, Western Australia, New Zealand and Fiji Islands. Call head office and we’ll put you in touch.</p>
</div>
</div>
<div class="form-wrap" id="enquiry">
<h2>Send an enquiry</h2>
<p class="muted">Fields marked * are required.</p>
<form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field" class="form">
<input type="hidden" name="form-name" value="contact">
<p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
<fieldset class="type-set"><legend>What do you need? *</legend>
<label class="opt"><input type="radio" name="enquiry-type" value="Book a service, repair or maintenance" data-type="service" required><span>Book a service or repair</span></label>
<label class="opt"><input type="radio" name="enquiry-type" value="Spare parts" data-type="parts"><span>Spare parts</span></label>
<label class="opt"><input type="radio" name="enquiry-type" value="New machine enquiry" data-type="machine"><span>A new machine</span></label>
<label class="opt"><input type="radio" name="enquiry-type" value="Training or something else" data-type="other"><span>Training / other</span></label>
</fieldset>
<div class="row2">
<p><label for="f-name">Your name *</label><input id="f-name" name="name" autocomplete="name" required></p>
<p><label for="f-company">Company *</label><input id="f-company" name="company" autocomplete="organization" required></p>
</div>
<div class="row2">
<p><label for="f-email">Email *</label><input id="f-email" type="email" name="email" autocomplete="email" required></p>
<p><label for="f-phone">Phone *</label><input id="f-phone" type="tel" name="phone" autocomplete="tel" required></p>
</div>
<p><label for="f-address">Address or suburb (for on-site service)</label><input id="f-address" name="address" autocomplete="street-address"></p>
<div class="row2">
<p><label for="f-model">Machine model number</label><input id="f-model" name="model" placeholder="e.g. 867-M"></p>
<p><label for="f-serial">Serial number</label><input id="f-serial" name="serial"></p>
</div>
<p><label for="f-msg">How can we help? *</label><textarea id="f-msg" name="message" rows="6" required></textarea></p>
<p><button class="btn btn-red btn-lg" type="submit">{ic("arrow")}<span>Send enquiry</span></button></p>
</form>
</div>
</div></section>
''' + foot()
pages["contact.html"] = c

# ---------- terms ----------
terms_src = (HERE / "notes" / "terms-and-condition.md").read_text(encoding="utf-8").splitlines()
start = terms_src.index("Payment Terms")
end = terms_src.index("search")
body = terms_src[start:end]
HEADS = {"Payment Terms", "Pricing", "Bank fees, Charges and Transaction Costs", "Title / Ownership of Goods", "Irrevocable Orders",
         "Freight / Transportation", "Lead Times", "Packaging", "Installation and Operator Training", "Test Materials", "Spare Part Sets",
         "Machinery That Produces Fumes", "Positioning of Equipment at the customer’s facility", "Limited Warranty", "Warranty Period",
         "DASEC Responsibilities", "General Service On-site Visits & Labour", "Remote Support", "Returning of Goods", "Back-ordered Items",
         "Relationship of Parties", "Limitations of Liability", "Indemnification", "Governing Law", "Force Majeure", "Acceptance"}
SUB = {"The user is responsible for:", "DASEC is not responsible for:"}
out, in_list = [], False
for line in body:
    if line in HEADS:
        if in_list: out.append("</ul>"); in_list = False
        out.append(f"<h2>{e(line)}</h2>")
    elif line in SUB:
        if in_list: out.append("</ul>")
        out.append(f"<p><strong>{e(line)}</strong></p><ul>"); in_list = True
    elif in_list and (len(line) < 140 and not line.startswith("Claims")):
        out.append(f"<li>{e(line)}</li>")
    else:
        if in_list: out.append("</ul>"); in_list = False
        out.append(f"<p>{e(line)}</p>")
if in_list: out.append("</ul>")
t = head("terms.html", "Terms &amp; Conditions of Sale and Warranty | Dasec",
         "Dasec Pty Limited general terms, sale conditions and warranties: payment, freight, installation, warranty, service labour, returns and more.")
t += page_hero("Terms", "General terms, sale conditions &amp; warranties", "The terms that apply to goods and services supplied by Dasec Pty Limited.")
t += '<section class="section"><div class="wrap prose">' + "\n".join(out) + '</div></section>\n' + foot()
pages["terms.html"] = t

# ---------- thanks / 404 ----------
th = head("thanks.html", "Thanks for your enquiry | Dasec", "Thanks for contacting Dasec. We’ll get back to you shortly.")
th += f'''<section class="section msg"><div class="wrap narrow">
<p class="kicker">Message sent</p><h1>Thanks, we’ve got your enquiry</h1>
<p class="lead">Someone from our team will get back to you shortly, Monday to Friday. If your machine is down and it’s urgent, please call us.</p>
<div class="hero-btns center-btns"><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a><a class="btn btn-blue-line btn-lg" href="index.html">{ic("arrow")}<span>Back to home</span></a></div>
</div>{SEAM}</section>
''' + foot()
pages["thanks.html"] = th
nf = head("404.html", "Page not found | Dasec", "Sorry, that page could not be found on the Dasec website.")
nf += f'''<section class="section msg"><div class="wrap narrow">
<p class="kicker">Error 404</p><h1>That page has dropped a stitch</h1>
<p class="lead">We couldn’t find the page you were looking for. Try one of these instead, or call us on <a href="{TEL}">{PHONE}</a>.</p>
<ul class="chips center-chips">{"".join(f'<li><a href="{h}">{t_}</a></li>' for h, t_ in NAV)}</ul>
</div>{SEAM}</section>
''' + foot()
pages["404.html"] = nf

for name, doc in pages.items():
    (SITE / name).write_text(doc, encoding="utf-8")
print("wrote", len(pages), "pages")

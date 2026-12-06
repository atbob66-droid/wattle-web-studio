#!/usr/bin/env python3
"""Generate the Finglinna Studios site. Usage: python3 build.py <lead dir>"""
import json, re, shutil, sys
from pathlib import Path

LEAD = Path(sys.argv[1])
SRC = LEAD / "source"
OUT = LEAD / "site"
IMG = OUT / "images"
DOM = "https://www.finglinna.com/"
PHONE = "(02) 6337 7178"
TEL = "tel:+61263377178"
EMAIL = "paddy@finglinna.com"
NAME = "Finglinna Studios"

proj = json.load(open(SRC / "projects.json"))

def slug(s):
    s = s.lower().replace("&", "and").replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def esc(s):
    return (s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;"))

def tidy(c):
    c = c.strip().rstrip(".").strip()
    fixes = {"slummped": "slumped", "kniited": "knitted", "colworked": "coldworked", "Deatil": "Detail",
             "postion": "position", "lamintaed": "laminated", "Australin": "Australian", "Sandblated": "Sandblasted",
             "messanine": "mezzanine", "consistant": "consistent", "Dalles da Verre": "dalles de verre",
             "southerland": "Sutherland", "- ": ": ", "  ": " "}
    for a, b in fixes.items():
        c = c.replace(a, b)
    c = re.sub(r"\s*:\s*", ": ", c).replace(" .", ".")
    return c[:1].upper() + c[1:] if c else c

# ------------------------------------------------------------------ images
if IMG.exists():
    shutil.rmtree(IMG)
IMG.mkdir(parents=True)
for f in ["favicon.png", "apple-touch-icon.png"]:
    shutil.copy(SRC / f, OUT / f)

SKIP = {"ascarticle.jpg", "Bs_Building_Blocks_and_others.jpg"}
used = {}

def img(orig, name):
    """Copy source image orig to images/<name>.jpg, return path."""
    dst = f"{name}.jpg"
    if orig not in used:
        shutil.copy(SRC / "img" / orig, IMG / dst)
        used[orig] = dst
    return "images/" + used[orig]

GROUPS = {}
for page, items in proj.items():
    out = []
    for i, pr in enumerate(items):
        t = pr["title"]
        if t == "?":
            continue
        ps = slug(t)[:40].strip("-")
        imgs = []
        for j, (f, cap) in enumerate(pr["images"]):
            if f in SKIP:
                continue
            p = img(f, f"{ps}-{j+1}")
            imgs.append((p, tidy(cap)))
        if imgs:
            out.append({"title": t, "id": slug(t)[:50], "imgs": imgs})
    GROUPS[page] = out

def find(page, title_start):
    for g in GROUPS[page]:
        if g["title"].startswith(title_start):
            return g
    raise KeyError(title_start)

def pic(page, title_start, n=0):
    return find(page, title_start)["imgs"][n][0]

# extra people images
img("paddy.JPG", "paddy-robinson")
img("bridget2.jpg", "bridget-thomas")
img("kath.jpg", "kath-lenz")
img("contact1.jpg", "terrigal-stained-glass-ceiling")

# ------------------------------------------------------------------ chrome
ICONS = {
 "mail": '<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="m3 7 9 6 9-6"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "fax": '<path d="M7 9V3h10v6M6 18H4V10h16v8h-2M7 14h10v7H7z"/>',
}
def ic(n):
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'

MARK = '<svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 2 38 20 20 20Z" fill="#1f3f8f"/><path d="M38 20 20 38 20 20Z" fill="#d99a1e"/><path d="M20 38 2 20 20 20Z" fill="#a0202e"/><path d="M2 20 20 2 20 20Z" fill="#2e7a4a"/><path d="M20 2 38 20 20 38 2 20Z M20 2V38M2 20H38" fill="none" stroke="#141311" stroke-width="2.6" stroke-linejoin="round"/></svg>'

NAV = [("index.html", "Home"), ("portfolio.html", "Commissions"), ("restoration.html", "Restoration"),
       ("exhibitions.html", "Exhibitions"), ("aboutus.html", "About"), ("contact.html", "Contact")]
SECTION_OF = {"religiousbuildings.html": "portfolio.html", "Nonreliousbuildings.html": "portfolio.html",
              "agedcare.html": "portfolio.html", "privateresidences.html": "portfolio.html",
              "bridgetexhibitions.html": "exhibitions.html", "publications.html": "exhibitions.html"}

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600&family=Karla:wght@400;700&display=swap">'

JSONLD = {
 "@context": "https://schema.org", "@type": "LocalBusiness", "name": "Finglinna Studios Pty Ltd",
 "description": "Architectural stained glass artists: stained glass windows and architectural glass commissions for churches, public buildings, aged care and homes, plus restoration, from a studio in the Central West of NSW.",
 "url": DOM, "image": DOM + "images/" + "", "telephone": "+61 2 6337 7178", "faxNumber": "+61 2 6337 7183",
 "email": EMAIL, "foundingDate": "1989",
 "founder": [{"@type": "Person", "name": "Paddy Robinson"}, {"@type": "Person", "name": "Neil Finn"}],
 "employee": [{"@type": "Person", "name": "Paddy Robinson", "jobTitle": "Glass artist"},
              {"@type": "Person", "name": "Bridget Thomas", "jobTitle": "Glass artist"}],
 "address": {"@type": "PostalAddress", "addressLocality": "Sofala", "addressRegion": "NSW", "postalCode": "2795", "addressCountry": "AU"},
 "areaServed": ["New South Wales", "Australia"],
}

def page(fname, title, desc, body, og):
    url = DOM if fname == "index.html" else DOM + fname
    cur = SECTION_OF.get(fname, fname)
    nav = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a></li>' for h, t in NAV)
    ld = ""
    if fname == "index.html":
        j = dict(JSONLD); j["image"] = DOM + og
        ld = f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n'
    html = f'''<!doctype html>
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
<meta property="og:image" content="{DOM}{og}">
<meta name="theme-color" content="#141311">
<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap head-row">
    <a class="brand" href="index.html" aria-label="Finglinna Studios, home">{MARK}<span class="brand-text"><span class="brand-name">Finglinna Studios</span><span class="brand-sub">Architectural glass artists</span></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{ic("menu")}<span>Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="btn btn-amber head-cta" href="mailto:{EMAIL}">{ic("mail")} Email Paddy</a>
  </div>
</header>
<main id="main">
{body}
</main>
<div class="came" aria-hidden="true"></div>
<footer class="site-footer">
  <div class="wrap foot-grid">
    <div>
      <p class="foot-name">{MARK} Finglinna Studios</p>
      <p>Stained glass windows and architectural glass for churches, public buildings, aged care and private homes, made in the Central West of NSW for buildings throughout Australia.</p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list">
        <li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
        <li>{ic("pin")}<span>Sofala studio, Central West NSW</span></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-nav">{nav}</ul>
    </div>
  </div>
  <div class="wrap foot-base"><p>&copy; 2026 Finglinna Studios Pty Ltd &middot; ABN 12 003 907 248 &middot; Fax (02) 6337 7183 &middot; From outside Australia: +61 2 6337 7178</p></div>
</footer>
<div class="actionbar" aria-label="Quick contact">
  <a href="mailto:{EMAIL}">{ic("mail")} Email</a>
  <a href="{TEL}">{ic("phone")} Call</a>
</div>
<script src="script.js" defer></script>
</body>
</html>
'''
    (OUT / fname).write_text(html)

def came(cls=""):
    return f'<div class="came {cls}" aria-hidden="true"></div>'

def figure(path, cap, cls=""):
    return f'<figure class="{cls}"><img src="{path}" alt="{esc(cap)}"><figcaption>{esc(cap)}</figcaption></figure>'

def project_block(g, dark=True):
    figs = "\n".join(figure(p, c or g["title"]) for p, c in g["imgs"])
    n = len(g["imgs"])
    cls = "masonry" + (" one" if n == 1 else " two" if n == 2 else "")
    return f'''<article class="project" id="{g["id"]}">
  <h2>{esc(g["title"])}</h2>
  <div class="{cls}">
{figs}
  </div>
</article>'''

def subnav(items, current):
    return '<nav class="subnav" aria-label="In this section"><ul>' + "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></li>' for h, t in items) + '</ul></nav>'

PORT_NAV = [("religiousbuildings.html", "Religious buildings"), ("Nonreliousbuildings.html", "Public buildings"),
            ("agedcare.html", "Aged care"), ("privateresidences.html", "Private residences")]
EXH_NAV = [("exhibitions.html", "Paddy Robinson"), ("bridgetexhibitions.html", "Bridget Thomas"), ("publications.html", "Publications")]

def cta(title="Planning a window, a screen or a restoration?", text="Tell Paddy about the building, the space and what you have in mind. Finglinna Studios designs, makes and installs architectural glass throughout New South Wales and Australia."):
    return f'''<section class="cta">
  <div class="wrap cta-row">
    <div><h2>{title}</h2><p>{text}</p></div>
    <div class="cta-actions">
      <a class="btn btn-amber btn-lg" href="mailto:{EMAIL}">{ic("mail")} {EMAIL}</a>
      <a class="btn btn-line-light btn-lg" href="{TEL}">{ic("phone")} {PHONE}</a>
    </div>
  </div>
</section>'''

def listing_page(fname, eyebrow, h1, lead, page_key, nav_items, title, desc, extra_after=""):
    groups = GROUPS[page_key]
    jump = "".join(f'<a href="#{g["id"]}">{esc(g["title"].split(",")[0])}</a>' for g in groups) if len(groups) > 3 else ""
    blocks = "\n".join(project_block(g) for g in groups)
    body = f'''<section class="page-hero">
  <div class="wrap">
    {subnav(nav_items, fname)}
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    {f'<details class="jump"><summary>Jump to a project ({len(groups)})</summary><div class="jump-list">{jump}</div></details>' if jump else ''}
  </div>
</section>
{came()}
<section class="gallery-section">
  <div class="wrap">
{blocks}
  </div>
</section>
{extra_after}
{cta()}'''
    og = groups[0]["imgs"][0][0]
    page(fname, title, desc, body, og)

# ------------------------------------------------------------------ index
hero_imgs = [(pic("religiousbuildings", "Blessed Sacrament"), "Annunciation window, Blessed Sacrament Catholic Church, Clifton Gardens"),
             (pic("religiousbuildings", "St John the Evangelist"), "Stained, painted and leaded antique glass window, St John the Evangelist Catholic Church, Riverstone"),
             (pic("religiousbuildings", "St Columba"), "Pentecost window, St Columba and the Holy Souls, Leichhardt")]
triptych = "".join(f'<figure class="lancet l{i}"><img src="{p}" alt="{esc(a)}"></figure>' for i, (p, a) in enumerate(hero_imgs))

cats = [("religiousbuildings.html", "Religious buildings", pic("religiousbuildings", "Our Lady of Fatima", 1), "Painted, acid-etched, engraved and leaded antique glass ceiling, The Creation, Our Lady of Fatima, Kingsgrove", "Windows, ceiling lights, screens, a carved glass statue and doors for churches, cathedrals and a friary."),
        ("Nonreliousbuildings.html", "Public buildings", pic("Nonreliousbuildings", "Bankstown RSL"), "Glass sculpture in a fish pond: laser-cut, acid-etched, sandblasted and laminated float glass, Bankstown RSL", "Entertainment centres, schools, a hospital quiet room, an airport and clubs."),
        ("agedcare.html", "Aged care", pic("agedcare", "Sacred Heart Hospice"), "Stained and bent glasses laminated onto slumped and engraved backing glass, Sacred Heart Hospice, Darlinghurst", "Chapels and quiet spaces at Sacred Heart Hospice, Southern Cross Care and a private chapel."),
        ("privateresidences.html", "Private residences", pic("privateresidences", "Private residence, O'Connell"), "Underwater Forms, 2002, laminated, sandblasted and engraved glass in a private house at O'Connell", "Windows, mirrors, panels and a private chapel for homes across NSW.")]
cat_cards = "".join(f'''<a class="cat" href="{h}"><img src="{p}" alt="{esc(a)}"><span class="cat-body"><span class="cat-title">{t}</span><span class="cat-text">{x}</span><span class="cat-more">View {t.lower()} {ic("arrow")}</span></span></a>''' for h, t, p, a, x in cats)

techniques = ["Stained, painted &amp; leaded glass", "Slab glass &ndash; dalles de verre", "Engraving", "Laminating", "Sandblasting &amp; acid etching", "Fused &amp; slumped glass", "Cast glass", "Knitted &amp; embroidered fibre glass"]
tech = "".join(f"<li>{t}</li>" for t in techniques)

index = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">Architectural glass artists &middot; Central West NSW</p>
      <h1>Stained glass windows and architectural glass, designed and made since&nbsp;1973</h1>
      <p class="lead">Paddy Robinson of Finglinna Studios has been designing, creating and installing stained glass windows and other glass works in New South Wales and throughout Australia since 1973, now with her daughter, glass artist Bridget Thomas.</p>
      <div class="hero-actions">
        <a class="btn btn-amber btn-lg" href="mailto:{EMAIL}">{ic("mail")} Email Paddy</a>
        <a class="btn btn-line-light btn-lg" href="{TEL}">{ic("phone")} {PHONE}</a>
      </div>
    </div>
    <div class="triptych">{triptych}</div>
  </div>
</section>
{came()}

<section class="section paper">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow eyebrow-dark">Commissions</p>
      <h2>Modern or traditional, placed architecturally throughout NSW</h2>
      <p class="sec-intro">Commission work for churches, clubs, schools, hospitals and homes, in many techniques, either modern or traditional in style.</p>
    </div>
    <div class="cats">{cat_cards}</div>
  </div>
</section>

<section class="section dark feature">
  <div class="wrap feature-grid">
    <figure class="feature-img"><img src="{pic("restoration", "All Saints Cathedral, Bathurst NSW")}" alt="Fully restored rose window, All Saints Cathedral, Bathurst"></figure>
    <div class="feature-copy">
      <p class="eyebrow">Restoration</p>
      <h2>Restoring the windows of All Saints Cathedral, Bathurst</h2>
      <p>The rose window, ambulatory, clerestory and Warriors' Chapel windows of All Saints Cathedral were restored by Finglinna Studios. We also restore other stained glass windows: replacing broken glass with matching glasses, and repainting and re-leading damaged panels.</p>
      <a class="text-link" href="restoration.html">See the restoration work {ic("arrow")}</a>
    </div>
  </div>
</section>

<section class="section paper">
  <div class="wrap tech-grid">
    <div>
      <p class="eyebrow eyebrow-dark">Techniques</p>
      <h2>Many ways of working with glass</h2>
      <p>Paddy's architectural commissions use slab glass, painting, engraving, laminating and sandblasting. Her exhibition works have been engraved, painted, fused, slumped, laminated and cast, and she is currently working in knitted and embroidered fibre glass.</p>
    </div>
    <ul class="chips">{tech}</ul>
  </div>
</section>

<section class="section stone">
  <div class="wrap artists">
    <div class="sec-head">
      <p class="eyebrow eyebrow-dark">The studio</p>
      <h2>Two glass artists, one studio</h2>
    </div>
    <div class="artist">
      <img src="images/paddy-robinson.jpg" alt="Paddy Robinson, glass artist and founder of Finglinna Studios">
      <div>
        <h3>Paddy Robinson</h3>
        <p>Trained in stained glass with Edward Marr in Belfast, Northern Ireland, and later in engraving with Anne Dybka in Sydney. She worked with Stephen Moor and David Saunders before forming Finglinna Studios with Neil Finn in 1989, and began the teaching of architectural and stained glass at Nepean CAE.</p>
      </div>
    </div>
    <div class="artist">
      <img src="images/bridget-thomas.jpg" alt="Bridget Thomas, glass artist at Finglinna Studios">
      <div>
        <h3>Bridget Thomas</h3>
        <p>Paddy's daughter, with an Honours degree in glass from the Australian National University (2008). Bridget has worked for many prominent glass artists in Canberra and at Canberra Glassworks, exhibits across Australia and is now full time at Finglinna Studios.</p>
      </div>
    </div>
    <p class="artists-more"><a class="text-link" href="aboutus.html">About the studio {ic("arrow")}</a></p>
  </div>
</section>

<section class="section dark collected">
  <div class="wrap collected-grid">
    <figure class="collected-img"><img src="{pic("exhibitions", "Beaver Galleries")}" alt="Faith, 1987, laminated and carved glass, Powerhouse Museum collection, Sydney"></figure>
    <div>
      <p class="eyebrow">Exhibition work</p>
      <h2>Collected in Australia, America, Britain and the Czech Republic</h2>
      <p>Paddy's exhibition work is usually highly personal in its imagery. Her pieces are in collections including the Powerhouse Museum in Sydney, the University of Adelaide, the University of Western Sydney, Bathurst Regional Gallery and the Glass Centre at Kamenick&yacute; &Scaron;enov in the Czech Republic.</p>
      <a class="text-link" href="exhibitions.html">See the exhibition work {ic("arrow")}</a>
    </div>
  </div>
</section>

{cta()}'''
page("index.html", "Finglinna Studios | Stained glass windows & architectural glass, NSW",
     "Architectural stained glass artists Paddy Robinson and Bridget Thomas: stained glass windows, engraved and laminated glass for churches, public buildings and homes, and restoration, NSW and Australia.",
     index, hero_imgs[0][0])

# ------------------------------------------------------------------ portfolio overview
pf_cards = "".join(f'''<a class="cat" href="{h}"><img src="{p}" alt="{esc(a)}"><span class="cat-body"><span class="cat-title">{t}</span><span class="cat-text">{x}</span><span class="cat-more">View {t.lower()} {ic("arrow")}</span></span></a>''' for h, t, p, a, x in cats)
portfolio = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Commissions</p>
    <h1>Architectural glass commissions</h1>
    <p class="lead">Her commission work, usually in public buildings such as churches or clubs, is either modern or traditional in style and technique, and is placed architecturally throughout NSW.</p>
  </div>
</section>
{came()}
<section class="section paper">
  <div class="wrap">
    <div class="cats">{pf_cards}</div>
    <div class="also">
      <img src="{pic("restoration", "All Saints Cathedral, Bathurst NSW", 1)}" alt="Restored ambulatory windows, All Saints Cathedral, Bathurst">
      <div><h2>Restoration</h2><p>Full restoration of the rose window, ambulatory, clerestory and Warriors' Chapel windows at All Saints Cathedral, Bathurst, and repairs to other stained glass windows.</p><a class="text-link" href="restoration.html">See restoration {ic("arrow")}</a></div>
    </div>
  </div>
</section>
{cta()}'''
page("portfolio.html", "Commissions | Finglinna Studios architectural glass",
     "Stained and architectural glass commissions by Finglinna Studios for religious buildings, public buildings, aged care facilities and private residences across NSW.",
     portfolio, cats[0][2])

listing_page("religiousbuildings.html", "Commissions &middot; Religious buildings", "Stained glass for churches and cathedrals",
  "Windows, ceiling lights, doors, screens, a sanctuary lamp and a life-size carved glass figure: painted, stained and leaded antique glass, slab glass, engraving and laminated glass for parishes across NSW.",
  "religiousbuildings", PORT_NAV, "Religious buildings | Church stained glass windows | Finglinna Studios",
  "Stained glass windows and architectural glass for churches in NSW, including Gosford, Brighton-Le-Sands, Pyrmont, Kingsgrove, Kellyville, Mona Vale and Christ Church Cathedral, Grafton.")
listing_page("Nonreliousbuildings.html", "Commissions &middot; Public buildings", "Glass for public buildings, schools and clubs",
  "Sculpture, leadlights, sandblasted and laminated glass walls and panels for entertainment centres, schools, a hospital quiet room, Bathurst Regional Airport and clubs.",
  "Nonreliousbuildings", PORT_NAV, "Public buildings | Architectural glass | Finglinna Studios",
  "Architectural glass for public buildings: Bathurst Memorial Entertainment Centre, Bathurst Base Hospital, Bathurst Regional Airport, schools and RSL clubs in NSW.")
listing_page("agedcare.html", "Commissions &middot; Aged care", "Glass for aged care chapels and quiet spaces",
  "Stained, painted, bent and laminated glass for chapels and spaces of reflection.",
  "agedcare", PORT_NAV, "Aged care | Stained glass for chapels | Finglinna Studios",
  "Stained and laminated glass for aged care: Sacred Heart Hospice, Darlinghurst; Southern Cross Care, Campbell ACT; and a private chapel in NSW.")
listing_page("privateresidences.html", "Commissions &middot; Private residences", "Windows, mirrors and panels for homes",
  "Leaded windows, engraved and laminated mirrors, painted panels and a private chapel for houses across New South Wales.",
  "privateresidences", PORT_NAV, "Private residences | Stained glass for homes | Finglinna Studios",
  "Stained glass windows, engraved mirrors and painted glass panels for private homes in NSW, including Kiama, O'Connell and a private chapel in Bathurst.")

# restoration
rest = find("restoration", "All Saints Cathedral, Bathurst NSW")
rest_body = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Restoration</p>
    <h1>Stained glass restoration</h1>
    <p class="lead">We fix broken glass by replacing it with matching glasses, and repaint and re-lead broken stained glass windows. Our restoration work includes the windows of All Saints Cathedral, Bathurst.</p>
  </div>
</section>
{came()}
<section class="gallery-section">
  <div class="wrap">
{project_block(rest)}
    <p class="note-light">The All Saints Cathedral restoration was featured in the Western Advocate in 2013.</p>
  </div>
</section>
{cta("Have a window that needs repair?", "Send Paddy a photo of the window and a note about the damage, or give the studio a call.")}'''
page("restoration.html", "Stained glass restoration | All Saints Cathedral Bathurst | Finglinna Studios",
     "Stained glass window restoration by Finglinna Studios, including the rose, ambulatory, clerestory and Warriors' Chapel windows at All Saints Cathedral, Bathurst NSW.",
     rest_body, rest["imgs"][0][0])

# exhibitions (Paddy): pieces captioned, history as text
def piece_wall(page_key):
    figs = []
    for g in GROUPS[page_key]:
        for p, c in g["imgs"]:
            figs.append(figure(p, c or "Exhibition work"))
    return '<div class="masonry">' + "\n".join(figs) + '</div>'

paddy_hist = [("1963, 1964, 1965", "Royal Dublin Society"), ("1979, 1983", "Blake Prize"), ("1980", "Window on Galoa"),
  ("1982", "Meat Market, Melbourne"), ("1987", "Sydney Opera House: group show, glass engraving"), ("1993, 1995", "Studio Showcase, Rozelle"),
  ("1996, 2002, 2005", "Glass Centre Kamenick&yacute; &Scaron;enov, Czech Republic"), ("2000", "L&amp;S Gallery, Bathurst"), ("2002", "Platts Winery"),
  ("2006", "Bathurst Regional Gallery"), ("2007", "Wagga Wagga Regional Gallery: group show, stained glass"),
  ("2010", "Glass Artists Gallery, Glebe: Full Circle, Paddy and Bridget"), ("2012", "Ranamok finalist, touring exhibition"),
  ("2012", "Glass Artists Gallery, Glebe: 30/30 group show"), ("2013", "Gallery Aloft: M.A.D."), ("2013", "Ranamok finalist, touring exhibition")]
paddy_coll = ["University of Adelaide", "Powerhouse Museum, Sydney", "University of Western Sydney", "Glass Centre Kamenick&yacute; &Scaron;enov, Czech Republic", "Bathurst Regional Gallery, Bathurst", "Private collections in Australia, America and Britain"]

def hist_table(rows):
    return '<table class="hist"><tbody>' + "".join(f'<tr><th scope="row">{y}</th><td>{e}</td></tr>' for y, e in rows) + '</tbody></table>'

exh = f'''<section class="page-hero">
  <div class="wrap">
    {subnav(EXH_NAV, "exhibitions.html")}
    <p class="eyebrow">Exhibitions</p>
    <h1>Paddy Robinson: exhibition work</h1>
    <p class="lead">Exhibition works created in engraved, painted, fused, slumped, laminated and cast glass, and now knitted and embroidered fibre glass. Her exhibition work is usually highly personal in imagery.</p>
  </div>
</section>
{came()}
<section class="gallery-section">
  <div class="wrap">
    {piece_wall("exhibitions")}
  </div>
</section>
<section class="section paper">
  <div class="wrap hist-grid">
    <div><h2>Exhibitions</h2>{hist_table(paddy_hist)}</div>
    <div><h2>Collections</h2><ul class="plain">{"".join(f"<li>{c}</li>" for c in paddy_coll)}</ul></div>
  </div>
</section>
{cta()}'''
page("exhibitions.html", "Paddy Robinson exhibitions & collections | Finglinna Studios",
     "Exhibition glass by Paddy Robinson: carved, laminated, cast and fused glass and knitted fibre glass, with exhibitions since 1963 and works in the Powerhouse Museum and other collections.",
     exh, pic("exhibitions", "Beaver Galleries"))

bridget_hist = [("2004", "TAFE Art and Design Prize: winner, touring show"), ("2005", "Warpstanza, Bathurst NSW"), ("2006", "Carcophony, The Front, Lyneham ACT"),
  ("2007", "Grad Show, ANU, ACT"), ("2008", "Grad Show (Honours), ANU, ACT"), ("2009", "New Wave, Glass Artists Gallery, Glebe NSW"),
  ("2009", "Clouds, Foyer Gallery, ANU, ACT"), ("2010", "Full Circle, Glass Artists Gallery, Glebe NSW"), ("2011", "Drink!, Canberra Glassworks, Kingston ACT"),
  ("2011", "From Urns to Ashes, Glass Artists Gallery, Glebe NSW"), ("2012", "Alphabet, Craft ACT, Civic ACT"), ("2012", "Eat!, Canberra Glassworks, Kingston ACT"),
  ("2012", "The Green Room, M16 Artspace Gallery, Griffith ACT"), ("2013", "MAGE, Mansfield VIC"), ("2013", "M.A.D., Gallery Aloft, Rozelle NSW"),
  ("2014", "Trees, Canberra Glassworks, Kingston ACT")]
bex = f'''<section class="page-hero">
  <div class="wrap">
    {subnav(EXH_NAV, "bridgetexhibitions.html")}
    <p class="eyebrow">Exhibitions</p>
    <h1>Bridget Thomas: exhibition work</h1>
    <p class="lead">Cast, life-cast, mould-blown, slumped, engraved and laminated glass by Bridget Thomas, who has exhibited across Australia since finishing her Honours degree in glass at the Australian National University in 2008.</p>
  </div>
</section>
{came()}
<section class="gallery-section">
  <div class="wrap">
    {piece_wall("bridgetexhibitions")}
  </div>
</section>
<section class="section paper">
  <div class="wrap hist-grid one">
    <div><h2>Exhibitions</h2>{hist_table(bridget_hist)}</div>
  </div>
</section>
{cta()}'''
page("bridgetexhibitions.html", "Bridget Thomas exhibitions | Finglinna Studios glass artist",
     "Exhibition glass by Bridget Thomas: cast, life-cast, slumped and laminated glass, with exhibitions in NSW, the ACT and Victoria since 2004.",
     bex, GROUPS["bridgetexhibitions"][1]["imgs"][0][0])

pubs = [("1966", "Bulletin"), ("1978", "Pol"), ("1988", "Vogue"), ("1988", "Craft Australia"), ("1990", "Craft Arts"), ("2012", "Craft Arts")]
cats_pub = ["Ranamok Glass Prize catalogue, 2013", "Ranamok Glass Prize catalogue, 2012", "Stained: a current glimpse, catalogue, 2006", "Craft Arts, 1990", "Images in Glass, exhibition catalogue"]
pub = f'''<section class="page-hero">
  <div class="wrap">
    {subnav(EXH_NAV, "publications.html")}
    <p class="eyebrow">Publications</p>
    <h1>Publications and catalogues</h1>
    <p class="lead">Finglinna Studios' work in magazines and exhibition catalogues since 1966.</p>
  </div>
</section>
{came()}
<section class="section paper">
  <div class="wrap hist-grid">
    <div><h2>Magazines</h2>{hist_table(pubs)}</div>
    <div><h2>Catalogues</h2><ul class="plain">{"".join(f"<li>{c}</li>" for c in cats_pub)}</ul></div>
  </div>
</section>
{cta()}'''
page("publications.html", "Publications | Finglinna Studios", "Finglinna Studios and Paddy Robinson in publications: Bulletin, Pol, Vogue, Craft Australia, Craft Arts and Ranamok Glass Prize catalogues.", pub, pic("exhibitions", "Ranamok finalist 2012"))

# ------------------------------------------------------------------ about
def tl(rows):
    return '<ol class="timeline">' + "".join(f'<li><span class="yr">{y}</span><span>{t}</span></li>' for y, t in rows) + '</ol>'
paddy_tl = [("1961&ndash;1964", "College Diploma (Stained Glass under Edward Marr), Belfast College of Art"), ("1964&ndash;1965", "Art Teacher's Diploma (N.I.), Belfast College of Art"),
  ("1965&ndash;1966", "Art Teacher, NSW Department of Education"), ("1966&ndash;1968", "Stained glass artist, Ars Sacra Studios (Stephen Moor)"),
  ("1968&ndash;1973", "Stained glass artist, Eroica Studios (David Saunders)"), ("1973", "Started Glin Studio"),
  ("1979&ndash;1988", "Lecturer in Glass, Nepean CAE"), ("1989", "Formed Finglinna Studios with Neil Finn"),
  ("2002&ndash;", "Part-time Drawing and Design Teacher, Western Institute of TAFE, Bathurst campus"), ("2012&ndash;", "Private architectural glass classes")]
bridget_tl = [("2004&ndash;", "Glass artist at Finglinna Studios"), ("2005&ndash;2008", "Bachelor of Visual Arts (Honours), Glass, Australian National University"),
  ("2006&ndash;2013", "Coldworking for artists including Matthew Curtis, Jenny Martinello, Clare Belfrage, Warren Langley, Ben and Kathy Edols, and Canberra Glassworks"),
  ("2008&ndash;", "Teaching adult and kids' glass classes at Canberra Glassworks"),
  ("2012&ndash;", "Teaching sandblasting, printmaking and design at Western Institute of TAFE (Bathurst and Orange) and the Girrawaa Creative Arts Centre"),
  ("2013", "Training and Assessment certificate")]
kath_tl = [("2003&ndash;", "Training and working at Finglinna Studios: cutting, leading, laminating, sandblasting and finishing architectural glass. A good colourist!"),
  ("2012", "Designed and made stained glass windows for a private residence"), ("2013&ndash;2014", "Designed and made stained glass door panels for a private residence")]

about = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">About us</p>
    <h1>The artists of Finglinna Studios</h1>
    <p class="lead">Paddy Robinson worked from Sydney for many years and now lives and works from her Sofala studio in the Central West of NSW, with her daughter Bridget Thomas and studio artist Kath Lenz.</p>
  </div>
</section>
{came()}
<section class="section paper">
  <div class="wrap person">
    <img src="images/paddy-robinson.jpg" alt="Paddy Robinson">
    <div>
      <p class="eyebrow eyebrow-dark">Founder &middot; glass artist</p>
      <h2>Paddy Robinson</h2>
      <p>Paddy has been designing, creating and installing stained glass windows and other glass works in New South Wales and throughout Australia since 1973. She trained in stained glass with Edward Marr in Belfast, Northern Ireland, and later in engraving with Anne Dybka in Sydney. In her early career she worked with Stephen Moor and David Saunders, before forming Finglinna Studios with Neil Finn in 1989.</p>
      <p>She was instrumental in beginning the teaching of architectural and stained glass at Nepean CAE (later the University of Western Sydney), and since moving out of Sydney has taught privately and at the Western Institute of TAFE.</p>
      <h3>Training and employment</h3>
      {tl(paddy_tl)}
    </div>
  </div>
</section>
<section class="section stone">
  <div class="wrap person flip">
    <img class="small" src="images/bridget-thomas.jpg" alt="Bridget Thomas">
    <div>
      <p class="eyebrow eyebrow-dark">Glass artist</p>
      <h2>Bridget Thomas</h2>
      <p>Bridget, Paddy's daughter, finished her Honours degree in glass at the Australian National University, Canberra, in 2008 and has exhibited across Australia. She has worked for many prominent glass artists in Canberra and at Canberra Glassworks, and is now full time at Finglinna Studios, as well as teaching visual arts and glass around Bathurst and the Central West.</p>
      <h3>Training and employment</h3>
      {tl(bridget_tl)}
    </div>
  </div>
</section>
<section class="section paper">
  <div class="wrap person">
    <img src="images/kath-lenz.jpg" alt="Kath Lenz">
    <div>
      <p class="eyebrow eyebrow-dark">Studio artist</p>
      <h2>Kath Lenz</h2>
      {tl(kath_tl)}
    </div>
  </div>
</section>
{cta()}'''
page("aboutus.html", "About Paddy Robinson & Bridget Thomas | Finglinna Studios",
     "Finglinna Studios: Paddy Robinson, stained glass artist since 1973 trained in Belfast and Sydney; her daughter Bridget Thomas (ANU Honours in glass); and studio artist Kath Lenz.",
     about, "images/paddy-robinson.jpg")

# ------------------------------------------------------------------ contact
contact = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Contact</p>
    <h1>Talk to Paddy about your glass</h1>
    <p class="lead">For commissions, restoration or exhibition enquiries, email or call Paddy Robinson at Finglinna Studios.</p>
  </div>
</section>
{came()}
<section class="section paper">
  <div class="wrap contact-grid">
    <div class="contact-card">
      <h2>Paddy Robinson, Finglinna Studios</h2>
      <ul class="info">
        <li>{ic("mail")}<div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{ic("phone")}<div><b>Phone</b><a href="{TEL}">{PHONE}</a><span class="small">From outside Australia: +61 2 6337 7178</span></div></li>
        <li>{ic("fax")}<div><b>Fax</b>(02) 6337 7183</div></li>
        <li>{ic("pin")}<div><b>Studio</b>Sofala, Central West NSW. We work on buildings throughout NSW and Australia.</div></li>
      </ul>
      <figure class="contact-fig"><img src="images/terrigal-stained-glass-ceiling.jpg" alt="70 square metre stained glass ceiling, Our Lady Star of the Sea Catholic Church, Terrigal"><figcaption>Our Lady Star of the Sea Catholic Church, Terrigal NSW: a 70 m&sup2; stained glass ceiling.</figcaption></figure>
    </div>
    <div class="form-card">
      <h2>Send an enquiry</h2>
      <p>Tell us about the building or space, the size of the opening if you know it, and any ideas you have. Photos can be emailed to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field-row">
          <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="f-phone">Phone <span class="opt">(optional)</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field"><label for="f-type">Enquiry about</label>
          <select id="f-type" name="type"><option>A new window or commission</option><option>Restoration or repair</option><option>Exhibition work</option><option>Classes</option><option>Something else</option></select></div>
        <div class="field"><label for="f-where">Building and location <span class="opt">(optional)</span></label><input id="f-where" name="location" type="text"></div>
        <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="6" required></textarea></div>
        <button class="btn btn-cobalt btn-lg" type="submit">Send enquiry {ic("arrow")}</button>
      </form>
    </div>
  </div>
</section>'''
page("contact.html", "Contact Finglinna Studios | Paddy Robinson, stained glass artist",
     "Contact Paddy Robinson at Finglinna Studios about stained glass commissions or restoration: paddy@finglinna.com or (02) 6337 7178. Studio in Sofala, Central West NSW.",
     contact, "images/terrigal-stained-glass-ceiling.jpg")

thanks = f'''<section class="page-hero tall">
  <div class="wrap">
    <p class="eyebrow">Thank you</p>
    <h1>Thank you, your message is on its way</h1>
    <p class="lead">Paddy will be in touch. You can also email <a class="link-light" href="mailto:{EMAIL}">{EMAIL}</a> or call <a class="link-light" href="{TEL}">{PHONE}</a>.</p>
    <p><a class="btn btn-line-light" href="index.html">Back to home</a></p>
  </div>
</section>
{came()}'''
page("thanks.html", "Thank you | Finglinna Studios", "Thank you for contacting Finglinna Studios.", thanks, hero_imgs[0][0])
nf = f'''<section class="page-hero tall">
  <div class="wrap">
    <p class="eyebrow">Page not found</p>
    <h1>That page isn't here</h1>
    <p class="lead">It may have moved when the website was updated.</p>
    <p class="hero-actions"><a class="btn btn-amber" href="index.html">Home</a> <a class="btn btn-line-light" href="portfolio.html">Commissions</a> <a class="btn btn-line-light" href="contact.html">Contact</a></p>
  </div>
</section>
{came()}'''
page("404.html", "Page not found | Finglinna Studios", "This page isn't on the Finglinna Studios website.", nf, hero_imgs[0][0])

pages = ["", "portfolio.html", "religiousbuildings.html", "Nonreliousbuildings.html", "agedcare.html", "privateresidences.html",
         "restoration.html", "exhibitions.html", "bridgetexhibitions.html", "publications.html", "aboutus.html", "contact.html"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{DOM}{p}</loc></url>\n" for p in pages) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n")
print("ok", len(used), "images")

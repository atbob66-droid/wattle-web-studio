#!/usr/bin/env python3
"""Generate Schoo's Studio site pages into ../site (run from anywhere)."""
from pathlib import Path
import json

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.schoosstudio.com.au"
PHONE, TEL = "02 6452 1282", "tel:+61264521282"
EMAIL = "theo@schoosstudio.com.au"
ADDR1, ADDR2 = "27 Bombala Street", "Cooma NSW 2630"
MAPS = "https://www.google.com/maps/search/?api=1&query=Schoo%27s+Studio+27+Bombala+Street+Cooma+NSW+2630"
FONTS = ('<link rel="preload" href="fonts/cormorant-garamond-600-normal-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
         '<link rel="stylesheet" href="fonts.css">')

NAV = [("index.html", "Home"), ("framing.html", "Framing &amp; printing"),
       ("photography.html", "Photography"), ("cameras.html", "Cameras"),
       ("contact.html", "Contact")]

IC = {
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "frame": '<rect x="3" y="3" width="18" height="18" rx="1"/><rect x="7" y="7" width="10" height="10"/><path d="m3 3 4 4M21 3l-4 4M3 21l4-4M21 21l-4-4"/>',
 "print": '<path d="M6 9V2h12v7"/><rect x="2" y="9" width="20" height="9" rx="2"/><rect x="6" y="14" width="12" height="8"/>',
 "camera": '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
 "id": '<rect x="2" y="4" width="20" height="16" rx="2"/><circle cx="8" cy="11" r="2.5"/><path d="M4.5 17a3.5 3.5 0 0 1 7 0M14 9h5M14 13h5"/>',
 "rings": '<circle cx="9" cy="14" r="6"/><circle cx="15" cy="14" r="6"/><path d="m10 4 2-2 2 2"/>',
 "bino": '<circle cx="6" cy="16" r="4"/><circle cx="18" cy="16" r="4"/><path d="M6 12V5h4v7M18 12V5h-4v7M10 9h4"/>',
 "layers": '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}

def ic(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{IC[name]}</svg>'

HOURS = [("Monday to Friday", "9:00am – 5:30pm"), ("Saturday", "9:00am – 12:00pm"), ("Sunday", "Closed")]

def hours_table():
    rows = "".join(f'<tr><th scope="row">{d}</th><td>{h}</td></tr>' for d, h in HOURS)
    return f'<table class="hours"><caption class="vh">Opening hours</caption><tbody>{rows}</tbody></table>'

def head(page, title, desc, active):
    url = DOMAIN + "/" + ("" if page == "index.html" else page)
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
<meta property="og:image" content="{DOMAIN}/images/og-image.jpg">
<meta property="og:locale" content="en_AU">
<meta name="theme-color" content="#810700">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap hdr">
    <a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">S</span><span class="brand-name">Schoo&rsquo;s Studio<small>Framing &middot; Printing &middot; Photography &middot; Cooma</small></span></a>
    <nav class="nav" aria-label="Main">
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu"><span class="bars" aria-hidden="true"></span>Menu</button>
      <ul id="menu">{"".join(f'<li><a href="{h}"' + (' aria-current="page"' if h == active else '') + f'>{t}</a></li>' for h, t in NAV)}</ul>
    </nav>
    <a class="btn btn-red hdr-call" href="{TEL}" aria-label="Call {PHONE}">{ic("phone")}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
'''

FOOT = f'''</main>
<footer class="site-footer">
  <div class="wrap foot-grid">
    <div>
      <p class="foot-name">Schoo&rsquo;s Studio</p>
      <p>Framing, printing and photography on the Monaro for over 60&nbsp;years. All work done in house.</p>
    </div>
    <div>
      <p class="foot-h">Visit</p>
      <p>{ADDR1}<br>{ADDR2}<br><a href="{MAPS}" rel="noopener">Get directions</a></p>
    </div>
    <div>
      <p class="foot-h">Contact</p>
      <p><a href="{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <div>
      <p class="foot-h">Hours</p>
      <p>Mon&ndash;Fri 9:00&ndash;5:30<br>Sat 9:00&ndash;12:00<br>Sun closed</p>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>&copy; 2026 Schoo&rsquo;s Studio &middot; ABN 42 167 603 383</p>
    <ul class="foot-nav">{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
  </div>
</footer>
<a class="callbar" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a>
<script src="script.js" defer></script>
</body>
</html>
'''

def framed(src, alt, cls="", w=None, h=None, cap=None):
    wh = f' width="{w}" height="{h}"' if w else ""
    capx = f'<figcaption>{cap}</figcaption>' if cap else ""
    return f'<figure class="framed {cls}"><div class="mat"><img src="{src}" alt="{alt}"{wh}></div>{capx}</figure>'

def label(text):
    return f'<p class="label">{text}</p>'

def cta(title="Bring it in, or give us a call", text="Drop in to the shop on Bombala Street with your photos, artwork or memory card, or call to book a sitting."):
    return f'''<section class="sec sec-cta">
  <div class="wrap cta">
    <div>
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="cta-btns">
      <a class="btn btn-red" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a>
      <a class="btn btn-line" href="{MAPS}" rel="noopener">{ic("pin")}<span>Get directions</span></a>
    </div>
  </div>
</section>
'''

def page_hero(crumb, h1, lede):
    return f'''<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> <span aria-hidden="true">/</span> {crumb}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
  </div>
</section>
'''

# ---------------- gallery data ----------------
WED = {
 "0": "Black and white photo of a bride and groom on the old Cooma railway platform bench",
 "1": "Young groomsman in a black suit, posed in the studio",
 "10": "Bride by a window holding a bouquet of pink roses",
 "11": "Bride and groom against a red and silver wall",
 "12": "Bride and groom smiling, framed by a red wall",
 "13": "Bride and groom photographed from above on a red staircase",
 "15": "Bridal party silhouetted against a blue evening sky",
 "18": "Bouquet of red roses against a red backdrop",
 "19": "Bride on the steps of an old timber building",
 "2": "Black and white photo of two groomsmen beside a vintage railway carriage",
 "21": "Bride and groom sitting close, with a bouquet of red roses",
 "23": "Bride and groom seen through an arched window in a brick wall",
 "24": "Close-up of a groom with his arm around the bride",
 "25": "Groom kissing the bride's cheek, red roses in her arms",
 "27": "Bride on a verandah holding red roses",
 "28": "Bride looking down at her bouquet, veil catching the light",
 "3": "Black and white close-up of a smiling bride and groom",
 "30": "Bride and groom by a creek among the trees",
 "33": "Bride and groom holding hands during the ceremony, guests behind",
 "35": "Groom kissing the bride, a bouquet of white flowers",
 "38": "Bride and groom on the lawn beside a tall flower arrangement",
 "4": "Bride and groom smiling, hills in the background",
 "6": "Groom leaning on a verandah rail",
 "8": "Bride and groom in a garden",
}
POR = {
 "1": "Baby in an oversized cowboy hat, studio portrait",
 "10": "Mother and daughter studio portrait",
 "11": "Young boy in an orange checked shirt, studio portrait",
 "12": "Teenage boy in a black suit, full-length studio portrait",
 "14": "Teenage boy in a red shirt and tie, studio portrait",
 "15": "Young girl smiling, studio portrait",
 "16": "Girl in a pink top resting her chin on her hand",
 "17": "Teenage girl in a white top, studio portrait",
 "18": "Three sisters, studio portrait",
 "19": "Smiling baby in pink, studio portrait",
 "2": "Baby in a cowboy hat lying on a studio backdrop",
 "21": "Two brothers with skateboards",
 "22": "Boy in a denim jacket, studio portrait",
 "23": "Toddler girl in a pink dress",
 "24": "Black and white outdoor portrait of a couple with their dog",
 "25": "Black and white portrait of three women on a verandah",
 "26": "Black and white outdoor portrait of three children",
 "27": "Black and white portrait of three children in long grass",
 "29": "Young boy inside a tractor tyre",
 "3": "Couple standing behind their baby, studio portrait",
 "30": "Father and son in cowboy hats in a paddock",
 "32": "Girl in a pink top, studio portrait",
 "33": "Boy in a waistcoat and bow tie",
 "34": "Young boy in a red bow tie",
 "35": "Three children on a studio couch",
 "36": "Couple lying on the studio floor, smiling",
 "37": "Girl in a floral dress, studio portrait",
 "38": "Boy in a green checked shirt, studio portrait",
 "4": "Toddler standing between his parents' legs",
 "5": "Smiling baby, studio portrait",
 "6": "Father holding his baby son",
 "9-2": "Brother and sister, studio portrait",
}

def wall(prefix, data, order):
    items = []
    for k in order:
        items.append(f'<li><div class="mini"><img src="images/gallery/{prefix}-{k}.jpg" alt="{data[k]}"></div></li>')
    return '<ul class="wall">' + "".join(items) + "</ul>"

WED_ORDER = ["12", "0", "10", "23", "25", "15", "3", "19", "11", "28", "30", "4", "18", "2", "21", "38", "13", "27", "24", "6", "33", "35", "8", "1"]
POR_ORDER = ["1", "22", "24", "37", "10", "33", "30", "15", "18", "29", "26", "16", "6", "19", "35", "11", "27", "23", "34", "14", "36", "17", "2", "38", "25", "32", "21", "5", "3", "9-2", "12", "4"]

# ---------------- pages ----------------
def index():
    title = "Schoo's Studio, Cooma | Picture Framing, Printing &amp; Photography"
    desc = "Picture framing, photo printing, laminating, passport photos and wedding and portrait photography at 27 Bombala Street, Cooma. On the Monaro for over 60 years."
    jl = {
        "@context": "https://schema.org", "@type": "LocalBusiness",
        "name": "Schoo's Studio", "url": DOMAIN + "/",
        "image": DOMAIN + "/images/og-image.jpg",
        "telephone": "+61 2 6452 1282", "faxNumber": "+61 2 6452 5492", "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Cooma",
                    "addressRegion": "NSW", "postalCode": "2630", "addressCountry": "AU"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "17:30"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "12:00"}],
        "description": "Picture framing, printing from small to poster size, laminating, passport photos and professional wedding and portrait photography in Cooma.",
        "taxID": "42 167 603 383",
    }
    body = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      {label("27 Bombala Street, Cooma")}
      <h1>Framing, printing and photography on the Monaro for over 60&nbsp;years</h1>
      <p class="lede">Custom frames in a range of timber finishes, prints from small to poster size, laminating, passport photos, and professional wedding and portrait photography &mdash; all done in house.</p>
      <div class="hero-btns">
        <a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a>
        <a class="btn btn-line btn-lg" href="framing.html"><span>Framing &amp; printing</span>{ic("arrow")}</a>
      </div>
      <p class="hero-open">{ic("clock")}<span>Open Mon&ndash;Fri 9:00&ndash;5:30 &middot; Sat 9:00&ndash;12:00</span></p>
    </div>
    <div class="hero-art">
      {framed("images/framing-shop-counter.jpg", "In the shop at Schoo's Studio: frame corner samples on the wall and a framed autumn landscape print", "framed-hero", 300, 482)}
      <p class="wall-label"><span>Schoo&rsquo;s Studio</span> In the shop, Bombala Street, Cooma</p>
    </div>
  </div>
</section>
<section class="facts" aria-label="Why Schoo's">
  <ul class="wrap facts-row">
    <li><b>60+ years</b><span>in business on the Monaro</span></li>
    <li><b>In house</b><span>all framing and printing done here</span></li>
    <li><b>Small to poster</b><span>prints, frames and laminating</span></li>
    <li><b>Passport photos</b><span>taken in the studio</span></li>
  </ul>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      {label("What we do")}
      <h2>Everything for your pictures, under one roof</h2>
    </div>
    <ol class="ticket-list">
      <li><a href="framing.html">{ic("frame", "ic ic-lg")}<span class="t-num">01</span><h3>Picture framing</h3><p>Frames in a range of finishes, or a custom frame made to your size in your choice of timber finish.</p></a></li>
      <li><a href="framing.html#printing">{ic("print", "ic ic-lg")}<span class="t-num">02</span><h3>Printing &amp; laminating</h3><p>Prints from your phone, USB drive, SD card or Bluetooth, from 4&times;6&Prime; up to poster size. Laminating too.</p></a></li>
      <li><a href="photography.html">{ic("rings", "ic ic-lg")}<span class="t-num">03</span><h3>Weddings &amp; portraits</h3><p>Professional photography for your wedding day, family and children&rsquo;s portraits, in the studio or outdoors.</p></a></li>
      <li><a href="framing.html#passport">{ic("id", "ic ic-lg")}<span class="t-num">04</span><h3>Passport photos</h3><p>Professional passport photos taken in the studio on Bombala Street.</p></a></li>
      <li><a href="cameras.html">{ic("camera", "ic ic-lg")}<span class="t-num">05</span><h3>Cameras &amp; accessories</h3><p>Cameras, lenses, memory cards, batteries, tripods and bags, plus anything special ordered in.</p></a></li>
      <li><a href="cameras.html#binoculars">{ic("bino", "ic ic-lg")}<span class="t-num">06</span><h3>Binoculars &amp; telescopes</h3><p>For star gazing, bird watching and sport on the Monaro.</p></a></li>
    </ol>
  </div>
</section>
<section class="sec sec-red">
  <div class="wrap split">
    <div class="split-art">
      {framed("images/framing-at-the-bench.jpg", "Framing a photograph at the bench in the Schoo's Studio workshop", "framed-dark", 302, 209)}
    </div>
    <div>
      {label("Picture framing")}
      <h2>Your treasured memories, beautifully framed</h2>
      <p>Bring in a photo, a certificate, a print or a piece of art. Our frames come in a range of finishes to give it the perfect touch, and we can arrange a custom frame in a selection of sizes and timber finishes to suit.</p>
      <p>Everything is put together here in the studio, so you can be assured of the best quality.</p>
      <a class="btn btn-cream" href="framing.html"><span>See framing &amp; printing</span>{ic("arrow")}</a>
    </div>
  </div>
  <div class="moulding" role="img" aria-label="Timber frame moulding corner samples"></div>
</section>
<section class="sec sec-wall">
  <div class="wrap">
    <div class="sec-head">
      {label("From our studio")}
      <h2>Weddings and portraits</h2>
      <p>Your wedding day is one of the most precious moments you will experience. We know you need a photographer who is discreet, yet attentive to your needs on the day.</p>
    </div>
    <ul class="salon">
      <li class="s1"><div class="mini"><img src="images/gallery/wedding-12.jpg" alt="{WED['12']}"></div></li>
      <li class="s2"><div class="mini"><img src="images/gallery/portrait-1.jpg" alt="{POR['1']}"></div></li>
      <li class="s3"><div class="mini"><img src="images/gallery/wedding-0.jpg" alt="{WED['0']}"></div></li>
      <li class="s4"><div class="mini"><img src="images/gallery/portrait-30.jpg" alt="{POR['30']}"></div></li>
      <li class="s5"><div class="mini"><img src="images/gallery/wedding-23.jpg" alt="{WED['23']}"></div></li>
      <li class="s6"><div class="mini"><img src="images/gallery/wedding-25.jpg" alt="{WED['25']}"></div></li>
    </ul>
    <p class="center"><a class="btn btn-cream" href="photography.html"><span>See the gallery</span>{ic("arrow")}</a></p>
  </div>
</section>
<section class="sec">
  <div class="wrap visit">
    <div>
      {label("Visit the shop")}
      <h2>27 Bombala Street, Cooma</h2>
      <p>Drop in with your photos, artwork or memory card. We&rsquo;re happy to help you choose a frame or the right print size.</p>
      <ul class="lines">
        <li>{ic("phone")}<span><b>Phone</b><a href="{TEL}">{PHONE}</a></span></li>
        <li>{ic("mail")}<span><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
        <li>{ic("pin")}<span><b>Shop</b>{ADDR1}, {ADDR2}<br><a href="{MAPS}" rel="noopener">Get directions</a></span></li>
      </ul>
    </div>
    <div class="panel">
      <h3>{ic("clock")} Opening hours</h3>
      {hours_table()}
    </div>
  </div>
</section>
'''
    return head("index.html", title, desc, "index.html").replace("</head>", f'<script type="application/ld+json">{json.dumps(jl, ensure_ascii=False)}</script>\n</head>') + body + FOOT


def framing():
    title = "Picture Framing, Printing &amp; Passport Photos | Schoo's Studio Cooma"
    desc = "Custom picture frames in a range of timber finishes, photo prints from your phone, USB or SD card up to poster size, laminating and passport photos in Cooma."
    sizes = [("4 &times; 6&Prime;", "Glossy or matte"), ("5 &times; 7&Prime;", "Matte"), ("6 &times; 8&Prime;", "Glossy or matte"),
             ("8 &times; 12&Prime;", "Glossy"), ("12 &times; 18&Prime;", "Glossy")]
    rows = "".join(f'<tr><th scope="row">{s}</th><td>{f}</td></tr>' for s, f in sizes)
    body = page_hero("Framing &amp; printing", "Framing &amp; printing", "Frames, prints and laminating from small to poster size, with all work done in house at our Bombala Street studio.") + f'''
<section class="sec">
  <div class="wrap split">
    <div>
      {label("Picture framing")}
      <h2>Beautifully crafted frames</h2>
      <p>Why not present your treasured memories in beautifully crafted frames? Our frames come in a range of finishes to give the perfect touch.</p>
      <p>We can also arrange a custom frame in a selection of sizes and timber finishes to suit your needs &mdash; for photos, prints, certificates or artwork, from small to poster size.</p>
      <ul class="ticks">
        <li>Ready-made frames in a range of finishes</li>
        <li>Custom frames in your choice of size and timber finish</li>
        <li>Small pieces right up to poster size</li>
        <li>All framing done in house</li>
      </ul>
    </div>
    <div class="split-art">
      {framed("images/framing-at-the-bench.jpg", "Framing a photograph at the bench in the Schoo's Studio workshop", "", 302, 209)}
    </div>
  </div>
</section>
<section class="sec sec-tint">
  <div class="wrap">
    <figure class="strip">
      <img src="images/frames-and-mouldings.jpg" alt="Silver photo frames on a shelf beside a fan of timber frame moulding corners" width="750" height="188">
      <figcaption>Silver frames on the shelf, and a few of the timber moulding finishes to choose from.</figcaption>
    </figure>
  </div>
</section>
<section class="sec" id="printing">
  <div class="wrap split split-rev">
    <div>
      {label("Printing &amp; laminating")}
      <h2>Prints from the format of your choosing</h2>
      <p>We print in house, straight from your mobile phone, a USB hard drive, an SD memory card or directly over Bluetooth. Bring in your photos and we&rsquo;ll print them in the size and finish you want.</p>
      <p>We also print from small up to poster size, and laminate too.</p>
      <ul class="chips-row" aria-label="Ways to bring your photos">
        <li>Mobile phone</li><li>USB hard drive</li><li>SD memory card</li><li>Bluetooth</li>
      </ul>
    </div>
    <div class="panel">
      <h3>{ic("print")} Print sizes</h3>
      <table class="hours sizes"><caption class="vh">Print sizes and finishes</caption><tbody>{rows}</tbody></table>
      <p class="small">Poster sizes and laminating also available &mdash; ask in store.</p>
    </div>
  </div>
</section>
<section class="sec sec-red" id="passport">
  <div class="wrap passport">
    {ic("id", "ic ic-xl")}
    <div>
      {label("Passport photos")}
      <h2>Professional passport photos</h2>
      <p>Need a passport photo? We take professional passport photos in the studio, along with studio and outdoor portraits.</p>
    </div>
    <a class="btn btn-cream" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a>
  </div>
</section>
''' + cta()
    return head("framing.html", title, desc, "framing.html") + body + FOOT


def photography():
    title = "Wedding &amp; Portrait Photography in Cooma | Schoo's Studio"
    desc = "Wedding photography and studio and outdoor portraits by Schoo's Studio, Cooma. See a gallery of our weddings and family and children's portraits."
    body = page_hero("Photography", "Wedding &amp; portrait photography", "An experienced eye, creative flair and attention to detail, in the studio on Bombala Street or out on location around the Monaro.") + f'''
<section class="sec sec-wall" id="weddings">
  <div class="wrap">
    <div class="sec-head">
      {label("Weddings")}
      <h2>Your wedding day</h2>
      <p>Your wedding day is one of the most precious moments you will experience. At Schoo&rsquo;s we know that you need your photographer to be discreet, yet attentive to your needs on your special day. We will help you style your memories to your tastes, and advise you on the best way to achieve that perfect memory.</p>
    </div>
    {wall("wedding", WED, WED_ORDER)}
  </div>
</section>
<section class="sec" id="portraits">
  <div class="wrap">
    <div class="sec-head">
      {label("Portraits")}
      <h2>Family, children &amp; individual portraits</h2>
      <p>Everyone has unique qualities, and capturing them takes an experienced eye, creative flair and attention to detail. That&rsquo;s where we can help you most: let us create the perfect memory of your loved ones to share and remember for years to come.</p>
      <p>Studio portraits, outdoor portraits and passport photos are all available.</p>
    </div>
    {wall("portrait", POR, POR_ORDER).replace('class="wall"', 'class="wall wall-light"')}
  </div>
</section>
''' + cta("Book a sitting or talk about your wedding", "Call us or drop in to the studio at 27 Bombala Street to talk through what you have in mind.")
    return head("photography.html", title, desc, "photography.html") + body + FOOT


def cameras():
    title = "Cameras, Accessories &amp; Binoculars | Schoo's Studio Cooma"
    desc = "Cameras and lenses for professionals and beginners, memory cards, batteries, tripods and bags, plus binoculars and telescopes at Schoo's Studio, Cooma."
    acc = ["Printer &amp; camera docks", "Memory cards &amp; card readers", "Batteries &amp; chargers", "Lenses &amp; filters", "Bags &amp; cases", "Cables", "Neck straps", "Tripods", "Lens pens"]
    body = page_hero("Cameras", "Cameras &amp; equipment", "Whether you&rsquo;re a professional or just starting out, we can cater to your image capture needs.") + f'''
<section class="sec">
  <div class="wrap split">
    <div>
      {label("Cameras &amp; lenses")}
      <h2>For every level of photography</h2>
      <p>We have a range of cameras and lenses for all levels of photography, from brands including Canon and Nikon. If you&rsquo;re after something specific, we can order in specialty items for both film and digital.</p>
      <h3 class="h-small">Accessories</h3>
      <ul class="ticks ticks-2">{"".join(f"<li>{a}</li>" for a in acc)}</ul>
    </div>
    <div class="split-art">
      {framed("images/canon-camera.jpg", "Canon camera with a zoom lens", "", 302, 209)}
    </div>
  </div>
</section>
<section class="sec sec-tint" id="binoculars">
  <div class="wrap split split-rev">
    <div>
      {label("Binoculars &amp; telescopes")}
      <h2>Star gazing, bird watching, sport</h2>
      <p>Whether your passion is star gazing, bird watching or sporting events, or you need navigation tools, our range of telescopes and binoculars will keep you ahead of the game.</p>
    </div>
    <div class="split-art">
      {framed("images/binoculars.jpg", "A pair of binoculars", "", 302, 209)}
    </div>
  </div>
</section>
''' + cta("Looking for something in particular?", "Give us a call to check what&rsquo;s in stock, or ask us to order it in.")
    return head("cameras.html", title, desc, "cameras.html") + body + FOOT


def contact():
    title = "Contact &amp; Opening Hours | Schoo's Studio, 27 Bombala Street Cooma"
    desc = f"Call {PHONE} or email {EMAIL}. Visit Schoo's Studio at 27 Bombala Street, Cooma NSW 2630: Monday to Friday 9am to 5:30pm, Saturday 9am to 12pm."
    body = page_hero("Contact", "Visit or get in touch", "Drop in to the studio on Bombala Street, give us a call, or send a message below.") + f'''
<section class="sec">
  <div class="wrap contact-grid">
    <div>
      {label("Contact details")}
      <h2>Schoo&rsquo;s Studio</h2>
      <ul class="lines">
        <li>{ic("phone")}<span><b>Phone</b><a href="{TEL}">{PHONE}</a></span></li>
        <li>{ic("mail")}<span><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
        <li>{ic("pin")}<span><b>Shop</b>{ADDR1}<br>{ADDR2}<br><a href="{MAPS}" rel="noopener">Get directions</a></span></li>
        <li>{ic("print")}<span><b>Fax</b>02 6452 5492</span></li>
      </ul>
      <div class="panel">
        <h3>{ic("clock")} Opening hours</h3>
        {hours_table()}
      </div>
    </div>
    <div class="form-card">
      <h2>Send us a message</h2>
      <p>Tell us what you&rsquo;d like framed or printed, or the date of your wedding, and we&rsquo;ll get back to you.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="f-topic">What&rsquo;s it about?</label><select id="f-topic" name="topic"><option>Picture framing</option><option>Printing or laminating</option><option>Wedding photography</option><option>Portraits</option><option>Passport photos</option><option>Cameras or binoculars</option><option>Something else</option></select></div>
        <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="5" required></textarea></div>
        <button class="btn btn-red btn-lg" type="submit">Send message</button>
      </form>
    </div>
  </div>
</section>
'''
    return head("contact.html", title, desc, "contact.html") + body + FOOT


def thanks():
    body = page_hero("Thanks", "Thanks, we&rsquo;ve got your message", f"We&rsquo;ll be in touch soon. If it&rsquo;s urgent, call us on <a href=\"{TEL}\">{PHONE}</a>.") + '<section class="sec"><div class="wrap"><a class="btn btn-red" href="index.html"><span>Back to the home page</span></a></div></section>\n'
    return head("thanks.html", "Message sent | Schoo's Studio Cooma", "Thanks for contacting Schoo's Studio in Cooma. We'll get back to you soon.", "") + body + FOOT


def notfound():
    body = page_hero("Page not found", "Sorry, that page isn&rsquo;t here", "It may have moved when our website was updated. Try one of these instead.") + f'''<section class="sec"><div class="wrap"><ul class="ticks">{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div></section>
'''
    return head("404.html", "Page not found | Schoo's Studio Cooma", "The page you were looking for couldn't be found on the Schoo's Studio website.", "") + body + FOOT


PAGES = {"index.html": index, "framing.html": framing, "photography.html": photography,
         "cameras.html": cameras, "contact.html": contact, "thanks.html": thanks, "404.html": notfound}

import re as _re
from PIL import Image as _Image

def _imgfix(html):
    first = [True]
    def fix(m):
        tag = m.group(0)
        tag = _re.sub(r'src="(images/[^"]+)\.jpg"', r'src="\1.webp"', tag)
        src = _re.search(r'src="([^"]+)"', tag).group(1)
        if "width=" not in tag:
            w, h = _Image.open(SITE / src).size
            tag = tag.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
        if first[0]:
            first[0] = False
            tag = tag.replace("<img ", '<img fetchpriority="high" decoding="async" ', 1)
        else:
            tag = tag.replace("<img ", '<img loading="lazy" decoding="async" ', 1)
        return tag
    return _re.sub(r"<img [^>]+>", fix, html)

if __name__ == "__main__":
    for name, fn in PAGES.items():
        (SITE / name).write_text(_imgfix(fn()), encoding="utf-8")
    sm = "".join(f"  <url><loc>{DOMAIN}/{'' if p == 'index.html' else p}</loc></url>\n" for p in ["index.html", "framing.html", "photography.html", "cameras.html", "contact.html"])
    (SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    print("ok")

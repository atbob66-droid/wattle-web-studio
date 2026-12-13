#!/usr/bin/env python3
"""Builds leads/trophy-choice-oconnor/site/*.html from one place (shared header/footer)."""
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.trophychoice.com.au/"
PHONE, PHONE_T = "(08) 9331 5455", "tel:+61893315455"
MOB, MOB_T = "0413 817 660", "tel:+61413817660"
EMAIL = "sales@trophychoice.com.au"
ADDR = "Unit 6, 6 Roper Street, O'Connor WA 6163"
MAPS = "https://www.google.com/maps/search/?api=1&query=Trophy+Choice+6+Roper+Street+O%27Connor+WA+6163"
FB, IG = "https://www.facebook.com/TrophyChoice/", "https://www.instagram.com/trophychoice/"

def ic(name):
    p = {
        "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
        "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
        "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M8 7h7"/>',
        "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
        "mobile": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
        "quote": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8M8 13h5"/>',
        "fb": '<path d="M15 3h-2.5A3.5 3.5 0 0 0 9 6.5V9H7v3.5h2V21h3.5v-8.5H15l.5-3.5h-3V7a1 1 0 0 1 1-1H15z"/>',
        "ig": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6"/>',
        "trophy": '<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8M9 17h6v4H9z"/>',
        "ext": '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    }[name]
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'

NAV = [("index.html", "Home"), ("trophies.html", "Trophies &amp; awards"), ("engraving.html", "Engraving"),
       ("merchandise.html", "Merchandise"), ("name-plaques.html", "Name plaques"), ("gallery.html", "Gallery"),
       ("about.html", "About"), ("contact.html", "Contact")]

def head(page, title, desc, og_img="images/og-image.jpg", extra=""):
    url = DOMAIN + ("" if page == "index.html" else page)
    return f"""<!doctype html>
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
<meta name="theme-color" content="#10243f">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@700&amp;family=Instrument+Sans:wght@400;600&amp;display=swap">
<link rel="stylesheet" href="styles.css">{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">
  <div class="tb-l"><span>{ic('pin')}O'Connor WA</span><span class="tb-hours tb-hide">{ic('clock')}Mon–Fri 9am–4:30pm</span></div>
  <div><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div></div>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><img src="images/logo.svg" width="160" height="85" alt="Trophy Choice, home"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{''.join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{t}</a></li>' for h, t in NAV)}</ul></nav>
    <a class="btn btn-navy head-cta" href="{PHONE_T}">{ic('phone')}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
"""

FOOT = f"""</main>
<footer class="site-foot">
  <div class="ribbon thin" aria-hidden="true"></div>
  <div class="wrap foot-in">
    <div>
      <img class="foot-logo" src="images/logo-white.svg" width="200" height="106" alt="Trophy Choice">
      <p>Trophies, medals, corporate awards, engraving and promotional merchandise for clubs, schools and businesses.</p>
      <div class="socials"><a href="{FB}" aria-label="Trophy Choice on Facebook">{ic('fb')}</a><a href="{IG}" aria-label="Trophy Choice on Instagram">{ic('ig')}</a></div>
    </div>
    <div>
      <h2>Showroom</h2>
      <p>{ADDR.replace("O'Connor", "<br>O'Connor")}<br><a href="{MAPS}">Get directions</a></p>
      <p>Monday–Friday<br>9am–4:30pm</p>
    </div>
    <div>
      <h2>Contact</h2>
      <ul>
        <li>Phone <a href="{PHONE_T}">{PHONE}</a></li>
        <li>Mobile <a href="{MOB_T}">{MOB}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="contact.html#enquiry">Request a quote or order</a></li>
      </ul>
    </div>
    <div>
      <h2>Browse</h2>
      <ul>
        <li><a href="trophies.html">Trophies &amp; awards</a></li>
        <li><a href="trophies.html#catalogues">2026/27 catalogues</a></li>
        <li><a href="engraving.html">Engraving</a></li>
        <li><a href="merchandise.html">Promotional merchandise</a></li>
        <li><a href="name-plaques.html">Personalised name plaques</a></li>
        <li><a href="gallery.html">Gallery</a></li>
        <li><a href="about.html">About us</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-base"><span>© 2026 Trophy Choice · ABN 92 083 837 204</span><span>{ADDR}</span></div>
</footer>
<div class="callbar"><a class="btn btn-gold" href="{PHONE_T}">{ic('phone')}Call</a><a class="btn btn-line" style="color:#fff" href="contact.html#enquiry">{ic('quote')}Get a quote</a></div>
<script src="script.js" defer></script>
</body>
</html>
"""

def write(name, html):
    (SITE / name).write_text(html, encoding="utf-8")

def page_head(crumb, h1, intro, plate=None):
    pl = f'<p class="plate">{plate}</p>' if plate else ""
    return f"""<section class="page-head on-dark"><div class="wrap">
  <p class="crumbs"><a href="index.html">Home</a> / {crumb}</p>
  {pl}<h1>{h1}</h1>
  <p>{intro}</p>
</div></section>
<div class="ribbon" aria-hidden="true"></div>
"""

def quote(text, who, where="", cls="quote small"):
    w = f"<small>{where}</small>" if where else ""
    return f'<blockquote class="{cls}"><p>“{text}”</p><footer>{who}{w}</footer></blockquote>'

def doc(href, label, note="PDF"):
    return f'<a class="doc" href="{href}">{ic("doc")}{label} <small>{note}</small></a>'

CTA = f"""<section class="sec tight cta-band on-dark"><div class="wrap">
  <h2>Can't see what you need?</h2>
  <p>The website shows only part of our range. Tell us what you're after and when you need it, and we'll come back with options and a price.</p>
  <div class="cta-row"><a class="btn btn-gold btn-lg" href="contact.html#enquiry">{ic('quote')}Request a quote</a><a class="btn btn-line btn-lg" href="{PHONE_T}">{ic('phone')}{PHONE}</a></div>
</div></section>
"""

# ------------------------------------------------------------------ HOME
CATS = [
    ("trophies.html#trophies", "cricket-bat-milestone-awards", "Trophies", "Resin, marble and wood trophies for most sports, engraved to suit.", "Milestone awards for CBC Cricket Club: mini cricket bats on trophy bases"),
    ("trophies.html#medals", "game-milestone-medals", "Medals", "3D and insert medals in gold, silver and bronze, with sewn ribbons.", "50, 100, 150 and 200 game medals with navy ribbons"),
    ("trophies.html#corporate", "glass-awards-ccf-earth-awards", "Corporate awards", "Glass and acrylic awards, laser engraved, sandblasted or sublimated.", "Glass awards with sublimated logos for the Civil Construction Federation Awards Night"),
    ("trophies.html#shields", "sbl-all-star-plaque-keyring", "Shields &amp; plaques", "Jarrah shields, perpetual trophies and commemorative plaques.", "Commemorative plaque and keyring for 25 years of the State Basketball League"),
    ("trophies.html#ribbons", "speech-drama-rosettes", "Ribbons &amp; rosettes", "Place, participation and personalised ribbons, rosettes and stickers.", "Decorative rosettes for a speech and drama festival"),
    ("trophies.html#honour-boards", "acrylic-honour-board", "Honour boards", "Jarrah veneer or acrylic boards, and updates to your existing board.", "Acrylic Best on Ground honour board"),
    ("merchandise.html", "leavers-jacket-back", "Clothing &amp; merchandise", "Polos, jackets, caps, bottles and more with your logo.", "Sublimated leavers jacket for John Paul College, Kalgoorlie"),
    ("name-plaques.html", "name-plaques-acrylic-wood", "Name plaques", "Wall names, name discs, letters and table place names.", "Personalised name plaques in wood and black acrylic"),
]
SHELF = [
    ("https://online.flippingbook.com/view/825158117/", "cat-main-2026", "Main catalogue"),
    ("https://online.flippingbook.com/view/824786959/", "cat-afl-2026", "Aussie Rules"),
    ("https://online.flippingbook.com/view/824200780/", "cat-dance-2026", "Dance"),
    ("https://online.flippingbook.com/view/825069883/", "cat-football-2026", "Football (soccer)"),
    ("https://online.flippingbook.com/view/824810552/", "cat-netball-2026", "Netball"),
    ("https://online.flippingbook.com/view/824295983/", "cat-rugby-2026", "Rugby"),
    ("https://online.flippingbook.com/view/824514330/", "cat-corporate-awards-2026", "Corporate awards"),
]

ld = {
    "@context": "https://schema.org", "@type": "Store", "name": "Trophy Choice",
    "description": "Trophies, medals, corporate awards, engraving and promotional merchandise for clubs, schools, associations and businesses.",
    "url": DOMAIN, "telephone": "+61 8 9331 5455", "email": EMAIL,
    "image": DOMAIN + "images/og-image.jpg", "logo": DOMAIN + "apple-touch-icon.png",
    "foundingDate": "1995-08",
    "address": {"@type": "PostalAddress", "streetAddress": "Unit 6, 6 Roper Street", "addressLocality": "O'Connor", "addressRegion": "WA", "postalCode": "6163", "addressCountry": "AU"},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "16:30"}],
    "sameAs": [FB, IG],
}

home = head("index.html", "Trophy Choice | Trophies, Medals &amp; Awards, O'Connor, Perth",
            "Trophies, medals, corporate awards, engraving and promotional merchandise for over 800 clubs, schools and businesses. Showroom in O'Connor WA. Call (08) 9331 5455.",
            extra=f'\n<script type="application/ld+json">{json.dumps(ld)}</script>')
home += f"""<section class="hero on-dark">
  <div class="wrap hero-in">
    <div class="hero-txt">
      <p class="plate">Trophies · Medals · Awards<span class="long">&nbsp;· Since 1995</span></p>
      <h1>Trophies, medals &amp; awards, <em>on time and exactly right</em></h1>
      <p class="lead">A comprehensive range of trophies, corporate awards and promotional merchandise at competitive prices, from Western Australia's largest trophy and awards supplier.</p>
      <div class="cta-row">
        <a class="btn btn-gold btn-lg" href="contact.html#enquiry">{ic('quote')}Request a quote</a>
        <a class="btn btn-line btn-lg" href="{PHONE_T}">{ic('phone')}Call {PHONE}</a>
      </div>
      <ul class="hero-facts">
        <li>{ic('pin')}Showroom: 6 Roper St, O'Connor</li>
        <li>{ic('clock')}Mon–Fri 9am–4:30pm</li>
      </ul>
    </div>
    <figure class="podium">
      <div class="step second"><div class="pic"><img src="images/silver-cup-golf-challenge.jpg" alt="Silver cup on a timber base for a golf challenge between W.A. Salt Refinery and Japan Salt Company, with Japanese text" width="553" height="768"></div><div class="block"><b>2</b><small>Cups</small></div></div>
      <div class="step first"><div class="pic"><img src="images/glass-awards-ccf-earth-awards.jpg" alt="Three glass awards with sublimated logos for the Civil Construction Federation Earth Awards" width="1289" height="1289"></div><div class="block"><b>1</b><small>Corporate awards</small></div></div>
      <div class="step third"><div class="pic"><img src="images/game-milestone-medals.jpg" alt="50, 100 and 150 game medals with navy ribbons" width="675" height="768"></div><div class="block"><b>3</b><small>Medals</small></div></div>
      <figcaption>Real work from our gallery: a golf challenge cup, Civil Construction Federation awards and game milestone medals.</figcaption>
    </figure>
  </div>
</section>
<div class="ribbon" aria-hidden="true"></div>

<section class="sec">
  <div class="wrap intro">
    <div>
      <p class="plate">Friendly service</p>
      <h2>From the largest order to the smallest</h2>
      <p class="big">We guarantee to provide a <strong>friendly service</strong>, and our hard-working staff will make sure your order is <strong>on time</strong> and <strong>exactly to your requirements</strong>.</p>
      <p>The website shows only part of our extensive range. If you can't find a product that suits, please get in touch by phone or email, or call into the showroom in O'Connor.</p>
      <a class="link-arrow" href="about.html">Our story since 1995 {ic('arrow')}</a>
    </div>
    <ul class="stat-list">
      <li><b>1995</b><span>started as K&amp;S Trophy Supplies</span></li>
      <li><b>800+</b><span>clubs, schools, associations and businesses</span></li>
      <li><b>2,500+</b><span>orders completed every year</span></li>
      <li><b>40+</b><span>medal ribbon colour combinations</span></li>
    </ul>
  </div>
</section>

<section class="sec paper">
  <div class="wrap">
    <div class="sec-head"><p class="plate">What we make</p><h2>Everything for the presentation night</h2><p>Trophies and medals for every sport, awards for the boardroom, and the shirts, caps and bottles to go with them.</p></div>
    <div class="cats">
      {''.join(f'<a class="cat" href="{h}"><img src="images/{img}.jpg" alt="{alt}"><div class="c-body"><h3>{t}</h3><p>{d}</p></div></a>' for h, img, t, d, alt in CATS)}
    </div>
  </div>
</section>

<section class="sec navy on-dark" id="catalogues">
  <div class="wrap">
    <div class="sec-head"><p class="plate">New for 2026/27</p><h2>The 2026–2027 catalogues are online</h2><p>A new Main Catalogue, plus catalogues for Aussie Rules, Dance, Football (soccer), Netball and Rugby, and our latest Corporate catalogue. Tap a cover to flick through it.</p></div>
    <div class="shelf">
      {''.join(f'<a class="book" href="{h}"><img src="images/{img}.jpg" alt="{t} catalogue cover" width="480" height="679"><span>{t}</span></a>' for h, img, t in SHELF)}
    </div>
    <p class="shelf-note">Price lists for each catalogue, plus cups, medals, shields and ribbons, are on the <a href="trophies.html">trophies &amp; awards page</a>. Helpful hint: print the matching price list to have beside you while you browse.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap split">
    <div class="split-pic pic-pair">
      <img src="images/embroidered-school-polo.jpg" alt="Blue, red and white polo shirt embroidered for Cottesloe Primary School">
      <img src="images/metal-water-bottles.jpg" alt="Metal house water bottles in silver, orange and green for Santa Maria College">
    </div>
    <div>
      <p class="plate">Promotional merchandise</p>
      <h2>Your logo on shirts, caps, bottles and bags</h2>
      <p>Clothing for every occasion, from polos and tees through to jackets, outerwear and safety wear, plus caps, beanies, drink bottles, stubby holders, bags and pens. We personalise all of it with your club, school or business logo, using embroidery, screen printing, pad printing and sublimation.</p>
      <a class="btn btn-line" href="merchandise.html">See merchandise {ic('arrow')}</a>
    </div>
  </div>
</section>

<section class="sec stone">
  <div class="wrap">
    <div class="sec-head"><p class="plate silver">From the gallery</p><h2>Made to order for our clients</h2></div>
    <div class="mosaic">
      <figure class="tall"><img src="images/acrylic-honour-board.jpg" alt="Acrylic Best on Ground honour board"><figcaption>Acrylic honour board for Pogo Physio</figcaption></figure>
      <figure class="wide"><img src="images/movember-star-trophies.jpg" alt="Three star-shaped Movember trophies with moustaches"><figcaption>Movember trophies for Christmas Island, 2013</figcaption></figure>
      <figure><img src="images/sublimated-riding-plaques.jpg" alt="Three sublimated championship plaques for an offroad riding club"><figcaption>Sublimated plaques, Offroad Riding Club of WA</figcaption></figure>
      <figure class="tall"><img src="images/anzac-stainless-plaque.jpg" alt="Laser engraved stainless steel plaque on a limestone Anzac memorial"><figcaption>Anzac Day memorial plaques, Bicton Primary School</figcaption></figure>
      <figure class="wide"><img src="images/truck-long-service-awards.jpg" alt="Model trucks mounted on jarrah bases as long service awards"><figcaption>Long service awards on jarrah bases, W.A. Limestone</figcaption></figure>
      <figure class="wide"><img src="images/name-letters.jpg" alt="Wooden and acrylic name letters"><figcaption>Name letters in wood or acrylic</figcaption></figure>
      <figure><img src="images/pink-stumps-trophy.jpg" alt="Pink cricket stumps trophy"><figcaption>Trophy recognising McGrath Foundation fundraising</figcaption></figure>
    </div>
    <p style="margin-top:24px"><a class="link-arrow" href="gallery.html">See the full gallery {ic('arrow')}</a></p>
  </div>
</section>

<section class="sec">
  <div class="wrap" style="max-width:900px">
    {quote("We have worked with Trophy Choice over many years for all our school sport trophies, ribbons, drink bottles, staff clothing, tour clothing and any other merchandise. We have been extremely happy with the prompt service, quality of products and attention to detail. Nothing is ever too difficult!", "Santa Maria College", "", "quote")}
  </div>
</section>

<section class="sec navy on-dark tight">
  <div class="wrap visit">
    <div>
      <p class="plate">Visit the showroom</p>
      <h2>Come and see the range in O'Connor</h2>
      <p>We're at Unit 6, 6 Roper Street, O'Connor. Call in to see samples, talk through an order, or collect your trophies.</p>
      <div class="cta-row"><a class="btn btn-gold" href="{MAPS}">{ic('pin')}Get directions</a><a class="btn btn-line" href="contact.html">Contact us</a></div>
    </div>
    <div>
      <h3>Opening hours</h3>
      <table class="hours"><tbody><tr><th scope="row">Monday – Friday</th><td>9am – 4:30pm</td></tr><tr><th scope="row">Saturday &amp; Sunday</th><td>Closed</td></tr></tbody></table>
    </div>
    <div>
      <h3>Get in touch</h3>
      <div class="item">{ic('phone')}<p>Phone <a href="{PHONE_T}">{PHONE}</a><br>Mobile <a href="{MOB_T}">{MOB}</a></p></div>
      <div class="item">{ic('mail')}<p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    </div>
  </div>
</section>
"""
write("index.html", home + FOOT)

# ------------------------------------------------------------------ TROPHIES
C = "catalogues/"
PRODS = [
 ("trophies", "Trophies", "Trophies for every sport", [
   "We supply an extensive range of resin trophies covering most sports, impressive marble trophies, and a comprehensive range of wood trophies in various colours.",
   "All trophies can be engraved, and figurines are interchangeable to suit your requirements. Various <a href=\"images/ball-stands-cases.jpg\">stands and acrylic cases</a> are also available to house that specially autographed ball.",
   "The Main Catalogue features trophies for Academic Achievement, Athletics, Baseball, Basketball, Cricket, Darts, Fishing, Golf, Gymnastics, Hockey, Lawn Bowls, Motorsport, Shooting, Snooker, Softball, Surf Lifesaving, Tennis, Touch and much more. The other catalogues are sport-specific for Aussie Rules, Dance, Football, Netball and Rugby."],
  "covers", [("cricket-bat-milestone-awards", "Milestone awards for CBC Cricket Club"), ("ball-stands-cases", "Stands and acrylic cases for signed balls")],
  ("I just wanted to reiterate how grateful I am for all of the work on this order, you and your team managed through last minute changes, shifting deadlines and even saved us when there were trophies we forgot we even needed!", "Applecross Junior Cricket Club")),
 ("medals", "Medals", "Medals in gold, silver and bronze", [
   "We offer an extensive range of medals in gold, silver and bronze: quality 3D medals available in most sports, plus insert medals where the insert is added to suit your requirements.",
   "We can fully personalise insert medals with 25mm and 50mm inserts carrying your club logo. Our medal ribbons are sewn and come in over 40 colour combinations, and presentation boxes and medal stands are available as an alternative to ribbons.",
   "We also offer a full range of prestige medals, along with customised medals."],
  [doc(C + "cat_medals.pdf", "Medals catalogue 2026/27", "PDF, 5.7 MB"), doc(C + "cat_medalsP.pdf", "Medals price list"), doc(C + "cat_personalmedals.pdf", "Customised medals", "PDF, 4.3 MB"), doc(C + "cat_engravingP.pdf", "Engraving price list")],
  [("personalised-medals", "Personalised medal options"), ("game-milestone-medals", "Game milestone medals")],
  ("In dealing with Kim and his team I have found the service that they provide to be one of the major reasons why I continue to ensure that our club maintains their affiliation with Trophy Choice despite the travelling distance.", "Secret Harbour Junior Football Club")),
 ("corporate", "Corporate awards &amp; giftware", "Corporate awards &amp; giftware", [
   "To reward an outstanding corporate achievement we supply a variety of attractive, modern trophies and giftware.",
   "Our quality acrylic and glass trophies can be laser engraved, sandblasted or sublimated to include your company logo, adding your personal touch to these prestigious awards.",
   "We also provide an extensive range of corporate giftware, including pens, key rings, clocks, desktop accessories and much more."],
  ['<a class="doc" href="https://online.flippingbook.com/view/824514330/">' + ic("book") + 'Awards for Distinction 2026/27 <small>online catalogue</small></a>', doc(C + "cat_corporate_awardsP.pdf", "Corporate price list"), '<a class="doc" href="https://www.premiercollection.com.au">' + ic("ext") + 'The Premier Collection <small>corporate gifts, external site</small></a>'],
  [("glass-awards-ccf-earth-awards", "Glass awards with sublimated logos, Civil Construction Federation Awards Night"), ("sandblasted-glass-trophy", "Sandblasted glass trophy for Bank of China, including text in Chinese")],
  ("The team at Trophy Choice are great to work with. They are extremely helpful and always provide outstanding service.", "Basketball W.A.")),
 ("shields", "Shields, plaques &amp; perpetuals", "Shields, plaques &amp; perpetual trophies", [
   "Our shields are made in various sizes to suit. The most popular smaller shields are solid jarrah, with larger perpetual shields in jarrah veneer.",
   "We supply plaques in various sizes in jarrah or wood-foil finish, and all plaques can be engraved or sublimated to your requirements. Long-lasting <a href=\"images/anzac-stainless-plaque.jpg\">commemorative plaques</a> can be made in stainless steel or outdoor plastic.",
   "We also supply perpetual trophies for all sports, from small through to large, and can produce specially designed perpetual trophies."],
  [doc(C + "cat_shields.pdf", "Shields, plaques &amp; perpetuals 2026/27", "PDF, 1.4 MB"), doc(C + "cat_shieldsP.pdf", "Price list"), doc(C + "cat_sampleshields.pdf", "Sample perpetual shields"), doc(C + "cat_sampletrophies.pdf", "Sample perpetual trophies"), doc(C + "cat_sampleplaques.pdf", "Sample plaques"), doc(C + "cat_engravingP.pdf", "Engraving price list")],
  [("movember-perpetual", "Perpetual trophy celebrating Movember on Christmas Island"), ("sbl-all-star-plaque-keyring", "Plaque and keyring for 25 years of the State Basketball League")],
  ("As always, the trophies look great Kim! Thanks for an amazing job.", "Department of Justice")),
 ("cups", "Cups", "Cups, mugs &amp; goblets", [
   "Gold and silver cups in a range of sizes and finishes, from small plastic cups through to large metal cups. Many of our cups can also be used as perpetual trophies.",
   "We also supply a range of pewter mugs and goblets, which our hand engraver can engrave to your requirements."],
  [doc(C + "cat_cups.pdf", "Cups catalogue 2026/27", "PDF, 5.5 MB"), doc(C + "cat_cupsP.pdf", "Cups price list"), doc(C + "cat_engravingP.pdf", "Engraving price list")],
  [("silver-cup-golf-challenge", "Silver cup for a golf challenge between W.A. Salt Refinery and Japan Salt Company, with sublimated Japanese text")],
  ("Have collected the trophies. Bloody Awesome! They look great. Very big, professional and really make a statement for our premier event at the golf club.", "Christmas Island Golf Club")),
 ("honour-boards", "Honour boards", "Honour boards", [
   "Our honour boards are made in jarrah veneer or acrylic to your specific requirements.",
   "Lettering is either vinyl computer lettering, or computerised engraving on gravoply, flexibrass or anodised aluminium plates.",
   "We also update honour boards to match your existing entries. All honour boards are individually priced, so please <a href=\"contact.html#enquiry\">request a quote</a>."],
  [doc(C + "cat_honourboards.pdf", "Sample honour boards")],
  [("acrylic-honour-board", "Acrylic honour board for Pogo Physio")],
  ("Thank you so much for the great job you guys did on replicating our Honour Board. We already have it proudly displayed in the front office and have received multiple compliments.", "Winterfold Primary School")),
 ("badges", "Badges", "Name badges &amp; lapel badges", [
   "We supply a number of attractive, durable name badges in various shapes and sizes, with magnetic backing, brooch clip or pocket clip fittings.",
   "The text is personalised to your requirements and a logo can be included. We also supply a range of life members badges and lapel badges."],
  [doc(C + "nocat_badgesP.pdf", "Badges price list"), doc(C + "cat_lapel.pdf", "Lapel badges")],
  [("name-badges", "Personalised name badges for a club")],
  ("Trophy Choice provide great service, advice and products of high quality. Their database makes re-ordering from year to year very easy. It's good to know I don't need to worry about orders arriving on time and without errors.", "Mt Pleasant Primary School")),
 ("ribbons", "Ribbons &amp; stickers", "Ribbons, rosettes &amp; stickers", [
   "A comprehensive range of ribbons for carnivals and events, plus an extensive range of place stickers and participation stickers."],
  [doc(C + "cat_ribbonsstickers.pdf", "Ribbons &amp; stickers 2026/27", "PDF, 8.1 MB"), doc(C + "cat_ribbonsstickersP.pdf", "Price list")],
  [("speech-drama-rosettes", "Decorative rosettes for the Speech &amp; Drama Festival at Dumbleyung Primary School"), ("screenprinted-pennant", "Pennant screen printed for Fremantle District Dart Association")],
  ("We have used Trophy Choice for a number of years now and can't say enough about quality of service, choice and help we get from Kim and his staff.", "Melville Athletics Club")),
]
RIBBON_LIST = '<ul class="ticks"><li>Plastic place ribbons</li><li>Satin place ribbons</li><li>Participation ribbons</li><li>Personalised ribbons</li><li>Pennants &amp; rosettes</li></ul>'

t = head("trophies.html", "Trophies, Medals, Shields &amp; Awards | Trophy Choice, O'Connor WA",
         "Trophies, medals, cups, shields, perpetuals, honour boards, badges, ribbons and corporate awards. 2026/27 catalogues and price lists. Trophy Choice, O'Connor WA.")
t += page_head("Trophies &amp; awards", "Trophies &amp; awards", "Trophies, medals, cups, shields, honour boards, badges, ribbons and corporate awards, all engraved to suit. Browse the 2026/27 catalogues and price lists below, then send us a quote request or order.", "2026/27 range")
t += '<nav class="subnav" aria-label="On this page"><div class="wrap"><ul>' + ''.join(f'<li><a href="#{k}">{n}</a></li>' for k, n, *_ in PRODS) + '</ul></div></nav>\n'
for i, (key, short, h2, paras, docs, pics, q) in enumerate(PRODS):
    if docs == "covers":
        rows = [("https://online.flippingbook.com/view/825158117/", "cat-main-2026", "Main 2026/27", C + "cat_mainP.pdf"),
                ("https://online.flippingbook.com/view/824786959/", "cat-afl-2026", "Aussie Rules", C + "cat_aflP.pdf"),
                ("https://online.flippingbook.com/view/824200780/", "cat-dance-2026", "Dance", C + "cat_danceP.pdf"),
                ("https://online.flippingbook.com/view/825069883/", "cat-football-2026", "Football", C + "cat_footballP.pdf"),
                ("https://online.flippingbook.com/view/824810552/", "cat-netball-2026", "Netball", C + "cat_netballP.pdf"),
                ("https://online.flippingbook.com/view/824295983/", "cat-rugby-2026", "Rugby", C + "cat_rugbyP.pdf")]
        dhtml = '<h3 id="catalogues">Catalogues &amp; price lists</h3><div class="mini-covers">' + ''.join(f'<a href="{h}"><img src="images/{im}.jpg" alt="{n} catalogue cover" width="480" height="679">{n}</a>' for h, im, n, _ in rows) + '</div><div class="docs">' + ''.join(doc(p, f"{n} price list") for _, _, n, p in rows) + doc(C + "cat_engravingP.pdf", "Engraving price list") + '</div><p class="hint">Helpful hint: print the matching price list to have beside you while you view the catalogue.</p>'
    else:
        dhtml = '<div class="docs">' + ''.join(docs) + '</div>'
    extra = RIBBON_LIST if key == "ribbons" else ""
    pcls = "prod-pics two" if len(pics) == 2 else "prod-pics"
    pich = f'<div class="{pcls}">' + ''.join(f'<figure><img src="images/{p}.jpg" alt="{a}"><figcaption>{a}</figcaption></figure>' for p, a in pics) + '</div>'
    t += f"""<section class="prod" id="{key}"><div class="wrap prod-in">
  <div>
    <p class="plate">{short}</p>
    <h2>{h2}</h2>
    {''.join(f'<p>{p}</p>' for p in paras)}
    {extra}
    {dhtml}
    <p><a class="btn btn-navy" href="contact.html#enquiry">{ic('quote')}Request a quote</a></p>
  </div>
  <div>{pich}<div style="margin-top:18px">{quote(q[0], q[1])}</div></div>
</div></section>
"""
write("trophies.html", t + CTA + FOOT)

# ------------------------------------------------------------------ ENGRAVING
METHODS = [
 ("Computerised engraving", ["We finish all our trophies and awards with computerised engraving on a variety of materials, including flexibrass, anodised aluminium and gravoply, in a choice of colours.", "We can also engrave your school, club or business logo onto these materials, and make signage including engraving for the plumbing and electrical trades, door signage and desk plates."], "laser-engraved-switch-panels", "Boat switch panels laser engraved for STS Marine"),
 ("Hand engraving", ["Our hand engraver provides quality engraving on pewter mugs, cups and perpetual trophies to suit your requirements.", "Glassware can also be hand engraved, along with giftware items for that special occasion."], "engraved-cake-knife", "Engraved cake knife"),
 ("Laser engraving &amp; sandblasting", ["Laser engraving or sandblasting gives that special finish on glass and acrylic trophies, as shown in our corporate awards.", "Our stainless steel commemorative plaques are laser engraved for a long-lasting, attractive reminder of an important opening or event."], "anzac-stainless-plaque", "Laser engraved stainless steel plaques for the Anzac Day memorial at Bicton Primary School"),
 ("Sublimation", ["We make attractive plaques with full-colour logos using sublimation.", "We also print coffee mugs, full-colour badges and signage this way, and many of our glass and acrylic trophies can be decorated in full colour through sublimation."], "sublimated-glass-birthday", "Glass trophy sublimated to celebrate a 60th birthday"),
 ("Embroidery, screen printing &amp; pad printing", ["We also offer a full embroidery, screen printing and pad printing service for clothing, headwear, bags and promotional products."], "embroidered-club-jacket", "Track suit jacket supplied and embroidered for Northam Swimming Club"),
]
e = head("engraving.html", "Engraving, Laser Engraving &amp; Sublimation | Trophy Choice, O'Connor WA",
         "Computerised, hand and laser engraving, sandblasting, sublimation, embroidery and screen printing for trophies, plaques, glassware, signage and clothing. Trophy Choice, O'Connor WA.")
e += page_head("Engraving", "Engraving &amp; decoration", "Here's how we personalise trophies, awards, glassware, signage and clothing, from engraved plates to full-colour sublimation.", "Finishing touches")
e += '<section class="sec paper"><div class="wrap">'
for n, (h, ps, img, alt) in enumerate(METHODS, 1):
    e += f"""<article class="method">
  <div><div class="num">0{n}</div></div>
  <div class="split" style="align-items:start">
    <div><h2>{h}</h2>{''.join(f'<p>{p}</p>' for p in ps)}</div>
    <figure class="prod-pics" style="margin:0"><img src="images/{img}.jpg" alt="{alt}"><figcaption>{alt}</figcaption></figure>
  </div>
</article>
"""
e += f"""</div></section>
<section class="sec tight"><div class="wrap split">
  <div>{quote("Just wanted to extend my thank you for the excellent medals. Our little soccer players were so thrilled with them! You provide a fantastic service.", "Private customer")}</div>
  <div><h2>Engraving prices</h2><p>Engraving prices are listed with each catalogue. Download the engraving price list, or ask us for a quote on anything custom.</p><div class="docs">{doc(C + 'cat_engravingP.pdf', 'Engraving price list')}</div></div>
</div></section>
"""
write("engraving.html", e + CTA + FOOT)

# ------------------------------------------------------------------ MERCHANDISE
MER = [
 ("clothing", "Clothing", ["Clothing for all occasions, from casual polo shirts and tee shirts through to formal business shirts. We also provide a wide range of jackets, outerwear and safety wear.", "We can personalise all our clothing with your club, school or corporate logo. Please request a quote for pricing."],
  [("https://www.bizcollection.com.au/", "Biz Collection"), ("https://www.jbswear.com.au/", "JB's Wear")], [("embroidered-school-polo", "Polo shirt supplied and embroidered for Cottesloe Primary School"), ("leavers-jacket-front", "Sublimated leavers jacket for John Paul College, Kalgoorlie")],
  ("The attention to detail, quality of product and delivery service is excellent. I would recommend them to everyone.", "East Fremantle Junior Cricket Club")),
 ("hats", "Hats &amp; headwear", ["Caps, beanies and all types of hats in a wide range of colours and styles. Our headwear can be fully decorated to suit your requirements. Please request a quote for pricing."],
  [("http://www.headwear.com.au/", "Headwear Professionals")], [("promotional-merchandise", "Polos, caps, bottles and mugs personalised for clubs, schools and businesses")],
  ("We have been using Trophy Choice for over 20 years now. They are helpful and experienced and take the stress out of end of season ordering.", "Melville Cricket Club")),
 ("drink", "Drink accessories", ["Some of our better-known advertising and fundraising products are stubby holders, water bottles, thermal mugs, coffee mugs and glassware.", "All of them can be fully decorated with your club, school or corporate logo. Please request a quote for pricing."],
  [("catalogues/cat_drink.pdf", "Drink accessories catalogue (PDF)"), ("https://www.premiercollection.com.au", "The Premier Collection")], [("metal-water-bottles", "Metal house water bottles for Santa Maria College")],
  ("The trophies have been delivered today and they look wonderful. Thank you to you and the team, it was lovely working with you again.", "Department of Jobs, Tourism, Science &amp; Innovation")),
 ("bags", "Bags", ["Casual bags, conference bags, school bags and sports bags. We have more bags than you can possibly comprehend, and all of them can be finished with an embroidered logo. Please request a quote for pricing."],
  [("https://www.legendlife.com.au", "Legend Life")], [("luggage-tag", "Personalised luggage tag for a school soccer tour")],
  ("We have been using Trophy Choice for over 25 years. The variety and quality is always excellent. Most importantly the accuracy in engraving the products and the timely delivery is second to none.", "Canning City Soccer Club")),
 ("pens", "Promotional pens", ["Pens are one of the most common promotional and fundraising products. Advertising is a choice of name and phone number on either the barrel or the clip, and a diverse selection of colours, styles and sizes means there's a pen to suit.", "We can also supply a large range of corporate pens in presentation cases for that special occasion. Please request a quote for pricing."],
  [("http://www.premiercollection.com.au", "The Premier Collection")], [],
  ("Thank you for the amazing service this year. We love our Badges that have just arrived. The kids love them too!", "Nedlands Primary School")),
 ("additional", "Additional merchandise", ["A range of additional merchandise, all of which can be personalised to your requirements. Simply email or call us to discuss what you need."],
  [], [("silicone-wristbands", "Silicone wristbands in a variety of colours, printed to suit")],
  ("Lots of places sell trophies. Trophy Choice offer fast, efficient service, that's important when you have a deadline.", "Offroad Riding Club of W.A.")),
]
ADD_LIST = '<ul class="ticks"><li>Aprons</li><li>Coasters</li><li>Fridge magnets</li><li>Golf accessories</li><li>Key rings and key tags</li><li>Lanyards</li><li>Notebook covers</li><li>Silicone wristbands</li><li>Towels</li><li>Umbrellas</li><li>…and much more</li></ul>'
m = head("merchandise.html", "Promotional Merchandise &amp; Logo Clothing | Trophy Choice, O'Connor WA",
         "Polos, jackets, caps, drink bottles, stubby holders, bags, pens and more, personalised with your club, school or business logo. Trophy Choice, O'Connor WA.")
m += page_head("Merchandise", "Promotional merchandise", "Clothing, headwear, drink bottles, bags, pens and more, all personalised with your club, school or business logo by embroidery, screen printing, pad printing or sublimation.", "Your logo on it")
m += '<nav class="subnav" aria-label="On this page"><div class="wrap"><ul>' + ''.join(f'<li><a href="#{k}">{n}</a></li>' for k, n, *_ in MER) + '</ul></div></nav>\n'
for key, h2, paras, links, pics, q in MER:
    lk = '<div class="docs">' + ''.join((doc(u, n.replace(" (PDF)", ""), "PDF, 1.9 MB") if u.endswith(".pdf") else f'<a class="doc" href="{u}">{ic("ext")}{n} <small>range, external site</small></a>') for u, n in links) + '</div>' if links else ""
    extra = ADD_LIST if key == "additional" else ""
    pcls = "prod-pics two" if len(pics) == 2 else "prod-pics"
    pich = (f'<div class="{pcls}">' + ''.join(f'<figure><img src="images/{p}.jpg" alt="{a}"><figcaption>{a}</figcaption></figure>' for p, a in pics) + '</div>') if pics else ""
    m += f"""<section class="prod" id="{key}"><div class="wrap prod-in">
  <div>
    <p class="plate">{h2}</p>
    <h2>{h2}</h2>
    {''.join(f'<p>{p}</p>' for p in paras)}
    {extra}{lk}
    <p><a class="btn btn-navy" href="contact.html#enquiry">{ic('quote')}Request a quote</a></p>
  </div>
  <div>{pich}<div style="margin-top:18px">{quote(q[0], q[1])}</div></div>
</div></section>
"""
write("merchandise.html", m + CTA + FOOT)

# ------------------------------------------------------------------ NAME PLAQUES
NP = [
 ("wall-names", "Wall names", "Attractive wall names in three sizes, in wood or acrylic and a choice of fonts.",
  [("S", "Small: up to 30cm long, max 15cm high", "$30"), ("M", "Medium: up to 55cm long, max 25cm high", "$68"), ("L", "Large: up to 75cm long, max 35cm high", "$95")],
  [("name-plaques-acrylic-wood", "Personalised name plaques in wood and acrylic")]),
 ("name-discs", "Name discs", "Personalised wooden name discs in three sizes and a choice of fonts.",
  [("S", "Small: 15cm diameter", "$18"), ("M", "Medium: 30cm diameter", "$40"), ("L", "Large: 50cm diameter", "$80")],
  [("name-discs", "Wooden name discs with names and dates")]),
 ("name-letters", "Name letters", "Individual name letters in three sizes, in wood or acrylic.",
  [("S", "Small: 15cm high", "$18"), ("M", "Medium: 30cm high", "$40"), ("L", "Large: 50cm high", "$80")],
  [("name-letters", "Name letters in wood and black acrylic")]),
 ("table-place-names", "Table place names", "Customised table place names for that special occasion, in wood or black acrylic, in various sizes and fonts. Minimum quantity is 20, and each order is individually priced.",
  [], [("table-place-names", "Customised table place names in black acrylic on a wedding table"), ("table-place-names-bride", "Place name for the bride")]),
]
n = head("name-plaques.html", "Personalised Wall Names, Name Discs &amp; Place Names | Trophy Choice",
         "Personalised wall names from $30, wooden name discs and name letters from $18, and custom table place names in wood or acrylic. Order from Trophy Choice, O'Connor WA.")
n += page_head("Name plaques", "Personalised name plaques", "Wall names, name discs, name letters and table place names, cut in wood or acrylic in a choice of fonts. Great for kids' rooms, gifts and weddings.", "Wood or acrylic")
for key, h2, intro, prices, pics in NP:
    pr = ('<ul class="prices">' + ''.join(f'<li><span><b>{s}</b>{d}</span><strong>{p}.00</strong></li>' for s, d, p in prices) + '</ul>') if prices else ""
    pcls = "prod-pics two" if len(pics) == 2 else "prod-pics"
    pich = f'<div class="{pcls}">' + ''.join(f'<figure><img src="images/{p}.jpg" alt="{a}"><figcaption>{a}</figcaption></figure>' for p, a in pics) + '</div>'
    n += f"""<section class="prod" id="{key}"><div class="wrap prod-in">
  <div>
    <p class="plate">{h2}</p><h2>{h2}</h2><p>{intro}</p>{pr}
    <p class="small-note">Postage is extra if required. Order with the form or email <a href="mailto:{EMAIL}">{EMAIL}</a>, and we'll contact you about payment by credit card or bank transfer.</p>
    <p><a class="btn btn-navy" href="contact.html#enquiry">{ic('quote')}{'Order or ask for a quote' if not prices else 'Order now'}</a></p>
  </div>
  <div>{pich}</div>
</div></section>
"""
write("name-plaques.html", n + FOOT)

# ------------------------------------------------------------------ GALLERY
pm = json.loads((SITE.parent / "source" / "photo-map.json").read_text())
caps = {int(u.split()[-1].split(".")[0]): c for u, c in json.loads((SITE.parent / "source" / "dl" / "gallery" / "captions.json").read_text())}
FALLBACK = {18: "Motocross trophies with interchangeable figurines", 23: "Hand-engraved cake knife", 24: "Hand-engraved cake server for a baptism, communion and confirmation", 25: "Engraved cake knives and servers"}
FIX = {32: "Commemorative game medals recognising individual achievement", 19: "Customised table settings in wood or black acrylic, in a variety of fonts", 29: "Customised table settings in wood or black acrylic, in a variety of fonts"}
g = head("gallery.html", "Gallery of Custom Trophies &amp; Awards | Trophy Choice, O'Connor WA",
         "Custom awards made for our clients: glass and silver trophies, honour boards, medals, plaques, leavers jackets, name plaques and more. Trophy Choice, O'Connor WA.")
g += page_head("Gallery", "Gallery", "A range of customised awards and merchandise, individually created to our clients' requirements.", "Made to order")
g += '<section class="sec paper"><div class="wrap"><div class="gal">'
order = [37, 4, 34, 32, 14, 3, 10, 35, 38, 7, 33, 9, 21, 12, 6, 40, 1, 16, 2, 30, 15, 13, 20, 5, 28, 19, 8, 11, 36, 17, 22, 31, 18, 26, 39, 24, 23, 25, 29]
for k in order:
    c = FIX.get(k) or caps.get(k) or FALLBACK[k]
    c = c.replace("NEW! ", "").replace("New to Trophy Choice! ", "").strip().rstrip(".")
    c = c.replace("Promoting your Business, School or Club is our Business! Trophy Choice can provide and personalise merchandise including Polo Shirts, Jackets, Caps and much more!", "Polo shirts, jackets, caps and more, personalised for your business, school or club")
    c = c.replace("Trophy Choice now produce personalised Luggage Tags for that Sporting Tour or School Trip", "Personalised luggage tags for a sporting tour or school trip")
    c = c.replace("Trophy Choice produce fully personalised Name Badges for your Club, School or Business requirements. Badge Backing can be either Magnetic or Pin Clip", "Personalised name badges with magnetic or pin clip backing")
    c = c.replace("Trophy Choice can provide a variety of stands and acrylic cases for that specially signed Football, Netball, Soccer or Rugby Ball", "Stands and acrylic cases for a specially signed football, netball, soccer or rugby ball")
    c = c.replace("Silicone Wrist Bands available at Trophy Choice in a variety of colours with print personalised to suit", "Silicone wristbands in a variety of colours, printed to suit")
    g += f'<figure><img src="images/{pm[str(k)]}.jpg" alt="{c}"><figcaption>{c}</figcaption></figure>'
g += "</div></div></section>\n"
write("gallery.html", g + CTA + FOOT)

# ------------------------------------------------------------------ ABOUT
a = head("about.html", "About Trophy Choice | Perth Trophy &amp; Awards Supplier Since 1995",
         "Trophy Choice began as K&amp;S Trophy Supplies in 1995 and today supplies over 800 clubs, schools, associations and businesses, completing over 2,500 orders a year.")
a += page_head("About us", "About Trophy Choice", "Western Australia's largest trophy and awards supplier, catering for over 800 clubs, schools, associations and businesses throughout Australia.", "Since 1995")
a += f"""<section class="sec paper"><div class="wrap split" style="align-items:start">
  <div>
    <h2>How we got here</h2>
    <ol class="timeline">
      <li><time datetime="1995-08">1995</time><p>We began as <strong>K&amp;S Trophy Supplies</strong> in August 1995, operating at first from a home office.</p></li>
      <li><time datetime="1999-12">1999</time><p>The business grew very quickly, and in December 1999 we moved to our current location in <strong>O'Connor</strong>.</p></li>
      <li><time datetime="2002-07">2002</time><p>In July 2002 we bought <strong>Ynot Promotions</strong>, a merchandising business specialising in personalised clothing, headwear, water bottles, stubby holders and many other marketing products.</p></li>
      <li><time datetime="2006-02">2006</time><p>In February 2006 we bought <strong>Cromwell's Trophy Centre</strong>, a trophy supplier in O'Connor for over 35 years.</p></li>
      <li><time datetime="2006-07-01">2006</time><p>From 1 July 2006, K&amp;S Trophy Supplies, Ynot Promotions and Cromwell's Trophy Centre were combined under one name: <strong>Trophy Choice</strong>.</p></li>
    </ol>
  </div>
  <div>
    <h2>Today</h2>
    <p>We now complete over 2,500 orders a year, but we still pride ourselves on providing a quality service and product for every customer, from the largest to the smallest.</p>
    <ul class="stat-list" style="margin:24px 0">
      <li><b>800+</b><span>clubs, schools, associations and businesses</span></li>
      <li><b>2,500+</b><span>orders a year</span></li>
    </ul>
    <div class="pic-pair"><img src="images/truck-long-service-awards.jpg" alt="Model trucks on specially made jarrah bases as long service awards for W.A. Limestone" style="aspect-ratio:4/3;object-fit:cover;border-radius:10px"><img src="images/theodolite-long-service-award.jpg" alt="Theodolite mounted on a specially made jarrah base as a long service award" style="aspect-ratio:4/3;object-fit:cover;border-radius:10px"></div>
    <p class="small-note" style="margin-top:8px">Long service awards made on specially made jarrah bases for W.A. Limestone.</p>
  </div>
</div></section>
<section class="sec navy on-dark tight"><div class="wrap">
  <p class="plate" style="display:flex;width:max-content;margin-inline:auto">Our mission</p>
  <p class="mission">To work in long-term partnerships with our clients by providing excellence in service and quality products at competitive prices.</p>
</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head"><p class="plate">Kind words</p><h2>What our clients say</h2></div>
  <div class="quotes">
    {quote("Our order arrived today and I just wanted to thank you for such a lovely job. I am so impressed with everything you have done and I know the children will love them too.", "Rachel McLeod Dance Studios", "Renmark, South Australia")}
    {quote("I just wanted to let you know how pleased we are with the Trophies. They look lovely, far better than anything we have had before. I appreciate the quality and service you have provided.", "Future Problem Solving Program Australia Inc.", "Burwood East, Victoria")}
    {quote("We have been using Trophy Choice for over 25 years. The variety and quality is always excellent. Most importantly the accuracy in engraving the products and the timely delivery is second to none.", "Canning City Soccer Club")}
  </div>
</div></section>
"""
write("about.html", a + CTA + FOOT)

# ------------------------------------------------------------------ CONTACT
PRODUCTS = ["Trophies", "Medals", "Corporate awards", "Shields, plaques &amp; perpetual trophies", "Cups", "Honour boards", "Badges", "Ribbons &amp; stickers", "Engraving", "Clothing", "Hats &amp; headwear", "Drink accessories", "Bags", "Pens", "Name plaques", "Something else"]
c = head("contact.html", "Contact Trophy Choice | Quotes &amp; Orders, O'Connor WA",
         "Request a quote or place an order with Trophy Choice. Phone (08) 9331 5455, email sales@trophychoice.com.au, or visit the showroom at 6 Roper Street, O'Connor WA.")
c += page_head("Contact", "Quotes, orders &amp; contact", "Tell us what you need and when you need it. We'll reply with options and a price, or confirm your order. Prefer to talk? Give us a call.", "Get in touch")
c += f"""<section class="sec"><div class="wrap contact-grid">
  <div class="contact-card">
    <h2>Trophy Choice</h2>
    <ul class="c-list">
      <li>{ic('phone')}<div><b>Phone</b><a href="{PHONE_T}">{PHONE}</a></div></li>
      <li>{ic('mobile')}<div><b>Mobile</b><a href="{MOB_T}">{MOB}</a></div></li>
      <li>{ic('mail')}<div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
      <li>{ic('pin')}<div><b>Showroom</b>Unit 6, 6 Roper Street<br>O'Connor WA 6163<br><a href="{MAPS}">Get directions</a></div></li>
    </ul>
    <h3>Showroom hours</h3>
    <table class="hours"><tbody><tr><th scope="row">Monday – Friday</th><td>9am – 4:30pm</td></tr><tr><th scope="row">Saturday &amp; Sunday</th><td>Closed</td></tr></tbody></table>
    <div class="socials" style="margin-top:20px"><a href="{FB}" aria-label="Trophy Choice on Facebook" style="border-color:var(--stone);color:var(--navy)">{ic('fb')}</a><a href="{IG}" aria-label="Trophy Choice on Instagram" style="border-color:var(--stone);color:var(--navy)">{ic('ig')}</a></div>
  </div>
  <form class="enq" id="enquiry" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="contact">
    <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
    <h2>Request a quote or place an order</h2>
    <fieldset class="field"><legend>I'd like to</legend>
      <div class="choice"><label><input type="radio" name="enquiry-type" value="Quote" checked> Get a quote</label><label><input type="radio" name="enquiry-type" value="Order"> Place an order</label><label><input type="radio" name="enquiry-type" value="Question"> Ask a question</label></div>
    </fieldset>
    <div class="f-row">
      <div class="field"><label for="f-name">Your name <span class="req">*</span></label><input id="f-name" name="name" autocomplete="name" required></div>
      <div class="field"><label for="f-org">Club, school or business</label><input id="f-org" name="organisation" autocomplete="organization"></div>
    </div>
    <div class="f-row">
      <div class="field"><label for="f-email">Email <span class="req">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
    </div>
    <div class="f-row">
      <div class="field"><label for="f-product">Product</label><select id="f-product" name="product">{''.join(f'<option>{p}</option>' for p in PRODUCTS)}</select></div>
      <div class="field"><label for="f-date">Date required</label><input id="f-date" name="date-required" type="date"></div>
    </div>
    <div class="f-row">
      <div class="field"><label for="f-po">Order number (if you have one)</label><input id="f-po" name="order-number"></div>
      <div class="field"><label for="f-addr">Delivery address (if needed)</label><input id="f-addr" name="delivery-address" autocomplete="street-address"></div>
    </div>
    <div class="field"><label for="f-msg">Details <span class="req">*</span></label><textarea id="f-msg" name="message" required placeholder="Quantities, catalogue codes, engraving wording, colours, logo…"></textarea></div>
    <p class="f-note">For logos, just mention it here and we'll reply so you can email the file.</p>
    <button class="btn btn-gold btn-lg" type="submit">{ic('quote')}Send enquiry</button>
  </form>
</div></section>
"""
write("contact.html", c + FOOT)

# ------------------------------------------------------------------ THANKS / 404
th = head("thanks.html", "Thanks for your enquiry | Trophy Choice", "Thanks for contacting Trophy Choice. We'll be in touch soon.")
th += page_head("Thanks", "Thanks, we've got your enquiry", f"We'll get back to you as soon as we can, usually within a business day. If it's urgent, call us on <a href=\"{PHONE_T}\" style=\"color:#fff\">{PHONE}</a>.", "Message sent")
th += f'<section class="sec"><div class="wrap"><div class="cta-row"><a class="btn btn-navy" href="index.html">Back to home</a><a class="btn btn-line" href="trophies.html#catalogues">Browse the catalogues</a></div></div></section>\n'
write("thanks.html", th + FOOT)
nf = head("404.html", "Page not found | Trophy Choice", "Sorry, that page couldn't be found. Browse trophies, medals and awards from Trophy Choice.")
nf += page_head("Not found", "Sorry, that page isn't here", "It may have moved when our website was updated. Try one of these instead.", "404")
nf += '<section class="sec"><div class="wrap"><div class="cta-row"><a class="btn btn-navy" href="index.html">Home</a><a class="btn btn-line" href="trophies.html">Trophies &amp; awards</a><a class="btn btn-line" href="merchandise.html">Merchandise</a><a class="btn btn-line" href="contact.html">Contact</a></div></div></section>\n'
write("404.html", nf + FOOT)
print("built")

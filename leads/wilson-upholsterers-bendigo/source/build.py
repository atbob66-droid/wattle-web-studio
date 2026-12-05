# Juno's page generator for this lead (not deployed). Run: python3 source/build.py
import json, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "site"
DOM = "https://www.wilsonupholsterers.com.au/"
PHONE = '<a href="tel:+61354433278">03 5443 3278</a>'
MOB = '<a href="tel:+61411684388">0411 684 388</a>'
EMAIL = '<a href="mailto:enquiries@wilsonupholsterers.com.au">enquiries@wilsonupholsterers.com.au</a>'
ICON_PHONE = '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
ICON_ARROW = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
NAV = [("index.html", "Home"), ("services.html", "Services"), ("gallery.html", "Gallery"), ("contact.html", "Contact &amp; location")]
TOWNS = ["Bendigo", "Rochester", "Echuca", "Kyabram", "Shepparton", "Tatura", "Heathcote", "Seymour", "Castlemaine", "Kyneton", "Maldon", "Dunolly", "Bridgewater", "Inglewood", "Wedderburn", "Charlton", "Kerang", "Swan Hill"]
OG_IMG = DOM + "images/carved-armchairs-floral-tapestry.jpg"

def page(fn, title, desc, body, path=None, extra_head=""):
    path = fn if path is None else path
    url = DOM + ("" if path == "index.html" else path)
    nav = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == fn else ""}>{t}</a></li>' for h, t in NAV)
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
<meta property="og:image" content="{OG_IMG}">
<meta property="og:locale" content="en_AU">
<meta name="theme-color" content="#6b1f2a">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span>Phone {PHONE}</span><span>Mobile {MOB}</span><span>{EMAIL}</span></div></div>
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="index.html" aria-label="Wilson Upholsterers home"><span class="brand-name">Wilson Upholsterers</span><span class="brand-sub">Paul Wilson · Bendigo</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span class="menu-label">Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul>{nav}</ul>
      <a class="btn btn-primary" href="tel:+61354433278">{ICON_PHONE} 03 5443 3278</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <h2>Wilson Upholsterers</h2>
        <p>Paul Wilson Upholsterer: domestic and commercial upholstery, and the repair and restoration of antique, modern and traditional furniture. Working within a two-hour radius of Bendigo.</p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li>Phone {PHONE}</li>
          <li>Mobile {MOB}</li>
          <li>{EMAIL}</li>
          <li>225 Breen Street, Bendigo VIC 3550</li>
        </ul>
      </div>
      <div>
        <h2>Pages</h2>
        <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
      </div>
    </div>
    <p class="foot-base">© 2026 Paul Wilson Upholsterer, Bendigo · ABN 19 274 758 757</p>
  </div>
</footer>
<script src="script.js"></script>
</body>
</html>
'''
    (OUT / fn).write_text(html, "utf-8")

def cta(heading="Got a piece that needs new life?", text="Call Paul for a chat about your furniture, or send an enquiry and we'll get back to you."):
    return f'''<section class="cta">
  <div class="wrap cta-in">
    <div><h2>{heading}</h2><p>{text}</p></div>
    <div class="hero-actions">
      <a class="btn btn-light" href="tel:+61354433278">{ICON_PHONE} 03 5443 3278</a>
      <a class="btn btn-outline-light" href="contact.html">Send an enquiry {ICON_ARROW}</a>
    </div>
  </div>
</section>'''

# ---------- index ----------
ld = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": "Wilson Upholsterers",
      "alternateName": "Paul Wilson Upholsterer", "url": DOM, "image": OG_IMG,
      "telephone": "+61 3 5443 3278", "email": "enquiries@wilsonupholsterers.com.au",
      "address": {"@type": "PostalAddress", "streetAddress": "225 Breen Street", "addressLocality": "Bendigo",
                  "addressRegion": "VIC", "postalCode": "3550", "addressCountry": "AU"},
      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "10:00", "closes": "17:00"}],
      "areaServed": TOWNS}
towns = "".join(f'<li{" class=\"home\"" if t == "Bendigo" else ""}>{t}</li>' for t in TOWNS)
page("index.html", "Wilson Upholsterers | Furniture Upholstery &amp; Antique Restoration, Bendigo",
     "Wilson Upholsterers in Bendigo: re-upholstery of lounges, chairs and antiques, commercial seating and furniture restoration within two hours of Bendigo. Call 03 5443 3278.",
f'''<section class="hero">
  <div class="wrap hero-in">
    <div>
      <p class="eyebrow">Bendigo upholsterers · Paul Wilson</p>
      <h1>Furniture upholstery &amp; restoration in Bendigo</h1>
      <p class="lead">From a favourite lounge to a set of antique chairs or a restaurant's banquet seating, Wilson Upholsterers repairs, restores and re-covers furniture of every style, from contemporary to classic.</p>
      <p>We travel within a two-hour radius of Bendigo, from Swan Hill to Seymour.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="tel:+61354433278">{ICON_PHONE} Call 03 5443 3278</a>
        <a class="btn btn-outline" href="gallery.html">See our work {ICON_ARROW}</a>
      </div>
    </div>
    <div class="hero-pics">
      <figure class="big"><img src="images/carved-armchairs-floral-tapestry.jpg" alt="Pair of carved timber armchairs re-covered in floral tapestry fabric" width="380" height="276"></figure>
      <figure><img src="images/buttoned-leather-tub-chair.jpg" alt="Buttoned black leather tub chair with carved timber legs" width="240" height="174"></figure>
      <figure><img src="images/x-frame-stool-damask-seat.jpg" alt="Timber X-frame stool with a new damask seat" width="380" height="276"></figure>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="intro center">
      <p class="eyebrow">What we do</p>
      <h2>The perfect solution for upholstered furniture</h2>
      <p>Wilson Upholsterers looks after household furniture, sofas, chairs and office furniture, and takes on commercial fit-outs for all types of upholstered furniture. We do custom design work, rejuvenation and furniture repairs, as well as antiques and period pieces.</p>
    </div>
    <div class="cards">
      <article class="card">
        <img src="images/carved-armchairs-floral-front.jpg" alt="Two carved armchairs in floral tapestry, front view" width="380" height="276" loading="lazy">
        <div class="card-body"><h3>Domestic upholstery</h3><p>Lounges, sofas, recliners, dining chairs, bedheads, ottomans and loose covers.</p><a class="more" href="services.html#domestic">Domestic services {ICON_ARROW}</a></div>
      </article>
      <article class="card">
        <img src="images/buttoned-dining-chairs-set.jpg" alt="Set of buttoned leather dining chairs lined up in the workshop" width="240" height="174" loading="lazy">
        <div class="card-body"><h3>Commercial upholstery</h3><p>Restaurants, hotels, clubs, retail stores, schools, libraries and offices, including banquet seating.</p><a class="more" href="services.html#commercial">Commercial services {ICON_ARROW}</a></div>
      </article>
      <article class="card">
        <img src="images/tub-chairs-stripped-back.jpg" alt="Two tub chairs stripped back to the frame and hessian ready for restoration" width="380" height="276" loading="lazy">
        <div class="card-body"><h3>Repair &amp; restoration</h3><p>Antique, period, modern and traditional furniture repaired and restored, plus custom design work.</p><a class="more" href="services.html#restoration">Restoration {ICON_ARROW}</a></div>
      </article>
    </div>
  </div>
</section>

<section class="block alt">
  <div class="wrap split">
    <div class="pair">
      <div class="framed"><img src="images/chaise-frame-stripped.jpg" alt="Chaise lounge stripped back to its timber frame" width="250" height="180" loading="lazy"></div>
      <div class="framed"><img src="images/grey-buttoned-chair-detail.jpg" alt="Close-up of a grey buttoned chair back with a carved timber frame" width="240" height="174" loading="lazy"></div>
      <div class="framed"><img src="images/timber-armchair-floral-cushions.jpg" alt="Timber armchair with new floral cushions" width="380" height="276" loading="lazy"></div>
      <div class="framed"><img src="images/buttoned-leather-back-detail.jpg" alt="Close-up of deep-buttoned black leather with stud trim" width="240" height="174" loading="lazy"></div>
    </div>
    <div>
      <p class="eyebrow">Contemporary to classic</p>
      <h2>Repair &amp; restoration of antiques, modern &amp; traditional furniture</h2>
      <p>Whether it's a family heirloom that needs careful restoration or a well-loved lounge that just needs new life, we'll take care of it, from the frame and springs through to the final fabric or leather.</p>
      <ul class="ticks">
        <li>Antiques and period furniture</li>
        <li>Chair re-upholstery and furniture repairs</li>
        <li>Custom design work and rejuvenation</li>
        <li>Commercial fit-outs</li>
      </ul>
      <a class="btn btn-primary" href="services.html">All our services {ICON_ARROW}</a>
    </div>
  </div>
</section>

<section class="block" id="area">
  <div class="wrap center">
    <p class="eyebrow">Service area</p>
    <h2>Servicing towns within two hours of Bendigo</h2>
    <p class="intro">Based at 225 Breen Street, Bendigo, we work across central and northern Victoria, and anywhere in between.</p>
    <ul class="towns" aria-label="Towns we service">{towns}</ul>
  </div>
</section>

{cta()}''', extra_head='\n<script type="application/ld+json">' + json.dumps(ld) + '</script>')

# ---------- services ----------
page("services.html", "Upholstery Services in Bendigo | Wilson Upholsterers",
     "Domestic upholstery (lounges, sofas, recliners, dining chairs, bedheads), commercial upholstery for venues, and antique furniture restoration in Bendigo and surrounds.",
f'''<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">Our services</p>
    <h1>Upholstery services</h1>
    <p class="lead">Wilson Upholsterers provides domestic and commercial upholstery to suit all your requirements, plus repairs and restoration of furniture old and new.</p>
  </div>
</section>

<section class="block" id="domestic">
  <div class="wrap split">
    <div>
      <p class="eyebrow">For your home</p>
      <h2>Domestic upholstery</h2>
      <p>Bring your favourite pieces back to life with new fabric, padding and repairs. We re-upholster:</p>
      <ul class="ticks cols-2">
        <li>Lounges</li><li>Sofas</li><li>Loose covers</li><li>Recliners</li><li>Chairs</li><li>Dining chairs</li><li>Bedheads</li><li>Ottomans</li><li>Antique restorations</li><li>And much more</li>
      </ul>
    </div>
    <div class="framed"><img src="images/carved-armchairs-floral-tapestry.jpg" alt="Pair of carved armchairs re-covered in floral tapestry" width="380" height="276"></div>
  </div>
</section>

<section class="block alt" id="commercial">
  <div class="wrap split rev">
    <div>
      <p class="eyebrow">For your business</p>
      <h2>Commercial upholstery</h2>
      <p>We deliver a high-quality job, on budget and within your timeframe, for a range of venues, including:</p>
      <ul class="ticks cols-2">
        <li>Restaurants</li><li>Hotels</li><li>Clubs</li><li>Retail stores</li><li>Schools</li><li>Libraries</li><li>Offices</li><li>And much more</li>
      </ul>
      <p>We'll work with you when it comes to re-upholstering your banquet seating.</p>
    </div>
    <div class="framed"><img src="images/buttoned-leather-chairs-group.jpg" alt="Group of buttoned leather chairs finished in the workshop" width="240" height="174"></div>
  </div>
</section>

<section class="block" id="restoration">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Old and new</p>
      <h2>Repair &amp; restoration</h2>
      <p>We specialise in the repair and restoration of antiques as well as modern and traditional furniture: antiques and period pieces, contemporary to classic styles, custom design work, rejuvenation and furniture repair work.</p>
      <p>Not sure whether a piece is worth restoring? Give us a call and talk it through.</p>
    </div>
    <div class="pair">
      <div class="framed"><img src="images/tub-chairs-stripped-back.jpg" alt="Tub chairs stripped back to the frame" width="380" height="276" loading="lazy"></div>
      <div class="framed"><img src="images/x-frame-stool-damask-seat.jpg" alt="Restored X-frame stool with a damask seat" width="380" height="276" loading="lazy"></div>
    </div>
  </div>
</section>

<section class="block alt">
  <div class="wrap center">
    <h2>We come to you</h2>
    <p class="intro">Wilson Upholsterers travels within a two-hour radius of Bendigo, including Echuca, Shepparton, Castlemaine, Kyneton, Swan Hill and everywhere in between. <a href="index.html#area">See the full list of towns</a> or <a href="contact.html">get in touch</a>.</p>
  </div>
</section>

{cta()}''')

# ---------- gallery ----------
G = [("carved-armchairs-floral-tapestry", "Carved armchairs in floral tapestry", 380, 276),
     ("buttoned-leather-tub-chair", "Buttoned leather tub chair", 240, 174),
     ("x-frame-stool-damask-seat", "X-frame stool with a damask seat", 380, 276),
     ("tub-chairs-stripped-back", "Tub chairs stripped back to the frame", 380, 276),
     ("grey-buttoned-chair-detail", "Buttoned chair back, detail", 240, 174),
     ("carved-armchairs-floral-front", "Carved armchairs, front view", 380, 276),
     ("buttoned-dining-chairs-set", "A set of buttoned chairs", 240, 174),
     ("timber-armchair-floral-cushions", "Timber armchair with floral cushions", 380, 276),
     ("buttoned-leather-back-detail", "Deep-buttoned leather, detail", 240, 174),
     ("chaise-frame-stripped", "Chaise lounge frame, stripped back", 250, 180),
     ("workshop-buttoned-chairs", "In the workshop", 240, 174),
     ("buttoned-leather-chairs-group", "Buttoned leather chairs", 240, 174)]
items = "".join(f'<li><a href="images/{f}.jpg" data-lightbox="work" data-caption="{c}"><img src="images/{f}.jpg" alt="{c}" width="{w}" height="{h}" loading="lazy"><span class="cap">{c}</span></a></li>' for f, c, w, h in G)
page("gallery.html", "Gallery of Our Work | Wilson Upholsterers Bendigo",
     "Photos of upholstery and furniture restoration by Wilson Upholsterers, Bendigo: antique chairs, buttoned leather, tapestry armchairs and more.",
f'''<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">Gallery</p>
    <h1>Some examples of our work</h1>
    <p class="lead">Antique chairs, buttoned leather, tapestry and more, straight from the workshop. Tap a photo to see it larger.</p>
  </div>
</section>
<section class="block">
  <div class="wrap">
    <ul class="gallery">{items}</ul>
  </div>
</section>
{cta("Like what you see?")}''')

# ---------- contact ----------
page("contact.html", "Contact &amp; Location | Wilson Upholsterers Bendigo",
     "Contact Wilson Upholsterers, 225 Breen Street, Bendigo. Phone 03 5443 3278, mobile 0411 684 388 or email enquiries@wilsonupholsterers.com.au.",
f'''<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">Contact &amp; location</p>
    <h1>Contact Wilson Upholsterers</h1>
    <p class="lead">Call, email or fill in the form below to make an enquiry.</p>
  </div>
</section>
<section class="block">
  <div class="wrap contact-grid">
    <div class="info" id="find-us">
      <h2>Where to find us</h2>
      <dl>
        <div><dt>Address</dt><dd>225 Breen Street<br>Bendigo VIC 3550</dd></div>
        <div><dt>Phone</dt><dd>{PHONE}</dd></div>
        <div><dt>Mobile</dt><dd>{MOB}</dd></div>
        <div><dt>Email</dt><dd>{EMAIL}</dd></div>
        <div><dt>Opening hours</dt><dd><table class="hours"><tr><td>Monday – Friday</td><td>10 am – 5 pm</td></tr><tr><td>Saturday – Sunday</td><td>Closed</td></tr></table></dd></div>
        <div><dt>Service area</dt><dd>Within a two-hour radius of Bendigo</dd></div>
      </dl>
    </div>
    <div>
      <h2>Make an enquiry</h2>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="field"><label for="f-name">Full name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field"><label for="f-email">Email address</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="field"><label for="f-type">What kind of work?</label><select id="f-type" name="type"><option>Domestic upholstery</option><option>Commercial upholstery</option><option>Repair or restoration</option><option>Something else</option></select></div>
        <div class="field"><label for="f-msg">Comments</label><textarea id="f-msg" name="message" required></textarea></div>
        <button class="btn btn-primary" type="submit">Send enquiry</button>
        <p class="form-note">Prefer to talk? Call {PHONE}.</p>
      </form>
    </div>
  </div>
  <div class="wrap">
    <div class="map"><iframe title="Map showing 225 Breen Street, Bendigo" src="https://maps.google.com/maps?q=225%20Breen%20Street%2C%20Bendigo%20VIC%203550&amp;z=15&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>''')

# ---------- thanks / 404 ----------
page("thanks.html", "Thanks for Your Enquiry | Wilson Upholsterers",
     "Thanks for contacting Wilson Upholsterers in Bendigo. We'll be in touch soon.",
f'''<section class="block"><div class="wrap center intro">
  <h1>Thanks, we've got your enquiry</h1>
  <p class="lead">We'll get back to you as soon as we can. If it's urgent, call {PHONE} or {MOB}.</p>
  <a class="btn btn-primary" href="index.html">Back to home</a>
</div></section>''')
page("404.html", "Page Not Found | Wilson Upholsterers",
     "Sorry, that page couldn't be found on the Wilson Upholsterers website.",
f'''<section class="block"><div class="wrap center intro">
  <h1>Sorry, that page isn't here</h1>
  <p class="lead">It may have moved when the website was updated. Try one of these instead:</p>
  <p><a class="btn btn-primary" href="index.html">Home</a> <a class="btn btn-outline" href="services.html">Services</a> <a class="btn btn-outline" href="contact.html">Contact</a></p>
</div></section>''')

(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n")
locs = "".join(f"  <url><loc>{DOM}{'' if p == 'index.html' else p}</loc></url>\n" for p in ["index.html", "services.html", "gallery.html", "contact.html"])
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{locs}</urlset>\n')
print("built")

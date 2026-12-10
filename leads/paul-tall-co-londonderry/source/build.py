import json, sys
from pathlib import Path
OUT = Path(sys.argv[1])
DOM = "https://www.paultall.com.au/"
TEL = "tel:+61247775344"
PH = "(02) 4777 5344"
EMAIL = "paul.tall@bigpond.com"
MAPS = "https://www.google.com/maps/search/?api=1&query=29+Boscobel+Road+Londonderry+NSW+2753"

ICON = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.3-7-12a7 7 0 0 1 14 0c0 5.7-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
 "wrench": '<path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3l7.5-7.5"/><path d="M14.5 6.5 17 4l3 3-2.5 2.5"/>',
 "shield": '<path d="M12 3 5 6v5c0 4.5 3 8.3 7 10 4-1.7 7-5.5 7-10V6z"/><path d="m9 12 2 2 4-4"/>',
 "awning": '<path d="M3 8h18l-2 5H5z"/><path d="M5 13v7M19 13v7M3 8l2-4h14l2 4"/>',
 "ruler": '<path d="m3 17 14-14 4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/>',
 "bolt": '<path d="M13 3 5 14h6l-1 7 8-11h-6z"/>',
 "snow": '<path d="M12 3v18M4.2 7.5l15.6 9M4.2 16.5l15.6-9"/>',
 "chassis": '<circle cx="7" cy="17" r="2.5"/><circle cx="17" cy="17" r="2.5"/><path d="M2 14h20M4 14V8h16v6"/>',
 "map": '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 "fridge": '<rect x="6" y="3" width="12" height="18" rx="2"/><path d="M6 10h12M9 6v2M9 13v3"/>',
 "gauge": '<path d="M4 16a8 8 0 1 1 16 0"/><path d="m12 16 4-5"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
 "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A5 5 0 0 1 21 19"/>',
}
def i(n, cls="i"): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON[n]}</svg>'

STRIPE = '<svg class="livery" viewBox="0 0 240 24" preserveAspectRatio="none" aria-hidden="true"><path d="M0 22 C70 22 120 4 240 2 L240 7 C130 9 80 24 0 24z" class="s1"/><path d="M0 16 C60 16 110 1 240 0 L240 3 C120 4 70 18 0 18z" class="s2"/><path d="M0 11 C50 11 95 0 200 0 L170 0 C90 2 45 12 0 12z" class="s3"/></svg>'

NAV = [("index.html","Home"),("services.html","Services"),("insurance.html","Insurance work"),("alterations.html","Alterations"),("about.html","About"),("gallery.html","Gallery"),("contact.html","Contact")]

def page(fn, title, desc, body, h_active=None, extra_head=""):
    url = DOM if fn == "index.html" else DOM + fn
    navli = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==(h_active or fn) else ""}>{t}</a></li>' for h,t in NAV)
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
<meta property="og:image" content="{DOM}images/og-image.jpg">
<meta name="theme-color" content="#0f2b45">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&amp;family=Barlow:wght@400;600&amp;display=swap">
<link rel="stylesheet" href="styles.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap topbar-in"><span>{i("pin")}29 Boscobel Rd, Londonderry NSW &middot; customers Australia-wide</span><span class="plate" title="Motor vehicle repairer licence">Licence MVRL51725</span></div></div>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><img src="images/paul-tall-logo.png" alt="" width="64" height="64"><span class="brand-t"><span class="brand-n">Paul Tall &amp; Co</span><span class="brand-s">Complete caravan &amp; RV repairs</span></span><span class="sr">, home</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{navli}</ul></nav>
    <a class="head-phone" href="{TEL}"><span class="hp-l">Mon&ndash;Fri 8am&ndash;5pm</span><span class="hp-n">{i("phone")}{PH}</span></a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="foot-stripe">{STRIPE}</div>
  <div class="wrap foot-in">
    <div class="foot-brand"><img src="images/paul-tall-logo.png" alt="Paul Tall &amp; Co logo" width="88" height="88" loading="lazy"><p><strong>Paul Tall &amp; Co</strong><br>Complete caravan and RV care, The Hawkesbury, Western Sydney.</p><p class="plate plate-foot">Licence MVRL51725</p></div>
    <div><h2 class="foot-h">Contact</h2><ul class="foot-list"><li><a href="{TEL}">{i("phone")}{PH}</a></li><li><a href="mailto:{EMAIL}">{i("mail")}{EMAIL}</a></li><li><a href="{MAPS}" rel="noopener">{i("pin")}29 Boscobel Rd, Londonderry NSW 2753</a></li><li><span>{i("clock")}Mon&ndash;Fri 8am&ndash;5pm</span></li></ul></div>
    <div><h2 class="foot-h">Pages</h2><ul class="foot-list foot-nav">{"".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)}</ul></div>
  </div>
  <div class="wrap foot-base"><p>&copy; 2026 Paul Tall &amp; Co &middot; ABN 35 669 674 530</p></div>
</footer>
<div class="callbar"><a href="{TEL}">{i("phone")}Call {PH}</a><a href="contact.html#quote">Get a quote</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''

def cta(heading="Talk to the team about your van", text="Call for a no-obligation chat, or send us the details and we&rsquo;ll get back to you."):
    return f'''<section class="cta-band"><div class="wrap cta-in"><div><h2>{heading}</h2><p>{text}</p></div><div class="btns"><a class="btn btn-lime btn-lg" href="{TEL}">{i("phone")}<span>Call {PH}</span></a><a class="btn btn-ghost-light btn-lg" href="contact.html#quote">Request a quote {i("arrow")}</a></div></div></section>'''

TRUST = '''<section class="trust" aria-label="Accreditations"><div class="wrap trust-in">
<figure><img src="images/jayco-authorised-service-agent.jpg" alt="Jayco Authorised Service Agent" width="200" height="139" loading="lazy"><figcaption>Jayco authorised service agent</figcaption></figure>
<figure><img src="images/alko-esc-certified-installer.jpg" alt="AL-KO ESC Electronic Stability Control certified installer" width="200" height="162" loading="lazy"><figcaption>AL-KO ESC certified installer</figcaption></figure>
<figure><img src="images/caravan-camping-industry-association-nsw.jpg" alt="Caravan &amp; Camping Industry Association NSW" width="200" height="92" loading="lazy"><figcaption>Member, Caravan &amp; Camping Industry Association NSW</figcaption></figure>
</div></section>'''

pages = {}

# ---------- HOME ----------
pages["index.html"] = page("index.html",
 "Paul Tall &amp; Co | Caravan &amp; RV Repairs, Servicing &amp; Insurance Work, Londonderry",
 "Family-owned caravan and RV repair specialists in Londonderry, Western Sydney. Servicing, insurance repairs, awnings, alterations and AL-KO ESC. Call (02) 4777 5344.",
f'''<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-text">
      <p class="kicker">{i("pin")}Londonderry &middot; Western Sydney &middot; Australia-wide customers</p>
      <h1>Complete caravan &amp; RV repairs, from a family that&rsquo;s done it for 25&nbsp;years</h1>
      <p class="lead">Servicing, insurance repairs, awnings, annexes and bespoke alterations for all makes and models. There is no repair we don&rsquo;t cover.</p>
      <div class="btns"><a class="btn btn-lime btn-lg" href="{TEL}">{i("phone")}<span>Call {PH}</span></a><a class="btn btn-ghost-light btn-lg" href="contact.html#quote">Request a quote {i("arrow")}</a></div>
      <ul class="hero-facts"><li>{i("check")}Family owned</li><li>{i("check")}Jayco authorised service agent</li><li>{i("check")}AL-KO ESC certified installer</li></ul>
    </div>
    <figure class="hero-photo"><img src="images/paul-tall-team-hi-vis.jpg" alt="The Paul Tall &amp; Co team in hi-vis shirts in front of caravans at the Londonderry service centre" width="960" height="350"><figcaption>The team at our Londonderry service centre</figcaption></figure>
  </div>
  <div class="hero-stripe">{STRIPE}</div>
</section>

<section class="stats" aria-label="About the business"><div class="wrap stats-in">
  <div><strong>25</strong><span>years in business</span></div>
  <div><strong>40+</strong><span>years&rsquo; experience in the industry</span></div>
  <div><strong>1200+</strong><span>caravans &amp; RVs repaired</span></div>
  <div><strong>8</strong><span>people (and two dogs) on the team</span></div>
</div></section>

<section class="sec">
  <div class="wrap split">
    <div class="prose">
      <p class="eyebrow">Welcome</p>
      <h2>Step inside and see why people Australia-wide come to Paul&nbsp;Tall</h2>
      {STRIPE}
      <p>We&rsquo;re a family-owned business with over 40 years&rsquo; experience in the caravan and RV repair industry. From our service centre in Londonderry we look after vans from Penrith, Sydney, all over New South Wales and customers right across Australia.</p>
      <p>Our promise is simple: excellent customer service, honest advice and superior workmanship by fully qualified repair technicians, the first time, every time.</p>
      <p><a class="link" href="about.html">About the family and the team {i("arrow")}</a></p>
    </div>
    <figure class="photo-card tilt"><img src="images/paul-tall-at-caravan-door.jpg" alt="Paul Tall smiling in the doorway of a caravan" width="960" height="250" class="crop-portrait"><figcaption>Reputation is everything</figcaption></figure>
  </div>
</section>

<section class="sec sec-clad">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">What we do</p><h2>Four ways we look after your van</h2>{STRIPE}</div>
    <div class="paths">
      <a class="path" href="services.html"><img src="images/awning-repair-workshop.jpg" alt="Technician working on a caravan roll-out awning in the workshop" width="960" height="250" loading="lazy"><span class="path-b"><span class="path-t">Servicing &amp; repairs</span><span class="path-d">All makes and models, from brakes and axles to air conditioners.</span><span class="path-go">See all services {i("arrow")}</span></span></a>
      <a class="path" href="insurance.html"><img src="images/gallery/damaged-regal-front.jpg" alt="Damaged caravan front wall in the workshop awaiting an insurance repair" width="538" height="358" loading="lazy"><span class="path-b"><span class="path-t">Insurance work</span><span class="path-d">Free insurance repair quotes. We liaise with the insurer for you.</span><span class="path-go">How insurance repairs work {i("arrow")}</span></span></a>
      <a class="path" href="alterations.html"><img src="images/workshop-sander.jpg" alt="Timber being shaped on a sander in the alterations workshop" width="600" height="257" loading="lazy"><span class="path-b"><span class="path-t">Alterations</span><span class="path-d">Windows, powerpoints, cupboards, showers, stoves, fridges, anything.</span><span class="path-go">Plan an alteration {i("arrow")}</span></span></a>
      <a class="path" href="services.html#esc"><img src="images/drill-checker-plate-fitting.jpg" alt="Fitting checker plate to a caravan with a cordless drill" width="960" height="250" loading="lazy"><span class="path-b"><span class="path-t">AL-KO ESC</span><span class="path-d">Licensed installation, service and warranty, one of few in Sydney.</span><span class="path-go">About AL-KO ESC {i("arrow")}</span></span></a>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap split split-rev">
    <figure class="before-after">
      <div><img src="images/gallery/damaged-van-roof-wall.jpg" alt="Caravan with damaged roof and front wall in the workshop" width="538" height="358" loading="lazy"><span class="tag tag-dark">In the workshop</span></div>
      <div><img src="images/gallery/regal-front-repaired.jpg" alt="Regal caravan front, repaired and finished" width="538" height="358" loading="lazy"><span class="tag">Back on the road</span></div>
    </figure>
    <div class="prose">
      <p class="eyebrow">Insurance repairs</p>
      <h2>Had an accident? Just call us and we look after the rest</h2>
      {STRIPE}
      <p>We know how stressful it is when accidents happen. Our insurance work comes direct from the insurance companies, and we promise to have your van fully repaired and looking as good as it did before, if not better.</p>
      <ul class="ticks"><li>{i("check")}Free caravan insurance repair quotes</li><li>{i("check")}We liaise with your insurer</li><li>{i("check")}Kept informed every step of the way</li></ul>
      <p><a class="btn btn-navy" href="insurance.html">Insurance work {i("arrow")}</a></p>
    </div>
  </div>
</section>

<section class="sec sec-navy brands">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow eyebrow-lime">All makes and models</p><h2>Qualified service agents for the brands you tow</h2></div>
    <ul class="brand-list"><li>Jayco</li><li>Regal</li><li>Nova</li><li>Retreat</li><li>Olympic</li><li>Thetford</li><li>AL-KO</li><li>Dometic</li></ul>
    <p class="brands-note">We service Regal, Nova, Jayco, Olympic and all other makes of caravans, RVs, motor trailers and camper homes.</p>
  </div>
</section>

{TRUST}
{cta()}
''', extra_head='<script type="application/ld+json">' + json.dumps({
  "@context":"https://schema.org","@type":"AutoRepair","name":"Paul Tall & Co",
  "description":"Family-owned caravan and RV repair specialist in Londonderry, Western Sydney: servicing, insurance repairs, awnings and annexes, alterations and AL-KO ESC installation.",
  "url":DOM,"telephone":"+61 2 4777 5344","email":EMAIL,"taxID":"35 669 674 530",
  "image":DOM+"images/og-image.jpg","logo":DOM+"apple-touch-icon.png",
  "address":{"@type":"PostalAddress","streetAddress":"29 Boscobel Road","addressLocality":"Londonderry","addressRegion":"NSW","postalCode":"2753","addressCountry":"AU"},
  "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"}],
  "areaServed":"Australia","memberOf":{"@type":"Organization","name":"Caravan & Camping Industry Association of NSW"}
}, ensure_ascii=False) + '</script>\n')

# ---------- SERVICES ----------
svc = [
 ("shield","Free caravan insurance repair quotes","And all caravan insurance work, direct from the insurers.","insurance.html"),
 ("wrench","Caravan servicing and repairs","Regular servicing and repairs for every make and model.",None),
 ("gauge","AL-KO ESC","Licensed installation, service and warranty of AL-KO Electronic Stability Control.","#esc"),
 ("awning","Roll-out awnings and annexes","Supply, fitting and repair.",None),
 ("awning","Canvas installations on pop tops","New canvas fitted to pop-top caravans.",None),
 ("check","Resealing","Keeping the weather out of your van.",None),
 ("ruler","Bespoke alterations","Windows, powerpoints, cupboards, showers, stoves, fridges and more.","alterations.html"),
 ("bolt","Lighting and battery systems","Lighting and battery installs and repairs.",None),
 ("snow","Air conditioners","Installation and repair.",None),
 ("fridge","Fridge and washing machine fitting","Appliances fitted properly and safely.",None),
 ("chassis","Chassis repairs","Plus brakes and axle repair.",None),
 ("chassis","Bumper bars and bike racks","Fitted to suit your van.",None),
 ("wrench","Gas bottle and jerry can holders","Supplied and fitted.",None),
 ("map","Trip-preparation advice","Expert advice for travellers touring Australia with their caravans.",None),
]
cards = "".join(f'<li id="{"esc" if l=="#esc" else ""}" class="svc">{i(ic,"i svc-i")}<h3>{t}</h3><p>{d}</p>{f"<a class=\"link\" href=\"{l}\">More {i("arrow")}</a>" if l and l!="#esc" else ""}</li>'.replace(' id=""','') for ic,t,d,l in svc)
pages["services.html"] = page("services.html",
 "Caravan &amp; RV Services | Repairs, Awnings, AL-KO ESC | Paul Tall &amp; Co",
 "All makes and models of caravans and RVs: servicing, insurance repairs, awnings and annexes, pop-top canvas, resealing, air conditioning, chassis, brakes, AL-KO ESC and alterations.",
f'''<section class="page-hero">
  <div class="wrap page-hero-in">
    <div><p class="eyebrow eyebrow-lime">Services</p><h1>Every repair your caravan or RV needs, under one roof</h1><p class="lead">We work on all makes and models of caravans and RVs, motor trailers and camper homes, and cover a huge range of repair and maintenance at our service centre in Londonderry.</p></div>
    <figure class="page-hero-photo"><img src="images/awning-repair-workshop.jpg" alt="Technician adjusting a roll-out awning on a caravan in the workshop" width="960" height="250"></figure>
  </div>
  <div class="hero-stripe">{STRIPE}</div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2>What we cover</h2>{STRIPE}<p>If you don&rsquo;t see your repair here, please ask. There is no repair that we don&rsquo;t cover.</p></div>
    <ul class="svc-grid">{cards}</ul>
  </div>
</section>
<section class="sec sec-clad">
  <div class="wrap split">
    <div class="prose">
      <p class="eyebrow">AL-KO Electronic Stability Control</p>
      <h2>One of the few AL-KO ESC installers in the Sydney metro area</h2>
      {STRIPE}
      <p>We&rsquo;re an AL-KO ESC certified installer, licensed for installation, service and warranty work on the AL-KO Electronic Stability Control system.</p>
      <p>We&rsquo;re also qualified service agents for Jayco, Regal, Nova, Retreat, Olympic, Thetford, AL-KO and Dometic.</p>
      <p><a class="btn btn-navy" href="{TEL}">{i("phone")}<span>Ask about ESC: {PH}</span></a></p>
    </div>
    <figure class="badge-card"><img src="images/alko-esc-certified-installer.jpg" alt="AL-KO ESC Electronic Stability Control certified installer badge" width="200" height="162" loading="lazy"><img src="images/jayco-authorised-service-agent.jpg" alt="Jayco Authorised Service Agent badge" width="200" height="139" loading="lazy"></figure>
  </div>
</section>
<section class="sec">
  <div class="wrap split split-rev">
    <figure class="photo-card"><img src="images/drill-checker-plate-fitting.jpg" alt="Fitting checker plate to a caravan with a cordless drill" width="960" height="250" loading="lazy" class="crop-wide"></figure>
    <div class="prose"><p class="eyebrow">Heading off touring?</p><h2>Get the right advice before you go</h2>{STRIPE}<p>We also provide expert advice on trip preparation for travellers touring Australia with their caravans. Bring the van in, or call and talk to a member of our knowledgeable staff.</p></div>
  </div>
</section>
{cta("Not sure what your van needs?")}
''')

# ---------- INSURANCE ----------
pages["insurance.html"] = page("insurance.html",
 "Caravan Insurance Repairs, Sydney | All Insurers | Paul Tall &amp; Co",
 "Caravan and RV insurance repairs in Western Sydney. Free insurance repair quotes, we liaise with your insurer and keep you informed. Call (02) 4777 5344.",
f'''<section class="page-hero">
  <div class="wrap page-hero-in">
    <div><p class="eyebrow eyebrow-lime">Insurance work</p><h1>Caravan insurance repairs, with someone in your corner</h1><p class="lead">We sympathise and understand just how stressful it is when accidents happen. From the very start of your insurance journey, we&rsquo;re there with you.</p><div class="btns"><a class="btn btn-lime btn-lg" href="{TEL}">{i("phone")}<span>Call {PH}</span></a></div></div>
    <figure class="page-hero-photo"><img src="images/gallery/damaged-regal-front.jpg" alt="Caravan with a damaged front wall in the workshop" width="538" height="358"></figure>
  </div>
  <div class="hero-stripe">{STRIPE}</div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2>All you have to do is call us</h2>{STRIPE}<p>Our team of professional repairers looks after the repair of your prized RV, and we look after the rest.</p></div>
    <ol class="steps">
      <li><span class="step-n">1</span><h3>Call us</h3><p>Ring {PH} for a no-obligation chat about your situation. Free caravan insurance repair quotes.</p></li>
      <li><span class="step-n">2</span><h3>We liaise with the insurer</h3><p>All our insurance work comes direct from the insurance companies. We deal with them for you.</p></li>
      <li><span class="step-n">3</span><h3>Kept informed</h3><p>We keep you informed every step of the way. Our aim is a worry-free repair.</p></li>
      <li><span class="step-n">4</span><h3>As good as before</h3><p>Fully repaired and looking as beautiful as it did before, if not better.</p></li>
    </ol>
  </div>
</section>
<section class="sec sec-clad">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">From our gallery</p><h2>Damage in, repaired vans out</h2>{STRIPE}</div>
    <div class="ba-row">
      <figure><img src="images/gallery/damaged-van-roof-wall.jpg" alt="Caravan with roof and front wall damage inside the workshop" width="538" height="358" loading="lazy"><figcaption><span class="tag tag-dark">In the workshop</span></figcaption></figure>
      <figure><img src="images/gallery/front-wall-removed-for-rebuild.jpg" alt="Caravan front wall removed, exposing the cabinetry for rebuilding" width="538" height="358" loading="lazy"><figcaption><span class="tag tag-dark">Stripped back</span></figcaption></figure>
      <figure><img src="images/gallery/timber-frame-rebuild.jpg" alt="New timber wall frame being built on a caravan" width="538" height="358" loading="lazy"><figcaption><span class="tag tag-dark">Rebuilt</span></figcaption></figure>
      <figure><img src="images/gallery/regal-front-checker-plate.jpg" alt="Regal caravan with new front checker plate, repaired and finished" width="538" height="358" loading="lazy"><figcaption><span class="tag">Finished</span></figcaption></figure>
    </div>
    <p class="center"><a class="link" href="gallery.html">See more work in the gallery {i("arrow")}</a></p>
  </div>
</section>
<section class="sec">
  <div class="wrap narrow prose center-text">
    <h2>Just after a quote?</h2>
    {STRIPE}
    <p>Even if you&rsquo;re just looking for insurance quotes, we&rsquo;re always happy to point you in the right direction.</p>
  </div>
</section>
{cta("Call us for a no-obligation chat", "Tell us what happened and we&rsquo;ll explain the next steps.")}
''')

# ---------- ALTERATIONS ----------
pages["alterations.html"] = page("alterations.html",
 "Caravan Alterations &amp; Bespoke Fit-outs | Paul Tall &amp; Co, Western Sydney",
 "Why buy a new caravan when you can alter the one you have? Windows, powerpoints, cupboards, showers, bigger stoves and fridges. Honest, ethical advice. Call (02) 4777 5344.",
f'''<section class="page-hero">
  <div class="wrap page-hero-in">
    <div><p class="eyebrow eyebrow-lime">Alterations</p><h1>Why buy a new caravan when you can alter the one you have?</h1><p class="lead">We&rsquo;re specialists at creating new, modern and inviting spaces in older RVs, or altering newer layouts that don&rsquo;t quite fit your lifestyle.</p></div>
    <figure class="page-hero-photo"><img src="images/workshop-sander.jpg" alt="Shaping timber on a disc and belt sander in the workshop" width="600" height="257"></figure>
  </div>
  <div class="hero-stripe">{STRIPE}</div>
</section>
<section class="sec">
  <div class="wrap split">
    <div class="prose">
      <h2>Families grow and change</h2>
      {STRIPE}
      <p>Our customers ask us for alterations for many reasons. What suited you before no longer fits, or perhaps your new RV needs some adjustments. Whatever you need, our dedicated team can talk through your plans with you.</p>
      <p>We promise to always give you an honest assessment and help you create the space that best suits your lifestyle. Our advice is always ethical, so we don&rsquo;t talk you into upgrades you won&rsquo;t use or that won&rsquo;t enhance your vehicle.</p>
    </div>
    <div class="photo-pair">
      <img src="images/alteration-cabinet-work.jpg" alt="Technician working on caravan cabinetry in the workshop" width="250" height="326" loading="lazy">
      <img src="images/timber-alteration-bench.jpg" alt="Team member measuring timber for an alteration at the workbench" width="250" height="333" loading="lazy">
    </div>
  </div>
</section>
<section class="sec sec-navy">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow eyebrow-lime">What we can add</p><h2>In fact, anything. The possibilities are endless.</h2></div>
    <ul class="chips"><li>Windows</li><li>Powerpoints</li><li>Cupboards</li><li>Showers</li><li>Bigger stoves</li><li>Bigger fridges</li><li>Bars</li><li>Lighting &amp; batteries</li><li>Fridge &amp; washing machine fitting</li><li>Water filters</li><li>Audio &amp; visual installation</li></ul>
    <p class="brands-note">Our team can also bring alternative ideas and solutions to the table, giving you the best possible outcome and design.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2>Inside the vans we&rsquo;ve worked on</h2>{STRIPE}</div>
    <div class="ba-row">
      <figure><img src="images/gallery/interior-kitchen.jpg" alt="Caravan interior kitchen with timber cabinetry and lighting" width="538" height="358" loading="lazy"></figure>
      <figure><img src="images/gallery/interior-bed-area.jpg" alt="Caravan interior bed area with timber cupboards" width="538" height="358" loading="lazy"></figure>
      <figure><img src="images/gallery/interior-lighting.jpg" alt="Caravan interior with overhead cupboards and lighting" width="538" height="358" loading="lazy"></figure>
      <figure><img src="images/gallery/interior-window-lighting.jpg" alt="Caravan window with blind, cupboards and LED lights" width="538" height="358" loading="lazy"></figure>
    </div>
  </div>
</section>
{cta("Have an idea for your van?", "Call or send us your plans for a no-obligation chat.")}
''')

# ---------- ABOUT ----------
pages["about.html"] = page("about.html",
 "About Us | Family-Owned Caravan &amp; RV Repairers | Paul Tall &amp; Co",
 "Paul Tall Caravan Repair: a family business employing eight people (and two dogs), with 40 years' experience. Jayco agent, AL-KO ESC installer, CCIA NSW member.",
f'''<section class="page-hero">
  <div class="wrap page-hero-in">
    <div><p class="eyebrow eyebrow-lime">About us</p><h1>Caravan repair, where reputation is everything</h1><p class="lead">Established 25 years ago to provide caravan and RV repair in NSW, now a thriving and trusted family business employing eight people and two dogs.</p></div>
    <figure class="page-hero-photo"><img src="images/paul-tall-at-caravan-door.jpg" alt="Paul Tall in the doorway of a caravan" width="960" height="250"></figure>
  </div>
  <div class="hero-stripe">{STRIPE}</div>
</section>
<section class="sec">
  <div class="wrap split">
    <div class="prose">
      <h2>Expert, reliable service that goes the extra mile</h2>
      {STRIPE}
      <p>Our forty years&rsquo; total experience in the repair and maintenance industry puts us head and shoulders above the rest. People from all over Australia bring their caravans and RVs to our service centre.</p>
      <p>We cover a wide range of repair and maintenance, including all insurance work, canvas installations, servicing, appliance fitting, water filters, audio and visual installation and more.</p>
      <p>Our warranty repair work is totally guaranteed for the whole life of your purchase.</p>
    </div>
    <figure class="photo-card"><img src="images/team-and-family.png" alt="The Paul Tall &amp; Co team and family standing in front of caravans" width="250" height="257" loading="lazy"><figcaption>The family and the team</figcaption></figure>
  </div>
</section>
<section class="sec sec-clad">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">The secret to our success?</p><h2>We don&rsquo;t cut corners</h2>{STRIPE}</div>
    <div class="values">
      <div>{i("users","i val-i")}<h3>Trained and accredited</h3><p>We&rsquo;re a local employer and invest in our staff through TAFE education and industry certification. Everyone, from front-line managers to repair technicians, is fully trained and accredited.</p></div>
      <div>{i("shield","i val-i")}<h3>Trusted links</h3><p>We have close industry links with trusted manufacturers and associations, and believe in networking with and supporting other local businesses.</p></div>
      <div>{i("wrench","i val-i")}<h3>Modern methods</h3><p>Our ethos is to provide only the most modern, up-to-date and innovative technology in RV repair.</p></div>
      <div>{i("chat","i val-i")}<h3>We listen</h3><p>We go the extra mile, but most of all we listen to what you want. Word of mouth means we look after entire families and RV clubs.</p></div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split split-rev">
    <figure class="photo-wide"><img src="images/paul-tall-family-team.jpg" alt="The whole Paul Tall &amp; Co family and team, including children, in front of the vans" width="960" height="250" loading="lazy"></figure>
    <div class="prose">
      <h2>Traditional family values</h2>
      {STRIPE}
      <p>Our personal goal is to give you the best of the best: the right advice, traditional family values and excellent service, the first time, every time. Our work speaks for itself.</p>
      <ul class="ticks"><li>{i("check")}Qualified service agents for Jayco, Regal, Nova, Retreat, Olympic, Thetford, AL-KO and Dometic</li><li>{i("check")}Members of the Caravan &amp; Camping Industry Association of NSW</li><li>{i("check")}One of the few AL-KO ESC installers in the Sydney metropolitan area</li></ul>
    </div>
  </div>
</section>
<section class="sec sec-navy dogs">
  <div class="wrap split">
    <figure class="dog-photo"><img src="images/workshop-dogs.jpg" alt="The workshop's two black-and-white border collies sitting on the grass" width="250" height="221" loading="lazy"></figure>
    <div class="prose"><p class="eyebrow eyebrow-lime">Eight people and two dogs</p><h2>Say hello when you drop your van in</h2><p>Our operating hours are 8am to 5pm, Monday to Friday, at 29 Boscobel Road, Londonderry.</p><p><a class="btn btn-lime" href="{MAPS}" rel="noopener">{i("pin")}<span>Get directions</span></a></p></div>
  </div>
</section>
{TRUST}
{cta()}
''')

# ---------- GALLERY ----------
gal = [
 ("Insurance repairs and rebuilds", [
  ("damaged-van-roof-wall","Caravan with roof and front wall damage in the workshop"),
  ("damaged-regal-front","Caravan with a damaged front wall in the workshop"),
  ("front-wall-removed-for-rebuild","Front wall removed, exposing the cabinetry"),
  ("front-rebuild-cabinetry","Front cabinetry during a rebuild"),
  ("front-rebuild-floor","Front floor and cabinetry during a rebuild"),
  ("timber-frame-rebuild","New timber wall frame on a caravan"),
  ("timber-frame-side","Timber wall framing along a caravan side"),
  ("wall-stripped-in-workshop","Caravan wall stripped in the workshop"),
 ]),
 ("Finished vans", [
  ("regal-front-repaired","Regal caravan front, repaired"),
  ("regal-front-checker-plate","Regal caravan with new front checker plate"),
  ("regal-side-repaired","Regal caravan side view, repaired"),
  ("regal-van-side-finished","Regal caravan, side view"),
  ("regal-van-rear-quarter","Regal caravan, rear quarter view"),
  ("new-checker-plate-and-window","New checker plate and window on a caravan front"),
  ("tourer-side-panels","Tourer caravan side panels"),
  ("tourer-window-and-door","Tourer caravan window and door"),
  ("tourer-door-side","Tourer caravan door side"),
  ("tourer-rear-finished","Tourer caravan, rear view"),
  ("supreme-van-front","Supreme caravan front with checker plate"),
  ("windsor-seaview-front","Windsor Seaview caravan front"),
  ("windsor-seaview-ready","Windsor Seaview caravan, ready to go"),
 ]),
 ("Interiors", [
  ("interior-kitchen","Caravan kitchen with timber cabinetry"),
  ("interior-bed-area","Caravan bed area and cupboards"),
  ("interior-front-window","Caravan front window and seating"),
  ("interior-lighting","Caravan interior lighting and cupboards"),
  ("interior-window-lighting","Caravan window with blind and LED lights"),
 ]),
]
gs = ""
for h, items in gal:
    figs = "".join(f'<figure><img src="images/gallery/{f}.jpg" alt="{a}" width="538" height="358" loading="lazy"><figcaption>{a}</figcaption></figure>' for f,a in items)
    gs += f'<section class="gal-sec"><h2>{h} <span class="count">{len(items)} photos</span></h2>{STRIPE}<div class="gal-grid">{figs}</div></section>'
pages["gallery.html"] = page("gallery.html",
 "Gallery | Caravan Repairs, Rebuilds &amp; Interiors | Paul Tall &amp; Co",
 "Photos of caravan insurance repairs, rebuilds, finished vans and interiors from the Paul Tall &amp; Co workshop in Londonderry, Western Sydney.",
f'''<section class="page-hero page-hero-slim">
  <div class="wrap"><p class="eyebrow eyebrow-lime">Gallery</p><h1>Our work speaks for itself</h1><p class="lead">Insurance repairs, rebuilds and finished vans from the workshop.</p></div>
  <div class="hero-stripe">{STRIPE}</div>
</section>
<div class="sec"><div class="wrap">{gs}</div></div>
{cta()}
''')

# ---------- CONTACT ----------
pages["contact.html"] = page("contact.html",
 "Contact Paul Tall &amp; Co | Caravan Repairs Londonderry | (02) 4777 5344",
 "Call (02) 4777 5344, email paul.tall@bigpond.com or visit 29 Boscobel Rd, Londonderry NSW 2753. Open Monday to Friday 8am to 5pm. Request a repair quote online.",
f'''<section class="page-hero page-hero-slim">
  <div class="wrap"><p class="eyebrow eyebrow-lime">Contact us</p><h1>We&rsquo;d love to hear from you</h1><p class="lead">Call, email or send the form and we&rsquo;ll get back to you.</p></div>
  <div class="hero-stripe">{STRIPE}</div>
</section>
<section class="sec">
  <div class="wrap contact-grid">
    <div class="contact-card">
      <h2>Talk to the team</h2>
      <a class="big-phone" href="{TEL}">{i("phone")}{PH}</a>
      <ul class="contact-list">
        <li>{i("mail")}<div><span class="cl-l">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{i("pin")}<div><span class="cl-l">Service centre</span>29 Boscobel Rd<br>Londonderry NSW 2753<br><a href="{MAPS}" rel="noopener">Get directions</a></div></li>
        <li>{i("clock")}<div><span class="cl-l">Hours</span><table class="hours"><tr><th scope="row">Monday&ndash;Friday</th><td>8am&ndash;5pm</td></tr><tr><th scope="row">Saturday&ndash;Sunday</th><td>Closed</td></tr></table></div></li>
      </ul>
      <p class="plate">Licence MVRL51725</p>
    </div>
    <div class="form-card" id="quote">
      <h2>Request a quote</h2>
      <p>Tell us about your van and what it needs. Fields marked * are required.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="f-row"><label for="f-name">Full name *</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="f-2"><div class="f-row"><label for="f-phone">Phone *</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
        <div class="f-row"><label for="f-email">Email *</label><input id="f-email" name="email" type="email" autocomplete="email" required></div></div>
        <div class="f-row"><label for="f-van">Make and model of your van</label><input id="f-van" name="van" type="text" placeholder="e.g. Jayco Starcraft"></div>
        <div class="f-row"><label for="f-type">What do you need?</label><select id="f-type" name="type"><option>Servicing or repairs</option><option>Insurance work</option><option>Alterations</option><option>Awnings, annexes or canvas</option><option>AL-KO ESC</option><option>Something else</option></select></div>
        <div class="f-row"><label for="f-msg">Enquiry *</label><textarea id="f-msg" name="message" rows="5" required></textarea></div>
        <button class="btn btn-navy btn-lg" type="submit">Send enquiry {i("arrow")}</button>
      </form>
    </div>
  </div>
</section>
''')

pages["thanks.html"] = page("thanks.html", "Thanks for your enquiry | Paul Tall &amp; Co",
 "Thanks for contacting Paul Tall &amp; Co. We'll get back to you soon.",
f'''<section class="page-hero page-hero-slim"><div class="wrap"><p class="eyebrow eyebrow-lime">Message sent</p><h1>Thanks, we&rsquo;ve got your enquiry</h1><p class="lead">We&rsquo;ll get back to you soon. If it&rsquo;s urgent, call us on <a class="on-dark" href="{TEL}">{PH}</a>, Monday to Friday 8am&ndash;5pm.</p><div class="btns"><a class="btn btn-lime" href="index.html">Back to home</a></div></div><div class="hero-stripe">{STRIPE}</div></section>''', h_active="contact.html")

pages["404.html"] = page("404.html", "Page not found | Paul Tall &amp; Co",
 "Sorry, that page can't be found on the Paul Tall &amp; Co website.",
f'''<section class="page-hero page-hero-slim"><div class="wrap"><p class="eyebrow eyebrow-lime">404</p><h1>Sorry, that page has gone touring</h1><p class="lead">The page you were after can&rsquo;t be found. Try one of these instead, or call us on <a class="on-dark" href="{TEL}">{PH}</a>.</p><div class="btns"><a class="btn btn-lime" href="index.html">Home</a><a class="btn btn-ghost-light" href="services.html">Services</a><a class="btn btn-ghost-light" href="contact.html">Contact</a></div></div><div class="hero-stripe">{STRIPE}</div></section>''', h_active="none")

for fn, html in pages.items():
    (OUT / fn).write_text(html, encoding="utf-8")

(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n")
urls = "".join(f"  <url><loc>{DOM if f=='index.html' else DOM+f}</loc></url>\n" for f in ["index.html","services.html","insurance.html","alterations.html","about.html","gallery.html","contact.html"])
(OUT/"sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
(OUT/"script.js").write_text('''(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');if(!b||!n)return;b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});})();
''')
print("ok", len(pages))

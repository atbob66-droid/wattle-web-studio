#!/usr/bin/env python3
"""Builds leads/flagstaff-autobody-kensington/site/*.html from one place."""
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.flagstaffautobody.com.au/"
PHONE, PHONE_T = "1300 622 120", "tel:1300622120"
DIRECT, DIRECT_T = "(03) 9372 5888", "tel:+61393725888"
FAX = "(03) 9372 5844"
EMAIL = "info@flagstaffautobody.com.au"
MAPS = "https://www.google.com/maps/search/?api=1&query=Flagstaff+Autobody+330+Arden+St+Kensington+VIC+3031"
FB = "https://www.facebook.com/panelbeatermelbourne"
YT = "https://www.youtube.com/channel/UCjGFPo4pJ27JpzCmjGFLEqA"


def ic(name):
    p = {
        "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
        "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
        "car": '<path d="M3 16v-4l2-5h14l2 5v4"/><path d="M3 12h18M3 16h18v2h-3v-2M6 16v2H3"/><circle cx="7.5" cy="14" r=".6"/><circle cx="16.5" cy="14" r=".6"/>',
        "truck": '<path d="M2 6h11v10H2zM13 10h4l4 4v2h-8z"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
        "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
        "spray": '<path d="M7 10h6v11H7zM9 10V7h2v3M13 4h2M16 2v2M16 6v2M18 4h2"/>',
        "hammer": '<path d="m14 4 6 6-3 3-6-6zM11 7 3 15l3 3 8-8"/>',
        "drop": '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
        "hail": '<path d="M7 14a4 4 0 0 1 .5-8 5 5 0 0 1 9.5 1.5A3.5 3.5 0 0 1 17 14z"/><circle cx="8" cy="18" r="1"/><circle cx="12" cy="20" r="1"/><circle cx="16" cy="18" r="1"/>',
        "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
        "leaf": '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15z"/><path d="M5 19 13 11"/>',
        "check": '<path d="m5 12 4.5 4.5L19 7"/>',
        "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
        "fleet": '<path d="M3 17v-3l1.5-4h9L15 14v3M3 14h12"/><path d="M9 10l1-3h8l1.5 4v3M15 11h6"/><circle cx="6" cy="17" r="1.5"/><circle cx="12" cy="17" r="1.5"/>',
        "fb": '<path d="M15 3h-2.5A3.5 3.5 0 0 0 9 6.5V9H7v3.5h2V21h3.5v-8.5H15l.5-3.5h-3V7a1 1 0 0 1 1-1H15z"/>',
        "yt": '<rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="m10 9 5 3-5 3z"/>',
        "quote": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8M8 13h5"/>',
    }[name]
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'


NAV = [("index.html", "Home"), ("repairs.html", "Repairs"), ("fleet.html", "Fleet"),
       ("guarantee.html", "Guarantee &amp; FAQs"), ("about.html", "About &amp; workshop"),
       ("contact.html", "Contact")]


def head(page, title, desc, extra=""):
    url = DOMAIN + ("" if page == "index.html" else page)
    nav = "".join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else "") + f">{t}</a></li>" for h, t in NAV)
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
<meta property="og:image" content="{DOMAIN}images/og-image.jpg">
<meta name="theme-color" content="#1d2124">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600&amp;family=Saira:wdth,wght@125,700&amp;display=swap">
<link rel="stylesheet" href="styles.css">{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><img src="images/logo.png" width="496" height="120" alt="Flagstaff Autobody, home"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="btn btn-blue head-cta" href="{PHONE_T}">{ic('phone')}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
"""


FOOT = f"""</main>
<footer class="site-foot">
  <div class="bayline" aria-hidden="true"></div>
  <div class="wrap foot-in">
    <div class="foot-brand">
      <img src="images/logo.png" width="248" height="60" alt="Flagstaff Autobody" loading="lazy">
      <p class="slogan">Do it right. Do it once.</p>
      <p>Accident, insurance and fleet smash repairs for Melbourne and regional Victoria, from our collision repair centre in Kensington.</p>
      <div class="socials"><a href="{FB}" aria-label="Flagstaff Autobody on Facebook">{ic('fb')}</a><a href="{YT}" aria-label="Flagstaff Autobody on YouTube">{ic('yt')}</a></div>
    </div>
    <div>
      <h2>Visit</h2>
      <p>330 Arden Street<br>Kensington VIC 3031<br><small>Enter via Lloyd Street</small><br><a href="{MAPS}">Get directions</a></p>
      <p>Mon–Fri 7:30am–4:00pm<br>Saturday 8:00am–10:30am</p>
    </div>
    <div>
      <h2>Contact</h2>
      <ul>
        <li>Phone <a href="{PHONE_T}">{PHONE}</a></li>
        <li>Direct <a href="{DIRECT_T}">{DIRECT}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="contact.html#enquiry">Send a repair enquiry</a></li>
      </ul>
    </div>
    <div>
      <h2>Repairs</h2>
      <ul>
        <li><a href="repairs.html">Accident &amp; insurance repairs</a></li>
        <li><a href="repairs.html#panel">Panel beating</a></li>
        <li><a href="repairs.html#paint">Spray painting</a></li>
        <li><a href="repairs.html#hail">Hail damage repair</a></li>
        <li><a href="fleet.html">Fleet smash repairs</a></li>
        <li><a href="guarantee.html">Lifetime guarantee</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-base"><span>© 2026 Flagstaff Autobody Repair Specialists · ABN 84 812 767 033</span><span>Accredited VACC member</span></div>
</footer>
<div class="callbar"><a class="btn btn-blue" href="{PHONE_T}">{ic('phone')}Call {PHONE}</a><a class="btn btn-ghost" href="contact.html#enquiry">{ic('quote')}Enquire</a></div>
<script src="script.js" defer></script>
</body>
</html>
"""


def write(name, html):
    (SITE / name).write_text(html, encoding="utf-8")


def page_head(bay, h1, intro, img=None, alt=""):
    pic = f'<div class="ph-img"><img src="images/{img}" alt="{alt}" width="1000" height="667"></div>' if img else ""
    return f"""<section class="page-head{' has-img' if img else ''}"><div class="wrap ph-in">
  <div class="ph-text">
    <p class="bay">{bay}</p>
    <h1>{h1}</h1>
    <p class="lead">{intro}</p>
    <div class="actions"><a class="btn btn-blue" href="{PHONE_T}">{ic('phone')}Call {PHONE}</a><a class="btn btn-ghost" href="contact.html#enquiry">Send an enquiry</a></div>
  </div>{pic}
</div></section>
<div class="rule" aria-hidden="true"></div>
"""


def cta(title="Had a prang? We'll take it from here.", text="Call us and we'll organise the pick-up, the replacement car and the claim. Most repairs take less than 5 days."):
    return f"""<section class="cta-band"><div class="wrap cta-in">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="actions"><a class="btn btn-yellow" href="{PHONE_T}">{ic('phone')}Call {PHONE}</a><a class="btn btn-ghost" href="contact.html#enquiry">Send an enquiry</a></div>
</div></section>
"""


def fig(img, alt, cap, cls=""):
    return f'<figure class="shot {cls}"><img src="images/{img}" alt="{alt}" width="1000" height="667" loading="lazy"><figcaption>{cap}</figcaption></figure>'


TRUST = f"""<ul class="trust">
  <li>{ic('shield')}<span><strong>Lifetime guarantee</strong> on all our work</span></li>
  <li>{ic('star')}<span><strong>Best New Shop Victoria</strong> Australasian Panel &amp; Paint, 2012</span></li>
  <li>{ic('check')}<span><strong>Accredited VACC member</strong></span></li>
  <li>{ic('car')}<span><strong>Replacement vehicle</strong> for the whole repair</span></li>
</ul>"""

# ---------------------------------------------------------------- index
jsonld = {
    "@context": "https://schema.org", "@type": "AutoBodyShop",
    "name": "Flagstaff Autobody", "legalName": "Flagstaff Autobody Repair Specialists",
    "url": DOMAIN, "logo": DOMAIN + "images/logo.png", "image": DOMAIN + "images/og-image.jpg",
    "telephone": "+61 1300 622 120", "email": EMAIL, "faxNumber": "+61 3 9372 5844",
    "address": {"@type": "PostalAddress", "streetAddress": "330 Arden Street", "addressLocality": "Kensington",
                "addressRegion": "VIC", "postalCode": "3031", "addressCountry": "AU"},
    "areaServed": ["Melbourne", "Victoria"],
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:30", "closes": "16:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "10:30"}],
    "award": "Australasian Panel & Paint Best New Shop Victoria Award 2012",
    "sameAs": [FB, YT],
}
LD = '\n<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>"

write("index.html", head("index.html", "Flagstaff Autobody | Panel beaters &amp; smash repairs, Kensington, Melbourne",
    "Accident, insurance and fleet smash repairs from a 2-acre collision repair centre in Kensington. Free pick-up and delivery, replacement vehicle and a lifetime guarantee. Call 1300 622 120.", LD) + f"""
<section class="hero">
  <img class="hero-img" src="images/lighting-bay-finished-car.jpg" alt="A freshly repaired black sedan under the lights of the Flagstaff Autobody lighting bay" width="960" height="640" fetchpriority="high">
  <div class="wrap hero-in">
    <p class="bay">Collision repair centre · Kensington, Melbourne</p>
    <h1>Do it right.<br><span>Do it once.</span></h1>
    <p class="lead">Accident and insurance repairs for Melbourne drivers and fleets. We pick your car up, leave you a replacement car, repair it to factory specification and back it with a lifetime guarantee.</p>
    <div class="actions"><a class="btn btn-yellow btn-lg" href="{PHONE_T}">{ic('phone')}Call {PHONE}</a><a class="btn btn-ghost btn-lg" href="contact.html#enquiry">Send a repair enquiry</a></div>
    <p class="hero-hours">{ic('clock')}Mon–Fri 7:30am–4pm · Sat 8–10:30am</p>
  </div>
</section>
<div class="rule" aria-hidden="true"></div>
<section class="trust-strip"><div class="wrap">{TRUST}</div></section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="bay">Bay 01 · After an accident</p><h2>Four steps, and you hardly lose a day</h2>
    <p>Having an accident is stressful enough. We're all about making the repair as smooth and easy for you as possible.</p></div>
    <ol class="steps">
      <li><span class="n">01</span><h3>Call us</h3><p>Ring {PHONE}. We work with all insurance companies and help with the claim from the start.</p></li>
      <li><span class="n">02</span><h3>We collect it</h3><p>Free pick-up from your home, office or wherever suits, and our own tow truck if it isn't drivable.</p></li>
      <li><span class="n">03</span><h3>You keep driving</h3><p>A clean, current-model replacement car with no signage on it, for the whole time we have yours.</p></li>
      <li><span class="n">04</span><h3>Back like new</h3><p>Repaired to OEM procedures, quality-checked about a dozen times, washed, detailed and delivered back.</p></li>
    </ol>
  </div>
</section>

<section class="sec sec-dark">
  <div class="wrap split">
    <div class="split-img">{fig('do-it-right-do-it-once.jpg', 'The words Do it right, do it once painted on the paint shop wall inside the Flagstaff Autobody workshop', 'Our slogan, painted on the paint shop wall.')}</div>
    <div>
      <p class="bay">Bay 02 · The workshop</p>
      <h2>Almost 2 acres, minutes from the CBD</h2>
      <p>Flagstaff Autobody is one of the largest panel beaters in Melbourne: a large, modern, very well-equipped smash repair facility on Arden Street, Kensington. Every repair follows strict OEM procedures.</p>
      <ul class="ticks">
        <li>{ic('check')}Car-O-Liner computerised measuring benches, accurate to under a millimetre</li>
        <li>{ic('check')}PPG Envirobase waterborne paint and low-bake spray booths</li>
        <li>{ic('check')}Touchflow workshop management with quality checks at every stage</li>
        <li>{ic('check')}Secure under-roof storage and a back-to-base monitored alarm</li>
      </ul>
      <a class="link" href="about.html#workshop">Look around the workshop {ic('arrow')}</a>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="bay">Bay 03 · What we repair</p><h2>Every make and model, from hatchbacks to 4WDs</h2></div>
    <div class="svc">
      <a class="svc-card" href="repairs.html#accident"><img src="images/heavy-repair-car-o-liner-bench.jpg" alt="A car on a Car-O-Liner bench in the heavy repair area" width="1000" height="667" loading="lazy"><span class="svc-t">{ic('car')}Accident &amp; insurance repairs</span><span class="svc-d">Smash repairs for private drivers and insurers, with complete claims assistance.</span></a>
      <a class="svc-card" href="repairs.html#panel"><img src="images/car-o-liner-tool-wall.jpg" alt="The Car-O-Liner tool wall in the panel shop" width="1000" height="667" loading="lazy"><span class="svc-t">{ic('hammer')}Panel beating</span><span class="svc-d">Chassis and body realignment, panel replacement and repair back to factory shape.</span></a>
      <a class="svc-card" href="repairs.html#paint"><img src="images/spray-painter-in-booth.jpg" alt="A Flagstaff spray painter in protective gear painting a panel in the spray booth" width="1000" height="667" loading="lazy"><span class="svc-t">{ic('spray')}Spray painting</span><span class="svc-d">Electronic colour matching and PPG paint, baked and hand-polished to a factory shine.</span></a>
      <a class="svc-card" href="repairs.html#hail"><img src="images/detail-and-inspection-bay.jpg" alt="The detail and inspection bay with a car under bright lights" width="1000" height="667" loading="lazy"><span class="svc-t">{ic('hail')}Hail damage repair</span><span class="svc-d">Specialist paintless dent repair (PDR) technicians after Melbourne's storms.</span></a>
    </div>
  </div>
</section>

<section class="sec sec-concrete">
  <div class="wrap split rev">
    <div>
      <p class="bay">Bay 04 · For business</p>
      <h2>Fleet repairs that keep your drivers on the road</h2>
      <p>For more than 10 years we've repaired vehicles for some of Melbourne's most recognised companies, fleet managers and leasing companies, right through to small local businesses.</p>
      <p>Our <strong>Priority One fleet loyalty program</strong> is free to join with no contract: priority scheduling, priority access to replacement cars, free pick-up and delivery, our tow truck, and a full wash and vacuum.</p>
      <a class="btn btn-dark" href="fleet.html">Priority One fleet program {ic('arrow')}</a>
    </div>
    <div class="split-img">{fig('flagstaff-tow-truck.jpg', 'The Flagstaff Autobody company tow truck', 'Our own tow truck moves damaged cars and loan cars.')}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="bay">Bay 05 · Why Flagstaff</p><h2>What sets us apart</h2></div>
    <div class="feat">
      <div>{ic('car')}<h3>Replacement vehicle</h3><p>Small hatchbacks to large wagons, current models replaced every couple of years, and none of them carry our branding.</p></div>
      <div>{ic('truck')}<h3>Free pick-up &amp; delivery</h3><p>To and from any suburb, at your home, office or anywhere that suits your day.</p></div>
      <div>{ic('shield')}<h3>Quality assured</h3><p>Around a dozen quality inspections per job, regular training with I-CAR and PPG, and a final check before handover.</p></div>
      <div>{ic('leaf')}<h3>Environmentally friendly</h3><p>Waterborne paint, EPA-approved booths that filter the air, LED lighting and waste that's recycled.</p></div>
      <div>{ic('lock')}<h3>Safe &amp; secure</h3><p>Cars held overnight stay under roof, never on the street, on a site with a monitored alarm.</p></div>
      <div>{ic('doc')}<h3>Claims assistance</h3><p>We work with all insurance companies and look after the paperwork with you.</p></div>
    </div>
  </div>
</section>

<section class="sec sec-dark visit">
  <div class="wrap split">
    <div>
      <p class="bay">Bay 06 · Find us</p>
      <h2>330 Arden Street, Kensington</h2>
      <p>Centrally located on the fringe of Melbourne's CBD, with quick access across suburban Melbourne and into regional Victoria. Enter via Lloyd Street.</p>
      <table class="hours"><caption class="sr">Opening hours</caption>
        <tr><th scope="row">Monday–Friday</th><td>7:30am – 4:00pm</td></tr>
        <tr><th scope="row">Saturday</th><td>8:00am – 10:30am</td></tr>
        <tr><th scope="row">Sunday</th><td>Closed</td></tr>
      </table>
      <div class="actions"><a class="btn btn-yellow" href="{MAPS}">{ic('pin')}Get directions</a><a class="btn btn-ghost" href="{PHONE_T}">{ic('phone')}{PHONE}</a></div>
    </div>
    <div class="split-img">{fig('customer-office.jpg', 'The Flagstaff Autobody customer office and waiting area', 'You can tour the facility before you book: just call ahead.')}</div>
  </div>
</section>
""" + cta() + FOOT)

# ---------------------------------------------------------------- repairs
INSURERS = ["PD Insurance: Approved Partnered Repairer", "AI Holdings Insurance: Approved Partnered Repairer",
            "Wesfarmers General Insurance: Partnered Repair Network", "Lumley Insurance: Partnered Repair Network",
            "Coles Insurance: Partnered Repair Network", "RACV: Associated Repairer",
            "Suncorp Vero: Fleet Approved Repairer", "Real Insurance: Approved Partnered Repairer"]
write("repairs.html", head("repairs.html", "Accident, insurance &amp; hail repairs | Flagstaff Autobody Kensington",
    "Accident and insurance smash repairs, panel beating, spray painting and hail damage repair in Melbourne. Free pick-up and delivery and a replacement vehicle. Call 1300 622 120.") +
    page_head("Repairs · Kensington, Melbourne", "Accident &amp; insurance repairs",
              "Professional panel beating and spray painting for all of Melbourne and regional Victoria, done the way the manufacturer intended.",
              "panel-shop-hoists.jpg", "The Flagstaff panel shop with cars on hoists") + f"""
<section class="sec" id="accident">
  <div class="wrap split">
    <div>
      <p class="bay">Bay 01 · Accident repairs</p>
      <h2>We make it easy</h2>
      <p>We're all about making the experience of having your vehicle repaired after an accident as smooth and easy for you as possible. Our mobile customer service representatives pick up and deliver your vehicle to and from your home, office or any other location that's convenient.</p>
      <p>We run a large fleet of <strong>replacement vehicles</strong> that we can drop off while collecting your car, so whether it's off the road for 1 day or 10, you're not stuck on public transport or paying for taxis. If your car isn't drivable, our company tow truck can bring it in and deliver your loan car at the same time.</p>
      <p>Most repairs take less than 5 days. If you're in a hurry, ask about our <strong>Express Repairs</strong> option (limited spots each week, and only for suitable jobs).</p>
    </div>
    <aside class="panel" id="insurance">
      <h3>{ic('doc')}Insurance repairs</h3>
      <p>We work with <strong>all insurance companies</strong>, and offer complete claims assistance. We're listed with these insurers:</p>
      <ul class="plain">{''.join(f'<li>{i}</li>' for i in INSURERS)}</ul>
      <p>We're also a partnered repairer for major lease providers, fleet managers and large organisations.</p>
    </aside>
  </div>
</section>

<section class="sec sec-concrete" id="panel">
  <div class="wrap">
    <div class="sec-head"><p class="bay">Bay 02 · Panel beating</p><h2>The repair process</h2>
    <p>Our panel beaters make sure the shape, fit, function and specifications match a vehicle fresh off the factory assembly line.</p></div>
    <ol class="process">
      <li><span class="n">01</span><div><h3>Determine the damage</h3><p>Panel beaters and estimators work out the extent of the damage and the right method of repair, using current information from manufacturers, industry bodies and training organisations.</p></div></li>
      <li><span class="n">02</span><div><h3>Prepare for repairs</h3><p>Parts are stripped and stored in our electronically logged parts room with any new panels. If needed, the car moves to a Car-O-Liner measuring and aligning bench.</p></div></li>
      <li><span class="n">03</span><div><h3>Align the body and chassis</h3><p>Car-O-Liner Quick 42 benches with computerised measuring realign the body and chassis to an accuracy of less than a millimetre, back to OEM specification.</p></div></li>
      <li><span class="n">04</span><div><h3>Replace panels</h3><p>Replacement panels are bolted, or welded and bonded with automatically calibrating inverter spot welders and OEM-specified bonding agents, just as on the assembly line.</p></div></li>
      <li><span class="n">05</span><div><h3>Repair panels</h3><p>With hammer and dolly, our panel beaters finesse dents back to factory shape, with special care for high-strength steels, then apply any OEM sound deadening and anti-chip coatings.</p></div></li>
      <li><span class="n">06</span><div><h3>On to paint</h3><p>Once the damage is fixed to the job sheet, the parts that need refinishing are collected and the car moves to the paint department.</p></div></li>
    </ol>
    <div class="duo">{fig('heavy-repair-car-o-liner-bench.jpg', 'A car on a Car-O-Liner measuring bench in the heavy repair area', 'Heavy repair: Car-O-Liner measuring and aligning bench.')}{fig('light-repair-panel-shop.jpg', 'The light repair area of the panel shop with yellow bay lines', 'Light repair area of the panel shop.')}</div>
  </div>
</section>

<section class="sec" id="paint">
  <div class="wrap">
    <div class="sec-head"><p class="bay">Bay 03 · Spray painting</p><h2>The refinish process</h2>
    <p>Paint is the first thing you see, so the paint department carries a big responsibility. We use PPG's Envirobase High Performance waterborne paint, which cuts the pollutants of solvent-based products, and our painters are trained by PPG.</p></div>
    <div class="split top">
      <ol class="process compact">
        <li><span class="n">01</span><div><h3>Preparation</h3><p>Repaired parts are primed and dust-free sanded. We prepare whole panels to avoid blending the top coat into old paint, a common spot for paint to fail.</p></div></li>
        <li><span class="n">02</span><div><h3>Colour matching</h3><p>PPG's 'Spectro' electronic eye reads your existing paint and finds the closest match in the PPG database; painters then fine-tune it by hand until it's spot on.</p></div></li>
        <li><span class="n">03</span><div><h3>Colour &amp; clear coat</h3><p>In a low-bake spray booth, the painter applies the colour and then a protective clear coat, and starts the baking cycle.</p></div></li>
        <li><span class="n">04</span><div><h3>Inspect &amp; denib</h3><p>A custom-built lighting tunnel shows any imperfections, which are carefully sanded out and hand-polished to a deep, factory gloss.</p></div></li>
      </ol>
      <div class="stack">{fig('ppg-paint-mixing.jpg', 'Rows of PPG paint tins in the paint mixing room', 'PPG paint mixing room.')}{fig('paint-shop-spray-booths.jpg', 'The row of spray and prep booths in the paint shop', 'Spray booths and prep booths.')}</div>
    </div>
  </div>
</section>

<section class="sec sec-dark" id="hail">
  <div class="wrap split">
    <div>
      <p class="bay">Bay 04 · Hail damage</p>
      <h2>Hail damage repair</h2>
      <p>Melbourne has had its share of damaging storms in recent years. Flagstaff Autobody has a specialised team of <strong>paintless dent repair (PDR)</strong> technicians. PDR is a very specialised field that needs thoroughly trained technicians, and ours have worked all over the world gaining the expertise to bring your car back to new.</p>
      <p>Because the team moves with the weather, please call {PHONE} to check current availability.</p>
      <p class="note">After a hail storm, clean the car and look closely in good light before deciding it's fine: hail damage can be tricky to spot to the untrained eye.</p>
    </div>
    <div class="split-img">{fig('detail-and-inspection-bay.jpg', 'The detail and inspection bay at Flagstaff Autobody', 'Detail and inspection bay.')}</div>
  </div>
</section>
""" + cta() + FOOT)

# ---------------------------------------------------------------- fleet
write("fleet.html", head("fleet.html", "Fleet smash repairs Melbourne | Priority One | Flagstaff Autobody",
    "Priority One fleet loyalty program: priority scheduling, unbranded replacement cars, free pick-up, delivery and towing. Free to join, no contract. Flagstaff Autobody, Kensington.") +
    page_head("Fleet · Priority One", "Fleet smash repairs", "For more than 10 years we've provided fleet smash repairs to some of Melbourne's most recognised companies, from small local businesses to large corporates and fleet leasing companies.",
              "paint-shop-assembly-area.jpg", "The paint shop assembly area at Flagstaff Autobody") + f"""
<section class="sec">
  <div class="wrap split">
    <div>
      <p class="bay">Priority One · Fleet loyalty program</p>
      <h2>Free to join. No contract. No monthly fees.</h2>
      <p>Staff downtime and lost production can be a burden for any business. Priority One adds value to the unfortunate experience of a motor vehicle accident, with a service tailored to the needs of your fleet, anywhere in metropolitan Melbourne and regional Victoria.</p>
      <p>It's completely free to join and there's no contract or commitment term. Why not try us out? We're certain you'll agree we're the perfect partner to <em>take care of your business</em>.</p>
      <div class="actions"><a class="btn btn-blue" href="{PHONE_T}">{ic('phone')}Call {PHONE}</a><a class="btn btn-line" href="contact.html#enquiry">Join Priority One</a></div>
    </div>
    <div class="split-img">{fig('panel-shop-hoists.jpg', 'Cars on hoists in the Flagstaff panel shop', 'Our workflow is scheduled so large and small jobs move smoothly.')}</div>
  </div>
</section>
<section class="sec sec-concrete">
  <div class="wrap">
    <div class="sec-head"><p class="bay">Key features &amp; benefits</p><h2>What Priority One members get</h2></div>
    <div class="feat">
      <div>{ic('car')}<h3>Replacement vehicles</h3><p>No waiting lists. Unbranded, clean, current-model, well-maintained cars: not mobile billboards for us.</p></div>
      <div>{ic('clock')}<h3>Priority service</h3><p>Priority scheduling for the most efficient, timely repair we can offer.</p></div>
      <div>{ic('fleet')}<h3>Tailored service</h3><p>We fit our service to the needs and requirements of your fleet. Tell us what you need.</p></div>
      <div>{ic('truck')}<h3>Free 24hr towing</h3><p>Exclusive availability of our company tow truck when your vehicles aren't drivable (pick-up and delivery of damaged vehicles).</p></div>
      <div>{ic('arrow')}<h3>Express repairs</h3><p>For urgent timeframes, turnaround can be significantly reduced. Limited weekly spots.</p></div>
      <div>{ic('drop')}<h3>Priority One car wash</h3><p>Full internal and external wash and vacuum, windows cleaned and tyres shined.</p></div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap narrow">
    <p class="bay">Who we work with</p>
    <h2>From one ute to a national fleet</h2>
    <p>Individuals, local businesses, large and multi-site businesses, corporate organisations, insurance brokers and insurers, fleet leasing companies and fleet managers. We're equipped for everything from executive luxury vehicles to hard-working commercial vehicles and 4WDs.</p>
  </div>
</section>
""" + cta("Manage a fleet? Let's talk.", "Call us or send an enquiry and we'll set your vehicles up on Priority One. No contract, no fees.") + FOOT)

# ---------------------------------------------------------------- guarantee + FAQ
FAQ = [
    ("How do I get in contact?", f'Very easy. Call <a href="{PHONE_T}">{PHONE}</a> and have a chat with us, or <a href="contact.html#enquiry">send us a message</a>.'),
    ("How long will my car take to repair?", "Most repairs take less than 5 days. Some processes take time and can't be rushed without hurting the finished quality. Our customer service staff will give you a guide to the timeframe; if you have a deadline, ask about Express Repairs or take a replacement vehicle."),
    ("Do you offer express repairs in 1–3 days?", "Yes, there's an Express Repairs option with limited spots available, when your car's repairs are suitable. Jobs that need time-intensive processes can't use it, but we'll still repair your car in a timely manner."),
    ("Do you offer a replacement vehicle?", "Yes. There's no catch and minimal terms and conditions. Our replacement cars don't have our signage or branding on them: you'll be driving a safe, well-maintained, current-model car for the full duration of repairs."),
    ("Do you offer free pick-up and delivery?", "Yes, throughout Melbourne and into regional Victoria, and we can bring your replacement car at the same time. If your car isn't drivable we'll use our tow truck, and in most cases the towing is free to you too."),
    ("How long does it take for the paint to dry?", "It's hard and ready for general use when you get the car back: the clear coat is baked in our low-bake spray booths. It takes around 30 days to fully cure, so during that time avoid wax or sealants, automatic car washes and brushes, clean off bird droppings straight away, and keep back from vehicles that throw stones."),
    ("How do you check the quality of repairs?", "Every vehicle is tracked in the Touchflow workshop management system, with around a dozen quality checks during the repair and a final fit, function and quality check before handover. Each department checks the work coming in as well as its own work going out."),
    ("Where do you store my car?", "Every car held overnight is stored securely under roof inside our workshops, never on the street or out in the open overnight. The whole site is secured and monitored by a back-to-base alarm."),
    ("Can I inspect your facility first?", f'Yes. We know people love their cars. Call <a href="{PHONE_T}">{PHONE}</a> to make an appointment, or just call past and we\'ll happily show you through and answer your questions.'),
    ("Do you clean my car after repairs?", "Yes. Cars are pre-washed before repairs start, and at the end we thoroughly wash the outside including the door, boot and bonnet openings, vacuum and wipe the interior and shine the tyres."),
    ("What forms of payment do you accept?", "Cash, EFTPOS, Visa and Mastercard, a 30-day account (on application) and direct deposit by arrangement (well before collection, so it can clear). Any excess is paid before or on collection or delivery; accounts and other terms need to be arranged before your car is finished."),
    ("What do you do with the waste you produce?", "We use waterborne paint instead of harsh solvent-based paint, and recycle paper, cardboard, metal, plastic and paint waste and thinners through external professionals. We choose energy-efficient equipment and are moving to LED lighting."),
]
CARE = [
    ("Bird droppings", "and other surface contaminants can damage the paint. Clean them off straight away with warm soapy water and rinse with clean water."),
    ("Industrial fallout", "can build up if you park near railway lines or industrial estates. Have a detailer remove it regularly before it stains the paint."),
    ("Concrete and bitumen", "splashes can do irreparable damage. Remove them immediately, before they dry; if they've dried, get a skilled detailer to help."),
    ("Stone chips", "happen more easily on fresh paint. For the first 30 days keep further back from trucks and drive slower on unsealed roads."),
    ("Swirls and scratches", "come from dirt trapped in your sponge. Pre-soak the car, rinse the sponge often, or use a car wash that recycles water."),
]
write("guarantee.html", head("guarantee.html", "Lifetime guarantee &amp; FAQs | Flagstaff Autobody Kensington",
    "Every repair at Flagstaff Autobody comes with a lifetime guarantee for the life of the vehicle. Answers on repair times, replacement cars, paint curing, payment and more.") +
    page_head("Guarantee · FAQs", "Lifetime guarantee", "We're so confident in the quality of our work that every repair at our collision repair centre comes with a guarantee for the lifetime of the vehicle.") + f"""
<section class="sec">
  <div class="wrap split top">
    <div>
      <p class="bay">What's covered</p>
      <h2>For the life of your car</h2>
      <p>Our lifetime guarantee covers <strong>all work we perform</strong>, for the lifetime of the vehicle, including any issue relating to that work. If we haven't met your standard, we'll attend to it immediately.</p>
      <p>You're also protected by our paint supplier's guarantee, covering their product applied in our facility to their specification.</p>
      <p>Some things aren't workmanship, so they fall outside the guarantee. Here's how to avoid the most common ones.</p>
    </div>
    <div class="care">
      <h3>Looking after fresh paint</h3>
      <ul>{''.join(f'<li><strong>{a}</strong> {b}</li>' for a, b in CARE)}</ul>
    </div>
  </div>
</section>
<section class="sec sec-concrete" id="faqs">
  <div class="wrap narrow">
    <p class="bay">FAQs</p>
    <h2>Answers to your questions</h2>
    <div class="faq">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)}</div>
  </div>
</section>
""" + cta() + FOOT)

# ---------------------------------------------------------------- about + workshop
GALLERY = [
    ("lighting-bay-finished-car.jpg", "A freshly painted black sedan in the lighting bay", "Lighting bay"),
    ("detail-and-inspection-bay.jpg", "The detail and inspection bay", "Detail and inspection"),
    ("panel-beater-equipment.jpg", "Panel beating equipment and a tool chest in the panel shop", "Panel beater equipment"),
    ("heavy-repair-car-o-liner-bench.jpg", "A car on a Car-O-Liner bench in heavy repair", "Heavy repair"),
    ("workshop-floor-cleaning.jpg", "A team member cleaning the workshop floor with a scrubber", "Professional panel beaters are clean!"),
    ("light-repair-panel-shop.jpg", "The light repair area of the panel shop", "Light repair"),
    ("car-o-liner-tool-wall.jpg", "The Car-O-Liner tool wall", "Panel beating tools and equipment"),
    ("panel-shop-hoists.jpg", "Cars on hoists in the panel shop", "Heavy assembly and light repair"),
    ("paint-shop-spray-booths.jpg", "Spray booths and prep booths in the paint shop", "Spray and prep booths"),
    ("ppg-paint-mixing.jpg", "PPG paint tins in the mixing room", "Paint mixing"),
    ("spray-painter-in-booth.jpg", "A spray painter at work in the spray booth", "Spray booth"),
    ("paint-shop-assembly-area.jpg", "The paint shop assembly area", "Paint shop assembly area"),
    ("flagstaff-tow-truck.jpg", "The Flagstaff Autobody tow truck", "Company tow truck"),
    ("customer-office.jpg", "The customer office and waiting area", "Office and amenities"),
]
write("about.html", head("about.html", "About us &amp; the workshop | Flagstaff Autobody Kensington",
    "Award-winning Melbourne panel beaters and an accredited VACC member: look around our 2-acre collision repair centre on Arden Street, Kensington.") +
    page_head("About · Workshop", "About Flagstaff Autobody", "Accident repairs for Australia's largest companies, insurers and fleet managers, right through to smaller fleets and private drivers, from Kensington, on the fringe of Melbourne's CBD.",
              "workshop-floor-cleaning.jpg", "A team member cleaning the Flagstaff workshop floor") + f"""
<section class="sec">
  <div class="wrap split top">
    <div>
      <p class="bay">A word from the director</p>
      <h2>A corporate level of service with a personal feel</h2>
      <p>It's an awareness of the need for constant improvement that drives us to keep getting better at what we do. We tailor our service to your specific needs, and back it up with quality repairs from a state-of-the-art facility covering almost 2 acres.</p>
      <p>All repairs at our facility follow strict OEM procedures and come with a lifetime guarantee, to maintain the value and integrity of your vehicle or fleet.</p>
      <p class="sign">John Barry<br><small>Director, Flagstaff Autobody</small></p>
    </div>
    <div class="panel">
      <h3>{ic('star')}Our philosophy</h3>
      <p>Our vision is to produce consistently high-quality autobody repairs with efficiency not seen before. A difficult situation doesn't have to be difficult if it's managed with the respect and dignity the people involved deserve. By listening, we focus on exactly what people want and tailor our service to suit.</p>
      <ul class="ticks">
        <li>{ic('check')}Australasian Panel &amp; Paint <strong>Best New Shop Victoria</strong> Award, 2012</li>
        <li>{ic('check')}Accredited <strong>VACC</strong> member</li>
        <li>{ic('check')}Real Insurance quality repair program</li>
        <li>{ic('check')}Training with I-CAR, PPG and others</li>
      </ul>
    </div>
  </div>
</section>
<section class="sec sec-dark">
  <div class="wrap">
    <div class="sec-head"><p class="bay">If it doesn't have wheels or feet…</p><h2>…it doesn't belong on the floor</h2>
    <p>We stick to that rule 100%. Parts are stored in an electronically controlled, logged parts room, not on the floor or the back seat. The workshop gets a regimented cleaning routine that keeps it looking and working like the first day.</p></div>
    <ul class="kit">
      <li><strong>Car-O-Liner</strong><span>Computerised measuring and Quick 42 aligning benches</span></li>
      <li><strong>PPG Envirobase</strong><span>Waterborne paint and 'Spectro' colour matching</span></li>
      <li><strong>Touchflow</strong><span>Workshop management and quality control</span></li>
      <li><strong>Low-bake booths</strong><span>EPA-approved spray booths that filter the air</span></li>
    </ul>
  </div>
</section>
<section class="sec" id="workshop">
  <div class="wrap">
    <div class="sec-head"><p class="bay">The workshop</p><h2>Take a look around</h2><p>You're welcome to see it for yourself: call ahead or just call past and we'll show you through.</p></div>
    <div class="gallery">{''.join(f'<figure><img src="images/{f}" alt="{a}" width="1000" height="667" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, a, c in GALLERY)}</div>
    <figure class="pano"><img src="images/arden-street-workshop.jpg" alt="The Flagstaff Autobody building and yard on Arden Street, Kensington" width="1920" height="400" loading="lazy"><figcaption>330 Arden Street, Kensington. Enter via Lloyd Street.</figcaption></figure>
  </div>
</section>
""" + cta() + FOOT)

# ---------------------------------------------------------------- contact
AREAS = [
    ("Inner Melbourne", "Melbourne CBD, Carlton, Docklands, Parkville, South Yarra, Albert Park, St Kilda, South Melbourne, Port Melbourne, Richmond, Fitzroy, Collingwood, Abbotsford, Prahran, Toorak"),
    ("North", "Essendon, Moonee Ponds, Airport West, North Melbourne, Brunswick, Coburg, Pascoe Vale, Preston, Northcote, Reservoir, Bundoora, Heidelberg, Greensborough, Epping, Mill Park, South Morang, Craigieburn, Tullamarine, Sunbury"),
    ("East", "Hawthorn, Kew, Camberwell, Balwyn, Box Hill, Blackburn, Doncaster, Templestowe, Mitcham, Ringwood, Croydon, Wantirna, Ferntree Gully, Rowville, Lilydale, Belgrave"),
    ("South-east &amp; bayside", "Brighton, Sandringham, Bentleigh, Caulfield, Moorabbin, Cheltenham, Mentone, Chadstone, Glen Waverley, Clayton, Dandenong, Springvale, Noble Park, Narre Warren, Berwick, Cranbourne, Pakenham, Frankston, Mornington, Rosebud"),
    ("West", "Footscray, Yarraville, Maribyrnong, Sunshine, St Albans, Keilor, Taylors Lakes, Caroline Springs, Melton, Williamstown, Altona, Laverton, Point Cook, Hoppers Crossing, Werribee, Tarneit"),
]
write("contact.html", head("contact.html", "Contact Flagstaff Autobody | 330 Arden St, Kensington | 1300 622 120",
    "Call 1300 622 120 or send a repair enquiry. 330 Arden Street, Kensington VIC 3031 (enter via Lloyd St). Open Mon–Fri 7:30am–4pm, Sat 8–10:30am.") +
    page_head("Contact", "Get in touch", "Call us for the quickest answer, or send an enquiry and one of our friendly team will get back to you.") + f"""
<section class="sec">
  <div class="wrap split top">
    <div class="contact-info">
      <ul class="cards">
        <li>{ic('phone')}<div><h2>Phone</h2><p><a class="big" href="{PHONE_T}">{PHONE}</a><br>Direct <a href="{DIRECT_T}">{DIRECT}</a><br>Fax {FAX}</p></div></li>
        <li>{ic('mail')}<div><h2>Email</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></li>
        <li>{ic('pin')}<div><h2>Workshop</h2><p>330 Arden Street, Kensington VIC 3031<br><strong>Enter via Lloyd Street</strong><br><a href="{MAPS}">Get directions</a></p></div></li>
        <li>{ic('truck')}<div><h2>Deliveries</h2><p>34 Bruce Street, Kensington VIC 3031</p></div></li>
        <li>{ic('clock')}<div><h2>Opening hours</h2>
          <table class="hours light"><caption class="sr">Opening hours</caption>
            <tr><th scope="row">Monday–Friday</th><td>7:30am – 4:00pm</td></tr>
            <tr><th scope="row">Saturday</th><td>8:00am – 10:30am</td></tr>
            <tr><th scope="row">Sunday</th><td>Closed</td></tr>
          </table></div></li>
      </ul>
    </div>
    <form class="form" id="enquiry" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <h2>Send a repair enquiry</h2>
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <div class="row2">
        <label>Your name<input name="name" autocomplete="name" required></label>
        <label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
      </div>
      <label>Email<input name="email" type="email" autocomplete="email"></label>
      <div class="row2">
        <label>Vehicle (make, model, year)<input name="vehicle"></label>
        <label>Insurer (if claiming)<input name="insurer"></label>
      </div>
      <label>What can we help with?
        <select name="topic">
          <option>Accident or insurance repair</option>
          <option>Private (non-insurance) repair</option>
          <option>Hail damage</option>
          <option>Fleet repairs / Priority One</option>
          <option>Something else</option>
        </select>
      </label>
      <label>Message<textarea name="message" rows="5" placeholder="Tell us about the damage, and whether you'd like pick-up or a replacement vehicle"></textarea></label>
      <button class="btn btn-blue btn-lg" type="submit">Send enquiry {ic('arrow')}</button>
      <p class="small">We'll reply by phone or email. For anything urgent, call {PHONE}.</p>
    </form>
  </div>
</section>
<section class="sec sec-concrete" id="areas">
  <div class="wrap">
    <div class="sec-head"><p class="bay">Areas we serve</p><h2>Free pick-up and delivery across Melbourne</h2>
    <p>We cover all of Melbourne and into regional Victoria. Here are some of the suburbs we collect from and deliver to regularly.</p></div>
    <div class="areas">{''.join(f'<div><h3>{r}</h3><p>{s}</p></div>' for r, s in AREAS)}</div>
  </div>
</section>
<section class="sec">
  <div class="wrap narrow">
    <p class="bay">Feedback</p>
    <h2>Happy with your repair?</h2>
    <p>We'd appreciate a review on our <a href="{FB}">Facebook page</a> or Google. If we haven't met your expectations and you'd like to raise it with the owner, <a href="#enquiry">send us a message</a> with your contact details and we'll follow it up.</p>
  </div>
</section>
""" + FOOT)

# ---------------------------------------------------------------- thanks / 404
write("thanks.html", head("thanks.html", "Thanks for your enquiry | Flagstaff Autobody", "Thanks for contacting Flagstaff Autobody. We'll be in touch soon.") + f"""
<section class="page-head"><div class="wrap ph-in"><div class="ph-text">
  <p class="bay">Message received</p>
  <h1>Thanks, we'll be in touch</h1>
  <p class="lead">One of our team will get back to you as soon as possible during opening hours. If it's urgent, give us a call.</p>
  <div class="actions"><a class="btn btn-yellow" href="{PHONE_T}">{ic('phone')}Call {PHONE}</a><a class="btn btn-ghost" href="index.html">Back to home</a></div>
</div></div></section>
<div class="rule" aria-hidden="true"></div>
""" + FOOT)

write("404.html", head("404.html", "Page not found | Flagstaff Autobody", "Sorry, that page couldn't be found on the Flagstaff Autobody website.") + f"""
<section class="page-head"><div class="wrap ph-in"><div class="ph-text">
  <p class="bay">Error 404</p>
  <h1>That page has been towed</h1>
  <p class="lead">We couldn't find the page you were after. Try one of these instead, or give us a call.</p>
  <div class="actions"><a class="btn btn-yellow" href="index.html">Home</a><a class="btn btn-ghost" href="repairs.html">Repairs</a><a class="btn btn-ghost" href="contact.html">Contact</a></div>
</div></div></section>
<div class="rule" aria-hidden="true"></div>
""" + FOOT)

pages = ["index.html", "repairs.html", "fleet.html", "guarantee.html", "about.html", "contact.html"]
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{DOMAIN}{'' if p == 'index.html' else p}</loc></url>\n" for p in pages) + "</urlset>\n")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
print("built", len(pages) + 2, "pages")

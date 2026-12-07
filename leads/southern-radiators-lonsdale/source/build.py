#!/usr/bin/env python3
"""Build Southern Radiators site pages into ../site (run from anywhere)."""
from pathlib import Path
import json

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.southernradiators.com.au"
PHONE = "08 8382 2052"
TEL = "tel:+61883822052"
EMAIL = "sales@southernradiators.com.au"
MAPS = "https://www.google.com/maps/search/?api=1&query=Southern+Radiators+44+O%27Sullivan+Beach+Road+Lonsdale+SA+5160"
YEAR = 2026

NAV = [
    ("index.html", "Home"),
    ("air-conditioning.html", "Air conditioning"),
    ("cooling-systems.html", "Cooling systems"),
    ("heaters.html", "Heaters"),
    ("industrial.html", "Industrial"),
    ("about.html", "About"),
    ("gallery.html", "Gallery"),
    ("contact.html", "Contact"),
]

I = {  # small inline icons, one family (24px stroke)
    "phone": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
    "mail": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "pin": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
    "clock": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "arrow": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "check": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
    "snow": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v20M4.5 6.5l15 11M19.5 6.5l-15 11M9 3.5l3 2.5 3-2.5M9 20.5l3-2.5 3 2.5"/></svg>',
    "rad": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="1.5"/><path d="M8 4v16M12 4v16M16 4v16"/></svg>',
    "heat": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 20c-2-3 2-5 0-8s0-5 0-8M12 20c-2-3 2-5 0-8s0-5 0-8M16 20c-2-3 2-5 0-8s0-5 0-8"/></svg>',
    "truck": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 6h11v10H2zM13 9h4l4 4v3h-8"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/></svg>',
    "shield": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/></svg>',
}

GAUGE = '<span class="gauge" aria-hidden="true"><b>C</b><i></i><b>H</b></span>'


def img(src, alt, w=None, h=None, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<img src="images/{src}" alt="{alt}"{c}>'


def head(page, title, desc, extra=""):
    return f"""<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}/{'' if page == 'index.html' else page}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{DOMAIN}/{'' if page == 'index.html' else page}">
<meta property="og:image" content="{DOMAIN}/images/og-image.jpg">
<meta name="theme-color" content="#0c1013">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@600;700&family=Work+Sans:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="Southern Radiators &amp; Air Conditioning, home"><img src="images/logo.jpg" alt="Southern Radiators &amp; Air Conditioning" width="522" height="120"></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main">
      <ul>
{nav_items(page)}
      </ul>
    </nav>
    <a class="btn btn-call head-call" href="{TEL}">{I['phone']}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
"""


def nav_items(page):
    out = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == page else ""
        out.append(f'        <li><a href="{href}"{cur}>{label}</a></li>')
    return "\n".join(out)


FOOT = f"""</main>
<footer class="site-foot">
  <div class="fins" aria-hidden="true"></div>
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="images/logo.jpg" alt="Southern Radiators &amp; Air Conditioning" width="522" height="120" loading="lazy">
      <p>Automotive heating &amp; cooling specialists. A family business serving the South since 1970.</p>
    </div>
    <div>
      <h2 class="foot-h">Visit or call</h2>
      <ul class="foot-list">
        <li>{I['phone']}<a href="{TEL}">{PHONE}</a></li>
        <li>{I['mail']}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{I['pin']}<a href="{MAPS}">44 O&rsquo;Sullivan Beach Road,<br>Lonsdale SA 5160</a></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Shop hours</h2>
      <ul class="foot-list hours-mini">
        <li><span>Mon&ndash;Thu</span> 7.30am &ndash; 5.00pm</li>
        <li><span>Friday</span> 7.30am &ndash; 4.00pm</li>
        <li><span>Saturday</span> by prior arrangement</li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Services</h2>
      <ul class="foot-links">
        <li><a href="air-conditioning.html">Air conditioning</a></li>
        <li><a href="cooling-systems.html">Cooling systems &amp; radiators</a></li>
        <li><a href="heaters.html">Heaters &amp; climate control</a></li>
        <li><a href="industrial.html">Industrial radiators</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>&copy; {YEAR} Southern Radiators &amp; Air Conditioning, Lonsdale SA. RAA approved repairer &middot; MTA member &middot; ARC licensed.</p>
  </div>
</footer>
<a class="call-bar" href="{TEL}">{I['phone']}Call {PHONE}</a>
<script src="script.js" defer></script>
</body>
</html>
"""


def page_hero(eyebrow, h1, lead, photo=None, alt=""):
    pic = ""
    if photo:
        pic = f'<figure class="ph-photo">{img(photo, alt)}</figure>'
    return f"""<section class="page-hero{' has-photo' if photo else ''}">
  <div class="fins" aria-hidden="true"></div>
  <div class="wrap ph-in">
    <div class="ph-text">
      <p class="eyebrow">{GAUGE}{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="actions">
        <a class="btn btn-call" href="{TEL}">{I['phone']}Call {PHONE}</a>
        <a class="btn btn-ghost" href="contact.html">Send an enquiry</a>
      </div>
    </div>
    {pic}
  </div>
</section>
"""


def cta(h="Something running hot, cold or leaking?", p="Call Debbie or Dave and tell us what&rsquo;s going on. If we need to see it, we&rsquo;ll book you in."):
    return f"""<section class="cta-band">
  <div class="wrap cta-in">
    <div>
      <h2>{h}</h2>
      <p>{p}</p>
    </div>
    <div class="cta-side">
      <a class="btn btn-call btn-lg" href="{TEL}">{I['phone']}{PHONE}</a>
      <p class="cta-meta">{I['clock']}Mon&ndash;Thu 7.30&ndash;5.00 &middot; Fri 7.30&ndash;4.00</p>
      <p class="cta-meta">{I['pin']}<a href="{MAPS}">44 O&rsquo;Sullivan Beach Rd, Lonsdale</a></p>
    </div>
  </div>
</section>
"""


def ticks(items, cls="ticks"):
    return f'<ul class="{cls}">' + "".join(f"<li>{I['check']}{x}</li>" for x in items) + "</ul>"


def write(name, html):
    (SITE / name).write_text(html, encoding="utf-8")


# ---------------------------------------------------------------- index
JSONLD = {
    "@context": "https://schema.org",
    "@type": "AutoRepair",
    "name": "Southern Radiators & Air Conditioning",
    "legalName": "Southern Radiators Pty Ltd",
    "url": DOMAIN + "/",
    "logo": DOMAIN + "/images/logo.jpg",
    "image": DOMAIN + "/images/og-image.jpg",
    "telephone": "+61 8 8382 2052",
    "email": EMAIL,
    "foundingDate": "1970",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "44 O'Sullivan Beach Road",
        "addressLocality": "Lonsdale",
        "addressRegion": "SA",
        "postalCode": "5160",
        "addressCountry": "AU",
    },
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "07:30", "closes": "17:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "07:30", "closes": "16:00"},
    ],
    "paymentAccepted": "Cash, Visa, Mastercard, EFTPOS",
}

home = head("index.html",
            "Southern Radiators & Air Conditioning | Lonsdale SA, since 1970",
            "Radiators, car air conditioning and heater specialists in Lonsdale, SA. Family business serving the South since 1970. RAA approved, licensed aircon technicians. Call 08 8382 2052.",
            f'<script type="application/ld+json">{json.dumps(JSONLD)}</script>\n')
home += f"""<section class="hero">
  <div class="fins" aria-hidden="true"></div>
  <div class="wrap hero-in">
    <div class="hero-text">
      <p class="eyebrow">{GAUGE}Lonsdale &middot; Automotive heating &amp; cooling specialists</p>
      <h1>Cooling systems and auto air&nbsp;conditioning you can count&nbsp;on.</h1>
      <p class="lead">Radiators, heaters and air conditioning for cars, 4WDs, trucks, vintage cars and heavy machinery. A family business serving the South since 1970.</p>
      <div class="actions">
        <a class="btn btn-call btn-lg" href="{TEL}">{I['phone']}Call {PHONE}</a>
        <a class="btn btn-ghost" href="{MAPS}">{I['pin']}Get directions</a>
      </div>
      <p class="hero-hours">{I['clock']}<span>Open Mon&ndash;Thu 7.30am&ndash;5.00pm, Fri 7.30am&ndash;4.00pm. Saturdays by prior arrangement.</span></p>
    </div>
    <figure class="hero-photo">
      {img('shopfront.jpg', 'The Southern Radiators workshop on O’Sullivan Beach Road, Lonsdale, with the company ute out the front')}
      <figcaption><span class="since">Since <strong>1970</strong></span><span>44 O&rsquo;Sullivan Beach Road, Lonsdale</span></figcaption>
    </figure>
  </div>
</section>

<section class="trust" aria-label="Accreditations">
  <div class="wrap trust-in">
    <p>{I['shield']}<span><strong>RAA</strong> approved repairer</span></p>
    <p>{I['shield']}<span><strong>MTA</strong> member</span></p>
    <p>{I['snow']}<span><strong>Licensed</strong> aircon technicians (ARC)</span></p>
    <p>{I['rad']}<span><strong>Family run</strong> since 1970</span></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow dark">{GAUGE}What we do</p>
      <h2>Everything that keeps an engine cool and a cabin comfortable</h2>
    </div>
    <div class="svc-grid">
      <a class="svc" href="air-conditioning.html">
        {img('aircon-parts.jpg', 'Air conditioning compressor and hoses on the workbench')}
        <div class="svc-body"><h3>{I['snow']}Air conditioning</h3><p>Leak detection with UV and tracer gas, service and regas, compressors, condensers, evaporators and new hoses. Aircon fitted to vintage cars and hot rods too.</p><span class="more">Air conditioning {I['arrow']}</span></div>
      </a>
      <a class="svc" href="cooling-systems.html">
        {img('replacement-radiator.jpg', 'A new replacement radiator on the chequer-plate bench')}
        <div class="svc-body"><h3>{I['rad']}Cooling systems</h3><p>Overheating diagnosis, pressure tests, flushes and coolant changes, new and recored radiators, water pumps, hoses, fans and custom performance radiators.</p><span class="more">Cooling systems {I['arrow']}</span></div>
      </a>
      <a class="svc" href="heaters.html">
        {img('heater-dashboard-removed.jpg', 'A car with its dashboard removed to replace the heater')}
        <div class="svc-body"><h3>{I['heat']}Heaters</h3><p>Leaking heater, coolant on the carpet, a fogging windscreen? Dashboards out, heaters recored, replaced or made new, all done in house.</p><span class="more">Heaters {I['arrow']}</span></div>
      </a>
      <a class="svc" href="industrial.html">
        {img('crane.jpg', 'A yellow mobile crane in the Southern Radiators workshop')}
        <div class="svc-body"><h3>{I['truck']}Industrial</h3><p>Earthmoving, agricultural, trucks and prime movers, forklifts, mining, marine and stationary engines. No job too big or too small.</p><span class="more">Industrial {I['arrow']}</span></div>
      </a>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    <div>
      <p class="eyebrow dark">{GAUGE}Aircon done properly</p>
      <h2>We find the leak before we regas.</h2>
      <p>Aircon gas doesn&rsquo;t get used up like fuel or oil. If your system has &ldquo;run out of gas&rdquo;, it has leaked out. A cheap regas without a leak check is like pumping up a flat tyre without fixing the puncture: it costs money and the cold air doesn&rsquo;t last.</p>
      <p><a class="text-link" href="air-conditioning.html">More about our air conditioning work {I['arrow']}</a></p>
    </div>
    <ol class="steps">
      <li><strong>Find the leak.</strong> We check with UV light, and if that doesn&rsquo;t show it, we pressure test the system with tracer gas.</li>
      <li><strong>Call you first.</strong> We tell you what needs repairing and give you a quote before any work goes ahead.</li>
      <li><strong>Repair it.</strong> The leak is fixed by licensed airconditioning technicians.</li>
      <li><strong>Recharge and test.</strong> The system is recharged with the right refrigerant, then the vehicle is run and checked.</li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head row">
      <div>
        <p class="eyebrow dark">{GAUGE}Recently on the bench</p>
        <h2>From Wolseleys to Kenworths</h2>
      </div>
      <a class="text-link" href="gallery.html">See the gallery {I['arrow']}</a>
    </div>
    <div class="mosaic">
      <figure class="m-a">{img('wolseley.jpg', 'A black vintage Wolseley sedan in the workshop')}<figcaption>Wolseley</figcaption></figure>
      <figure class="m-b">{img('wolseley-radiator.jpg', 'The Wolseley’s radiator after work at Southern Radiators')}<figcaption>Wolseley radiator</figcaption></figure>
      <figure class="m-c">{img('corvette.jpg', 'A silver Corvette at the workshop')}<figcaption>Corvette</figcaption></figure>
      <figure class="m-d">{img('kenworth.jpg', 'A red Kenworth prime mover in the workshop')}<figcaption>Kenworth</figcaption></figure>
    </div>
  </div>
</section>

<section class="section dark">
  <div class="fins" aria-hidden="true"></div>
  <div class="wrap split family">
    <div>
      <p class="eyebrow">{GAUGE}Family since 1970</p>
      <h2>Started by Hans and Valerie. Still a family business.</h2>
      <p>Southern Radiators was started in 1970 by Hans and his wife Valerie. Hans still owns the business, though he&rsquo;s stepped back from the cars and the bench. Dave has been here since 1979, and Debbie, Hans&rsquo; daughter, since 1992.</p>
      <p>We&rsquo;re proud to be <strong>female friendly</strong>: our female staff don&rsquo;t just work in the office, they work on radiators too, and they&rsquo;re great at explaining radiator and car problems to people who aren&rsquo;t so car savvy.</p>
      <p><a class="text-link light" href="about.html">About us {I['arrow']}</a></p>
    </div>
    <dl class="years">
      <div><dt>1970</dt><dd>Hans &amp; Valerie open Southern Radiators</dd></div>
      <div><dt>1979</dt><dd>Dave joins the team</dd></div>
      <div><dt>1992</dt><dd>Debbie joins the family business</dd></div>
    </dl>
  </div>
</section>

<section class="section">
  <div class="wrap split also">
    <div>
      <p class="eyebrow dark">{GAUGE}Also in the workshop</p>
      <h2>The rest of what we do</h2>
      <p>Car heaters are our specialty, and we&rsquo;ll gladly help with auto airconditioning and heating problems. We&rsquo;re always smiling and friendly and happy to go out of our way to do the best possible job.</p>
    </div>
    <ul class="chips">
      <li>Recores &amp; new radiators</li><li>Changeovers</li><li>Heater removal &amp; replacement</li><li>Airconditioning repairs</li><li>Water pumps</li><li>Flush &amp; coolant changes</li><li>Supercharge batteries</li><li>Bead blasting</li><li>Aluminium welding &amp; fabrication</li><li>Soldering repairs</li><li>Corvette specialists</li>
    </ul>
  </div>
</section>
"""
home += cta() + FOOT
write("index.html", home)

# ---------------------------------------------------------------- air conditioning
p = head("air-conditioning.html", "Car Air Conditioning Repairs & Regas | Southern Radiators Lonsdale",
         "Licensed auto air conditioning repairs in Lonsdale SA: leak detection with tracer gas, service and regas, compressors, condensers and evaporators. Aircon for vintage cars and hot rods.")
p += page_hero("Air conditioning", "Auto air conditioning, fixed properly",
               "Licensed airconditioning technicians who find and fix the leak before recharging. We also fit air conditioning to unique vehicles: vintage cars, hot rods and more.",
               "aircon-parts.jpg", "Air conditioning compressor, hoses and fittings laid out on the workbench")
p += f"""<section class="section">
  <div class="wrap split">
    <div>
      <h2>What we do</h2>
      {ticks(["Leak detection", "Tracer gas leak testing", "Service and regas", "Evaporator replacement", "Compressors", "Condensers", "Evaporators", "TX valves", "Thermostats", "Make new refrigerant hoses", "Deodorise evaporators", "Aircon fitted to vintage cars &amp; hot rods"], "ticks cols")}
    </div>
    <aside class="note-card">
      <h3>{I['shield']}Licensed &amp; accredited</h3>
      <ul>
        <li>Licensed airconditioning technicians</li>
        <li>National Refrigerant Trading Authorisation</li>
        <li>ARC member (Australian Refrigeration Council)</li>
      </ul>
      <p>The national licensing system aims to cut emissions of harmful ozone-depleting and synthetic greenhouse gas refrigerants. Refrigerant is only handled by licensed technicians, our vacuum pumps, leak detectors and recovery units are serviced regularly, and audits are done at random.</p>
    </aside>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    <div>
      <p class="eyebrow dark">{GAUGE}The cheap regas trap</p>
      <h2>Aircon gas doesn&rsquo;t get used up. It leaks out.</h2>
      <p>It&rsquo;s a common belief that airconditioning gas gets used up like fuel or oil. If your system has &ldquo;run out of gas&rdquo;, it has leaked out.</p>
      <p>Lots of workshops advertise cheap regassing, but it&rsquo;s not a good option. The regas is done with no leak check, and down the track the aircon isn&rsquo;t cold anymore. It&rsquo;s like pumping up a flat tyre without fixing the puncture, and it costs money. We hear so many sad stories like this. Often the people offering it aren&rsquo;t even licensed, and use the wrong refrigerant for later-model vehicles.</p>
    </div>
    <ol class="steps">
      <li><strong>Find the leak.</strong> We check with UV light. If that doesn&rsquo;t show it, we pressure test the system with tracer gas.</li>
      <li><strong>Call you with a quote.</strong> Once the leak is found, we contact you, explain what needs repairing and quote it.</li>
      <li><strong>Repair.</strong> The repairs are done in our workshop.</li>
      <li><strong>Recharge, run and check.</strong> The system is recharged with refrigerant, then the vehicle is run and checked.</li>
    </ol>
  </div>
</section>
"""
p += cta("Aircon blowing warm?", "Call us and we&rsquo;ll find out why, then quote you before we fix it.") + FOOT
write("air-conditioning.html", p)

# ---------------------------------------------------------------- cooling
p = head("cooling-systems.html", "Radiators & Cooling System Repairs | Southern Radiators Lonsdale",
         "Radiator repairs, recores and new radiators in Lonsdale SA. Overheating diagnosis, pressure tests, flushes, water pumps and custom performance radiators for cars, 4WDs and motorbikes.")
p += page_hero("Cooling systems", "Radiators and cooling systems",
               "Overheating, leaking or just due for a flush? We look after the whole cooling system for cars, 4WDs, commercial and industrial vehicles, motorbikes and vintage cars.",
               "replacement-radiator.jpg", "A new replacement radiator on the chequer-plate bench, ready for fitting")
p += f"""<section class="section">
  <div class="wrap split">
    <div>
      <h2>Cooling system services</h2>
      {ticks(["Pressure test for leaks", "Diagnose overheating", "Cooling &amp; heating system flush, check and coolant change", "Clean out blocked radiators", "New radiators", "Recore radiators", "Repairs and modifications", "Design custom, hotrod &amp; performance radiators", "Vintage radiators"], "ticks")}
      <p class="small">We supply and fit water pumps, hoses, caps, thermostats, housings, inlet manifold gaskets, heater taps, electric fans and fan clutches, for cars, 4WD, commercial, industrial and motorbikes.</p>
    </div>
    <div class="photo-pair">
      <figure>{img('water-pump.jpg', 'A new water pump on the chequer-plate bench')}<figcaption>Water pumps</figcaption></figure>
      <figure>{img('radiator-hoses.jpg', 'Radiator hoses')}<figcaption>Hoses</figcaption></figure>
      <figure>{img('thermostat-caps-coolant.jpg', 'Thermostats, a housing, radiator caps and coolant')}<figcaption>Thermostats, caps &amp; coolant</figcaption></figure>
      <figure>{img('motorbike-radiator.jpg', 'A motorbike radiator')}<figcaption>Motorbike radiators</figcaption></figure>
    </div>
  </div>
</section>

<section class="section dark">
  <div class="fins" aria-hidden="true"></div>
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{GAUGE}Every radiator job</p>
      <h2>What happens when your radiator is fitted or serviced here</h2>
    </div>
    <ol class="flow">
      <li><span>01</span>The engine and heater are flushed thoroughly.</li>
      <li><span>02</span>The thermostat is removed to flush the motor, and tested.</li>
      <li><span>03</span>Hoses are removed and checked inside for splits and perishing.</li>
      <li><span>04</span>The cap is always checked and the overflow bottle cleaned.</li>
      <li><span>05</span>If any part is faulty, we tell you the cost before replacing it.</li>
      <li><span>06</span>The system is pressure tested, run up to operating temperature, and electric fans checked.</li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow dark">{GAUGE}Look after it</p>
      <h2>Coolant has an expiry date</h2>
      <p>Regular flushing and coolant replacement helps prevent unnecessary breakdowns and extends the life of the radiator and cooling system. Coolant does have an expiry date and can cause corrosion if it isn&rsquo;t changed at regular intervals.</p>
      <h3 class="h-sm">Brands we work with</h3>
      <p class="brands">Denso &middot; Natra &middot; Adrad &middot; Koyorad &middot; Jayrad &middot; Air Radiators &middot; Redback Radiators &middot; BEHR &middot; Nissens &middot; PWR</p>
    </div>
    <aside class="note-card">
      <h3>{I['check']}Doing it right</h3>
      <ul>
        <li>RAA approved repairer</li>
        <li>Motor Trade Association member</li>
        <li>We follow SA Water trade waste practices, with regular site compliance inspections</li>
        <li>We recycle all copper, brass, aluminium, solder, cardboard and paper</li>
      </ul>
    </aside>
  </div>
</section>
"""
p += cta("Engine running hot?", "Don&rsquo;t keep driving it. Call us and we&rsquo;ll get it checked.") + FOOT
write("cooling-systems.html", p)

# ---------------------------------------------------------------- heaters
p = head("heaters.html", "Car Heater Repairs & Replacement | Southern Radiators Lonsdale",
         "Leaking car heater? Coolant on the carpet or a fogging windscreen? Heater specialists in Lonsdale SA: dashboards removed, heaters recored, replaced or made new, all in house.")
p += page_hero("Heaters &amp; climate control", "Car heaters are our specialty",
               "Dashboards removed, heaters recored, replaced or made new. And because we&rsquo;re airconditioning specialists too, we can do the whole job in house.",
               "heater-job-dash-out.jpg", "A car interior with the dashboard taken out for a heater replacement")
p += f"""<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow dark">{GAUGE}Is your heater leaking?</p>
      <h2>The signs to look for</h2>
      <ul class="signs">
        <li>Coolant on the carpet</li>
        <li>Windscreen fogging up</li>
        <li>A coolant smell through the air vents</li>
        <li>Heater not hot, or air direction not working</li>
      </ul>
      <p>The first three are all symptoms of a leaking heater. A heater that isn&rsquo;t hot, or air direction that isn&rsquo;t working, can be fixed too.</p>
    </div>
    <div>
      <h2>How we do it</h2>
      <p>Most heater replacements mean taking the dashboard out to get to the heater, and often the airconditioner&rsquo;s refrigerant has to be taken out too. We&rsquo;re airconditioning specialists as well, so we do the whole job in house.</p>
      <p>While the heater box is out of the vehicle, we also clean and pressure test the evaporator.</p>
      {ticks(["Dashboards removed", "New heaters", "Recore heaters", "Make new heaters"], "ticks")}
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    <div class="photo-pair two">
      <figure>{img('heater-core.jpg', 'A heater core on the bench')}<figcaption>Heater core</figcaption></figure>
      <figure>{img('small-heater-core.jpg', 'A small heater core on the workbench beside a coffee mug for scale')}<figcaption>Small heater, mug for scale</figcaption></figure>
    </div>
    <div>
      <h2>Heaters on most vehicles</h2>
      <p>Basically any vehicle with a heater, including:</p>
      <ul class="chips light">
        <li>Commodores</li><li>Falcons</li><li>Magnas</li><li>Landcruisers</li><li>Swift</li><li>Focus</li><li>4WDs</li><li>Jeep Grand Cherokees</li>
      </ul>
    </div>
  </div>
</section>
"""
p += cta("Coolant on the carpet?", "Call us and we&rsquo;ll book it in for a look.") + FOOT
write("heaters.html", p)

# ---------------------------------------------------------------- industrial
p = head("industrial.html", "Industrial & Heavy Machinery Radiators | Southern Radiators Lonsdale",
         "Radiator repairs, recores and cleanouts for earthmoving, agricultural, trucks, forklifts, mining, marine and stationary engines. Southern Radiators, Lonsdale SA.")
p += page_hero("Industrial", "Heavy machinery radiators",
               "We&rsquo;re equipped to deal with heavy machinery radiators: we remove and replace radiators, and flush and check cooling systems. There&rsquo;s no job too big or too small.",
               "forklift-radiator.jpg", "A large radiator stood up in front of a yellow forklift")
p += f"""<section class="section">
  <div class="wrap">
    <div class="ind-grid">
      <div>
        <h2>Machines</h2>
        {ticks(["Earthmoving", "Tractors &amp; agricultural", "Trucks, including prime movers", "Stationary engines", "Forklifts", "Mining", "Marine"])}
      </div>
      <div>
        <h2>Work</h2>
        {ticks(["Cleanouts", "Repairs", "Recores", "Air conditioning", "Remove &amp; replace radiators", "Flush &amp; check cooling systems"])}
      </div>
      <div>
        <h2>Types</h2>
        {ticks(["Bolt-together radiators", "Solder-together radiators", "Panel radiators", "Tube stacks &amp; heat exchangers", "Intercoolers &amp; charge air coolers"])}
      </div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow dark">{GAUGE}Big jobs</p><h2>Heavy gear through the workshop</h2></div>
    <div class="strip">
      <figure>{img('crane.jpg', 'A yellow mobile crane in the workshop')}<figcaption>Mobile crane</figcaption></figure>
      <figure>{img('kenworth.jpg', 'A red Kenworth prime mover')}<figcaption>Kenworth prime mover</figcaption></figure>
      <figure>{img('engine-radiator.jpg', 'A radiator fitted to a yellow industrial engine')}<figcaption>Engine radiator</figcaption></figure>
      <figure>{img('large-industrial-radiator.jpg', 'A very large industrial radiator, taller than a person, in the workshop')}<figcaption>Large industrial core</figcaption></figure>
    </div>
  </div>
</section>
"""
p += cta("Machine down?", "Call us about removing, recoring or replacing the radiator.") + FOOT
write("industrial.html", p)

# ---------------------------------------------------------------- about
p = head("about.html", "About Us | Southern Radiators & Air Conditioning, Lonsdale",
         "A family business serving the South since 1970, started by Hans and Valerie. Female friendly, RAA approved, MTA member and licensed aircon technicians in Lonsdale SA.")
p += page_hero("About us", "Serving the South since 1970",
               "A family business with people who have been at the bench for decades, and who are always smiling, friendly and willing to go out of their way for customers.",
               "shopfront-wide.jpg", "The yellow Southern Radiators workshop with the company ute parked out the front")
p += f"""<section class="section">
  <div class="wrap split">
    <div class="prose">
      <h2>The family</h2>
      <p>Southern Radiators is a family business started in 1970 by Hans and his wife Valerie. Many people around the South know Hans. He still owns the business, but has stepped back from working on the cars and the bench.</p>
      <p>Dave has been here since 1979, and Debbie, Hans&rsquo; daughter, has been here since 1992. When you call, it&rsquo;s Debbie or Dave you&rsquo;ll talk to.</p>
      <h2>Female friendly</h2>
      <p>We&rsquo;re proud to say we&rsquo;re female friendly. We have female staff who don&rsquo;t only work in the office, they work on radiators too. They have a special touch when it comes to explaining radiator problems and car issues to people who aren&rsquo;t so car savvy.</p>
    </div>
    <dl class="years light">
      <div><dt>1970</dt><dd>Hans &amp; Valerie start Southern Radiators</dd></div>
      <div><dt>1979</dt><dd>Dave joins</dd></div>
      <div><dt>1992</dt><dd>Debbie, Hans&rsquo; daughter, joins</dd></div>
      <div><dt>Today</dt><dd>Still family owned, at 44 O&rsquo;Sullivan Beach Road</dd></div>
    </dl>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow dark">{GAUGE}Accreditations</p><h2>Approved, licensed and doing it right</h2></div>
    <div class="accred">
      <div class="acc">{img('raa-logo.jpg', 'RAA logo')}<h3>RAA approved repairer</h3></div>
      <div class="acc">{img('mta-logo.jpg', 'Motor Trade Association logo')}<h3>Motor Trade Association member</h3></div>
      <div class="acc">{img('arc-logo.jpg', 'Australian Refrigeration Council logo')}<h3>ARC member, licensed aircon technicians</h3></div>
    </div>
    {ticks(["National Refrigerant Trading Authorisation", "We follow SA Water trade waste practices, with regular site compliance inspections", "Recycling: all copper, brass, aluminium, solder, cardboard and paper"], "ticks wide")}
  </div>
</section>
"""
p += cta() + FOOT
write("about.html", p)

# ---------------------------------------------------------------- gallery
G = [
    ("shopfront.jpg", "The Southern Radiators workshop in Lonsdale with the company ute", "The workshop, Lonsdale"),
    ("wolseley.jpg", "A black vintage Wolseley sedan in the workshop", "Wolseley"),
    ("wolseley-radiator.jpg", "The Wolseley’s radiator", "Wolseley radiator"),
    ("vintage-radiator-shell.jpg", "A vintage car radiator with its chrome shell on the bench", "Vintage radiator & shell"),
    ("corvette.jpg", "A silver Corvette at the workshop", "Corvette"),
    ("kenworth.jpg", "A red Kenworth prime mover in the workshop", "Kenworth"),
    ("crane.jpg", "A yellow mobile crane in the workshop", "Mobile crane"),
    ("mining-radiator.jpg", "A large mining radiator standing upright", "Mining radiator"),
    ("concrete-pump-radiator.jpg", "A concrete pump radiator", "Concrete pump radiator"),
    ("forklift-radiator.jpg", "A large radiator in front of a yellow forklift", "Forklift radiator"),
    ("engine-radiator.jpg", "A radiator fitted to a yellow industrial engine", "Industrial engine"),
    ("large-industrial-radiator.jpg", "A very large industrial radiator in the workshop", "Large industrial core"),
    ("heater-job-dash-out.jpg", "A car with the dashboard out for a heater job", "Heater job, dash out"),
    ("heater-dashboard-removed.jpg", "A car with its dashboard removed", "Dashboard removed"),
    ("aircon-parts.jpg", "Air conditioning compressor and hoses on the bench", "Aircon parts"),
    ("small-heater-core.jpg", "A small heater core beside a coffee mug", "Small heater core"),
    ("vintage-radiator.jpg", "A small vintage radiator", "Vintage radiator"),
    ("replacement-radiator.jpg", "A new replacement radiator", "Replacement radiator"),
    ("aluminium-tank.jpg", "An aluminium radiator tank and pipe", "Aluminium work"),
    ("transmission-oil-cooler.jpg", "A transmission oil cooler kit in its box", "Transmission oil cooler"),
]
p = head("gallery.html", "Gallery | Southern Radiators & Air Conditioning, Lonsdale",
         "Photos from the Southern Radiators workshop in Lonsdale: vintage cars, Corvettes, Kenworths, cranes, mining and industrial radiators, heater and aircon jobs.")
p += f"""<section class="page-hero slim">
  <div class="fins" aria-hidden="true"></div>
  <div class="wrap ph-in">
    <div class="ph-text">
      <p class="eyebrow">{GAUGE}Gallery</p>
      <h1>From the workshop</h1>
      <p class="lead">Vintage cars, sports cars, trucks, cranes and mining gear. A few of the jobs that have come through.</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <ul class="gallery">
"""
for src, alt, cap in G:
    p += f'      <li><figure>{img(src, alt)}<figcaption>{cap}</figcaption></figure></li>\n'
p += """    </ul>
  </div>
</section>
"""
p += cta() + FOOT
write("gallery.html", p)

# ---------------------------------------------------------------- contact
p = head("contact.html", "Contact Us | Southern Radiators & Air Conditioning, Lonsdale SA",
         "Call Debbie or Dave on 08 8382 2052, email sales@southernradiators.com.au or visit 44 O'Sullivan Beach Road, Lonsdale SA. Open Mon–Thu 7.30–5.00, Fri 7.30–4.00.")
p += f"""<section class="page-hero slim">
  <div class="fins" aria-hidden="true"></div>
  <div class="wrap ph-in">
    <div class="ph-text">
      <p class="eyebrow">{GAUGE}Contact us</p>
      <h1>Talk to Debbie or Dave</h1>
      <p class="lead">The quickest way is a phone call. You&rsquo;re also welcome to email, send the form below, or drop in to the workshop.</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <a class="big-call" href="{TEL}">{I['phone']}<span><small>Call</small>{PHONE}</span></a>
      <ul class="c-list">
        <li>{I['mail']}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{I['pin']}<span>44 O&rsquo;Sullivan Beach Road<br>Lonsdale SA 5160<br><a class="text-link" href="{MAPS}">Get directions {I['arrow']}</a></span></li>
      </ul>
      <h2 class="h-sm">Shop hours</h2>
      <table class="hours">
        <tbody>
          <tr><th scope="row">Monday &ndash; Thursday</th><td>7.30am &ndash; 5.00pm</td></tr>
          <tr><th scope="row">Friday</th><td>7.30am &ndash; 4.00pm</td></tr>
          <tr><th scope="row">Saturday</th><td>By prior arrangement only</td></tr>
          <tr><th scope="row">Sunday</th><td>Closed</td></tr>
        </tbody>
      </table>
      <p class="pay">{img('payment-cards.jpg', 'Visa, Mastercard and EFTPOS')}<span>Visa, Mastercard, EFTPOS and cash all accepted.</span></p>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don&rsquo;t fill this out: <input name="bot-field"></label></p>
      <h2>Send an enquiry</h2>
      <div class="f-row">
        <label for="f-name">Your name</label>
        <input id="f-name" name="name" type="text" autocomplete="name" required>
      </div>
      <div class="f-2">
        <div class="f-row">
          <label for="f-phone">Phone</label>
          <input id="f-phone" name="phone" type="tel" autocomplete="tel" required>
        </div>
        <div class="f-row">
          <label for="f-email">Email</label>
          <input id="f-email" name="email" type="email" autocomplete="email">
        </div>
      </div>
      <div class="f-row">
        <label for="f-vehicle">Vehicle or machine <span class="opt">(make, model, year)</span></label>
        <input id="f-vehicle" name="vehicle" type="text">
      </div>
      <div class="f-row">
        <label for="f-topic">What do you need help with?</label>
        <select id="f-topic" name="topic">
          <option>Air conditioning</option>
          <option>Radiator / cooling system</option>
          <option>Heater</option>
          <option>Industrial radiator</option>
          <option>Something else</option>
        </select>
      </div>
      <div class="f-row">
        <label for="f-msg">Message</label>
        <textarea id="f-msg" name="message" rows="5" required></textarea>
      </div>
      <button class="btn btn-call" type="submit">Send enquiry {I['arrow']}</button>
    </form>
  </div>
</section>
"""
p += FOOT
write("contact.html", p)

# ---------------------------------------------------------------- thanks / 404
for name, title, desc, h1, lead in [
    ("thanks.html", "Thanks for your enquiry | Southern Radiators", "Thanks for contacting Southern Radiators & Air Conditioning in Lonsdale SA.",
     "Thanks, we&rsquo;ve got your message", "Debbie or Dave will get back to you during shop hours. If it&rsquo;s urgent, give us a call."),
    ("404.html", "Page not found | Southern Radiators", "That page couldn't be found on the Southern Radiators & Air Conditioning website.",
     "That page has overheated", "We can&rsquo;t find the page you were after. Try the home page, or give us a call."),
]:
    p = head(name, title, desc)
    p += f"""<section class="page-hero slim tall">
  <div class="fins" aria-hidden="true"></div>
  <div class="wrap ph-in">
    <div class="ph-text">
      <p class="eyebrow">{GAUGE}Southern Radiators</p>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="actions">
        <a class="btn btn-call" href="{TEL}">{I['phone']}Call {PHONE}</a>
        <a class="btn btn-ghost" href="index.html">Back to home</a>
      </div>
    </div>
  </div>
</section>
"""
    p += FOOT
    write(name, p)

# ---------------------------------------------------------------- sitemap / robots
pages = ["", "air-conditioning.html", "cooling-systems.html", "heaters.html", "industrial.html", "about.html", "gallery.html", "contact.html"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for pg in pages:
    sm += f"  <url><loc>{DOMAIN}/{pg}</loc></url>\n"
sm += "</urlset>\n"
write("sitemap.xml", sm)
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
write("script.js", "(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');if(!b||!n)return;b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus()}})})();\n")
print("built", len(list(SITE.glob('*.html'))), "pages")

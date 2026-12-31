#!/usr/bin/env python3
"""Generates site/*.html from shared header/footer. Juno's helper, not deployed."""
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://rightchoiceautomotive.com.au/"
PHONE = "(07) 3892 5659"
TEL = "tel:+61738925659"
EMAIL = "mechanic@rightchoiceautomotive.com.au"
EMAILW = "mechanic@<wbr>rightchoiceautomotive.com.au"
MAPS = "https://www.google.com/maps/search/?api=1&query=Right+Choice+Automotive+42+Walker+Street+Tennyson+QLD+4105"

I = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13l2 2 4-4"/>',
 "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 "disc": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3"/>',
 "wheel": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 8V3M8.5 14 4.5 17M15.5 14l4 3"/>',
 "steer": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2"/><path d="M3.5 10h17M12 14v7"/>',
 "truck": '<path d="M2 6h11v10H2zM13 9h5l3 4v3h-8z"/><circle cx="6" cy="17.5" r="2"/><circle cx="17" cy="17.5" r="2"/>',
 "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',
 "drop": '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
 "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0M16 5a3 3 0 0 1 0 6M21 20a5 5 0 0 0-4-5"/>',
}

def ic(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'

TICK = '<svg class="tick" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12.5c2.6 1 4.4 2.7 6 5.5C11 10.5 16 5.5 22 3c-5 4-9 9.5-12.6 18-2-3.6-4.6-6-7.4-8.5z"/></svg>'

NAV = [("index.html", "Home"), ("services.html", "Repairs &amp; RWC"), ("servicing.html", "Servicing"),
       ("fleet.html", "Fleet"), ("contact.html", "Contact")]


def head(file, title, desc):
    url = DOMAIN + ("" if file == "index.html" else file)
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
<meta property="og:image" content="{DOMAIN}images/og-image.png">
<meta name="theme-color" content="#1c3778">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Kanit:ital,wght@1,700&amp;family=Albert+Sans:wght@400;600&amp;display=swap">
<link rel="stylesheet" href="styles.css">
'''


def header(file):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == file else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="logo" href="index.html"><img src="images/logo.png" alt="Right Choice Automotive, home" width="535" height="168" fetchpriority="high"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{items}</ul></nav>
    <a class="btn btn-red head-call" href="{TEL}">{ic("phone")}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
'''


def footer():
    return f'''</main>
<section class="cta-band">
  <div class="wrap cta-in">
    <div>
      <h2>Bring it in, or book a time that suits you.</h2>
      <p>Stop by for an estimate, or call or email to schedule your car, truck or diesel in.</p>
    </div>
    <div class="cta-btns"><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a><a class="btn btn-line btn-lg" href="mailto:{EMAIL}">{ic("mail")}<span>Email us</span></a></div>
  </div>
</section>
<footer class="site-foot">
  <div class="wrap foot-in">
    <div class="foot-brand">
      <p class="foot-name">Right Choice Automotive</p>
      <p>Family owned and operated car, truck and diesel repairs in Tennyson, Brisbane.</p>
    </div>
    <div>
      <h2 class="foot-h">Visit</h2>
      <p>Unit 21 / 42 Walker Street<br>Tennyson QLD 4105</p>
      <p><a href="{MAPS}" rel="noopener">Get directions</a></p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <p><a href="{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAILW}</a></p>
      <p>Mon to Fri, 9am to 5pm</p>
    </div>
    <div>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-nav">{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
    </div>
  </div>
  <div class="wrap foot-base"><p>&copy; 2026 Right Choice Automotive &middot; ABN 49 095 983 841</p></div>
</footer>
<div class="callbar"><a href="{TEL}">{ic("phone")}<span>Call now</span></a><a href="mailto:{EMAIL}">{ic("mail")}<span>Email</span></a></div>
<script src="script.js" defer></script>
</body>
</html>
'''


def page(file, title, desc, body, extra_head=""):
    (SITE / file).write_text(head(file, title, desc) + extra_head + "</head>\n" + header(file) + body + footer(), "utf-8")


def ticks(items, cls="ticks"):
    return f'<ul class="{cls}">' + "".join(f"<li>{TICK}<span>{x}</span></li>" for x in items) + "</ul>"


def kicker(n, text):
    return f'<p class="kicker"><span class="box" aria-hidden="true">{TICK}</span>{text}</p>'


# ---------------------------------------------------------------- index
LD = {
    "@context": "https://schema.org", "@type": "AutoRepair", "name": "Right Choice Automotive",
    "description": "Family owned and operated car repair facility in Tennyson, Brisbane: same day safety certificates (RWC), servicing, EFI diagnostics, clutch and brake repairs, steering and suspension, tyres and fleet servicing for petrol and diesel cars and trucks.",
    "url": DOMAIN, "image": DOMAIN + "images/og-image.png", "logo": DOMAIN + "images/logo.png",
    "telephone": "+61738925659", "email": EMAIL, "taxID": "49 095 983 841",
    "address": {"@type": "PostalAddress", "streetAddress": "Unit 21 / 42 Walker Street", "addressLocality": "Tennyson",
                "addressRegion": "QLD", "postalCode": "4105", "addressCountry": "AU"},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "17:00"}],
    "areaServed": ["Tennyson", "Yeronga", "Brisbane"],
}

INSPECT = ["Vehicle identification", "Tyres, wheels and brakes", "Steering and suspension", "Engines and drivelines",
           "Body rust or damage", "Windscreen and windows", "Lights and electrical components", "Seats and restraints",
           "Exhaust emissions", "Road test"]

card = "".join(f'<li>{TICK}<span>{x}</span></li>' for x in INSPECT[:7])

index_body = f'''<section class="hero">
  <svg class="swoosh" viewBox="0 0 600 400" aria-hidden="true"><path d="M0 170c70 25 120 70 160 150C260 140 420 40 600 0 470 70 330 190 205 400 150 300 80 230 0 170z"/></svg>
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow">Family owned &middot; Tennyson, Brisbane</p>
      <h1>A complete car repair facility for cars, trucks and&nbsp;diesels.</h1>
      <p class="lede">We diagnose, repair, service and maintain domestic, import and European vehicles, petrol and diesel, all serviced by qualified technicians. Same day roadworthies, and now servicing fleet accounts.</p>
      <div class="hero-btns"><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a><a class="btn btn-navy-line btn-lg" href="services.html#rwc">Same day RWC</a></div>
      <ul class="hero-meta"><li>{ic("clock")}Mon to Fri, 9am to 5pm</li><li>{ic("pin")}42 Walker Street, Tennyson</li></ul>
    </div>
    <aside class="check-panel" aria-label="What our safety certificate inspection covers">
      <div class="check-card">
        <p class="check-top"><span>Safety certificate</span><span class="stamp">Same day</span></p>
        <p class="check-title">Inspection includes</p>
        <ul class="check-list">{card}</ul>
        <a class="more" href="services.html#rwc">See the full checklist {ic("arrow")}</a>
      </div>
    </aside>
  </div>
</section>

<section class="strip" aria-label="Why drivers choose us">
  <div class="wrap"><ul>
    <li>{ic("users")}<span><strong>Family owned</strong> and operated</span></li>
    <li>{ic("shield")}<span><strong>Qualified</strong>, technically trained staff</span></li>
    <li>{ic("drop")}<span><strong>Petrol &amp; diesel</strong>, cars and trucks</span></li>
    <li>{ic("doc")}<span><strong>Extended warranties</strong> honoured</span></li>
  </ul></div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      {kicker(1, "What we do")}
      <h2>Repairs, servicing and roadworthies under one roof.</h2>
      <p>We have a firm commitment to service and quality repair, and can quickly and accurately diagnose most problems while you wait.</p>
    </div>
    <div class="svc-grid">
      <a class="svc" href="services.html#rwc">{ic("doc", "i svc-i")}<h3>Same day RWC</h3><p>On-site Queensland safety certificates and pre-purchase inspections, with a detailed condition report.</p><span class="more">Safety certificates {ic("arrow")}</span></a>
      <a class="svc" href="servicing.html">{ic("wrench", "i svc-i")}<h3>Servicing &amp; packages</h3><p>Bronze, Silver and Gold service packages, from an oil change to a full inspection with plugs and filters.</p><span class="more">Servicing {ic("arrow")}</span></a>
      <a class="svc" href="services.html#efi">{ic("chip", "i svc-i")}<h3>EFI service &amp; tune-ups</h3><p>The latest EFI computer diagnostic equipment, plus ultrasonic fuel injector testing and cleaning.</p><span class="more">EFI diagnostics {ic("arrow")}</span></a>
      <a class="svc" href="services.html#brakes">{ic("disc", "i svc-i")}<h3>Clutch &amp; brake repairs</h3><p>Complete clutch service, brake pads, disc and drum machining, brake testing and hose manufacture on site.</p><span class="more">Clutch and brakes {ic("arrow")}</span></a>
      <a class="svc" href="services.html#steering">{ic("steer", "i svc-i")}<h3>Steering &amp; suspension</h3><p>Suspension checks, a full under body diagnosis, wheel alignments and balancing.</p><span class="more">Steering and suspension {ic("arrow")}</span></a>
      <a class="svc" href="services.html#tyres">{ic("wheel", "i svc-i")}<h3>Tyres</h3><p>A large range of tyres in stock, from Bridgestone and Kumho to Nexen, Kenda and more.</p><span class="more">Tyres {ic("arrow")}</span></a>
    </div>
  </div>
</section>

<section class="section about-band">
  <div class="wrap about-in">
    <div class="about-copy">
      {kicker(2, "About us")}
      <h2>Respect, honesty and work that leaves in proper order.</h2>
      <p>Right Choice Automotive is a family owned and operated business that has been servicing the Yeronga area and surrounding suburbs for over 15 years.</p>
      <p>We have stayed in business by treating our customers with respect and honesty. We complete quality car repairs quickly and efficiently, and honour extended car and truck warranties, with the satisfaction that your vehicle will leave Right Choice Automotive in proper working order. We are confident you will return because of our customer service and workmanship.</p>
      <p>Only qualified and technically trained staff carry out the repairs and maintenance on your vehicle.</p>
    </div>
    <div class="about-side">
      <div class="quote-box">
        <p class="qb-title">Before we start any extra work</p>
        <p>If our inspection finds something else your vehicle needs, we give you a quotation first. We only go ahead with additional work with your consent.</p>
      </div>
      <div class="fleet-box">
        {ic("truck", "i fb-i")}
        <p class="qb-title">Running a fleet?</p>
        <p>Fleet labour rates, priority scheduling, wholesale tyre pricing and an easy, no-hassle account setup.</p>
        <a class="more more-light" href="fleet.html">Fleet accounts {ic("arrow")}</a>
      </div>
    </div>
  </div>
</section>

<section class="section visit">
  <div class="wrap visit-in">
    <div>
      {kicker(3, "Find us")}
      <h2>We&rsquo;ve moved to Walker Street, Tennyson.</h2>
      <p>Bring your car, truck or diesel in for estimates, repairs and maintenance. If you prefer an appointment, call or email us to schedule a time that is convenient for you.</p>
      <a class="btn btn-navy" href="{MAPS}" rel="noopener">{ic("pin")}<span>Get directions</span></a>
    </div>
    <dl class="visit-card">
      <div><dt>{ic("pin")}Address</dt><dd>Unit 21 / 42 Walker Street<br>Tennyson QLD 4105</dd></div>
      <div><dt>{ic("phone")}Phone</dt><dd><a href="{TEL}">{PHONE}</a></dd></div>
      <div><dt>{ic("mail")}Email</dt><dd><a href="mailto:{EMAIL}">{EMAILW}</a></dd></div>
      <div><dt>{ic("clock")}Hours</dt><dd>Monday to Friday, 9am to 5pm<br>Saturday and Sunday closed</dd></div>
    </dl>
  </div>
</section>
'''
page("index.html", "Right Choice Automotive | Mechanic &amp; Same Day RWC, Tennyson QLD",
     "Family owned car, truck and diesel repairs in Tennyson, Brisbane. Same day safety certificates, servicing, EFI, clutch, brakes, tyres and fleet work. Ph (07) 3892 5659.",
     index_body, f'<script type="application/ld+json">{json.dumps(LD)}</script>\n')

# ---------------------------------------------------------------- services
services_body = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Repairs &amp; RWC</p>
    <h1>Safety certificates, diagnostics and repairs.</h1>
    <p class="lede">Only qualified and technically trained staff work on your vehicle. We can quickly and accurately diagnose most problems while you wait.</p>
    <nav class="jump" aria-label="On this page"><a href="#rwc">Same day RWC</a><a href="#efi">EFI &amp; tune-ups</a><a href="#brakes">Clutch &amp; brakes</a><a href="#steering">Steering &amp; suspension</a><a href="#tyres">Tyres</a></nav>
  </div>
</section>

<section class="section" id="rwc">
  <div class="wrap split">
    <div>
      {kicker(1, "Same day RWC")}
      <h2>Queensland safety certificates (roadworthy).</h2>
      <p>Safety certificates are a Queensland Government requirement when you are:</p>
      {ticks(["Selling a registered vehicle in Queensland", "Transferring registration to a new owner", "Transferring registration from another state to Queensland", "Re-registering an unregistered vehicle"])}
      <p>Right Choice Automotive offers on-site safety certificates that are independent and thorough. We provide a detailed condition report on your vehicle, including any defects and work required.</p>
      <ul class="pills"><li>Queensland safety certificates</li><li>Pre-purchase inspections</li><li>Car and vehicle inspections</li><li>Same day service</li></ul>
      <p class="note">Our fully qualified mechanics will come to you. Call {PHONE} to arrange it.</p>
    </div>
    <div class="check-card check-card-lg">
      <p class="check-top"><span>Safety certificate</span><span class="stamp">Same day</span></p>
      <p class="check-title">Inspection includes</p>
      <ul class="check-list">{"".join(f"<li>{TICK}<span>{x}</span></li>" for x in ["Vehicle identification", "Tyres, wheels and brakes", "Steering and suspension", "Engines and drivelines", "Body rust or damage", "Windscreen and windows", "Lights and electrical components", "Road test", "Vehicle modifications", "Exhaust emissions", "Hand brake test", "Seats and restraints"])}</ul>
    </div>
  </div>
</section>

<section class="section alt" id="efi">
  <div class="wrap">
    <div class="sec-head">
      {kicker(2, "EFI service &amp; tune-ups")}
      <h2>The service of a specialist EFI centre.</h2>
      <p>This workshop is equipped with the latest EFI computer diagnostic equipment. We can accurately diagnose and repair any EFI problem to restore the power and economy of your vehicle.</p>
    </div>
    <div class="cols3">
      <div class="col">
        <h3>Fuel injector cleaning</h3>
        <p>As part of our EFI diagnostic service we test and clean petrol fuel injectors, finding leaky injectors, poor spray patterns, electronically or mechanically damaged injectors, weak return springs, annular bore and solenoid winding differences and more.</p>
      </div>
      <div class="col">
        <h3>How we clean them</h3>
        <p>Our injector cleaning equipment pulses injectors at up to 9,900 pulses per minute, the range needed to test the latest engines. Cleaning is ultrasonic, in a mild detergent-type fluid that is non-toxic and environmentally sound.</p>
      </div>
      <div class="col">
        <h3>Why clean injectors?</h3>
        <p>Each time you stop a hot engine, a little residue adds to the build-up on the injectors. Over time it reduces fuel flow and disrupts the spray pattern, so the engine runs lean, causing flat spots and hesitation. Fuel detergents can only do so much.</p>
      </div>
    </div>
    <div class="facts">
      <p class="facts-title">Things you need to know</p>
      {ticks(["Injectors contaminated at the seat will drip or spray when the computer thinks they are closed.", "There are over 30 different configurations of electronic injectors on the market.", "Some engines reach 7,000 to 7,500 RPM, so test equipment needs that range to find difficult problems.", "Some inferior EFI equipment can attack the alloy components in modern injectors.", "Carbon deposits only 0.5 microns thick can cut an injector&rsquo;s flow by up to 25%, causing rough idle, poor acceleration and poor fuel economy."])}
    </div>
  </div>
</section>

<section class="section" id="brakes">
  <div class="wrap">
    <div class="sec-head">
      {kicker(3, "Clutch &amp; brake repairs")}
      <h2>Clutches and brakes, diagnosed properly and fixed on site.</h2>
    </div>
    <div class="cols2">
      <div>
        <h3>Clutch repairs</h3>
        <p>Your vehicle may need a clutch repair if the pedal goes to the floor, it&rsquo;s hard to get into gear, it&rsquo;s leaking fluid, the revs keep climbing, you lose acceleration, the car won&rsquo;t move when you let the clutch out, or the clutch slips while driving. We have the expertise to diagnose the problem and the equipment to get your clutch working properly again.</p>
        <p class="sub">Our complete clutch service covers repair or replacement of:</p>
        <ul class="pills"><li>Master cylinder</li><li>Flywheel</li><li>Clutch bearing</li><li>Slave cylinder</li><li>Clutch cable</li><li>Clutch kit</li></ul>
      </div>
      <div>
        <h3>Brake service and repairs</h3>
        <p>A well serviced vehicle includes safe brakes. Whenever we service your vehicle we check and report on the condition of your brakes. Have them checked as soon as possible if you notice squealing, losing grip on the road, pulling to the left or right, a low, hard or spongy pedal, steering shudder, or longer stopping distances.</p>
        <p>Our brake service includes replacing brake pads, machining disc rotors and drums, and brake testing. We have the equipment to do all brake repairs on site, including a brake lathe, an on-car brake lathe and brake hose manufacture.</p>
      </div>
    </div>
  </div>
</section>

<section class="section alt" id="steering">
  <div class="wrap split split-even">
    <div>
      {kicker(4, "Steering &amp; suspension")}
      <h2>Have your suspension checked at least once a year.</h2>
      <p>Worn or damaged suspension components can cause pulling, erratic steering, excessive tyre wear and poor handling. Our servicing also includes a full under body diagnosis, to make sure there is no major damage underneath your vehicle.</p>
    </div>
    <div class="panel-navy">
      <h3>Wheel alignments &amp; balancing</h3>
      <p>Alignments and balancing reduce tyre wear and improve fuel economy, handling, safety and driving enjoyment. Using the latest wheel alignment technology, we recommend a wheel alignment every six months.</p>
    </div>
  </div>
</section>

<section class="section" id="tyres">
  <div class="wrap">
    <div class="sec-head">
      {kicker(5, "Tyres")}
      <h2>A large range of tyres in stock.</h2>
      <p>We also do wheel alignments and balancing, and fleet customers get wholesale tyre pricing.</p>
    </div>
    <ul class="brands"><li>Bridgestone</li><li>Kumho</li><li>Nexen</li><li>Kenda</li><li>Nankang</li><li>Achilles</li><li>Federal</li><li>Hercules</li><li>Neuton</li></ul>
  </div>
</section>
'''
page("services.html", "Same Day RWC, EFI, Clutch &amp; Brake Repairs | Right Choice Automotive",
     "Queensland safety certificates the same day, pre-purchase inspections, EFI diagnostics and injector cleaning, clutch and brake repairs, steering, suspension and tyres in Tennyson.",
     services_body)

# ---------------------------------------------------------------- servicing
silver = ["Engine flush", "Change engine oil and oil filter", "Fuel treatment", "Full vehicle inspection and report",
          "Inspect fuel filter, air filter, belts (external belts only) and braking system",
          "Adjust handbrake, tyre pressures and rotate tyres", "Inspect and top up all fluids if needed",
          "Cooling system inspection", "Lights, wipers, battery and electrical check", "Road test"]
bronze = ["Change oil and oil filter (up to 5L of oil)", "Visual inspection of vehicle", "Check tyre pressures",
          "Check condition of fluids", "Light inspection", "Road test"]
gold_extra = ["Replace air filter", "Replace fuel filter", "Replace standard spark plugs (platinum and iridium not included)"]

servicing_body = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Servicing</p>
    <h1>Service packages to keep you safely on the road.</h1>
    <p class="lede">Pick the level your car needs. Every package finishes with a road test, and nothing extra is done without your OK.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="packs">
      <article class="pack pack-bronze">
        <p class="pack-tier">Bronze</p>
        <h2>Oil change &amp; check</h2>
        {ticks(bronze)}
      </article>
      <article class="pack pack-silver">
        <p class="pack-tier">Silver</p>
        <h2>Full maintenance service</h2>
        {ticks(silver)}
      </article>
      <article class="pack pack-gold">
        <p class="pack-tier">Gold</p>
        <h2>Silver, plus filters &amp; plugs</h2>
        <p class="pack-inc">Everything in Silver, and:</p>
        {ticks(gold_extra)}
      </article>
    </div>
    <p class="center-cta">Call <a href="{TEL}">{PHONE}</a> or <a href="contact.html">ask for a free quote online</a>.</p>
  </div>
</section>

<section class="section alt">
  <div class="wrap split split-even">
    <div>
      {kicker(1, "Customer information")}
      <h2>Extra work only ever goes ahead with your consent.</h2>
      <p>Our inspection may show your vehicle needs extra work. We will give you a quotation for any additional work or parts that your vehicle needs, or that we suggest for safe and reliable motoring, and we only go ahead with your consent.</p>
    </div>
    <div class="panel-navy">
      <h3>Good to know</h3>
      <p>Imported, commercial or diesel vehicles may cost more, and full synthetic oils incur a surcharge. We will let you know if this applies.</p>
    </div>
  </div>
</section>
'''
page("servicing.html", "Car Servicing Packages: Bronze, Silver, Gold | Right Choice Automotive",
     "Bronze, Silver and Gold car service packages in Tennyson, Brisbane: oil and filter, full vehicle inspection, fluids, cooling, electrical, filters, spark plugs and road test.",
     servicing_body)

# ---------------------------------------------------------------- fleet
groups = {
    "Engine performance": ["Batteries", "Tune ups", "Starters", "Alternators", "Spark plugs", "Check engine light", "Computerised diagnostics and repair", "Water pumps", "Thermostats", "Radiators", "Transmission coolers", "Ignition", "Fuel economy", "Fuel injection service"],
    "Suspension &amp; driveline": ["Car alignments", "Shocks", "Struts", "CV boots and joints", "Uni joints", "Clutch repair", "Axles", "Rack and pinion steering", "Front, rear and four wheel drive"],
    "Maintenance": ["Oil and filter changes", "Battery service", "Transmission service", "Brake service", "Belts", "Hoses", "Fluid flushes", "Power steering fluid", "Headlights and lamps", "Wiper blades"],
    "Air conditioning &amp; transmissions": ["A/C service and repair", "Compressors", "Heating system repair", "Transmission service and repair", "Transmission fluid", "Automatic transmission repair", "Manual transmissions", "Head gaskets", "Valve cover gaskets", "Valve adjustments", "Intake manifolds"],
    "Engine repair": ["Engine rebuilds", "Engine replacement", "Oil pans", "Timing belts", "Power steering service", "Differential repair", "Drive shaft replacement"],
    "Exhaust &amp; brakes": ["Mufflers", "Exhaust leaks", "Exhaust pipes", "Complete brake systems", "Brake pads", "Drums and rotors", "Master cylinders", "Wheel cylinders", "Brake calipers"],
}
gl = "".join(f'<div class="grp"><h3>{k}</h3><ul>' + "".join(f"<li>{x}</li>" for x in v) + "</ul></div>" for k, v in groups.items())

fleet_body = f'''<section class="page-hero page-hero-navy">
  <div class="wrap">
    <p class="eyebrow">Fleet work &amp; servicing</p>
    <h1>Fleet accounts without the hassle.</h1>
    <p class="lede">Cars and trucks, petrol and diesel, domestic, import and European, serviced by qualified technicians. Setting up an account is easy.</p>
    <div class="hero-btns"><a class="btn btn-yellow btn-lg" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a><a class="btn btn-line btn-lg" href="mailto:{EMAIL}?subject=Fleet%20account">{ic("mail")}<span>Email about an account</span></a></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      {kicker(1, "What fleet customers get")}
      <h2>Priority, fair rates and wholesale tyres.</h2>
    </div>
    <ul class="perks">
      <li>{TICK}<span><strong>Priority scheduling</strong> and priority service</span></li>
      <li>{TICK}<span><strong>Fleet labour rates</strong></span></li>
      <li>{TICK}<span><strong>Easy, no-hassle</strong> account setup</span></li>
      <li>{TICK}<span><strong>Wholesale tyre pricing</strong></span></li>
      <li>{TICK}<span><strong>Same day RWC</strong></span></li>
      <li>{TICK}<span><strong>Qualified technicians</strong></span></li>
      <li>{TICK}<span><strong>Free fluid top ups</strong> and air pressure checks</span></li>
      <li>{TICK}<span><strong>Your employees get the fleet labour rate</strong> on their personal vehicles</span></li>
    </ul>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="sec-head">
      {kicker(2, "Fleet work we do")}
      <h2>Everything from batteries to engine rebuilds.</h2>
    </div>
    <div class="groups">{gl}</div>
  </div>
</section>
'''
page("fleet.html", "Fleet Servicing &amp; Repairs, Brisbane | Right Choice Automotive",
     "Fleet accounts in Tennyson, Brisbane: priority scheduling, fleet labour rates, wholesale tyre pricing and easy setup. Servicing and repairs for petrol and diesel cars and trucks.",
     fleet_body)

# ---------------------------------------------------------------- contact
contact_body = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Contact</p>
    <h1>Call, email or drop in to Walker Street.</h1>
    <p class="lede">For a quote, a booking or a same day roadworthy, the quickest way is to call us on <a href="{TEL}">{PHONE}</a>.</p>
  </div>
</section>

<section class="section">
  <div class="wrap contact-in">
    <dl class="visit-card">
      <div><dt>{ic("phone")}Phone</dt><dd><a href="{TEL}">{PHONE}</a></dd></div>
      <div><dt>{ic("mail")}Email</dt><dd><a href="mailto:{EMAIL}">{EMAILW}</a></dd></div>
      <div><dt>{ic("pin")}Workshop</dt><dd>Unit 21 / 42 Walker Street<br>Tennyson QLD 4105<br><a href="{MAPS}" rel="noopener">Get directions</a></dd></div>
      <div><dt>{ic("clock")}Hours</dt><dd><table class="hours"><tr><th scope="row">Mon to Fri</th><td>9am to 5pm</td></tr><tr><th scope="row">Sat &amp; Sun</th><td>Closed</td></tr></table></dd></div>
    </dl>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <h2>Ask for a free quote</h2>
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <div class="f-row">
        <p><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></p>
        <p><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></p>
      </div>
      <p><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></p>
      <div class="f-row">
        <p><label for="f-vehicle">Vehicle (make, model, year)</label><input id="f-vehicle" name="vehicle" type="text"></p>
        <p><label for="f-job">What do you need?</label><select id="f-job" name="job"><option>Same day RWC / safety certificate</option><option>Service package</option><option>Repair or diagnosis</option><option>Tyres or wheel alignment</option><option>Fleet account</option><option>Something else</option></select></p>
      </div>
      <p><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="5"></textarea></p>
      <button class="btn btn-red btn-lg" type="submit">Send enquiry</button>
    </form>
  </div>
</section>
'''
page("contact.html", "Contact Right Choice Automotive | Walker Street, Tennyson QLD",
     "Contact Right Choice Automotive, Unit 21 / 42 Walker Street, Tennyson QLD 4105. Phone (07) 3892 5659 or email for a quote, booking or same day safety certificate.",
     contact_body)

page("thanks.html", "Thanks for your enquiry | Right Choice Automotive",
     "Thanks for contacting Right Choice Automotive in Tennyson. We will get back to you soon.",
     f'''<section class="page-hero page-short">
  <div class="wrap">
    <p class="eyebrow">Message sent</p>
    <h1>Thanks, we&rsquo;ve got your enquiry.</h1>
    <p class="lede">We&rsquo;ll get back to you as soon as we can. If it&rsquo;s urgent, call us on <a href="{TEL}">{PHONE}</a>.</p>
    <p><a class="btn btn-navy" href="index.html">Back to the home page</a></p>
  </div>
</section>
''')

page("404.html", "Page not found | Right Choice Automotive",
     "Sorry, that page could not be found on the Right Choice Automotive website.",
     f'''<section class="page-hero page-short">
  <div class="wrap">
    <p class="eyebrow">Error 404</p>
    <h1>Sorry, that page isn&rsquo;t here.</h1>
    <p class="lede">It may have moved when we updated our website. Try one of these instead, or call us on <a href="{TEL}">{PHONE}</a>.</p>
    <p class="hero-btns"><a class="btn btn-navy" href="index.html">Home</a><a class="btn btn-navy-line" href="services.html">Repairs &amp; RWC</a><a class="btn btn-navy-line" href="contact.html">Contact</a></p>
  </div>
</section>
''')
print("built")

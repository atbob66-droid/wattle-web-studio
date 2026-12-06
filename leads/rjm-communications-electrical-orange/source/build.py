#!/usr/bin/env python3
"""Builds site/ for RJM Communications & Electrical. Run from anywhere."""
import json, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DOMAIN = "https://www.rjmcoms.com.au"
PHONE = "1300 100 906"
TEL = "tel:1300100906"
PHONE2 = "02 6391 2270"
TEL2 = "tel:+61263912270"
EMAIL = "admin_rjm@rjmcoms.com.au"
YEAR = 2026

# --- dot-matrix wordmark from their logo -------------------------------------
GRID = (ROOT / "source" / "logo-grid.txt").read_text().split()
def dots_svg(cls, label=None):
    p = 10
    w, h = len(GRID[0]) * p, len(GRID) * p
    c = "".join(f'<circle cx="{x*p+5}" cy="{y*p+5}" r="3.7"/>'
                for y, row in enumerate(GRID) for x, ch in enumerate(row) if ch == "#")
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" {aria} fill="currentColor">{c}</svg>'

# --- icons (one family: 24px, 1.75 stroke, round) -----------------------------
I = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "desk": '<rect x="3" y="10" width="18" height="10" rx="2"/><path d="M7 10V6a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v4"/><path d="M7 14h2M11 14h2M15 14h2M7 17h2M11 17h2M15 17h2"/>',
 "net": '<rect x="3" y="4" width="18" height="6" rx="1.5"/><path d="M7 7h.01M10 7h.01M13 7h.01M16 7h.01"/><path d="M7 10v4c0 2 1 3 3 3h0M12 10v10M17 10v4c0 2-1 3-3 3"/>',
 "bolt": '<path d="M13 3 5 14h6l-1 7 8-11h-6z"/>',
 "head": '<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/><path d="M19 20c0 1-1 2-3 2h-3"/>',
 "wifi": '<path d="M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0"/><path d="M12 19.5h.01"/>',
 "mobile": '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18h2"/>',
 "cap": '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 "wrench": '<path d="M14.5 6.5a4 4 0 0 0 5 5L21 13l-8 8-3-3 8-8-1.5-1.5a4 4 0 0 1-5-5L13 2z" transform="rotate(0)"/>',
 "truck": '<path d="M2 6h11v10H2zM13 9h4l4 4v3h-8"/><circle cx="6" cy="17.5" r="2"/><circle cx="17" cy="17.5" r="2"/>',
 "move": '<path d="M3 12h14M13 8l4 4-4 4"/><rect x="18" y="5" width="3" height="14" rx="1"/>',
 "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 "check": '<path d="m5 12 5 5 9-10"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "ear": '<path d="M7 9a5 5 0 0 1 10 0c0 3-3 4-3 7a3 3 0 0 1-6 0"/><path d="M10 9a2 2 0 0 1 4 0c0 1.5-2 2-2 3"/>',
 "ask": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .8-1 1.5V14M12 17h.01"/>',
 "search": '<circle cx="11" cy="11" r="6"/><path d="m20 20-4.5-4.5"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
 "pencil": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13 7 4 4"/>',
 "people": '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14c2.8 0 5 2 5 5"/>',
 "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 "dl": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
}
def ic(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'

NAV = [("index.html", "Home"), ("phones.html", "Phones & comms"), ("data.html", "Data & cabling"),
       ("electrical.html", "Electrical"), ("about.html", "About"), ("contact.html", "Contact")]

def ports(n=14):
    return '<div class="ports" aria-hidden="true">' + "<i></i>" * n + "</div>"

def page(fname, title, desc, body, h_cur=None, extra_head=""):
    cur = h_cur or fname
    nav = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a></li>' for h, t in NAV)
    url = DOMAIN + "/" + ("" if fname == "index.html" else fname)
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
<meta property="og:image" content="{DOMAIN}/images/og-image.jpg">
<meta property="og:locale" content="en_AU">
<meta name="theme-color" content="#141416">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600&family=Space+Grotesk:wght@500;700&display=swap">
<link rel="stylesheet" href="styles.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="RJM Communications and Electrical, home">{dots_svg("brand-dots")}<span class="brand-txt"><span>Communications</span><span>&amp; Electrical</span></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{ic("menu")}<span>Menu</span></button>
    <nav id="nav" class="nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="btn btn-orange head-call" href="{TEL}">{ic("phone")}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      {dots_svg("foot-dots")}
      <p class="foot-name">RJM Communications &amp; Electrical</p>
      <p>Phones, data and electrical for businesses across Central West NSW since 1990.</p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list">
        <li><a href="{TEL}">{ic("phone")}{PHONE}</a></li>
        <li><a href="{TEL2}">{ic("phone")}{PHONE2}</a></li>
        <li><a href="mailto:{EMAIL}">{ic("mail")}{EMAIL}</a></li>
        <li>{ic("pin")}<span>Shop 10, Anson Plaza<br>212 Anson Street, Orange NSW 2800</span></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Services</h2>
      <ul class="foot-list plain">
        <li><a href="phones.html">Business phone systems</a></li>
        <li><a href="phones.html#voip">VoIP &amp; headsets</a></li>
        <li><a href="data.html">Data &amp; cabling</a></li>
        <li><a href="data.html#relocations">Office relocations</a></li>
        <li><a href="electrical.html">Electrical</a></li>
        <li><a href="contact.html">Quotes &amp; service calls</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>&copy; {YEAR} RJM Comms Pty Ltd, trading as RJM Communications &amp; Electrical. ABN 11 102 677 850. Electrical contractor licence ECO40786.</p>
  </div>
</footer>
<div class="call-bar"><a href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a><a href="contact.html">{ic("mail")}<span>Get a quote</span></a></div>
<script src="script.js" defer></script>
</body>
</html>
"""

def hero_sub(eyebrow, h1, lede, icon=None):
    return f"""<section class="page-hero">
  <div class="matrix" aria-hidden="true"></div>
  <div class="wrap">
    <p class="eyebrow">{ic(icon) if icon else ""}{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
    <div class="hero-actions"><a class="btn btn-orange" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a><a class="btn btn-ghost" href="contact.html">Request a quote{ic("arrow")}</a></div>
  </div>
</section>
"""

def cta(h="Not sure what you need?", p="Call us and we'll point you in the right direction. There's always a way."):
    return f"""<section class="cta">
  <div class="wrap cta-in">
    <div><h2>{h}</h2><p>{p}</p></div>
    <div class="cta-actions"><a class="btn btn-dark" href="{TEL}">{ic("phone")}<span>{PHONE}</span></a><a class="btn btn-line" href="contact.html">Request a quote{ic("arrow")}</a></div>
  </div>
</section>"""

def ticks(items, cls="ticks"):
    return f'<ul class="{cls}">' + "".join(f"<li>{ic('check')}<span>{x}</span></li>" for x in items) + "</ul>"

STEPS = [("ear", "Listen", "We gather the clues to understand your individual requirements."),
         ("ask", "Ask", "We fill in the brief with the vital details you may not know to mention."),
         ("search", "Research", "We collate every solution that could fit your brief."),
         ("chat", "Advise", "We talk you through the proposed solution before anything is designed."),
         ("pencil", "Design", "We custom-design a plan for your site, now and for future growth."),
         ("people", "Communicate", "You're kept in the loop at all times."),
         ("flag", "Deliver", "Installed, commissioned and handed over, with service after.")]

def process(dark=True):
    lis = "".join(f'<li><span class="node">{ic(i)}<b>{n+1}</b></span><h3>{t}</h3><p>{d}</p></li>'
                  for n, (i, t, d) in enumerate(STEPS))
    return f"""<section class="process{' dark' if dark else ''}">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">How every job runs</p>
      <h2>One approach, whether you're a large or small operation</h2>
      <p>Every phone, data and electrical job at RJM follows the same seven steps, from the first conversation to the final hand-over.</p>
    </div>
    <ol class="steps">{lis}</ol>
  </div>
</section>"""

# ============================================================================
pages = {}

# ---------- HOME ----------
home = f"""<section class="hero">
  <div class="matrix" aria-hidden="true"></div>
  <svg class="cables" viewBox="0 0 800 400" preserveAspectRatio="none" aria-hidden="true"><path d="M0 300 C200 300 250 120 420 140 S650 320 800 260"/><path d="M0 330 C180 320 300 180 450 190 S640 360 800 300"/><path d="M0 270 C220 270 230 60 400 90 S700 260 800 210"/></svg>
  {dots_svg("hero-dots")}
  <div class="wrap hero-in">
    <p class="eyebrow">{ic("pin")}Orange, Central West NSW &middot; since 1990</p>
    <h1>Phones, data and electrical. <span>One local team.</span></h1>
    <p class="lede">RJM designs, installs and looks after business phone systems, data cabling and electrical work for businesses large and small across Central West NSW.</p>
    <div class="hero-actions">
      <a class="btn btn-orange btn-lg" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a>
      <a class="btn btn-ghost btn-lg" href="contact.html">Request a quote{ic("arrow")}</a>
    </div>
    <ul class="hero-facts">
      <li><strong>1990</strong><span>Established in Orange</span></li>
      <li><strong>12</strong><span>Strong local team</span></li>
      <li><strong>1999</strong><span>Samsung partner since</span></li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow eyebrow-dark">What we do</p>
      <h2>Custom solutions for communications</h2>
      <p>One call covers the phones on your desk, the cabling behind them and the power that runs it all. We project-manage from the first consultation through design, installation and commissioning.</p>
    </div>
    <div class="trio">
      <a class="svc" href="phones.html">
        <span class="svc-ic">{ic("desk")}</span>
        <h3>Phones &amp; communications</h3>
        <p>Digital and IP phone systems from 2 to 500 extensions, VoIP, Telstra business systems, headsets, cordless and mobile phones, plus training and maintenance.</p>
        <span class="more">Phones &amp; comms{ic("arrow")}</span>
      </a>
      <a class="svc" href="data.html">
        <span class="svc-ic">{ic("net")}</span>
        <h3>Data &amp; cabling</h3>
        <p>Structured Cat5e and Cat6 cabling, fibre optic, data cabinets, network design, cable certification and office relocations with minimal downtime.</p>
        <span class="more">Data &amp; cabling{ic("arrow")}</span>
      </a>
      <a class="svc" href="electrical.html">
        <span class="svc-ic">{ic("bolt")}</span>
        <h3>Electrical</h3>
        <p>Fully licensed electricians for residential, commercial and industrial work: switchboards, rewires, Level 2 underground mains, emergency lighting and more.</p>
        <span class="more">Electrical{ic("arrow")}</span>
      </a>
    </div>
  </div>
</section>

{process()}

<section class="section split-sec">
  <div class="wrap split">
    <div>
      <p class="eyebrow eyebrow-dark">About RJM</p>
      <h2>Built on one principle: service</h2>
      <p>RJM was established in 1990 when managing director Robert Mason started a small business as a telecommunications and electrical service technician. He could see that businesses weren't getting what they wanted: <strong>service</strong>.</p>
      <p>Now well into its fourth decade with a 12-strong team, RJM is still built on that same principle, with ACA-qualified technicians, fully licensed electricians and service managers who actively monitor and respond to every customer request.</p>
      <a class="text-link" href="about.html">Our story and clients{ic("arrow")}</a>
    </div>
    <figure class="vision">
      <div class="vision-dots" aria-hidden="true"></div>
      <blockquote><p>&ldquo;To deliver a standard of service that is much more than our customers expect.&rdquo;</p></blockquote>
      <figcaption>Our vision</figcaption>
    </figure>
  </div>
</section>

<section class="trust">
  <div class="wrap">
    {ports(44)}
    <ul class="trust-list">
      <li>{ic("shield")}<span><strong>ACA-qualified</strong> technicians</span></li>
      <li>{ic("bolt")}<span><strong>Licensed</strong> electrical contractor ECO40786</span></li>
      <li>{ic("desk")}<span><strong>Samsung partner</strong> since 1999, sales awards 2005 &amp; 2010</span></li>
      <li>{ic("flag")}<span><strong>Government Endorsed</strong> Supplier</span></li>
    </ul>
  </div>
</section>

<section class="section clients-sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow eyebrow-dark">Who we work with</p>
      <h2>No job too large, no client too small</h2>
      <p>From one-person offices to motor dealers, hotels, schools and media, across Orange, Bathurst, Dubbo, Mudgee and the Central West.</p>
    </div>
    <ul class="sectors">
      <li><strong>Hospitality</strong><span>de Russie Suites Orange &amp; Mudgee, Ambassador Motor Inn, Orange Hotel</span></li>
      <li><strong>Motor dealers</strong><span>Orange Motor Group, Orange Audi Centre, Canobolas Holden, Bathurst Holden</span></li>
      <li><strong>Real estate</strong><span>LJ Hooker, Raine &amp; Horne Bathurst, McCarron Cullinane</span></li>
      <li><strong>Media</strong><span>Channel Ten / Star 105.9 and 2GZ 105.1</span></li>
    </ul>
    <a class="text-link" href="about.html#clients">See more of our clients{ic("arrow")}</a>
  </div>
</section>

{cta()}
"""
ld = {
  "@context": "https://schema.org", "@type": "Electrician",
  "name": "RJM Communications & Electrical", "legalName": "RJM Comms Pty Ltd",
  "url": DOMAIN + "/", "image": DOMAIN + "/images/og-image.jpg", "logo": DOMAIN + "/apple-touch-icon.png",
  "description": "Telecommunications, business phone systems, data cabling and electrical contractor in Orange, Central West NSW, since 1990.",
  "telephone": "+61 1300 100 906", "email": EMAIL, "foundingDate": "1990",
  "address": {"@type": "PostalAddress", "streetAddress": "Shop 10, Anson Plaza, 212 Anson Street",
              "addressLocality": "Orange", "addressRegion": "NSW", "postalCode": "2800", "addressCountry": "AU"},
  "areaServed": "Central West NSW", "taxID": "11 102 677 850",
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "17:00"}],
}
pages["index.html"] = page("index.html",
    "RJM Communications & Electrical | Phones, Data & Electrical, Orange NSW",
    "Business phone systems, VoIP, data cabling and licensed electricians in Orange and Central West NSW since 1990. Call RJM on 1300 100 906.",
    home, extra_head=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')

# ---------- PHONES ----------
phones = hero_sub("Phones &amp; communications",
    "Business phone systems that fit the way you work",
    "Tailor-made phone solutions backed by quality products, chosen to keep costs down and productivity up. Sales, rental, leasing, installation and maintenance.", "desk") + f"""
<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow eyebrow-dark">Phone systems</p>
      <h2>From 2 to 500 extensions</h2>
      <p>Don't know what to look for in a phone system? Call us and we'll tell you how a reliable system can help your business save. RJM supplies Samsung digital and IP phone systems, and has been a Samsung partner since 1999.</p>
      <p>We tailor every system to your business with the latest telecommunications technology, then stay on as your single local point of contact.</p>
    </div>
    <div class="panel">
      <h3>RJM phone products include</h3>
      {ticks(["Samsung digital and IP telephone systems, 2 to 500 extensions", "Computer telephony integration (CTI)", "Sales, rental, leasing, installation and maintenance", "Voicemail and auto attendant", "Hospitality (hotel and motel) solutions", "Call accounting software and call centre applications", "Teleconferencing, conference speaker phones and video conferencing", "Music on hold", "Routers, switches and other active equipment"])}
    </div>
  </div>
</section>

<section class="band" id="telstra">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Telstra Business Systems</p>
      <h2>Your phone system, maintenance and finance on one Telstra bill</h2>
      <p>Whatever the size of your organisation, a Telstra Business Phone System gives you one simple communications package. We supply and install it, then provide ongoing maintenance and management, with finance options that keep your working capital free.*</p>
      <p class="fine">*Approval criteria and third-party finance terms and conditions apply. Contact RJM, your Telstra Account Executive, for details.</p>
    </div>
    <ul class="feature-list">
      <li><h3>Packages</h3><p>New business phone systems with Telstra's range of application-rich IP PBXs and handsets, from small single sites to fully integrated systems.</p></li>
      <li><h3>Ongoing maintenance &amp; management</h3><p>On-site service, performance reporting, preventative maintenance and PBX software upgrades.</p></li>
      <li><h3>Expert advice, design &amp; installation</h3><p>Personalised and tailored to your requirements, whether you're expanding, relocating or upgrading.</p></li>
    </ul>
  </div>
</section>

<section class="section" id="voip">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow eyebrow-dark">Beyond the desk phone</p>
      <h2>VoIP, headsets, cordless and mobiles</h2>
    </div>
    <div class="rows">
      <article class="row-item">{ic("wifi", "i row-ic")}<div><h3>Voice over IP</h3><p>Voice, fax, SMS and voicemail carried over your internet connection instead of the traditional phone network. We offer a wide range of Samsung VoIP keysets and IP phones with superior audio and high-resolution displays, with messaging, video calling and a shared phone book.</p></div></article>
      <article class="row-item">{ic("head", "i row-ic")}<div><h3>Cordless headsets</h3><p>It's amazing how much gets done when both hands are free. Hands-free calls, wireless roaming around the office and secure conversations without interference.</p></div></article>
      <article class="row-item">{ic("wifi", "i row-ic")}<div><h3>Cordless and WLAN phones</h3><p>Wireless office solutions that free you from the desk and cut unnecessary cabling and maintenance, with full voice and data on your corporate wireless network.</p></div></article>
      <article class="row-item">{ic("mobile", "i row-ic")}<div><h3>Mobile phones and plans</h3><p>With so many phones and plans on the market, how do you know which is right? Give us a call and we'll help you choose the right mobile, plus data, internet and voice plans to suit any size of business.</p></div></article>
    </div>
  </div>
</section>

<section class="section alt" id="training">
  <div class="wrap split">
    <div>
      <p class="eyebrow eyebrow-dark">Training &amp; maintenance</p>
      <h2>Get the most out of your system</h2>
      <p><strong>Phone system training.</strong> Perhaps your trained staff have moved on, or you have new people on board. We make sure everyone knows how to use the system correctly and efficiently, and we offer technical training to bring in-house technicians up to speed.</p>
      <p><strong>Maintenance agreements.</strong> Our fully trained technicians keep in touch with new developments in communications. Service and maintenance agreements are tailored to your business.</p>
      <a class="btn btn-orange" href="contact.html">{ic("wrench")}<span>Book a technician</span></a>
    </div>
    <div class="panel panel-dark" id="tracking">
      <span class="panel-ic">{ic("truck")}</span>
      <h3>Vehicle tracking</h3>
      <p>GPS vehicle tracking and fleet management from Navman Wireless: real-time information on every vehicle, two-way communication and navigation, and reports that help you increase productivity and cut costs.</p>
    </div>
  </div>
</section>
""" + cta("Unsure which system is right for you?", "You talk, we'll listen. Call us and we'll recommend the right phones for your business.")
pages["phones.html"] = page("phones.html", "Business Phone Systems, VoIP & Headsets in Orange | RJM",
    "Samsung and Telstra business phone systems from 2 to 500 extensions, VoIP, headsets, cordless and mobile phones, training and maintenance in Orange NSW.", phones)

# ---------- DATA ----------
data = hero_sub("Data &amp; cabling",
    "Cabling that's structured, labelled and built for what's next",
    "Voice and data cabling, network design, fibre optic and office relocations, executed and tested with the latest technology.", "net") + f"""
<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow eyebrow-dark">Quality cabling</p>
      <h2>Easy to find, well labelled, well presented</h2>
      <p>At RJM we understand the importance of structured, tidy cabling. Every job is executed and tested with the latest technology available.</p>
      <p>Using our listen, ask, research, advise, design and communicate approach, we make sure you get the most appropriate solution for your installation now, for future expansion and for easy maintenance.</p>
      <ul class="badges"><li>{ic("shield")}Panduit certified</li><li>{ic("flag")}Government Endorsed Supplier</li></ul>
    </div>
    <div class="panel">
      <h3>Our cabling services include</h3>
      {ticks(["Designing and implementing data networks based on your needs", "Analysing, auditing and testing", "Fibre optic cabling, installation and termination", "Site certification", "Data cabinets, Cat5e and Cat6 structured cable", "Integrated voice and data cabling", "Phone system and VoIP network cabling", "Connection of network services to your PABX / PBX"])}
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">Data &amp; IT installations</p>
      <h2>Phone and data solutions for today and the future</h2>
      <p>Our sales team gets to know your communication and IT cabling requirements, then puts together a package to suit your budget, your size and your needs.</p>
    </div>
    <ul class="grid-list">
      <li>{ic("wifi")}ADSL, BDSL and wireless broadband</li>
      <li>{ic("net")}Network design</li>
      <li>{ic("net")}All types of data cabling</li>
      <li>{ic("bolt")}Fibre optic installations</li>
      <li>{ic("desk")}Network hardware: hubs and switches</li>
      <li>{ic("search")}Network traffic audits</li>
      <li>{ic("check")}Cable certifications</li>
      <li>{ic("desk")}Computer access floors and air conditioning</li>
      <li>{ic("net")}Modem cabinets</li>
      <li>{ic("pin")}Underground conduit and pit installations</li>
    </ul>
  </div>
</section>

<section class="section" id="relocations">
  <div class="wrap split split-rev">
    <div class="move-art" aria-hidden="true">{ports(24)}<div class="move-line">{ic("move", "i move-ic")}</div>{ports(24)}</div>
    <div>
      <p class="eyebrow eyebrow-dark">Relocations</p>
      <h2>Moving office doesn't have to be stressful</h2>
      <p>With careful planning and consultation, we work to keep your downtime to a minimum during the move. We listen, ask, research, advise and design so your new telecommunications setup meets your needs now and into the future.</p>
      <p>Our aim is a system that's practical and makes the most of your investment.</p>
    </div>
  </div>
</section>
""" + cta("Planning a fit-out or a move?", "Talk to us early and we'll plan the cabling, phones and power together.")
pages["data.html"] = page("data.html", "Data Cabling, Fibre & Office Relocations in Orange | RJM",
    "Structured Cat5e/Cat6 and fibre optic cabling, network design, cable certification and office relocations across Central West NSW. Panduit certified.", data)

# ---------- ELECTRICAL ----------
elec = hero_sub("Electrical &middot; licence ECO40786",
    "Neat, reliable electrical work for homes, businesses and industry",
    "RJM's team of fully qualified electricians provide quality installations and maintenance for residential, commercial and industrial sites.", "bolt") + f"""
<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow eyebrow-dark">Our electrical services</p>
      <h2>A snapshot of what we do</h2>
    </div>
    <ul class="elec-grid">
      <li><h3>Residential, commercial &amp; industrial</h3><p>All types of electrical installations, plus design, construction and maintenance.</p></li>
      <li><h3>Level 2 electrical</h3><p>Underground mains and metering.</p></li>
      <li><h3>Switchboard upgrades</h3><p>Plus safety switches to protect people and property.</p></li>
      <li><h3>Rewires</h3><p>Old wiring replaced, neatly and safely.</p></li>
      <li><h3>Smart and green wiring</h3><p>Smart wiring and energy-efficient lighting.</p></li>
      <li><h3>Exit &amp; emergency lighting</h3><p>Maintenance of exit and emergency lighting.</p></li>
      <li><h3>UPS power systems</h3><p>Keep critical equipment running.</p></li>
      <li><h3>Service &amp; maintenance</h3><p>Ongoing service for your site.</p></li>
    </ul>
  </div>
</section>

<section class="band">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Major projects</p>
      <h2>Trusted on schools, sporting venues and accommodation</h2>
      <p>Our electricians have worked on the Orange Tennis Complex, de Russie Suites in Mudgee and Orange, Stor Co Manufacturing and public schools across the region, including East Orange, Rylstone, Mudgee, Kelso and Bathurst.</p>
    </div>
    <div>
      <p class="eyebrow">Builders we work with</p>
      <p class="big-list">R-Tec Building &middot; Mustac Enterprises &middot; GJ Gardiner &middot; Rawsons &middot; Graham Thornberry</p>
    </div>
  </div>
</section>
""" + cta("Need an electrician?", "Call today to book a technician.")
pages["electrical.html"] = page("electrical.html", "Licensed Electricians in Orange NSW | RJM Communications & Electrical",
    "Residential, commercial and industrial electrical work in Orange and Central West NSW: switchboards, rewires, Level 2 underground mains, emergency lighting, UPS. Licence ECO40786.", elec)

# ---------- ABOUT ----------
about = hero_sub("About RJM",
    "Local people, supporting local business since 1990",
    "A telecommunications and electrical service company based in Orange, with a network of dealers Australia-wide.", "people") + f"""
<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow eyebrow-dark">Our story</p>
      <h2>It started with service</h2>
      <p>RJM Communications and Electrical was established in 1990 when managing director Robert Mason formed a small business as a telecommunications and electrical service technician. Robert could see that businesses weren't getting what they wanted: service.</p>
      <p>Since then RJM has grown into a highly qualified sales and service team, building strong relationships with businesses throughout Central NSW. Now well into its fourth decade and 12 people strong, RJM's success is still based on the same guiding principle: service.</p>
      <p>We're a complete solution provider, with experienced, ACA-qualified technicians and fully licensed electricians.</p>
    </div>
    <div class="stack">
      <div class="panel"><h3>{ic("shield")}We care</h3><p>RJM has an outstanding customer service record. Our service managers, project managers and administration staff work together to actively monitor and respond to every customer request in a timely, organised manner.</p></div>
      <div class="panel"><h3>{ic("people")}Our team</h3><p>Our team is built with local people, by local people, to support local people. No job is too large and no client is too small. We're in the business of tailor-made solutions: whatever your priority, we make it our priority.</p></div>
    </div>
  </div>
</section>

<section class="band" id="partners">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Partners</p>
      <h2>A Samsung partner since 1999</h2>
      <p>RJM has partnered with Samsung since 1999 and received Samsung sales awards in 2005 and 2010. Samsung built its reputation in Australia on cost-effective, feature-rich and reliable phone systems, working with strategic partner Telstra.</p>
    </div>
    <ul class="trust-list trust-col">
      <li>{ic("desk")}<span><strong>Samsung</strong> partner since 1999</span></li>
      <li>{ic("phone")}<span><strong>Telstra</strong> Business Systems</span></li>
      <li>{ic("net")}<span><strong>Panduit</strong> certified cabling</span></li>
      <li>{ic("flag")}<span><strong>Government Endorsed</strong> Supplier</span></li>
    </ul>
  </div>
</section>

<section class="section" id="clients">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow eyebrow-dark">Some of our clients</p>
      <h2>Working with businesses across the Central West</h2>
    </div>
    <dl class="client-list">
      <div><dt>Hospitality</dt><dd>de Russie Suites Orange &amp; Mudgee, Ambassador Motor Inn, Number 95 Dubbo, Orange Hotel</dd></div>
      <div><dt>Real estate</dt><dd>LJ Hooker, Peter Fisher, McCormack Barber, Chris Gryllis, McCarron Cullinane, Raine &amp; Horne Bathurst</dd></div>
      <div><dt>Motor dealers</dt><dd>Orange Motor Group, Orange Auto Central, Orange Audi Centre, Canobolas Holden, Bathurst Holden</dd></div>
      <div><dt>Media</dt><dd>Channel Ten / Star 105.9, 2GZ 105.1</dd></div>
      <div><dt>Builders (electrical)</dt><dd>R-Tec Building, Mustac Enterprises, GJ Gardiner, Rawsons, Graham Thornberry</dd></div>
      <div><dt>Council &amp; engineering</dt><dd>Blayney Council, Barnsons</dd></div>
      <div><dt>Local business</dt><dd>Cadia Plumbing Equipment, Fitness Perfection, Orange Central Fitness, Carewest, Challenge Implements, Advance Document Systems, Stor Co, Orange Lift Truck, Peter Basha Planning, Roger Heath Consulting, Banks Bolts, Acropole Coffee Molong, Bathurst &amp; Orange Tile Markets, Complete Business Partners Bathurst, Quality Painting Supplies, 3D Paint, Opposite Lock, WHK Accountants, Travel Scene Orange &amp; Bathurst</dd></div>
      <div><dt>Electrical projects</dt><dd>Orange Tennis Complex, East Orange, Rylstone, Mudgee, Kelso and Bathurst public schools, St Joseph's Molong, de Russie Suites Mudgee &amp; Orange, Stor Co Manufacturing</dd></div>
      <div><dt>Data projects</dt><dd>Wattle Flat, Hill End, Hargraves, Zig Zag, Lue, Wollar, Eglinton, Ilford and Cullen Bullen schools, Orange Aboriginal Medical Service, Carewest</dd></div>
    </dl>
  </div>
</section>
""" + process(dark=True) + cta("Let's talk about your business", "Call the team or send us the details and we'll be in touch.")
pages["about.html"] = page("about.html", "About RJM | Telecommunications & Electrical in Orange since 1990",
    "RJM Communications & Electrical was founded in Orange in 1990 by Robert Mason. A 12-strong local team of ACA-qualified technicians and licensed electricians.", about)

# ---------- CONTACT ----------
reqs = ["Extra handsets, extensions, relocations and upgrades", "Phone system training", "Headsets and conference speaker phones",
        "Voicemail system", "Fibre optic cabling and networking", "Long-range cordless phones", "Mobile phones",
        "Computer networking", "New or additional lines and services", "Broadband", "Electrical work"]
req_html = "".join(f'<label class="chk"><input type="checkbox" name="requirements" value="{r}"><span>{r}</span></label>' for r in reqs)
contact = f"""<section class="page-hero">
  <div class="matrix" aria-hidden="true"></div>
  <div class="wrap">
    <p class="eyebrow">{ic("phone")}Contact</p>
    <h1>Talk to our friendly team</h1>
    <p class="lede">Call for advice, a quote or to book a technician, or send the details below and one of our service advisors will be in touch as soon as possible.</p>
  </div>
</section>

<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <a class="big-call" href="{TEL}">{ic("phone")}<span><small>Call us</small>{PHONE}</span></a>
      <ul class="c-list">
        <li>{ic("phone")}<div><strong>Office</strong><a href="{TEL2}">{PHONE2}</a><br>Fax 02 6391 2299</div></li>
        <li>{ic("mail")}<div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{ic("pin")}<div><strong>Showroom</strong>Shop 10, Anson Plaza<br>212 Anson Street, Orange NSW 2800<br><a href="https://www.google.com/maps/search/?api=1&amp;query=Anson+Plaza+212+Anson+Street+Orange+NSW+2800">Get directions</a></div></li>
        <li>{ic("mail")}<div><strong>Postal address</strong>PO Box 8212, Orange NSW 2800</div></li>
      </ul>
      <table class="hours">
        <caption>{ic("clock")}Opening hours</caption>
        <tbody>
          <tr><th scope="row">Monday – Friday</th><td>9:00 am – 5:00 pm</td></tr>
          <tr><th scope="row">Saturday – Sunday</th><td>Closed</td></tr>
        </tbody>
      </table>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <h2>Send us the details</h2>
      <fieldset class="seg">
        <legend>What do you need?</legend>
        <label><input type="radio" name="enquiry" value="Quote" checked><span>A quote</span></label>
        <label><input type="radio" name="enquiry" value="Service call"><span>A technician</span></label>
        <label><input type="radio" name="enquiry" value="General question"><span>A question</span></label>
      </fieldset>
      <div class="f2">
        <div class="field"><label for="company">Company name</label><input id="company" name="company" autocomplete="organization"></div>
        <div class="field"><label for="name">Contact name <span class="req">(required)</span></label><input id="name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="phone">Best contact number <span class="req">(required)</span></label><input id="phone" name="phone" type="tel" autocomplete="tel" required></div>
        <div class="field"><label for="email">Email <span class="req">(required)</span></label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="address">Site address</label><input id="address" name="address" autocomplete="street-address"></div>
        <div class="field"><label for="users">Number of users / phones</label><input id="users" name="users" inputmode="numeric"></div>
        <div class="field"><label for="system">Current phone system (if known)</label><input id="system" name="phone-system"></div>
        <div class="field"><label for="contract">Maintenance contract with RJM?</label><select id="contract" name="maintenance-contract"><option value="Not sure">Not sure</option><option value="Yes">Yes</option><option value="No">No</option></select></div>
      </div>
      <fieldset class="reqs">
        <legend>Requirements (tick any that apply)</legend>
        <div class="chk-grid">{req_html}</div>
      </fieldset>
      <div class="field"><label for="message">Job details or message</label><textarea id="message" name="message" rows="5"></textarea></div>
      <button class="btn btn-orange btn-lg" type="submit">{ic("arrow")}<span>Send enquiry</span></button>
    </form>
  </div>
</section>
"""
pages["contact.html"] = page("contact.html", "Contact RJM | 1300 100 906 | Anson Street, Orange NSW",
    "Call RJM Communications & Electrical on 1300 100 906, email admin_rjm@rjmcoms.com.au, or request a quote or service call online. Shop 10, Anson Plaza, Orange.", contact)

# ---------- THANKS / 404 ----------
pages["thanks.html"] = page("thanks.html", "Thanks for your enquiry | RJM Communications & Electrical",
    "Thanks for contacting RJM Communications & Electrical. One of our team will be in touch soon.",
    f"""<section class="page-hero short"><div class="matrix" aria-hidden="true"></div><div class="wrap">
<p class="eyebrow">{ic("check")}Message sent</p><h1>Thanks, we've got your enquiry</h1>
<p class="lede">One of our team will be in touch as soon as possible. If it's urgent, call us on <a href="{TEL}">{PHONE}</a>.</p>
<div class="hero-actions"><a class="btn btn-ghost" href="index.html">Back to home{ic("arrow")}</a></div></div></section>""", h_cur="contact.html")
pages["404.html"] = page("404.html", "Page not found | RJM Communications & Electrical",
    "Sorry, that page couldn't be found. Find phone systems, data cabling and electrical services from RJM in Orange NSW.",
    f"""<section class="page-hero short"><div class="matrix" aria-hidden="true"></div><div class="wrap">
<p class="eyebrow">Error 404</p><h1>No signal on this page</h1>
<p class="lede">The page you're after has moved or doesn't exist. Try one of these instead, or call <a href="{TEL}">{PHONE}</a>.</p>
<div class="hero-actions"><a class="btn btn-orange" href="index.html">Home</a><a class="btn btn-ghost" href="phones.html">Phones</a><a class="btn btn-ghost" href="data.html">Data</a><a class="btn btn-ghost" href="electrical.html">Electrical</a></div></div></section>""", h_cur="none")

for name, html in pages.items():
    (SITE / name).write_text(html)

urls = ["", "phones.html", "data.html", "electrical.html", "about.html", "contact.html"]
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{DOMAIN}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
print("built", len(pages), "pages")

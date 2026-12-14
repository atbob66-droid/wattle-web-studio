#!/usr/bin/env python3
"""Juno's page generator for The Nerencom Group (shared header/footer). Run: python3 source/build.py"""
from pathlib import Path
import json

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.nerencom.com.au/"
PHONE = "(02) 4966 0155"
TEL = "tel:+61249660155"
EMAIL = "info@nerencom.com.au"

ICON = {
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "check": '<path d="m5 12 4.5 4.5L19 7"/>',
    "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
    "send": '<path d="M4 12 20 4l-6 16-3-7z"/><path d="m11 13 9-9"/>',
    "voice": '<path d="M6 3h4l1.5 4.5-2.5 1.5a11 11 0 0 0 6 6l1.5-2.5L21 14v4a2 2 0 0 1-2 2A17 17 0 0 1 4 5a2 2 0 0 1 2-2"/>',
    "network": '<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/><path d="M12 8v4M6 16v-4h12v4"/>',
    "cable": '<rect x="7" y="3" width="10" height="8" rx="1.5"/><path d="M9.5 6v2M12 6v2M14.5 6v2M12 11v4c0 3-2 6-6 6"/>',
    "bolt": '<path d="M13 2 5 13h6l-1 9 8-11h-6z"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.5-3.5 3.2-6 6.5-6s6 2.5 6.5 6"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14c2 .7 3.3 2.9 3.5 6"/>',
}


def ic(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON[name]}</svg>'


PORTS = [
    # key, file, nav label, title, short, colour class, icon
    ("voice", "telecommunications.html", "Telecommunications", "Business telephone systems",
     "PABX, key systems, handsets and converged VoIP, from small offices to large businesses.", "c-voice", "voice"),
    ("networks", "networks.html", "IT &amp; networks", "IT and computer networks",
     "Local and wide area networks, servers, wireless and microwave links, designed to grow with you.", "c-net", "network"),
    ("cabling", "data-cabling.html", "Data cabling", "Structured data cabling",
     "Category 5, 6, 7 and fibre, certified and backed by a 25-year manufacturer guarantee.", "c-cab", "cable"),
    ("electrical", "electrical.html", "Electrical", "Electrical engineering and services",
     "Design, installation, programmed maintenance and a 24-hour breakdown service.", "c-elec", "bolt"),
]

MORE = {"voice": "Phone systems", "networks": "IT and networks", "cabling": "Data cabling", "electrical": "Electrical services"}

NAV = [("index.html", "Home")] + [(p[1], p[2]) for p in PORTS] + [("about.html", "About"), ("contact.html", "Contact")]


def wordmark(cls="wm"):
    return (f'<span class="{cls}" aria-hidden="true"><span class="wm-the">The</span>'
            '<span class="wm-name">Nerencom</span><span class="wm-group">Group</span>'
            '<svg class="wm-swoosh" viewBox="0 0 120 40"><path d="M6 34C22 8 70-2 114 22C82 6 40 8 6 34z"/></svg></span>')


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
<meta property="og:image" content="{DOMAIN}images/og-image.png">
<meta name="theme-color" content="#0d1a36">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Chivo:ital,wght@0,700;1,800&amp;family=Source+Sans+3:wght@400;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra}</head>
'''


def header(page):
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == page else ""
        items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="The Nerencom Group, home">{wordmark()}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{''.join(items)}</ul></nav>
    <a class="btn btn-orange head-cta" href="{TEL}">{ic("phone")}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
'''


def footer():
    svc = "".join(f'<li><a href="{p[1]}"><span class="dot {p[5]}" aria-hidden="true"></span>{p[3]}</a></li>' for p in PORTS)
    return f'''</main>
<footer class="site-foot">
  <div class="cable-rule" aria-hidden="true"><span class="c-voice"></span><span class="c-net"></span><span class="c-cab"></span><span class="c-elec"></span></div>
  <div class="wrap foot-in">
    <div class="foot-brand">
      {wordmark("wm wm-light")}
      <p class="foot-tag">Integrated Electrical, Data and Communication Solutions</p>
      <p class="foot-small">State Government Approved ICT Services Supplier under Contract 2020 and GTA&nbsp;5. Our technicians carry an ACA licence.</p>
    </div>
    <div>
      <h2 class="foot-h">Services</h2>
      <ul class="foot-list">{svc}</ul>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list foot-contact">
        <li><a href="{TEL}">{ic("phone")}{PHONE}</a></li>
        <li><a href="mailto:{EMAIL}">{ic("mail")}{EMAIL}</a></li>
        <li>{ic("pin")}<span>Unit 7, 24 Enterprise Drive<br>Beresfield NSW 2322</span></li>
        <li>{ic("doc")}<span>Post: P.O. Box 803<br>Cessnock NSW 2325</span></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>&copy; 2026 The Nerencom Group Pty Limited &middot; <span class="nowrap">ABN 23 091 199 405</span></p>
    <p><a href="about.html">About us</a> <a href="downloads/nerencom-company-profile.pdf">Company profile (PDF)</a> <a href="downloads/nerencom-terms-and-conditions.pdf">Terms &amp; conditions (PDF)</a></p>
  </div>
</footer>
<div class="callbar"><a class="btn btn-orange" href="{TEL}">{ic("phone")}<span>Call</span></a><a class="btn btn-line" href="contact.html#enquiry">{ic("send")}<span>Enquire</span></a></div>
<script src="script.js" defer></script>
</body>
</html>
'''


def page(name, title, desc, body, extra=""):
    (SITE / name).write_text(head(name, title, desc, extra) + header(name) + body + footer(), "utf-8")


def cta_band(line):
    return f'''
<section class="cta-band">
  <div class="wrap cta-in">
    <h2>{line}</h2>
    <div class="cta-btns">
      <a class="btn btn-orange btn-lg" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a>
      <a class="btn btn-line btn-lg" href="contact.html#enquiry">{ic("send")}<span>Send an enquiry</span></a>
    </div>
  </div>
</section>
'''


def panel_svg():
    # patch panel with four ports + cable runs swooping out (logo swoosh)
    return '''<svg class="panel" viewBox="0 0 520 420" role="img" aria-label="A patch panel with four numbered ports: voice, networks, cabling and electrical">
  <g class="leads" fill="none" stroke-linecap="round" stroke-width="9">
    <path class="s-voice" d="M92 176C92 270 160 330 300 352S500 380 540 340"/>
    <path class="s-net" d="M196 176C196 250 250 300 360 312S500 312 540 280"/>
    <path class="s-cab" d="M300 176C300 230 340 258 420 262S520 250 540 226"/>
    <path class="s-elec" d="M404 176C404 204 440 216 480 212S530 200 540 184"/>
  </g>
  <rect class="rack" x="20" y="40" width="460" height="128" rx="10"/>
  <circle class="screw" cx="40" cy="62" r="5"/><circle class="screw" cx="40" cy="146" r="5"/>
  <circle class="screw" cx="460" cy="62" r="5"/><circle class="screw" cx="460" cy="146" r="5"/>
  <g class="ports">
    <g transform="translate(60 72)"><rect class="port" width="64" height="56" rx="5"/><path class="jack" d="M14 16h36v24h-8v6H22v-6h-8z"/><rect class="boot b-voice" x="18" y="58" width="28" height="22" rx="3"/></g>
    <g transform="translate(164 72)"><rect class="port" width="64" height="56" rx="5"/><path class="jack" d="M14 16h36v24h-8v6H22v-6h-8z"/><rect class="boot b-net" x="18" y="58" width="28" height="22" rx="3"/></g>
    <g transform="translate(268 72)"><rect class="port" width="64" height="56" rx="5"/><path class="jack" d="M14 16h36v24h-8v6H22v-6h-8z"/><rect class="boot b-cab" x="18" y="58" width="28" height="22" rx="3"/></g>
    <g transform="translate(372 72)"><rect class="port" width="64" height="56" rx="5"/><path class="jack" d="M14 16h36v24h-8v6H22v-6h-8z"/><rect class="boot b-elec" x="18" y="58" width="28" height="22" rx="3"/></g>
  </g>
  <g class="plabels"><text x="92" y="62">01</text><text x="196" y="62">02</text><text x="300" y="62">03</text><text x="404" y="62">04</text></g>
  <g class="leds"><circle class="led-on" cx="116" cy="62" r="3.5"/><circle class="led-on" cx="220" cy="62" r="3.5"/><circle class="led-on" cx="324" cy="62" r="3.5"/><circle class="led-on" cx="428" cy="62" r="3.5"/></g>
</svg>'''


def port_grid():
    cards = []
    for i, p in enumerate(PORTS, 1):
        cards.append(f'''<li class="port-card {p[5]}">
      <a href="{p[1]}">
        <span class="port-no">Port 0{i}</span>
        <span class="port-ic">{ic(p[6])}</span>
        <h3>{p[3]}</h3>
        <p>{p[4]}</p>
        <span class="more">{MORE[p[0]]} {ic("arrow")}</span>
      </a>
    </li>''')
    return f'<ul class="port-grid" role="list">{"".join(cards)}</ul>'


def patch_strip(current):
    out = []
    for i, p in enumerate(PORTS, 1):
        cur = ' aria-current="page"' if p[0] == current else ""
        out.append(f'<li><a class="{p[5]}" href="{p[1]}"{cur}><span class="ps-no">0{i}</span>{p[2]}</a></li>')
    return f'<nav class="patch-strip" aria-label="Our services"><div class="wrap"><ul>{"".join(out)}</ul></div></nav>'


def page_head(key, kicker, h1, lead):
    idx = [p[0] for p in PORTS].index(key) if key in [p[0] for p in PORTS] else None
    p = PORTS[idx] if idx is not None else None
    tag = f'<span class="ph-port {p[5]}"><span class="ph-jack">{ic(p[6])}</span>Port 0{idx + 1}</span>' if p else ""
    cls = p[5] if p else "c-voice"
    return f'''<section class="page-head {cls}">
  <div class="wrap ph-in">
    {tag}<p class="kicker">{kicker}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    <div class="hero-btns">
      <a class="btn btn-orange btn-lg" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a>
      <a class="btn btn-line btn-lg" href="contact.html#enquiry">{ic("send")}<span>Send an enquiry</span></a>
    </div>
  </div>
  <div class="ph-cable" aria-hidden="true"></div>
</section>
'''


def spec(title, items, note=""):
    lis = "".join(f'<li><span class="sp-no">{i:02d}</span><span>{t}</span></li>' for i, t in enumerate(items, 1))
    n = f'<p class="spec-note">{note}</p>' if note else ""
    return f'<div class="spec"><p class="spec-h">{title}</p><ol class="spec-list">{lis}</ol>{n}</div>'


TRUST = f'''<ul class="trust" role="list">
  <li>{ic("shield")}<span><strong>State Government approved</strong> ICT Services Supplier (Contract 2020 and GTA&nbsp;5)</span></li>
  <li>{ic("check")}<span><strong>Formed in 1999</strong>, based in the Hunter Valley</span></li>
  <li>{ic("cable")}<span><strong>Molex &amp; AMP Netconnect</strong> certified cabling installer</span></li>
  <li>{ic("doc")}<span><strong>25-year</strong> manufacturer performance and component guarantee on installed cabling</span></li>
</ul>'''

SECTORS = ["Mining", "Transport", "Legal", "Accountancy", "Media", "Education", "Building", "Manufacturing", "Government agencies"]


# ---------------------------------------------------------------- index
def build_index():
    ld = {
        "@context": "https://schema.org", "@type": "Electrician",
        "name": "The Nerencom Group", "legalName": "The Nerencom Group Pty Limited",
        "url": DOMAIN, "image": DOMAIN + "images/og-image.png", "logo": DOMAIN + "apple-touch-icon.png",
        "description": "Integrated electrical, data and communication solutions: business telephone systems, IT networks, structured data cabling and electrical services.",
        "telephone": "+61 2 4966 0155", "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Unit 7, 24 Enterprise Drive", "addressLocality": "Beresfield",
                    "addressRegion": "NSW", "postalCode": "2322", "addressCountry": "AU"},
        "foundingDate": "1999", "taxID": "23091199405",
        "slogan": "Integrated Electrical, Data and Communication Solutions",
        "areaServed": "Hunter Valley, NSW",
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                                       "opens": "09:00", "closes": "17:30"}],
    }
    extra = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n'
    sectors = "".join(f"<li>{s}</li>" for s in SECTORS)
    body = f'''<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-txt">
      <p class="kicker kicker-light">Beresfield &middot; Hunter Valley &middot; Since 1999</p>
      <h1>Integrated electrical, data and communication solutions</h1>
      <p class="lead">From network design and premises cabling through to business telephone systems and electrical services, one team for large and small organisations.</p>
      <div class="hero-btns">
        <a class="btn btn-orange btn-lg" href="{TEL}">{ic("phone")}<span>Call {PHONE}</span></a>
        <a class="btn btn-line btn-lg" href="contact.html#enquiry">{ic("send")}<span>Discuss a project</span></a>
      </div>
      <p class="hero-note">{ic("shield")}State Government Approved ICT Services Supplier</p>
    </div>
    <div class="hero-art">{panel_svg()}</div>
  </div>
</section>

<section class="section trust-sec">
  <div class="wrap">{TRUST}</div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">Four divisions, one contractor</p>
      <h2>What we look after</h2>
      <p class="sec-lead">Our clients have told us that by providing the full range of electrical, IT and communication products and services we are able to consistently deliver the highest quality and cost effective solutions.</p>
    </div>
    {port_grid()}
  </div>
</section>

<section class="section band-ink integrated">
  <div class="wrap int-in">
    <div class="int-txt">
      <p class="kicker kicker-light">Integrated electrical and IT cabling projects</p>
      <h2>Power and data on the one project, under the one roof</h2>
      <p>Having skills and resources in electrical cabling and IT cabling allows Nerencom to combine these functions into the one project, from small additions right through to complete new systems covering lighting, power, alarms, emergency lighting, IT, communications cabling and ancillary services.</p>
    </div>
    <ol class="int-list">
      <li><span class="int-no">01</span><div><h3>A single point of contact</h3><p>One team managing the project means improved efficiencies and reduced costs.</p></div></li>
      <li><span class="int-no">02</span><div><h3>Full coordination</h3><p>Any project modifications are implemented throughout the entire installation.</p></div></li>
      <li><span class="int-no">03</span><div><h3>Better delivery and documentation</h3><p>Improved delivery of solutions and improved documentation at handover.</p></div></li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap how-in">
    <div class="sec-head">
      <p class="kicker">How we work</p>
      <h2>It starts with understanding your business</h2>
      <p class="sec-lead">We gain an in-depth knowledge of your business and your IT and communications requirements through our own &ldquo;Client Diagnostic Process&rdquo;, so the solution matches where you are now and where you&rsquo;re heading.</p>
    </div>
    <ol class="steps" role="list">
      <li><span class="step-no">1</span><h3>Diagnose</h3><p>We look at your business environment, now and in the future, and your IT and communication strategies.</p></li>
      <li><span class="step-no">2</span><h3>Design</h3><p>A tailored solution using the best available products, with networks that can support the applications you may want tomorrow.</p></li>
      <li><span class="step-no">3</span><h3>Install</h3><p>We work with you to minimise disruptions and complete your project on time, fully certified and documented.</p></li>
      <li><span class="step-no">4</span><h3>Train</h3><p>We train your staff to use all the features of the new system, so you get every gain it allows.</p></li>
    </ol>
  </div>
</section>

<section class="section band-soft">
  <div class="wrap sectors-in">
    <div>
      <p class="kicker">Who we work with</p>
      <h2>Trusted across many industry sectors</h2>
      <p>Our years of serving large and small organisations have given us the capability and know-how to offer effective tailored solutions. We&rsquo;re also a preferred installer for State Government Departments.</p>
      <p><a class="text-link" href="about.html">About The Nerencom Group {ic("arrow")}</a></p>
    </div>
    <ul class="sectors" role="list">{sectors}</ul>
  </div>
</section>
{cta_band("Planning an electrical, voice and data infrastructure project?")}'''
    page("index.html", "The Nerencom Group | Electrical, Data Cabling, IT &amp; Phone Systems, Beresfield",
         "Integrated electrical, data and communication solutions from Beresfield in the Hunter Valley: business phone systems, IT networks, structured data cabling and electrical services since 1999.",
         body, extra)


# ---------------------------------------------------------------- services
def build_services():
    # Telecommunications
    body = page_head("voice", "Business telephone systems", "Telephone systems that fit your business, now and later",
                     "Nerencom provides the technical expertise and project management skills needed to ensure that your new telephone system is effective.") + patch_strip("voice") + f'''
<section class="section">
  <div class="wrap two-col">
    <div class="prose">
      <h2>All your telephone equipment needs</h2>
      <p>Nerencom can attend to all your telephone equipment needs, including traditional PABX, key systems, handsets, conference phones, headsets, cordless phones and much more.</p>
      <p>We provide a multi-vendor portfolio ranging from solutions for small and medium enterprises through to large businesses. Our range of carefully selected technology partners includes Nortel Networks and Avaya, allowing us to deliver vendor independent, best-of-type solutions.</p>
      <p>We use the different types of systems available to best match each client&rsquo;s needs. This ensures you receive a flexible, future-proof solution that lets you adopt new technologies at your own pace.</p>
    </div>
    {spec("Telephone equipment", ["Traditional PABX systems", "Key systems", "Handsets and cordless phones", "Conference phones", "Headsets", "Converged / VoIP solutions", "Project management of your new system"], "Technology partners include Nortel Networks and Avaya.")}
  </div>
</section>
<section class="section band-soft">
  <div class="wrap feature c-voice">
    <div class="feature-ic">{ic("voice")}</div>
    <div class="prose">
      <p class="kicker">Converged / VoIP specialists</p>
      <h2>Voice and data on the same network</h2>
      <p>Converged telephony is providing increased network efficiency and cost savings. In simple terms, Voice over Internet Protocol (VoIP) allows both data and voice to travel through the same communications network.</p>
      <p>Although the benefits of VoIP don&rsquo;t apply in every situation, many organisations are able to make significant cost and time savings through this technology. Whatever the right solution for your organisation, Nerencom delivers solutions that boost business performance.</p>
    </div>
  </div>
</section>
{cta_band("Need a new business telephone system?")}'''
    page("telecommunications.html", "Business Telephone Systems, PABX &amp; VoIP | The Nerencom Group",
         "PABX, key systems, handsets, conference phones and converged VoIP solutions for small to large businesses. Avaya and Nortel technology partners. The Nerencom Group, Beresfield.", body)

    # IT & networks
    body = page_head("networks", "Information technology", "Networks built to grow with your organisation",
                     "Nerencom is skilled in the evaluation, design, installation and support of local and wide area networks.") + patch_strip("networks") + f'''
<section class="section">
  <div class="wrap two-col">
    <div class="prose">
      <h2>Getting information where it&rsquo;s needed</h2>
      <p>Organisations are increasingly trying to provide customer information at the point where it&rsquo;s needed, to gain a competitive advantage. That places increasing pressure on the communications and data networks delivering the information.</p>
      <p>Nerencom specialises in designing and implementing high-performing yet manageable networks that are able to grow as your organisation requires. We offer total solutions, from server design and build through to procurement of desktop hardware and applications.</p>
      <p>We concentrate on logical network integration and design, and related equipment integration.</p>
    </div>
    {spec("Our computer networking services", ["Network hardware and software products", "Microwave and wireless networks", "Network consulting and design", "Network installation and integration", "Facilities management", "Network troubleshooting and performance audits"])}
  </div>
</section>
<section class="section band-soft">
  <div class="wrap feature c-net">
    <div class="feature-ic">{ic("network")}</div>
    <div class="prose">
      <p class="kicker">Thinking ahead</p>
      <h2>Ready for tomorrow&rsquo;s applications</h2>
      <p>We look further than your immediate needs, to make sure the network you put in now will support the applications you may want tomorrow, from LAN and WAN design to server builds, hardware and software sales, and ongoing support.</p>
    </div>
  </div>
</section>
{cta_band("Upgrading your network or IT hardware?")}'''
    page("networks.html", "IT &amp; Computer Networks, LAN/WAN &amp; Wireless | The Nerencom Group",
         "Design, installation and support of local and wide area networks, servers, wireless and microwave links, network audits and facilities management. The Nerencom Group, Beresfield NSW.", body)

    # Data cabling
    body = page_head("cabling", "Data cabling systems and services", "Structured cabling: the backbone of your communications",
                     "With over 20 years&rsquo; experience in structured cabling, Nerencom provides reliable, manageable and well-designed cabling for all your needs.") + patch_strip("cabling") + f'''
<section class="section">
  <div class="wrap two-col">
    <div class="prose">
      <h2>Designed, installed and project managed</h2>
      <p>The backbone of any communications system, whether voice or data, is the cable plan. Properly installed and configured for your current and future requirements, it will provide years of fault-free operation.</p>
      <p>Nerencom offers a complete cabling design, installation and project management service. Thanks to our high degree of technical expertise, we are fully certified to handle both Molex Premise Networks and AMP Netconnect, and we&rsquo;re a preferred installer for State Government Departments.</p>
      <p>Whether you need 1,000 outlets of structured cabling to run Gigabit applications or a simple network point test, Nerencom can deliver.</p>
    </div>
    {spec("Data cabling systems and services", ["Structured cabling from Category 5, 6 and 7 and beyond", "Cable facilities management", "Infrastructure network design and audit", "Project management of infrastructure contracts", "Commercial-grade and secure network infrastructure, copper and fibre optic", "Passive network testing, certification and documentation", "Microwave and wireless solutions"])}
  </div>
</section>
<section class="section band-ink">
  <div class="wrap guarantee">
    <p class="g-big"><span>25</span>year</p>
    <div>
      <p class="kicker kicker-light">Fully warranted</p>
      <h2>Backed by a 25-year manufacturer guarantee</h2>
      <p>We offer a fully warranted system, backed by a 25-year manufacturer performance and component guarantee on all installed cable base.</p>
      <ul class="badges" role="list"><li>Molex Premise Networks certified</li><li>AMP Netconnect certified</li><li>Preferred installer for State Government Departments</li></ul>
    </div>
  </div>
</section>
{cta_band("Planning a voice or data infrastructure project?")}'''
    page("data-cabling.html", "Structured Data Cabling, Cat 6 &amp; Fibre | The Nerencom Group",
         "Structured data cabling from Category 5 to 7, copper and fibre optic, testing and certification. Molex and AMP Netconnect certified with a 25-year manufacturer guarantee. Beresfield NSW.", body)

    # Electrical
    body = page_head("electrical", "Electrical engineering", "Electrical systems, designed to installed to maintained",
                     "A skilled team of engineers and electricians, managing everything from small additions right through to complete new electrical systems.") + patch_strip("electrical") + f'''
<section class="section">
  <div class="wrap two-col">
    <div class="prose">
      <h2>Complete electrical systems</h2>
      <p>Nerencom offers complete electrical systems design and installation services for industrial and commercial requirements, covering lighting, power, alarms, emergency lighting, IT, communications cabling and ancillary services.</p>
      <p>All installations are managed by our skilled engineers, comply with the relevant Australian Standards, and are fully certified and documented.</p>
    </div>
    {spec("Electrical systems services", ["Design", "Installation", "Programmed maintenance", "24-hour breakdown service", "Documentation"])}
  </div>
</section>
<section class="section band-soft">
  <div class="wrap duo">
    <div class="duo-card c-elec">
      <span class="duo-ic">{ic("check")}</span>
      <h2>Inspection and testing of leads and tools</h2>
      <p>To help you comply with current health and safety legislation, we offer a full test and inspection service for electrical leads and tools, with an inspection report including recommendations and appropriate testing schedules.</p>
    </div>
    <div class="duo-card c-net">
      <span class="duo-ic">{ic("cable")}</span>
      <h2>Electrical and IT cabling in one project</h2>
      <p>Because we have the skills and resources for both electrical and IT cabling, we can combine them into one project: a single point of contact, full coordination of any changes, and improved delivery and documentation.</p>
    </div>
  </div>
</section>
{cta_band("Need electrical work or programmed maintenance?")}'''
    page("electrical.html", "Commercial &amp; Industrial Electrical Services | The Nerencom Group",
         "Electrical systems design, installation, programmed maintenance, 24-hour breakdown service and test and inspection of leads and tools. The Nerencom Group, Beresfield NSW.", body)


# ---------------------------------------------------------------- about
def build_about():
    body = f'''<section class="page-head c-net">
  <div class="wrap ph-in">
    <p class="kicker">About us</p>
    <h1>The Nerencom Group</h1>
    <p class="lead">Formed in 1999 and dedicated to providing excellent IT and communications solutions, from network design and premises cabling through to business telephone systems and electrical services.</p>
  </div>
  <div class="ph-cable" aria-hidden="true"></div>
</section>
<section class="section">
  <div class="wrap two-col">
    <div class="prose">
      <h2>Based in the Hunter Valley</h2>
      <p>Over the years The Nerencom Group has developed into a leader in the design, installation and maintenance of converged voice and data systems. These systems help clients improve their customer service and boost productivity by letting staff communicate more efficiently with customers, suppliers, stakeholders and each other.</p>
      <p>Strategically based in the Hunter Valley of NSW, we provide business solutions that fix problems in our clients&rsquo; operations, so they can realise improved efficiencies, improved profits and a stronger customer focus.</p>
      <p>As a Nerencom customer you can be assured of the best possible equipment, service and installation. We know the importance of working with you to minimise disruptions and complete your projects on time.</p>
    </div>
    <aside class="md-card">
      <span class="md-ic">{ic("users")}</span>
      <p class="kicker">Managing Director</p>
      <h2>Neil Stevens</h2>
      <p>Neil is recognised as an innovator and leader in the IT and communications industry. Combining over 20 years of hands-on practical experience, he has long advocated for high levels of education, training and industry qualifications for his staff.</p>
      <p>As a tribute to that emphasis on training, our engineers, electricians and technicians are amongst the most highly qualified in this industry sector.</p>
    </aside>
  </div>
</section>
<section class="section band-ink">
  <div class="wrap commit-in">
    <div>
      <p class="kicker kicker-light">Our team</p>
      <h2>Every staff member is committed to</h2>
      <p>We value team effort and professional standards. Our staff specialise in particular industry sectors, are fully qualified in their area of speciality, and bring years of experience at the forefront of the industry.</p>
    </div>
    <ol class="int-list">
      <li><span class="int-no">01</span><div><h3>Putting the client first</h3><p>The best interest of the client, at all times.</p></div></li>
      <li><span class="int-no">02</span><div><h3>A safe workplace</h3><p>Participating in providing a safe working environment.</p></div></li>
      <li><span class="int-no">03</span><div><h3>Owning the quality</h3><p>Taking responsibility for the quality of their work.</p></div></li>
      <li><span class="int-no">04</span><div><h3>Ethics and care</h3><p>Acting ethically and professionally, with high standards of customer care.</p></div></li>
    </ol>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">Our values</p>
      <h2>What underpins everything we do</h2>
    </div>
    <div class="values">
      <div><h3>Customer focus</h3><p>Building deep and firm relationships by delivering innovative, effective, tailored IT and communication services.</p></div>
      <div><h3>Culture</h3><p>A culture that actively promotes group and individual achievement, with high energy, mutual respect and a positive, committed workforce.</p></div>
      <div><h3>Staff</h3><p>Treating our staff and colleagues with respect, consistency, honesty and open communication.</p></div>
      <div><h3>Training clients too</h3><p>We put real time into training clients to use all the features of their new systems, so they make every possible gain.</p></div>
    </div>
  </div>
</section>
<section class="section band-soft">
  <div class="wrap creds">
    <div>
      <p class="kicker">Approvals and credentials</p>
      <h2>Qualified, certified and government approved</h2>
    </div>
    <ul class="cred-list" role="list">
      <li>{ic("shield")}<span>State Government Approved ICT Services Supplier under Contract 2020 and GTA&nbsp;5</span></li>
      <li>{ic("check")}<span>Preferred installer for State Government Departments</span></li>
      <li>{ic("cable")}<span>Fully certified for Molex Premise Networks and AMP Netconnect</span></li>
      <li>{ic("voice")}<span>Technology partners include Nortel Networks and Avaya</span></li>
      <li>{ic("doc")}<span>Our technicians carry an ACA licence</span></li>
    </ul>
    <p class="downloads"><a class="btn btn-navy" href="downloads/nerencom-company-profile.pdf">{ic("doc")}<span>Download our company profile (PDF)</span></a> <a class="text-link" href="downloads/nerencom-terms-and-conditions.pdf">Terms and conditions of trade (PDF) {ic("arrow")}</a></p>
  </div>
</section>
{cta_band("Let&rsquo;s talk about your next project")}'''
    page("about.html", "About The Nerencom Group | Hunter Valley, Since 1999",
         "The Nerencom Group was formed in 1999 in the Hunter Valley. Highly qualified engineers, electricians and technicians led by Managing Director Neil Stevens. State Government approved ICT supplier.", body)


# ---------------------------------------------------------------- contact
def build_contact():
    opts = "".join(f"<option>{p[3]}</option>" for p in PORTS)
    body = f'''<section class="page-head c-voice">
  <div class="wrap ph-in">
    <p class="kicker">Contact us</p>
    <h1>Talk to us about your project</h1>
    <p class="lead">Whether your requirement is in IT or communications, from network design and premises cabling through to business telephone systems and electrical services, Nerencom will provide practical, prompt and cost-effective solutions.</p>
  </div>
  <div class="ph-cable" aria-hidden="true"></div>
</section>
<section class="section">
  <div class="wrap contact-in">
    <div class="contact-card">
      <h2>Get in touch</h2>
      <ul class="c-list">
        <li>{ic("phone")}<div><span class="c-lab">Phone</span><a class="c-big" href="{TEL}">{PHONE}</a></div></li>
        <li>{ic("mail")}<div><span class="c-lab">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{ic("pin")}<div><span class="c-lab">Address</span><span>Unit 7, 24 Enterprise Drive<br>Beresfield NSW 2322</span><a class="text-link" href="https://www.google.com/maps/search/?api=1&amp;query=Unit+7+24+Enterprise+Drive+Beresfield+NSW+2322">Get directions {ic("arrow")}</a></div></li>
        <li>{ic("doc")}<div><span class="c-lab">Postal address</span><span>P.O. Box 803<br>Cessnock NSW 2325</span></div></li>
        <li>{ic("clock")}<div><span class="c-lab">Office hours</span><span>Monday to Friday, 9:00am to 5:30pm</span><span class="c-note">24-hour breakdown service for electrical clients</span></div></li>
      </ul>
    </div>
    <div class="form-wrap" id="enquiry">
      <h2>Send an enquiry</h2>
      <p>Tell us a little about what you need and we&rsquo;ll get back to you.</p>
      <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don&rsquo;t fill this out: <input name="bot-field"></label></p>
        <div class="f-row">
          <p><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></p>
          <p><label for="f-org">Organisation</label><input id="f-org" name="organisation" autocomplete="organization"></p>
        </div>
        <div class="f-row">
          <p><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></p>
          <p><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></p>
        </div>
        <p><label for="f-svc">What do you need help with?</label><select id="f-svc" name="service"><option>Not sure yet / a combination</option>{opts}</select></p>
        <p><label for="f-msg">About your project</label><textarea id="f-msg" name="message" rows="6" required></textarea></p>
        <button class="btn btn-orange btn-lg" type="submit">{ic("send")}<span>Send enquiry</span></button>
      </form>
    </div>
  </div>
</section>'''
    page("contact.html", "Contact The Nerencom Group | Beresfield NSW",
         "Contact The Nerencom Group on (02) 4966 0155 or info@nerencom.com.au. Unit 7, 24 Enterprise Drive, Beresfield NSW 2322. Electrical, data cabling, IT and phone system projects.", body)


def build_misc():
    body = f'''<section class="page-head c-cab short">
  <div class="wrap ph-in">
    <p class="kicker">Message sent</p>
    <h1>Thanks, we&rsquo;ve got your enquiry</h1>
    <p class="lead">We&rsquo;ll be in touch soon. If it&rsquo;s urgent, please call us on <a href="{TEL}">{PHONE}</a>.</p>
    <div class="hero-btns"><a class="btn btn-orange btn-lg" href="index.html">{ic("arrow")}<span>Back to home</span></a></div>
  </div>
  <div class="ph-cable" aria-hidden="true"></div>
</section>'''
    page("thanks.html", "Thank you | The Nerencom Group", "Thanks for contacting The Nerencom Group. We'll be in touch soon.", body)
    body = f'''<section class="page-head c-elec short">
  <div class="wrap ph-in">
    <p class="kicker">Error 404</p>
    <h1>That page isn&rsquo;t connected</h1>
    <p class="lead">The page you were looking for has moved or no longer exists. Try one of our services below, or call us on <a href="{TEL}">{PHONE}</a>.</p>
    <div class="hero-btns"><a class="btn btn-orange btn-lg" href="index.html">{ic("arrow")}<span>Back to home</span></a></div>
  </div>
  <div class="ph-cable" aria-hidden="true"></div>
</section>
<section class="section"><div class="wrap">{port_grid()}</div></section>'''
    page("404.html", "Page not found | The Nerencom Group", "Sorry, that page couldn't be found on The Nerencom Group website.", body)
    pages = ["", "telecommunications.html", "networks.html", "data-cabling.html", "electrical.html", "about.html", "contact.html"]
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + "".join(f"  <url><loc>{DOMAIN}{p}</loc></url>\n" for p in pages) + "</urlset>\n")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")


if __name__ == "__main__":
    build_index(); build_services(); build_about(); build_contact(); build_misc()
    print("built")

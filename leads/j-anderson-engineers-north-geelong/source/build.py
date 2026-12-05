#!/usr/bin/env python3
"""Generate J. Anderson & Co site pages."""
import json, sys
from pathlib import Path

OUT = Path(sys.argv[1])
DOM = "https://www.janderson.com.au/"
PHONE = "(03) 5240 4888"
TEL = "tel:+61352404888"
EMAIL = "sales@janderson.com.au"

I = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'lathe': '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 4v3M12 17v3M4 12h3M17 12h3"/>',
 'weld': '<path d="M4 20h16"/><path d="M7 20V9l5-5 5 5v11"/><path d="M10 14h4"/>',
 'gear': '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
 'wrench': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
 'cad': '<rect x="3" y="4" width="18" height="13" rx="1"/><path d="M8 21h8M12 17v4M7 13l3-5 3 3 4-4"/>',
 'crane': '<path d="M3 21h18M6 21V4h12M6 8h12M14 4v4M18 4v9"/><path d="M16 13h4v3h-4z"/>',
 'truck': '<path d="M2 7h11v9H2zM13 10h4l4 3v3h-8"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
}

def ic(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'

NAV = [("index.html", "Home"), ("services.html", "What we do"), ("capacity.html", "Capacity"),
       ("sample_projects.html", "Projects"), ("about_us.html", "About"), ("contact.html", "Contact")]

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap">'

JSONLD = {
  "@context": "https://schema.org", "@type": "LocalBusiness",
  "name": "J. Anderson & Co Pty Ltd", "alternateName": "Anderson Engineers",
  "description": "Engineering, machining and fabrication/boilermaking workshop in North Geelong, serving industry across Australia since 1958.",
  "url": DOM, "logo": DOM + "images/anderson-logo.png", "image": DOM + "images/cecap-machine-on-low-loader.jpg",
  "telephone": "+61 3 5240 4888", "faxNumber": "+61 3 5278 8120", "email": EMAIL,
  "foundingDate": "1958", "founder": {"@type": "Person", "name": "Jack Anderson"},
  "address": {"@type": "PostalAddress", "streetAddress": "121 Douro Street", "addressLocality": "North Geelong",
              "addressRegion": "VIC", "postalCode": "3215", "addressCountry": "AU"},
  "areaServed": "Australia",
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:30", "closes": "17:00"}],
  "slogan": "On time at the right price",
}

def page(fname, title, desc, body, h_extra="", og_img="images/cecap-machine-on-low-loader.jpg"):
    url = DOM if fname == "index.html" else DOM + fname
    nav = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a></li>' for h, t in NAV)
    ld = f'<script type="application/ld+json">{json.dumps(JSONLD, ensure_ascii=False)}</script>\n' if fname == "index.html" else ""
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
<meta property="og:image" content="{DOM}{og_img}">
<meta name="theme-color" content="#15191c">
<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
{ld}{h_extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap head-row">
    <a class="brand" href="index.html"><img src="images/anderson-logo.png" alt="Anderson Engineers (J. Anderson &amp; Co), home" width="349" height="203"><span class="brand-text"><span class="brand-name">J. Anderson &amp; Co</span><span class="brand-sub">Engineers &middot; North Geelong</span></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{ic("menu")}<span>Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="btn btn-green head-call" href="{TEL}">{ic("phone")} {PHONE}</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="images/anderson-logo.png" alt="Anderson Engineers" width="349" height="203" loading="lazy">
      <p class="foot-motto">On time at the right price.</p>
      <p>Engineering, machining and fabrication for industry across Australia, from North Geelong since 1958.</p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list">
        <li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
        <li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ic("pin")}<span>121 Douro Street<br>North Geelong VIC 3215</span></li>
        <li>{ic("clock")}<span>Mon&ndash;Fri 7:30 am &ndash; 5:00 pm</span></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-nav">{nav}</ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>&copy; 2026 J. Anderson &amp; Co Pty Ltd &middot; ABN 45 004 693 912 &middot; Fax (03) 5278 8120 &middot; PO Box 5340, Geelong North VIC 3215</p>
  </div>
</footer>
<div class="callbar" aria-label="Quick contact">
  <a href="{TEL}">{ic("phone")} Call</a>
  <a href="mailto:{EMAIL}">{ic("mail")} Email</a>
</div>
<script src="script.js" defer></script>
</body>
</html>
'''
    (OUT / fname).write_text(html)


def dim(label=""):
    lab = f'<span class="dim-label">{label}</span>' if label else ""
    return f'<span class="dim" aria-hidden="true"><span class="dim-line"></span>{lab}</span>'

def head(eyebrow, h2, intro="", cls=""):
    p = f'<p class="sec-intro">{intro}</p>' if intro else ""
    return f'<div class="sec-head {cls}"><p class="eyebrow">{eyebrow}</p><h2>{h2}</h2>{dim()}{p}</div>'

def fig(img, alt, cap, cls="ph"):
    return f'<figure class="{cls}"><img src="images/{img}.jpg" alt="{alt}"><figcaption>{cap}</figcaption></figure>'

def cta(title="Got a drawing or a job to quote?", text="Call the workshop or email your drawings to sales. Every project is personally managed by a member of our management team, from concept through to completion."):
    return f'''<section class="cta">
  <div class="wrap cta-row">
    <div>
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-green btn-lg" href="{TEL}">{ic("phone")} Call {PHONE}</a>
      <a class="btn btn-ghost btn-lg" href="mailto:{EMAIL}">{ic("mail")} {EMAIL}</a>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- index
index = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow eyebrow-light">Engineering <span class="dia">&diams;</span> Machining <span class="dia">&diams;</span> Fabrication</p>
      <h1>Engineering, machining and fabrication under one roof in Geelong</h1>
      <p class="lead">Serving industry across Australia since 1958. Our trades-qualified team fabricates and machines complex components in the same workshop, so we keep complete control of quality, from one-off parts to complete machines.</p>
      <div class="hero-actions">
        <a class="btn btn-green btn-lg" href="{TEL}">{ic("phone")} Call {PHONE}</a>
        <a class="btn btn-ghost btn-lg" href="contact.html">Send an enquiry {ic("arrow")}</a>
      </div>
    </div>
    <div class="hero-view">
      {dim("Douro Street, North Geelong")}
      <figure class="drawing">
        <img src="images/cecap-machine-on-low-loader.jpg" alt="A large blue machine built by J. Anderson &amp; Co loaded on a low-loader truck outside the Anderson Engineers workshop in North Geelong" width="800" height="600">
        <figcaption class="title-block">
          <span><b>Project</b>CECAP machine, over 66 t</span>
          <span><b>Scope</b>Machined, built, tested, transported, installed</span>
        </figcaption>
      </figure>
    </div>
  </div>
  <div class="wrap">
    <ul class="facts">
      <li><strong>1958</strong><span>started by Jack Anderson on this site</span></li>
      <li><strong>3,000 m&sup2;+</strong><span>undercover workshop, heavy-truck access</span></li>
      <li><strong>7 &times; 10 t</strong><span>overhead cranes</span></li>
      <li><strong>150+</strong><span>companies choose J. Anderson &amp; Co</span></li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {head("What we do", "Three trades, one workshop", "We fabricate and machine in the same workshop. That broad capability means one supplier, one project manager and one set of quality standards for the whole job.")}
    <div class="trio">
      <a class="trio-card" href="services.html#machining">
        <img src="images/geminis-lathe.jpg" alt="Long shaft being turned on the Geminis manual lathe">
        <div class="trio-body"><h3>{ic("lathe")} Machining</h3><p>Manual and CNC turning, milling and boring, including lathes up to 5,000 mm long and a horizontal borer with a 2,500 &times; 2,500 mm table.</p><span class="more">Machining {ic("arrow")}</span></div>
      </a>
      <a class="trio-card" href="services.html#fabrication">
        <img src="images/300-tonne-press.jpg" alt="Tradesman bending plate on the 300 tonne brake press">
        <div class="trio-body"><h3>{ic("weld")} Fabrication &amp; boilermaking</h3><p>A 300 tonne brake press, plate and section rollers, guillotine, bandsaw and a full range of MIG, TIG, arc and spot welding.</p><span class="more">Fabrication {ic("arrow")}</span></div>
      </a>
      <a class="trio-card" href="services.html#machine-building">
        <img src="images/1600mm-valve-refurbishment.jpg" alt="Large yellow 1600 mm gate valve after refurbishment in the workshop">
        <div class="trio-body"><h3>{ic("gear")} Machine building &amp; refurbishment</h3><p>Complete machines and production lines, plus refurbishing valves up to 1,600 mm, high-capacity pumps and gearboxes, all tested in house.</p><span class="more">Building &amp; refurbishing {ic("arrow")}</span></div>
      </a>
    </div>
  </div>
</section>

<section class="section section-steel">
  <div class="wrap split">
    <div class="split-photos">
      <img class="sp-a" src="images/scharmann-horizontal-borer.jpg" alt="Operator at the large Scharmann WB horizontal borer">
      <img class="sp-b" src="images/okuma-cnc-lathe.jpg" alt="Machinist programming the Okuma CNC lathe">
    </div>
    <div class="split-copy">
      <p class="eyebrow">Capacity</p>
      <h2>Built to handle the largest of jobs</h2>
      {dim()}
      <p>Our North Geelong workshop is just off the Geelong to Melbourne highway, over the road from the railway and very close to the Geelong Port, with easy access for even the biggest transport vehicles.</p>
      <ul class="ticks">
        <li>More than 3,000 m&sup2; of undercover workshop</li>
        <li>Seven overhead gantry cranes, each with a 10 tonne lift</li>
        <li>Large horizontal borer: 5,050 mm cross travel, 2,460 mm vertical travel</li>
        <li>CNC mills with a 2,500 &times; 1,000 &times; 1,000 mm work envelope, up to 4 axis</li>
        <li>Full 3D CAD/CAM: we import any drawing file type directly</li>
      </ul>
      <a class="btn btn-dark" href="capacity.html">See the full equipment list {ic("arrow")}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {head("Sample projects", "From precision parts to 66-tonne machines")}
    <div class="strip">
      {fig("conveyors", "Orange conveyor frames fabricated in the workshop", "Conveyors")}
      {fig("hydraulic-cylinder-ends", "Two machined hydraulic cylinder ends", "Hydraulic cylinder ends")}
      {fig("mining-gearbox-refurbishment", "Large green mining-industry gearbox being refurbished under the crane", "Mining gearbox refurbishment")}
      {fig("turnover-jig", "Yellow turnover jig built by J. Anderson &amp; Co", "Turnover jig")}
    </div>
    <p class="center"><a class="btn btn-dark" href="sample_projects.html">See all sample projects {ic("arrow")}</a></p>
  </div>
</section>

<section class="section section-dark values">
  <div class="wrap values-grid">
    <div>
      <p class="eyebrow eyebrow-light">Our values</p>
      <p class="motto">On time at the right&nbsp;price.</p>
      {dim()}
    </div>
    <div class="values-copy">
      <p>We are driven to give our customers the best quality outcome for their project needs, on time and at the right price. To this end, each project is personally managed by a member of our management team from concept through to completion.</p>
      <p>To retain and build upon our decades of experience, we provide our employees with the best working conditions we can so that they, in turn, can put their best work into your project.</p>
      <a class="link-light" href="about_us.html">About J. Anderson &amp; Co {ic("arrow")}</a>
    </div>
  </div>
</section>

{cta()}'''

page("index.html", "J. Anderson & Co | Engineering, machining & fabrication, North Geelong",
     "Geelong engineering, machining and fabrication/boilermaking workshop since 1958. 3,000 m² workshop with 10 tonne cranes, capable of large and complex projects. Call (03) 5240 4888.",
     index)

# ---------------------------------------------------------------- services
services = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">What we do</p>
    <h1>Machining, fabrication, machine building and refurbishment</h1>
    <p class="lead">Our highly skilled, trades-qualified team share decades of experience and are experts at fabricating and machining complex components in a variety of materials.</p>
    <nav class="jump" aria-label="On this page"><a href="#machining">Machining</a><a href="#fabrication">Fabrication</a><a href="#cad-cam">3D CAD/CAM</a><a href="#machine-building">Machine building</a><a href="#refurbishment">Refurbishment</a></nav>
  </div>
</section>

<section class="section" id="machining">
  <div class="wrap feature">
    <div class="feature-copy">
      <p class="eyebrow">01 &middot; Machining</p>
      <h2>Manual and CNC machining</h2>
      {dim()}
      <p>A big range of manual machines alongside CNC mills, CNC lathes and a CNC horizontal borer. Manual lathes take work up to 5,000 mm long with a 1,000 mm swing, and the large horizontal borer has a 2,500 &times; 2,500 mm table.</p>
      <ul class="ticks">
        <li>Turning, milling, boring, grinding, planing and slotting</li>
        <li>CNC milling up to 4 axis in a 2,500 &times; 1,000 &times; 1,000 mm envelope</li>
        <li>High-tolerance multi-axis machining</li>
        <li>Electric discharge machining (EDM)</li>
      </ul>
      <a class="text-link" href="capacity.html#manual">Machine sizes and envelopes {ic("arrow")}</a>
    </div>
    <div class="feature-media two">
      {fig("lagun-cnc-mill", "Machinist at the Lagun CNC mill", "Lagun CNC mill")}
      {fig("vtec-vertical-machining-centre", "Operator at the Vtec vertical machining centre", "Vtec vertical machining centre")}
    </div>
  </div>
</section>

<section class="section section-steel" id="fabrication">
  <div class="wrap feature flip">
    <div class="feature-copy">
      <p class="eyebrow">02 &middot; Fabrication</p>
      <h2>Fabrication and boilermaking</h2>
      {dim()}
      <p>Frames, platforms, tanks, cabinets and structures fabricated in the same workshop where they're machined, with seven 10 tonne overhead cranes and plenty of space for large projects.</p>
      <ul class="ticks">
        <li>300 tonne brake press, 3,700 mm wide</li>
        <li>Plate rollers up to 2,500 mm wide, plus section rollers</li>
        <li>3,000 mm guillotine (cuts 10 mm plate) and automatic bandsaw</li>
        <li>MIG, TIG, arc and spot welding</li>
      </ul>
    </div>
    <div class="feature-media two">
      {fig("section-rolling", "Tradesman at the section rolling machine", "Section rolling")}
      {fig("large-frame", "Large white fabricated frame in the workshop", "Large frame")}
    </div>
  </div>
</section>

<section class="section" id="cad-cam">
  <div class="wrap feature">
    <div class="feature-copy">
      <p class="eyebrow">03 &middot; 3D CAD/CAM</p>
      <h2>Fully 3D programming</h2>
      {dim()}
      <p>We can import any drawing file type directly into our software. Both our CNC mills and CNC lathes run the same software, so we can quickly and easily program complex parts and export them directly to the machines.</p>
      <p>All our CNC operators are highly experienced at programming and machining complex 3D components.</p>
    </div>
    <div class="feature-media two">
      {fig("3d-contours-milled", "Coolant spraying as 3D contours are milled over compound angles", "3D contours milled over compound angles")}
      {fig("multi-axis-toolpath", "Screen showing a multi-axis machining toolpath on an impeller", "Multi-axis machining toolpath")}
    </div>
  </div>
</section>

<section class="section section-dark" id="machine-building">
  <div class="wrap">
    {head("04 &middot; Machine building", "Complete machines and production lines", "We design, fabricate, machine, assemble and integrate. Examples include:", "on-dark")}
    <ol class="cases">
      <li><h3>Developmental CECAP machine</h3><p>The manufacture of a developmental CECAP (Continuous Equal Channel Angular Process) machine. Weighing over 66 tonnes and requiring large components to be precision machined, we constructed, tested, transported and installed the unit.</p></li>
      <li><h3>Windscreen assembly line</h3><p>A full assembly line for producing the front and rear windscreen glass for the Toyota Camry: fabricating the frames, machining all the parts, assembly and integration with pneumatic and electrical control systems.</p></li>
      <li><h3>Fabric processing machine</h3><p>The design and construction of a fabric processing machine for a local company in the medical industry, built to run at high temperatures with hydraulic and electric motors controlled by PLC.</p></li>
      <li><h3>Explosives production line</h3><p>A new production line for an explosives company, which required specialised non-static materials and emergency systems.</p></li>
    </ol>
    <div class="strip strip-3">
      {fig("cecap-machine-on-low-loader", "The CECAP machine loaded on a low-loader outside the workshop", "CECAP machine leaving the workshop")}
      {fig("fabric-processing-machine", "Fabric processing machine with a roll of fabric, built by J. Anderson &amp; Co", "Fabric processing machine")}
      {fig("production-line-frame", "Long blue production line under construction in the workshop", "Production line in the workshop")}
    </div>
  </div>
</section>

<section class="section" id="refurbishment">
  <div class="wrap">
    {head("05 &middot; Refurbishment", "Valves, pumps, gearboxes and specialist machines", "All inspection, assessment, refurbishing and testing is carried out in house.")}
    <div class="refurb">
      <figure class="ph tall"><img src="images/1600mm-valve-refurbishment.jpg" alt="Yellow 1600 mm gate valve standing upright in the workshop after refurbishment"><figcaption>1,600 mm valve</figcaption></figure>
      <div class="refurb-list">
        <div class="refurb-item"><h3>{ic("wrench")} Valves up to 1,600 mm</h3><p>We refurbish valves of all shapes and sizes up to 1,600 mm inside diameter. The body and cap castings of the valve shown weigh over 11 tonnes. We replace the shaft and nut that raise and lower the gate, replace all the bronze wear strips, then re-assemble, re-paint and test.</p></div>
        <div class="refurb-item"><h3>{ic("gear")} High-capacity pumps</h3><p>Expert refurbishment of high-capacity pumps, with all inspection, assessment, refurbishing and testing done in house.</p></div>
        <div class="refurb-item"><h3>{ic("lathe")} Gearboxes</h3><p>Gearboxes of all shapes and sizes. The mining-industry gearbox shown rotates a 9 metre shaft with large, heavy paddles, so it has to be refurbished and checked to a very high standard to cope with the torque and a difficult operating environment.</p></div>
        <div class="refurb-item"><h3>{ic("crane")} Specialist machines</h3><p>Refurbishment of specialist machines of unique design, for production or workshop use.</p></div>
      </div>
      <figure class="ph tall"><img src="images/mining-gearbox-refurbishment.jpg" alt="Green mining gearbox lifted by crane during refurbishment"><figcaption>Mining gearbox</figcaption></figure>
    </div>
  </div>
</section>

{cta()}'''

page("services.html", "What we do | Machining, fabrication & refurbishment | J. Anderson & Co Geelong",
     "Manual and CNC machining, fabrication and boilermaking, 3D CAD/CAM, machine building and refurbishment of valves, pumps and gearboxes in North Geelong.",
     services)

# ---------------------------------------------------------------- capacity
def spec(rows):
    r = "".join(f'<tr><td class="qty">{q}</td><th scope="row">{m}</th><td>{c}</td></tr>' for q, m, c in rows)
    return f'<div class="table-wrap"><table class="spec"><thead><tr><th scope="col">Qty</th><th scope="col">Machine</th><th scope="col">Capacity</th></tr></thead><tbody>{r}</tbody></table></div>'

manual = spec([
 ("10", "Manual lathe", "5,000 mm long &times; 1,000 mm swing"),
 ("6", "Manual mill", "1,000 mm long &times; 600 mm wide &times; 500 mm high"),
 ("1", "Surface grinder", "1,000 mm long &times; 300 mm wide &times; 250 mm high"),
 ("1", "Cylindrical grinder", "260 mm dia swing &times; 600 mm long"),
 ("2", "Planer", "5,230 mm long &times; 1,800 mm wide &times; 1,220 mm high"),
 ("2", "Slotter", "900 mm throat &times; 533 mm stroke"),
 ("1", "Large horizontal borer", "2,500 &times; 2,500 mm table; 5,050 mm cross travel &times; 2,460 mm vertical travel"),
 ("1", "Large radial drill", "&ndash;"),
 ("1", "Electric discharge machine", "1,200 &times; 600 mm table, 800 mm high"),
])
cnc = spec([
 ("3", "CNC mill", "2,500 &times; 1,000 &times; 1,000 mm work envelope, up to 4 axis"),
 ("2", "CNC lathe", "1,400 mm long travel &times; 600 mm dia swing &times; 70 mm dia bore"),
 ("1", "CNC horizontal borer", "1,250 &times; 1,400 mm table; 1,600 mm cross &times; 1,250 mm vertical &times; 1,600 mm longitudinal travel; 710 mm spindle travel"),
])
fab = spec([
 ("1", "Brake press", "3,700 mm wide, 300 tonne &times; 310 mm throat"),
 ("1", "Section rollers", "&ndash;"),
 ("3", "Plate rollers", "2,500 mm wide"),
 ("1", "Automatic bandsaw", "Up to 280 mm diameter"),
 ("1", "Guillotine", "3,000 mm long, cuts 10 mm plate"),
 ("3", "Arbour press", "1,650 mm high &times; 1,290 mm wide; 8&frac14;&Prime; dia ram &times; 550 mm throat, 150 tonnes force"),
 ("&ndash;", "Welding", "Full range: MIG, TIG, arc and spot welding"),
 ("7", "Overhead crane", "10 tonne lift"),
])

capacity = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">Capacity</p>
    <h1>A well-equipped, spacious workshop able to handle very large jobs</h1>
    <p class="lead">More than 3,000 m&sup2; of undercover workshop with seven gantry cranes, just off the Geelong to Melbourne highway, over the road from the railway and very close to the Geelong Port.</p>
    <ul class="facts facts-tight">
      <li><strong>7 &times; 10 t</strong><span>overhead cranes</span></li>
      <li><strong>5,050 mm</strong><span>borer cross travel</span></li>
      <li><strong>300 t</strong><span>brake press, 3,700 mm wide</span></li>
      <li><strong>4 axis</strong><span>CNC milling</span></li>
    </ul>
  </div>
</section>

<section class="section" id="manual">
  <div class="wrap spec-block">
    <div class="spec-side">
      <p class="eyebrow">Equipment list</p>
      <h2>Manual machining</h2>
      {dim()}
      {fig("scharmann-horizontal-borer", "The Scharmann WB horizontal borer", "Scharmann WB horizontal borer")}
      {fig("geminis-lathe", "Long workpiece on the Geminis lathe", "Geminis lathe")}
    </div>
    <div class="spec-main">{manual}</div>
  </div>
</section>

<section class="section section-steel" id="cnc">
  <div class="wrap spec-block">
    <div class="spec-side">
      <p class="eyebrow">Equipment list</p>
      <h2>CNC machining</h2>
      {dim()}
      {fig("okuma-cnc-lathe", "The Okuma CNC lathe", "Okuma N.C. lathe")}
      {fig("union-horizontal-borer", "The Union CNC horizontal borer", "Union horizontal borer")}
    </div>
    <div class="spec-main">{cnc}
      <div class="note">
        <h3>{ic("cad")} 3D CAD/CAM programming</h3>
        <p>Fully three-dimensional programming. We import any drawing file type directly into our software, and both the CNC mills and CNC lathes run the same software, so complex parts are programmed quickly and exported straight to the machines.</p>
      </div>
      <div class="strip strip-3 small">
        {fig("3d-mould-drawing", "3D mould drawing on screen", "3D mould drawing")}
        {fig("3d-contour-program", "Program for 3D contours on screen", "Program for 3D contours")}
        {fig("vtec-vertical-machining-centre", "The Vtec vertical machining centre", "Vtec vertical machining centre")}
      </div>
    </div>
  </div>
</section>

<section class="section" id="fabrication">
  <div class="wrap spec-block">
    <div class="spec-side">
      <p class="eyebrow">Equipment list</p>
      <h2>Fabrication and boilermaking</h2>
      {dim()}
      {fig("300-tonne-press", "Bending plate on the 300 tonne press", "300 tonne press")}
      {fig("stirrer-shaft", "Long stirrer shaft with paddles on a truck", "Stirrer shaft")}
    </div>
    <div class="spec-main">{fab}
      <div class="note">
        <h3>{ic("truck")} Easy in, easy out</h3>
        <p>The workshop has easy access for even the biggest transport vehicles, so large frames, machines and castings can be delivered and collected without fuss.</p>
      </div>
    </div>
  </div>
</section>

{cta("Not sure if it fits?", "Send us the drawing or the dimensions and we'll tell you straight away whether it fits our machines.")}'''

page("capacity.html", "Capacity & equipment list | J. Anderson & Co, North Geelong",
     "Equipment list and machine capacities: manual and CNC lathes, mills and borers, 300 tonne brake press, plate rollers and seven 10 tonne overhead cranes in a 3,000 m² Geelong workshop.",
     capacity)

# ---------------------------------------------------------------- projects
projects = [
 ("cecap-machine-on-low-loader", "Developmental CECAP machine on a low-loader outside the workshop", "Developmental CECAP machine"),
 ("hydraulic-cylinder-ends", "Two machined hydraulic cylinder ends on a bench", "Hydraulic cylinder ends: high-tolerance multi-axis machining"),
 ("turnover-jig", "Yellow turnover jig", "Turnover jig"),
 ("sample-dryer", "Stainless sample dryer with its lid open, beside a worker", "Sample dryer"),
 ("stainless-steel-components", "Stainless steel components laid out on the floor", "Stainless steel components"),
 ("two-stage-pump-housings", "Machined two-stage pump housings on pallets", "2-stage pump housings"),
 ("fabric-processing-machine", "Fabric processing machine with a roll of fabric", "Fabric processing machine"),
 ("conveyors", "Orange conveyor frames in the workshop", "Conveyors"),
 ("hydraulic-tank-cabinets", "Grey hydraulic tank cabinets with doors open", "Hydraulic tank cabinets"),
 ("cabinets", "Two grey steel cabinets", "Cabinets"),
 ("valve-shaft-and-nut", "Long valve shaft and nut on the workshop floor", "Valve shaft &amp; nut"),
 ("robot-head-fingers", "Pair of machined robot head fingers", "Robot head fingers"),
 ("mining-gearbox-refurbishment", "Mining gearbox being refurbished", "Mining gearbox refurbishment"),
 ("mirror-button-tooling", "Machined mirror button tooling parts beside a steel rule", "Mirror button tooling"),
 ("vibrating-table-frame", "Fabricated vibrating table frame", "Vibrating table frame"),
 ("1600mm-valve-refurbishment", "Yellow 1600 mm gate valve after refurbishment", "1,600 mm valve refurbishment"),
 ("machined-mould-label", "Machined label for a plastic mould", "Machined label for plastic mould"),
 ("large-platform", "Large yellow platform with stairs and handrails", "Large platform"),
 ("four-tonne-bath-pan", "Four tonne steel bath pan", "4 tonne bath pans"),
 ("aluminium-amplifier-part", "Machined aluminium part for a retro amplifier", "Aluminium part for retro amplifier"),
 ("large-hydraulic-oil-tank", "Very large hydraulic oil tank on a trailer", "Largest hydraulic oil tank built in the Southern Hemisphere"),
 ("gantry-pins", "Machined gantry pins and bronze bushes", "Gantry pins"),
 ("hydraulic-tester", "Blue hydraulic tester on wheels", "Hydraulic tester"),
 ("bronze-pump-housing", "Machined bronze pump housings", "Bronze pump housing"),
 ("machine-sections-assembly", "Blue machine sections being assembled", "Machine build in progress"),
 ("production-line-frame", "Long blue production line frame", "Production line"),
 ("machine-assembly-green", "Green machine assembly with a lifting arm", "Machine assembly"),
 ("teal-machine-platform", "Teal machine platform with stairs", "Machine platform"),
 ("blue-machine-stands", "Three tall blue machine stands", "Machine stands"),
 ("rolled-drum-machining", "Large rolled steel drum on a machine in the workshop", "Large drum in the workshop"),
]
cards = "\n".join(f'<li><figure class="ph"><img src="images/{f}.jpg" alt="{a}"><figcaption>{c}</figcaption></figure></li>' for f, a, c in projects)
proj = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">Sample projects</p>
    <h1>Sample projects from the North Geelong workshop</h1>
    <p class="lead">A selection of parts, fabrications, machines and refurbishments, from machined labels and amplifier parts to 4 tonne bath pans and the largest hydraulic oil tank built in the Southern Hemisphere.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <ul class="gallery">
{cards}
    </ul>
  </div>
</section>
{cta()}'''
page("sample_projects.html", "Sample projects | J. Anderson & Co engineers, Geelong",
     "Sample machining, fabrication, machine building and refurbishment projects by J. Anderson & Co: pump housings, hydraulic tanks, platforms, valves, gearboxes and complete machines.",
     proj)

# ---------------------------------------------------------------- about
staff = [("john", "John Bath", "john@janderson.com.au", "(03) 5240 4824", "+61352404824"),
         ("tim", "Tim Beckwith", "tim@janderson.com.au", "(03) 5240 4825", "+61352404825"),
         ("fred", "Fred Webster", "fred@janderson.com.au", "(03) 5240 4822", "+61352404822")]
def people(cls="people"):
    return f'<ul class="{cls}">' + "".join(
        f'<li><img src="images/{k}.jpg" alt="{n}" width="100" height="150" loading="lazy"><div><h3>{n}</h3><p><a href="tel:{t}">{ic("phone")} {p}</a><br><a href="mailto:{e}">{ic("mail")} {e}</a></p></div></li>'
        for k, n, e, p, t in staff) + '</ul>'

about = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">About us</p>
    <h1>A Geelong engineering workshop since 1958</h1>
    <p class="lead">J. Anderson &amp; Co was started by Jack Anderson in 1958 as a two-man operation on the present site in Douro Street, North Geelong.</p>
  </div>
</section>

<section class="section">
  <div class="wrap story">
    <div class="story-copy">
      <p class="eyebrow">Our story</p>
      <h2>From two people to a workforce of more than twenty</h2>
      {dim()}
      <p>Since 1958 the business has grown through five major building extensions and the purchase of dozens of engineering machines, and it now has a workforce of more than twenty.</p>
      <p>Established for more than 50 years, over 150 respected companies choose J. Anderson &amp; Co because we deliver on time and precisely to their exacting standards.</p>
    </div>
    <ol class="timeline" aria-label="Milestones">
      <li><strong>1958</strong><span>Jack Anderson starts the business as a two-man operation, on the same site we work from today.</span></li>
      <li><strong>5</strong><span>major building extensions since, growing to more than 3,000 m&sup2; of undercover workshop.</span></li>
      <li><strong>20+</strong><span>people in the workforce, with dozens of engineering machines.</span></li>
    </ol>
  </div>
</section>

<section class="team-band">
  <figure class="wrap team-fig">
    <img src="images/anderson-team.jpg" alt="The J. Anderson &amp; Co team in orange overalls and work shirts, gathered in the workshop">
    <figcaption>The J. Anderson &amp; Co team in the North Geelong workshop.</figcaption>
  </figure>
</section>

<section class="section section-steel">
  <div class="wrap">
    {head("Management", "Your project, personally managed", "J. Anderson &amp; Co is supported by a very able management team, who between them have extensive experience managing projects to machine and fabricate complex pieces of equipment. Each project is personally managed by one of them from concept through to completion.")}
    {people()}
  </div>
</section>

<section class="section section-dark values">
  <div class="wrap values-grid">
    <div>
      <p class="eyebrow eyebrow-light">Our values</p>
      <p class="motto">On time at the right&nbsp;price.</p>
      {dim()}
    </div>
    <div class="values-copy">
      <p>We are driven to give our customers the best quality outcome for their project needs, on time and at the right price.</p>
      <p>To retain and build upon our decades of experience, we provide our employees with the best working conditions we can so that they, in turn, can put their best work into your project.</p>
    </div>
  </div>
</section>
{cta()}'''
page("about_us.html", "About us | J. Anderson & Co, Geelong engineers since 1958",
     "J. Anderson & Co was started by Jack Anderson in 1958 in North Geelong. Today a team of more than twenty, led by John Bath, Tim Beckwith and Fred Webster.",
     about, og_img="images/anderson-team.jpg")

# ---------------------------------------------------------------- contact
contact = f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">Contact</p>
    <h1>Talk to the workshop</h1>
    <p class="lead">Call, email your drawings, or send an enquiry below. You'll deal directly with a member of our management team.</p>
  </div>
</section>

<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <div class="info-card">
        <h2>J. Anderson &amp; Co Pty Ltd</h2>
        {dim()}
        <ul class="info-list">
          <li>{ic("phone")}<div><b>Phone</b><a href="{TEL}">{PHONE}</a></div></li>
          <li>{ic("mail")}<div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
          <li>{ic("pin")}<div><b>Workshop</b>121 Douro Street<br>North Geelong VIC 3215<br><a href="https://www.google.com/maps/search/?api=1&amp;query=121+Douro+Street+North+Geelong+VIC+3215">Get directions {ic("arrow")}</a></div></li>
          <li>{ic("mail")}<div><b>Postal</b>PO Box 5340<br>Geelong North VIC 3215</div></li>
          <li>{ic("clock")}<div><b>Hours</b>
            <table class="hours"><tbody><tr><th scope="row">Monday&ndash;Friday</th><td>7:30 am &ndash; 5:00 pm</td></tr><tr><th scope="row">Saturday&ndash;Sunday</th><td>Closed</td></tr></tbody></table></div></li>
        </ul>
        <p class="fax">Fax (03) 5278 8120</p>
      </div>
    </div>
    <div class="form-card">
      <h2>Send an enquiry</h2>
      <p>Tell us about the job. For drawings, email them to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="field-row">
          <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
          <div class="field"><label for="f-company">Company <span class="opt">(optional)</span></label><input id="f-company" name="company" type="text" autocomplete="organization"></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field"><label for="f-type">Type of work</label>
          <select id="f-type" name="type"><option>Machining</option><option>Fabrication / boilermaking</option><option>Machine building</option><option>Refurbishment</option><option>Something else</option></select></div>
        <div class="field"><label for="f-msg">Enquiry</label><textarea id="f-msg" name="message" rows="6" required></textarea></div>
        <button class="btn btn-green btn-lg" type="submit">Send enquiry {ic("arrow")}</button>
      </form>
    </div>
  </div>
</section>

<section class="section section-steel">
  <div class="wrap">
    {head("Management team", "Contact us directly")}
    {people()}
  </div>
</section>'''
page("contact.html", "Contact | J. Anderson & Co, 121 Douro Street, North Geelong",
     "Contact J. Anderson & Co engineers: (03) 5240 4888, sales@janderson.com.au, 121 Douro Street, North Geelong VIC 3215. Open Monday to Friday 7:30 am to 5 pm.",
     contact)

thanks = f'''<section class="page-hero short">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">Thank you</p>
    <h1>Thanks, your enquiry is on its way</h1>
    <p class="lead">A member of our management team will get back to you. If it's urgent, call the workshop on <a class="link-light" href="{TEL}">{PHONE}</a>.</p>
    <p><a class="btn btn-ghost" href="index.html">Back to home {ic("arrow")}</a></p>
  </div>
</section>'''
page("thanks.html", "Thank you | J. Anderson & Co", "Thanks for your enquiry to J. Anderson & Co, engineers in North Geelong.", thanks)

nf = f'''<section class="page-hero short">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">Page not found</p>
    <h1>That page isn't here</h1>
    <p class="lead">It may have moved when the website was updated. Try one of these, or call us on <a class="link-light" href="{TEL}">{PHONE}</a>.</p>
    <p class="hero-actions"><a class="btn btn-green" href="index.html">Home</a> <a class="btn btn-ghost" href="services.html">What we do</a> <a class="btn btn-ghost" href="sample_projects.html">Sample projects</a></p>
  </div>
</section>'''
page("404.html", "Page not found | J. Anderson & Co", "The page you were looking for isn't on the J. Anderson & Co website.", nf)

pages = ["", "services.html", "capacity.html", "sample_projects.html", "about_us.html", "contact.html"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{DOM}{p}</loc></url>\n" for p in pages) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n")
print("ok")

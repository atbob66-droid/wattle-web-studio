#!/usr/bin/env python3
"""Generate the Benzie Plumbing and Gas site pages (shared header/footer)."""
import json
from pathlib import Path

OUT = Path("/home/user/wattle-web-studio/leads/benzie-plumbing-and-gas-gawler-east/site")
DOMAIN = "https://www.benzieplumbingandgas.com.au/"
NAME = "Benzie Plumbing and Gas"
TEL = "tel:+61417829186"
PHONE = "0417&nbsp;829&nbsp;186"
EMAIL = "adam@benzieplumbingandgas.com.au"

ICONS = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.6-3.4 8.3-8 9-4.6-.7-8-4.4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "badge": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.2"/><path d="M5.8 16.2c.6-1.6 1.8-2.4 3.2-2.4s2.6.8 3.2 2.4M14.5 10h4M14.5 13.5h3"/>',
 "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "flame": '<path d="M12 3c1 3.5 5 5.8 5 10.5A5 5 0 0 1 7 13.5c0-2.4 1.3-3.8 2.4-5 .3 1.7 1.2 2.8 2.3 3.2C11 9 11 6 12 3z"/>',
 "drop": '<path d="M12 3s6 6.8 6 11a6 6 0 0 1-12 0c0-4.2 6-11 6-11z"/><path d="M9 14.5a3 3 0 0 0 2.5 2.8"/>',
 "tank": '<rect x="7" y="3" width="10" height="16" rx="3"/><path d="M9.5 22v-3M14.5 22v-3M10 8h4"/><path d="M12 11.5c.8 1 1.5 1.8 1.5 2.6a1.5 1.5 0 0 1-3 0c0-.8.7-1.6 1.5-2.6z"/>',
 "tap": '<path d="M4 9h9a3 3 0 0 1 3 3v2M8 6h3M9.5 6v3"/><path d="M16 18c0 1.2-.9 2-2 2s-2-.8-2-2c0-1 2-3 2-3s2 2 2 3z"/><path d="M4 7v4"/>',
 "pipe": '<path d="M3 7h9a4 4 0 0 1 4 4v10"/><path d="M3 11h9v10"/><path d="M2 5v8M10 19h8"/>',
 "roof": '<path d="M2 12l10-8 10 8"/><path d="M5 10v9h14v-9"/><path d="M19 19v2.5"/><path d="M17 21.5h4"/>',
 "rain": '<path d="M7 15a4 4 0 0 1-.6-7.95A5.5 5.5 0 0 1 17 7.5a3.75 3.75 0 0 1 .5 7.5"/><path d="M8 19l1-2M12 21l1-2M16 19l1-2"/>',
 "home": '<path d="M3 11l9-7 9 7"/><path d="M5 9.5V20h14V9.5"/><path d="M10 20v-5h4v5"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "wrench": '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 11h7M9 14.5h7"/><circle cx="11" cy="18.5" r="1.2"/>',
 "toilet": '<path d="M6 3h7v7H6zM4 10h15a6 6 0 0 1-6 6H10a6 6 0 0 1-6-6z"/><path d="M9.5 16l-1 5h7l-1-5"/>',
 "valve": '<path d="M3 14h4M17 14h4M7 11h10v6H7zM12 11V7M9 5h6"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.3-4 4.4-6 8-6s6.7 2 8 6"/>',
}
def ic(n, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'

LOGO = ('<svg viewBox="0 0 196 96" aria-hidden="true" focusable="false">'
        '<rect width="196" height="96" fill="#0B0F52"/>'
        '<g font-family="Barlow Condensed, Arial Narrow, Arial, sans-serif" font-weight="700" fill="#fff" letter-spacing="1.5">'
        '<text x="9" y="28" font-size="27">BENZIE</text><text x="9" y="59" font-size="27">PLUMBING</text><text x="9" y="88" font-size="27">AND GAS</text></g>'
        '<rect x="9" y="33" width="104" height="4" fill="#E3262F"/><rect x="9" y="64" width="104" height="4" fill="#E3262F"/>'
        '<g fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">'
        '<path d="M127 15h38c-4 7-6 15-6 30v5h22c-1 15-10 27-23 36h-22c3-13 4-25 1-38-2-10-5-21-10-33z"/>'
        '<path d="M143 15v-4h6v4"/></g></svg>')

NAV = [("index.html", "Home"), ("services.html", "Services"), ("gallery.html", "Gallery"), ("about.html", "About Adam"), ("contact.html", "Contact")]

def head(page, title, desc, path, jsonld=""):
    url = DOMAIN + ("" if path == "index.html" else path)
    t = title.replace("&", "&amp;") if "&amp;" not in title else title
    return f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}images/og-image.jpg">
<meta name="theme-color" content="#0B0F52">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&amp;family=Barlow:wght@400;600&amp;display=swap">
<link rel="stylesheet" href="styles.css">{jsonld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html">{LOGO}<span class="brand-tag">Family owned &amp; run</span><span class="sr">{NAME}, home</span></a>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{"".join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{n}</a></li>' for h, n in NAV)}</ul></nav>
    <a class="head-call" href="{TEL}"><small>Call Adam &middot; 24/7</small><span>{ic("phone")}{PHONE}</span></a>
    <a class="call-icon" href="{TEL}" aria-label="Call Adam on {PHONE}">{ic("phone")}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
  </div>
</header>
<main id="main">
'''

def foot():
    links = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in NAV) + '<li><a href="services.html#prices">Prices &amp; quotes</a></li><li><a href="terms.html">Terms &amp; conditions</a></li>'
    return f'''</main>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      {LOGO}
      <p>A family owned and run business. Adam Benzie is the owner and the plumber: plumbing and gas fitting, 24 hours, 7 days a week, all areas.</p>
    </div>
    <div>
      <h2>Contact</h2>
      <ul class="foot-contact">
        <li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
        <li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></li>
        <li>{ic("pin")}<span>Munno Para West SA 5115</span></li>
        <li>{ic("badge")}<span>Licence PGE160931</span></li>
      </ul>
    </div>
    <div>
      <h2>Pages</h2>
      <ul class="foot-links">{links}</ul>
    </div>
  </div>
  <div class="wrap foot-base"><p>&copy; 2026 {NAME}</p><p>$5 million public liability &middot; CGU Insurance</p></div>
</footer>
<div class="callbar"><a class="cb-call" href="{TEL}">{ic("phone")}Call Adam {PHONE}</a><a class="cb-form" href="contact.html#enquiry">{ic("mail")}Enquire</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''

def page_head(kicker, h1, lead, crumb, extra=""):
    return f'''<section class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / {crumb}</p>
    <p class="kicker">{kicker}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>{extra}
  </div>
</section>
'''

def band(h="Need a plumber or gas fitter?", p="Call Adam any time, 24 hours a day, 7 days a week. All areas."):
    return f'''<section class="band">
  <div class="wrap band-in">
    <div><h2>{h}</h2><p>{p}</p></div>
    <div class="btns" style="margin:0"><a class="btn btn-ink btn-lg" href="{TEL}">{ic("phone")}Call {PHONE}</a><a class="btn btn-line-l btn-lg" href="contact.html#enquiry">Send an enquiry</a></div>
  </div>
</section>
'''

def img(src, alt, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<img src="images/{src}" alt="{alt}"{c}>'

pages = {}

# ---------- HOME ----------
ld = {"@context": "https://schema.org", "@type": "Plumber", "name": NAME,
      "description": "Family owned and run plumbing and gas fitting business. Owner Adam Benzie is licensed for all plumbing and gas fitting work and holds a Class B electrical licence for electric hot water units. Available 24 hours, 7 days a week, all areas.",
      "url": DOMAIN, "telephone": "+61 417 829 186", "email": EMAIL,
      "image": DOMAIN + "images/og-image.jpg", "logo": DOMAIN + "apple-touch-icon.png",
      "founder": {"@type": "Person", "name": "Adam Benzie"},
      "address": {"@type": "PostalAddress", "streetAddress": "24 Jarrah Drive", "addressLocality": "Munno Para West", "addressRegion": "SA", "postalCode": "5115", "addressCountry": "AU"},
      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}],
      "paymentAccepted": "Cash, Cheque, Bank transfer"}
jsonld = '\n<script type="application/ld+json">' + json.dumps(ld, separators=(",", ":")) + '</script>'

tiles = [
 ("tank", "Hot water", "Services, repairs, new installations and conversions, including electric units."),
 ("flame", "Gas fitting", "Natural gas and LPG: repairs, services, mains upgrades and leak detection."),
 ("tap", "Taps &amp; cisterns", "Tap repairs, plus cistern repairs, services and replacements."),
 ("toilet", "Fixtures", "Toilets, basins, vanities and sinks supplied and installed."),
 ("pipe", "Drains &amp; pipes", "Drain cleaning, burst water pipes and water mains upgrades."),
 ("roof", "Roofs &amp; gutters", "Roof and gutter repairs, gutter cleaning and down pipes."),
 ("rain", "Rainwater &amp; backflow", "Rainwater harvesting, plus backflow testing, installation and servicing."),
 ("home", "Renovations &amp; new homes", "Bathrooms, kitchens, new homes and insurance work."),
]
tiles_html = "".join(f'<li><span class="ic">{ic(i)}</span><h3>{h}</h3><p>{p}</p></li>' for i, h, p in tiles)

pages["index.html"] = head("index.html", "Benzie Plumbing and Gas | 24/7 Plumber & Gas Fitter, Munno Para West SA",
  "Family owned plumbing and gas fitting. Call Adam Benzie, the plumber and the owner, 24 hours a day, 7 days a week, all areas: 0417 829 186. Licence PGE160931.", "index.html", jsonld) + f'''<section class="hero">
  <div class="wrap hero-in">
    <div>
      <p class="kicker"><span class="dot" aria-hidden="true"></span>Plumbing &amp; gas &middot; 24 hours, 7 days &middot; all areas</p>
      <h1>Call Benzie and talk to <em>the plumber.</em></h1>
      <p class="lead">Benzie Plumbing and Gas is family owned and run. When you call, you&rsquo;re talking to Adam: the plumber <em>and</em> the owner. A fast, reliable and honest service, available 24 hours a day, 7 days a week.</p>
      <div class="btns"><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}Call Adam {PHONE}</a><a class="btn btn-line-l btn-lg" href="contact.html#enquiry">Send an enquiry {ic("arrow")}</a></div>
      <p class="hero-phone">Emergencies, quotes, or just a question: <a href="{TEL}">{PHONE}</a></p>
    </div>
    <figure class="hero-card">
      {img("benzie-work-ute.jpg", "The white Benzie Plumbing and Gas work ute with the business signage on the door")}
      <figcaption>The Benzie Plumbing and Gas ute: one plumber, start to finish.</figcaption>
      <dl class="licence">
        <div><dt>Plumbing &amp; gas</dt><dd>PGE160931</dd></div>
        <div><dt>Electrical</dt><dd>Class B</dd></div>
        <div><dt>Liability</dt><dd>$5 million</dd></div>
      </dl>
    </figure>
  </div>
</section>
<section class="facts" aria-label="Why call Benzie">
  <div class="wrap"><ul>
    <li>{ic("clock")}<div><strong>24 / 7</strong><span>Emergencies, all areas, every day</span></div></li>
    <li>{ic("user")}<div><strong>Owner-operated</strong><span>Adam answers and does the work</span></div></li>
    <li>{ic("bolt")}<div><strong>Class B electrical</strong><span>Electric hot water, no extra electrician</span></div></li>
    <li>{ic("shield")}<div><strong>Fully insured</strong><span>$5 million public liability with CGU</span></div></li>
  </ul></div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head sec-head-split">
      <div><span class="rules" aria-hidden="true"></span><p class="kicker">What Adam does</p><h2>Plumbing and gas work, big or small</h2></div>
      <p class="lead">Adam is licensed to do all plumbing and gas fitting work, from a dripping tap to a full bathroom. If you&rsquo;re not sure whether it&rsquo;s a job for him, just call.</p>
    </div>
    <ul class="tiles">{tiles_html}</ul>
    <p style="margin-top:var(--s3)"><a class="more" href="services.html">See every service {ic("arrow")}</a></p>
  </div>
</section>
<section class="sec sec-white">
  <div class="wrap split">
    <div>
      <span class="rules" aria-hidden="true"></span>
      <p class="kicker">Hot water</p>
      <h2>Hot water, sorted by one tradesman</h2>
      <p class="lead">Adam holds a Class B electrical licence as well as his plumbing and gas licence, so he can work on electric hot water units himself, saving you the extra cost of an electrician.</p>
      <ul class="ticks">
        <li>{ic("check")}<span>Hot water services, repairs and installations</span></li>
        <li>{ic("check")}<span>Conversions between hot water systems</span></li>
        <li>{ic("check")}<span>Gas (natural and LPG) and electric units</span></li>
      </ul>
      <a class="btn btn-ink" href="{TEL}">{ic("phone")}Hot water trouble? Call {PHONE}</a>
    </div>
    <div class="ba">
      <figure><span class="tag">Before</span>{img("hot-water-before.jpg", "The old hot water unit on a brick wall before replacement")}<figcaption>The old unit</figcaption></figure>
      <figure><span class="tag tag-red">After</span>{img("hot-water-after-bosch.jpg", "A new Bosch gas hot water unit installed on the same brick wall")}<figcaption>A new Bosch unit, neatly plumbed</figcaption></figure>
    </div>
  </div>
</section>
<section class="sec sec-ink">
  <div class="wrap">
    <div class="sec-head sec-head-split">
      <div><p class="kicker">Renovations</p><h2>From bare walls to a finished bathroom</h2></div>
      <p class="lead">Bathroom and kitchen renovations, new homes and insurance work. Here&rsquo;s one bathroom from Adam&rsquo;s gallery, start to finish.</p>
    </div>
    <div class="stage">
      <figure><span class="tag">Before</span>{img("bathroom-b-before-14.jpg", "The old bathroom with mustard yellow tiles and a shower over the bath")}<figcaption>The old mustard-tiled bathroom</figcaption></figure>
      <figure><span class="tag">During</span>{img("bathroom-b-during-17.jpg", "The stripped bathroom with new pipework roughed in and the checkerboard floor laid")}<figcaption>Stripped back and re-plumbed</figcaption></figure>
      <figure><span class="tag tag-red">After</span>{img("bathroom-b-after-18.jpg", "The finished bathroom with a double vanity, large mirror and black and white checkerboard floor")}<figcaption>Finished, with a new double vanity</figcaption></figure>
    </div>
    <div class="btns"><a class="btn btn-line-l" href="gallery.html">See the full gallery {ic("arrow")}</a></div>
  </div>
</section>
<section class="sec">
  <div class="wrap adam">
    <div>
      <span class="rules" aria-hidden="true"></span>
      <p class="kicker">About Adam</p>
      <blockquote class="pull"><p>&ldquo;You can call with confidence, as you will be talking to the plumber and the owner.&rdquo;</p><footer>Adam Benzie, owner</footer></blockquote>
      <p style="margin-top:var(--s3)" class="narrow">Adam runs Benzie Plumbing and Gas as a sole trader. He did his 4-year apprenticeship, then spent 10 years with one of the largest plumbing companies in South Australia, working on new installations, maintenance, multi-storey buildings, plumbing solutions and the design of plumbing systems.</p>
      <a class="more" href="about.html">More about Adam {ic("arrow")}</a>
    </div>
    <ul class="creds">
      <li>{ic("badge")}<div><strong>Licence PGE160931</strong><span>Licensed for all plumbing and gas fitting work</span></div></li>
      <li>{ic("bolt")}<div><strong>Class B electrical licence</strong><span>Works on electric hot water units</span></div></li>
      <li>{ic("shield")}<div><strong>$5 million public liability</strong><span>Insured with CGU Insurance</span></div></li>
      <li>{ic("wrench")}<div><strong>Contractor&rsquo;s licence</strong><span>With the required TAFE studies completed</span></div></li>
    </ul>
  </div>
</section>
<section class="sec sec-paper2">
  <div class="wrap">
    <div class="prices">
      <div><span class="rules" aria-hidden="true"></span><p class="kicker">Prices &amp; quotes</p><h2>Talk to Adam about the cost</h2><p class="lead" style="margin:0">Call Adam for fees and charges, or to organise a time for him to come out and give you a quote.</p></div>
      <div class="btns" style="margin:0"><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}Call {PHONE}</a><a class="btn btn-line btn-lg" href="contact.html#enquiry">Ask for a quote</a></div>
    </div>
  </div>
</section>
''' + band() + foot()

# ---------- SERVICES ----------
svcs = [
 ("hot-water", "tank", "Hot water", "Hot water systems",
  "Services, repairs, new installations and conversions. Adam&rsquo;s Class B electrical licence means he can work on electric hot water units too, saving you the cost of a separate electrician.",
  ["Services", "Repairs", "Installations", "Conversions", "Electric units"],
  [("hot-water-before.jpg", "An old hot water unit before replacement", "Before"), ("hot-water-after-bosch.jpg", "A new Bosch gas hot water unit after installation", "After: new Bosch unit")], True),
 ("gas", "flame", "Gas fitting", "Gas: natural and LPG",
  "Licensed gas fitting for natural gas and LPG, from new cooktops and ovens to heaters, mains upgrades and tracking down leaks.",
  ["Repairs", "Services", "Mains upgrades", "Leak detection", "Cooktops &amp; ovens", "Wall furnaces"],
  [("gas-cooktop-new.jpg", "A new five-burner stainless steel gas cooktop installed in a bench", "New gas cooktop"), ("gas-wall-furnace.jpg", "A gas wall furnace installed in a living room", "Gas wall furnace")], False),
 ("taps", "tap", "Taps, toilets &amp; fixtures", "Taps, cisterns and fixtures",
  "The everyday jobs done properly: dripping taps, running cisterns and new fixtures installed.",
  ["Tap repairs", "Cistern repairs", "Cistern services", "Cistern replacements", "Toilets", "Basins", "Vanities", "Sinks"],
  [("kitchen-new-sink.jpg", "A new stainless steel kitchen sink and mixer under a window", "New kitchen sink"), ("bathroom-b-after-23.jpg", "A new white toilet on a black and white checkerboard floor", "New toilet")], True),
 ("drains", "pipe", "Drains &amp; water pipes", "Drains, burst pipes and water mains",
  "Blocked drains cleared, burst water pipes repaired and old water mains upgraded.",
  ["Drain cleaning", "Burst water pipes", "Water mains upgrades", "Drainage"],
  [("drainage-trench-1.jpg", "A trench dug through red soil with new white drainage pipe laid in it", "New drainage line"), ("drainage-trench-2.jpg", "A long trench beside a fence with new pipe laid along it", "Drainage along a fence line")], True),
 ("roof", "roof", "Roofs &amp; gutters", "Roof and gutter work",
  "Roof and gutter repairs, gutter cleaning and down pipes, so the rain goes where it should.",
  ["Roof repairs", "Gutter repairs", "Gutter cleaning", "Down pipes"], [], False),
 ("rainwater", "rain", "Rainwater &amp; backflow", "Rainwater harvesting and backflow",
  "Rainwater harvesting set up and filtered, plus backflow prevention devices tested, installed and serviced.",
  ["Rainwater harvesting", "Backflow testing", "Backflow installations", "Backflow servicing"],
  [("rainwater-filter-system.jpg", "A rainwater filter system with twin blue filter housings mounted on a brick wall", "Rainwater filter system")], False),
 ("renovations", "home", "Renovations &amp; new homes", "Renovations, new homes and insurance work",
  "Plumbing for bathroom and kitchen renovations and new homes, plus insurance work.",
  ["Bathroom renovations", "Kitchen renovations", "New homes", "Insurance work"],
  [("kitchen-after.jpg", "A renovated kitchen with white cabinets, black splashback and checkerboard floor", "Kitchen renovation"), ("bathroom-b-after-20.jpg", "A renovated bathroom with a glass shower screen and checkerboard floor", "Bathroom renovation")], True),
]
rows = []
for n, (sid, icon, short, h2, p, chips, photos, tall) in enumerate(svcs, 1):
    chips_html = "".join(f"<li>{c}</li>" for c in chips)
    if photos:
        figs = "".join(f'<figure>{img(s, a)}<figcaption>{c}</figcaption></figure>' for s, a, c in photos)
        side = f'<div class="svc-photos{" tall" if tall else ""}">{figs}</div>'
    else:
        side = f'<div class="svc-note"><strong>Not sure if it&rsquo;s a plumbing job?</strong><p>Call Adam on <a href="{TEL}">{PHONE}</a> and ask. You&rsquo;ll be talking to the plumber himself.</p></div>'
    rows.append(f'''<article class="svc" id="{sid}">
  <div class="svc-text"><p class="svc-num">{ic(icon)}{n:02d} &middot; {short}</p><h2>{h2}</h2><p class="lead">{p}</p><ul class="chips">{chips_html}</ul></div>
  {side}
</article>''')
jump = '<ul class="jump">' + "".join(f'<li><a href="#{s[0]}">{s[2]}</a></li>' for s in svcs) + '<li><a href="#prices">Prices &amp; quotes</a></li></ul>'
pages["services.html"] = head("services.html", "Plumbing & Gas Services | Benzie Plumbing and Gas",
  "Hot water, gas fitting (natural and LPG), taps and cisterns, drains and burst pipes, roofs and gutters, rainwater, backflow, renovations and 24 hour emergencies.", "services.html") + \
  page_head("Services", "Plumbing &amp; gas services", "Licensed for all plumbing and gas fitting work, with 24 hour emergencies and quotes. If you&rsquo;re unsure whether Adam does a job, please don&rsquo;t hesitate to call him.", "Services", jump) + \
  f'''<section class="sec"><div class="wrap">
{chr(10).join(rows)}
</div></section>
<section class="sec sec-ink">
  <div class="wrap split">
    <div><p class="kicker">24 hour emergencies</p><h2>Burst pipe at 2am? Call Adam.</h2><p class="lead">Benzie Plumbing and Gas is available 24 hours a day, 7 days a week, all areas.</p></div>
    <div><ul class="ticks">
      <li>{ic("check")}<span>Burst water pipes</span></li>
      <li>{ic("check")}<span>Gas leak detection</span></li>
      <li>{ic("check")}<span>Hot water repairs</span></li>
      <li>{ic("check")}<span>Drain cleaning</span></li>
    </ul><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}Call {PHONE}</a></div>
  </div>
</section>
<section class="sec sec-paper2" id="prices">
  <div class="wrap">
    <div class="prices">
      <div><span class="rules" aria-hidden="true"></span><p class="kicker">Prices &amp; quotes</p><h2>Fees, charges and quotes</h2><p class="lead" style="margin:0">Please call Adam on {PHONE} for fees and charges, or to organise a time for him to come and give you a quote. Quotes are binding if accepted within 30 days.</p><p style="margin:.9rem 0 0"><a href="terms.html">Read the terms and conditions</a></p></div>
      <div class="btns" style="margin:0"><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}Call {PHONE}</a><a class="btn btn-line btn-lg" href="contact.html#enquiry">Ask for a quote</a></div>
    </div>
  </div>
</section>
''' + foot()

# ---------- GALLERY ----------
def grid(items):
    out = []
    for f, alt, cap, *w in items:
        cls = ' class="wide"' if w else ""
        out.append(f'<li{cls}><figure>{img(f, alt)}<figcaption>{cap}</figcaption></figure></li>')
    return '<ul class="grid">' + "".join(out) + "</ul>"

def lane(title, items):
    return f'<div class="lane"><h3>{title}</h3>{grid(items)}</div>'

bath = [
 lane("Before", [("bathroom-b-before-13.jpg", "The old bathroom with yellow wall tiles, a toilet and a small basin", "The old toilet and basin"),
                 ("bathroom-b-before-14.jpg", "The old shower over the bath with yellow tiles", "The old shower over the bath")]),
 lane("During", [("bathroom-b-during-15.jpg", "Adam laying new pipework under the floor of the stripped room", "New pipework under the floor"),
                 ("bathroom-b-during-16.jpg", "Two tradesmen working in the stripped-back bathroom", "Stripped back to the walls"),
                 ("bathroom-b-during-17.jpg", "Pipework roughed in on the walls with the new checkerboard floor laid", "Roughed in, floor laid")]),
 lane("After", [("bathroom-b-after-18.jpg", "The new double vanity with a large mirror", "New double vanity"),
                ("bathroom-b-after-19.jpg", "The finished bathroom with vanity lights and shower screen", "Vanity and shower"),
                ("bathroom-b-after-20.jpg", "The glass shower screen and checkerboard floor", "Walk-in shower"),
                ("bathroom-b-after-21.jpg", "A large square rain shower head on white tiles with a black diamond border", "Rain shower head"),
                ("bathroom-b-after-22.jpg", "The rain shower head and feature tile border", "Feature tile border"),
                ("bathroom-b-after-23.jpg", "A new white toilet on the checkerboard floor", "New toilet")]),
]
kitchen = [
 lane("Before &amp; during", [("kitchen-before.jpg", "The old kitchen with open cabinets and an old stove", "The old kitchen", 1),
                              ("kitchen-during.jpg", "The kitchen floor stripped with new pipework coming up through it", "New pipework in")]),
 lane("After", [("kitchen-after.jpg", "The renovated kitchen with white cabinets and a black splashback", "The new kitchen"),
                ("kitchen-new-sink.jpg", "The new stainless steel sink and mixer under the window", "New sink and mixer")]),
]
jobs = [
 lane("Gas", [("gas-wall-furnace.jpg", "A gas wall furnace installed in a living room", "Gas wall furnace"),
              ("gas-cooktop-new.jpg", "A new five-burner gas cooktop", "New gas cooktop", 1),
              ("gas-oven-install.jpg", "A new freestanding stainless steel gas oven and cooktop", "Gas oven", 1)]),
 lane("Hot water &amp; rainwater", [("hot-water-before.jpg", "The old hot water unit before replacement", "Hot water system: before"),
              ("hot-water-after-bosch.jpg", "The new Bosch hot water unit after installation", "Hot water system: after"),
              ("rainwater-filter-system.jpg", "A rainwater filter system on a brick wall", "Rainwater filter system", 1)]),
 lane("Drainage", [("drainage-trench-1.jpg", "New drainage pipe laid in a trench", "Drainage"),
              ("drainage-trench-2.jpg", "New pipe laid along a fence line trench", "Drainage")]),
 lane("Bathroom: before &amp; after", [("bathroom-a-before-pipework.jpg", "Exposed copper pipework on a stripped bathroom wall", "Bathroom before: new pipework"),
              ("bathroom-a-before-drains.jpg", "New drainage pipes set into the dug-out bathroom floor", "Bathroom before: drains", 1),
              ("bathroom-a-after-bath.jpg", "The finished bathroom with a new bath and dark floor tiles", "Bathroom after", 1),
              ("bathroom-a-after-vanity.jpg", "The new wall-hung vanity and bath", "Bathroom after")]),
]
pages["gallery.html"] = head("gallery.html", "Photo Gallery: Bathrooms, Kitchens & Gas | Benzie Plumbing and Gas",
  "Photos of Adam Benzie's work: a bathroom renovation and a kitchen renovation from start to finish, plus gas, hot water, rainwater and drainage jobs.", "gallery.html") + \
  page_head("Photo gallery", "The work, start to finish", "Real jobs by Adam Benzie: two renovations shown from the old room to the finished one, plus everyday gas, hot water and drainage work.", "Gallery") + \
  f'''<section class="sec"><div class="wrap">
<article class="story" id="bathroom">
  <div class="story-head"><div><span class="rules" aria-hidden="true"></span><p class="kicker">Job 01</p><h2>Bathroom renovation</h2></div><p>An old mustard-tiled bathroom stripped to the walls, re-plumbed and finished with a double vanity, walk-in shower and checkerboard floor.</p></div>
  {"".join(bath)}
</article>
<article class="story" id="kitchen">
  <div class="story-head"><div><span class="rules" aria-hidden="true"></span><p class="kicker">Job 02</p><h2>Kitchen renovation</h2></div><p>New pipework through the floor, then a new sink and mixer in the finished kitchen.</p></div>
  {"".join(kitchen)}
</article>
<article class="story" id="jobs">
  <div class="story-head"><div><span class="rules" aria-hidden="true"></span><p class="kicker">Everyday work</p><h2>Plumbing &amp; gas jobs</h2></div><p>Gas appliances, hot water, rainwater, drainage and another bathroom.</p></div>
  {"".join(jobs)}
</article>
</div></section>
''' + band("Planning a bathroom or kitchen?", "Call Adam to organise a time for him to come and give you a quote.") + foot()

# ---------- ABOUT ----------
pages["about.html"] = head("about.html", "About Adam Benzie | Benzie Plumbing and Gas",
  "Benzie Plumbing and Gas is family owned and run. Owner Adam Benzie is licensed for all plumbing and gas fitting work and holds a Class B electrical licence.", "about.html") + \
  page_head("About", "Meet Adam Benzie", "Benzie Plumbing and Gas is a family owned and run business. Adam is the owner and runs it as a sole trader, so the person you call is the person who does the job.", "About Adam") + \
  f'''<section class="sec">
  <div class="wrap split" style="align-items:start">
    <div class="prose">
      <h2>The plumber and the owner</h2>
      <p>Adam Benzie owns and runs Benzie Plumbing and Gas as a sole trader. So you can call {PHONE} with confidence: you will be talking to the &ldquo;plumber&rdquo; and the &ldquo;owner&rdquo;.</p>
      <h2>Trained the long way</h2>
      <p>Adam completed a 4-year plumbing apprenticeship and operates under his contractor&rsquo;s licence, having completed the required TAFE studies.</p>
      <p>He then spent 10 years working for one of the largest plumbing companies in South Australia. That gave him experience in an extensive variety of plumbing jobs, including new installations, maintenance, multi-storey buildings, plumbing solutions and the design of plumbing systems.</p>
      <h2>Plumbing, gas, and the hot water wiring too</h2>
      <p>Adam is licensed to do all plumbing and gas fitting work, and also holds a Class B electrical licence. That lets him work on electric hot water units, saving his clients the extra cost of an electrician.</p>
    </div>
    <aside class="card sticky-side" aria-label="Licences and insurance">
      <h2>Licences &amp; insurance</h2>
      <ul class="creds">
        <li>{ic("badge")}<div><strong>PGE160931</strong><span>Plumbing and gas fitting licence</span></div></li>
        <li>{ic("wrench")}<div><strong>Contractor&rsquo;s licence</strong><span>Required TAFE studies completed</span></div></li>
        <li>{ic("bolt")}<div><strong>Class B electrical licence</strong><span>Electric hot water units</span></div></li>
        <li>{ic("shield")}<div><strong>$5 million public liability</strong><span>CGU Insurance</span></div></li>
      </ul>
      <div class="btns" style="margin:1.1rem 0 .9rem"><a class="btn btn-red" href="{TEL}">{ic("phone")}Call Adam</a></div>
    </aside>
  </div>
</section>
<section class="sec sec-ink">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">The promise</p><h2>Fast, reliable, honest</h2><p class="lead">In Adam&rsquo;s words: Benzie Plumbing and Gas will provide a fast, reliable and honest service, available 24 hours, 7 days a week, all areas.</p></div>
    <ul class="values">
      <li><strong>Fast</strong><span>Available 24 hours a day, 7 days a week.</span></li>
      <li><strong>Reliable</strong><span>One licensed tradesman from the quote to the finished job.</span></li>
      <li><strong>Honest</strong><span>Talk to the owner about the job and the cost, up front.</span></li>
    </ul>
  </div>
</section>
''' + band() + foot()

# ---------- CONTACT ----------
pages["contact.html"] = head("contact.html", "Contact Adam | Benzie Plumbing and Gas, 0417 829 186",
  "Call Adam Benzie on 0417 829 186, 24 hours a day, 7 days a week, or email adam@benzieplumbingandgas.com.au. Send an online enquiry for a quote.", "contact.html") + \
  page_head("Contact", "Call Adam, any time", "For emergencies, call. For quotes and questions, call or send an online enquiry and Adam will get back to you.", "Contact") + \
  f'''<section class="sec">
  <div class="wrap contact-grid">
    <div>
      <a class="big-call" href="{TEL}"><small>24 hours &middot; 7 days &middot; all areas</small><span>{ic("phone")}{PHONE}</span></a>
      <dl class="dl">
        <div>{ic("mail")}<dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></dd></div>
        <div>{ic("pin")}<dt>Address</dt><dd>24 Jarrah Drive<br>Munno Para West SA 5115</dd></div>
        <div>{ic("clock")}<dt>Hours</dt><dd>24 hours, 7 days a week</dd></div>
        <div>{ic("badge")}<dt>Licence</dt><dd>PGE160931</dd></div>
        <div>{ic("shield")}<dt>Insurance</dt><dd>CGU Insurance, $5 million liability</dd></div>
      </dl>
    </div>
    <form class="form" id="enquiry" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <h2>Send an online enquiry</h2>
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <div class="two">
        <div class="field"><label for="f-name">Name <span>*</span></label><input id="f-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="f-phone">Phone <span>*</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
      </div>
      <div class="field"><label for="f-email">Email <span>*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-msg">Message <span>*</span></label><textarea id="f-msg" name="message" required></textarea></div>
      <button class="btn btn-red btn-lg" type="submit">Send enquiry {ic("arrow")}</button>
      <p class="note">* Required. For anything urgent, please call {PHONE}.</p>
    </form>
  </div>
</section>
''' + foot()

# ---------- TERMS ----------
terms = [
 "Any instruction received by Benzie Plumbing and Gas from the client for the supply and installation of goods shall constitute acceptance of these terms and conditions.",
 "Where there is more than one client involved, both parties will be held responsible for payment of the price.",
 "Clients must give 14 days&rsquo; notice of a change of address or ownership. If not, the client will be liable for any losses incurred by Benzie Plumbing and Gas.",
 "The price shall be set by Benzie Plumbing and Gas and shown on the invoice or the quote, which shall be binding if the client accepts within 30 days of the date shown on the quote.",
 "Benzie Plumbing and Gas reserves the right to change the prices in the event of any variations to the quote, planned schedule, out of hours work or specifications. Payments on variations must be paid in full at the completion time of such task.",
 "A deposit may be required at Benzie Plumbing and Gas&rsquo; discretion (based on materials).",
 "Time of payment shall be stated on the invoice.",
 "Progress payments may be needed on completed sections of work.",
 "Payment must be made by cash, cheque, bank transfer, or by any other method agreed upon by Benzie Plumbing and Gas.",
 "GST will be shown on invoices and quotes.",
 "Electricity used by Benzie Plumbing and Gas shall be supplied and paid for by the client.",
 "No responsibility will be taken by Benzie Plumbing and Gas for the safety of third parties, including children and pets.",
 "The client agrees to remove or protect any personal property inside and out. No liability is accepted for accidental damage.",
 "This contract does not contemplate the removal or disturbance of asbestos or other hazardous materials. In the event of such substances being found, work will stop immediately until such materials are safely removed. An extra charge will be added for loss of time to Benzie Plumbing and Gas.",
 "Once goods have been delivered to the client, they are the client&rsquo;s full responsibility.",
 "The client shall give the exact location of all underground services (plumbing, electrical and gas), otherwise an extra charge will be added to the price for someone to identify the locations.",
 "The client has 7 days after the completion of work to notify Benzie Plumbing and Gas of any defects. After 7 days it is the client&rsquo;s responsibility, and extra cost will occur for Benzie Plumbing and Gas to repair the defect.",
 "All drawings made by Benzie Plumbing and Gas shall remain the property of Benzie Plumbing and Gas and be used only at their discretion.",
 "Cancellation of a contract must be made in writing before goods and services have changed hands or commenced. If they have, then the client will be compensated the remainder of the sum of the contract owing. If the item is a specific item, then full responsibility will be held by the client if the product has already begun production.",
 "Benzie Plumbing and Gas reserves the right to add an extra cost for any unforeseen problems when digging, hitting underground services or rock, where extra time or machinery is needed to complete the job.",
 "All disputes must be in writing to Benzie Plumbing and Gas.",
]
pages["terms.html"] = head("terms.html", "Terms and Conditions | Benzie Plumbing and Gas",
  "The terms and conditions for plumbing and gas fitting work by Benzie Plumbing and Gas: quotes, payment, variations, defects and cancellations.", "terms.html") + \
  page_head("Terms &amp; conditions", "Terms &amp; conditions", "The terms that apply to work carried out by Benzie Plumbing and Gas. Questions? Call Adam on " + PHONE + ".", "Terms &amp; conditions") + \
  '<section class="sec sec-white"><div class="wrap"><ol class="terms">' + "".join(f"<li><span>{t}</span></li>" for t in terms) + '</ol></div></section>\n' + foot()

# ---------- THANKS / 404 ----------
pages["thanks.html"] = head("", "Thanks for your enquiry | Benzie Plumbing and Gas",
  "Thanks for your enquiry. Adam Benzie will get back to you soon.", "thanks.html") + f'''<section class="simple"><div class="wrap">
  <span class="rules rules-c" aria-hidden="true"></span><h1>Thanks, your enquiry is in</h1>
  <p class="lead">Adam will get back to you as soon as he can. If it&rsquo;s urgent, please call him now.</p>
  <div class="btns"><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}Call {PHONE}</a><a class="btn btn-line btn-lg" href="index.html">Back to home</a></div>
</div></section>
''' + foot()
pages["404.html"] = head("", "Page not found | Benzie Plumbing and Gas",
  "Sorry, that page couldn't be found. Head back to the Benzie Plumbing and Gas home page or call Adam on 0417 829 186.", "404.html") + f'''<section class="simple"><div class="wrap">
  <span class="rules rules-c" aria-hidden="true"></span><h1>That page has gone down the drain</h1>
  <p class="lead">Sorry, we couldn&rsquo;t find that page. Try one of these instead, or just give Adam a call.</p>
  <div class="btns"><a class="btn btn-ink btn-lg" href="index.html">Home</a><a class="btn btn-line btn-lg" href="services.html">Services</a><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}{PHONE}</a></div>
</div></section>
''' + foot()

for name, html in pages.items():
    (OUT / name).write_text(html)
(OUT / "script.js").write_text("(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');if(!b||!n)return;b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});})();\n")
urls = ["", "services.html", "gallery.html", "about.html", "contact.html", "terms.html"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{DOMAIN}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
print("ok", list(pages))

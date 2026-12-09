import json, os
OUT = '/home/user/wattle-web-studio/leads/punch-manufacturing-salisbury-south/site'
DOM = 'https://www.punchmanufacturing.com.au/'
TEL = 'tel:+61881629813'
PH = '(08) 8162 9813'
EM = 'info@punchmanufacturing.com.au'
MAPS = 'https://www.google.com/maps/search/?api=1&query=21B+Pentland+Road+Salisbury+South+SA+5106'

I = {
 'phone': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 'mail': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 'pin': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 'clock': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'arrow': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'check': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
 'shield': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 3v6c0 4.6-3.4 8.3-8 9-4.6-.7-8-4.4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>',
}

NAV = [('index.html','Home'),('dit-products.html','DIT products'),('fabrication.html','Fabrication &amp; signage'),('installation.html','Installation'),('gallery.html','Gallery'),('contact.html','Contact')]

def head(page, title, desc, extra=''):
    url = DOM if page == 'index.html' else DOM + page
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
<meta name="theme-color" content="#1C1F22">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;600;700&display=swap">
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><img src="images/punch-logo.png" width="334" height="113" alt="Punch Manufacturing, home"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{''.join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{t}</a></li>' for h, t in NAV)}</ul></nav>
    <div class="head-cta"><a class="btn btn-yellow" href="{TEL}">{I['phone']}<span>{PH}</span></a></div>
  </div>
</header>
<main id="main">
'''

def foot():
    return f'''</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div><img class="foot-logo" src="images/punch-logo.png" width="334" height="113" alt="Punch Manufacturing" loading="lazy"><p>Family-owned metal fabrication in Adelaide since 1923. DIT approved road products, light steel fabrication, signage and installation.</p></div>
      <div><h2>Contact</h2><ul><li><a href="{TEL}">{PH}</a></li><li><a href="mailto:{EM}">{EM}</a></li><li>21B Pentland Road<br>Salisbury South SA 5106</li><li><a href="{MAPS}" rel="noopener">Get directions</a></li></ul></div>
      <div><h2>Hours</h2><ul><li>Mon&ndash;Thurs: 7am&ndash;4pm</li><li>Fri: 7am&ndash;1:30pm</li><li>Weekends &amp; public holidays: closed</li></ul></div>
      <div><h2>Pages</h2><ul class="foot-links">{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
    </div>
    <div class="foot-base"><span>&copy; 2026 Punch Manufacturing. All rights reserved.</span><span>Salisbury South, Adelaide, South Australia</span></div>
  </div>
</footer>
<nav class="callbar" aria-label="Quick contact"><a class="cb-call" href="{TEL}">{I['phone']}Call {PH}</a><a class="cb-mail" href="mailto:{EM}">{I['mail']}Email</a></nav>
<script src="script.js" defer></script>
</body>
</html>
'''

def cta(h='Got a job or a part number?', p='Call the workshop or send through your drawings and quantities. Open Monday to Thursday 7am&ndash;4pm and Friday until 1:30pm.'):
    return f'''<section class="cta">
  <div class="wrap cta-in">
    <div><h2>{h}</h2><p>{p}</p></div>
    <div class="btns"><a class="btn btn-red btn-lg" href="{TEL}">{I['phone']}<span>Call {PH}</span></a><a class="btn btn-line btn-lg" href="contact.html">Send an enquiry {I['arrow']}</a></div>
  </div>
</section>
'''

def write(name, html):
    open(os.path.join(OUT, name), 'w').write(html)

# ---------- index ----------
ld = {"@context":"https://schema.org","@type":"LocalBusiness","name":"Punch Manufacturing","description":"Family-owned metal fabrication business in Adelaide since 1923: DIT approved road lighting, traffic signal and pit products, light steel fabrication, signage, and installation of boardwalks, bridges, recycled plastic and fibre composite structures.","url":DOM,"telephone":"+61 8 8162 9813","email":EM,"image":DOM+"images/og-image.jpg","logo":DOM+"apple-touch-icon.png","address":{"@type":"PostalAddress","streetAddress":"21B Pentland Road","addressLocality":"Salisbury South","addressRegion":"SA","postalCode":"5106","addressCountry":"AU"},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday"],"opens":"07:00","closes":"16:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Friday","opens":"07:00","closes":"13:30"}],"foundingDate":"1923"}
idx = head('index.html', 'Punch Manufacturing | Metal Fabrication, DIT Road Products &amp; Signage, Adelaide',
  'Family-owned Adelaide metal fabricators since 1923. DIT approved road lighting, traffic signal and pit products, light steel fabrication, signage and boardwalk installation. Salisbury South.',
  f'<script type="application/ld+json">{json.dumps(ld, separators=(",",":"))}</script>\n')
idx += f'''<section class="hero">
  <div class="wrap hero-in">
    <div>
      <p class="kicker">Metal fabrication in Adelaide since 1923</p>
      <h1>Made in steel. <span>Built to last.</span></h1>
      <p class="lead">A family business making DIT approved road lighting, traffic signal and pit products, light steel fabrication and signage, and installing boardwalks, bridges and staircases in South Australia.</p>
      <div class="btns"><a class="btn btn-yellow btn-lg" href="{TEL}">{I['phone']}<span>Call {PH}</span></a><a class="btn btn-ghost btn-lg" href="dit-products.html">DIT products {I['arrow']}</a></div>
      <ul class="hero-meta"><li>{I['pin']}21B Pentland Road, Salisbury South</li><li>{I['clock']}Mon&ndash;Thu 7&ndash;4, Fri 7&ndash;1:30</li></ul>
    </div>
    <figure class="plate"><img src="images/boardwalk-installation.jpg" width="980" height="420" alt="A long timber-look boardwalk with steel railings running along the coast under a cloudy sky"><figcaption><b>Installation</b><span>Boardwalks, bridges &amp; staircases</span></figcaption></figure>
  </div>
</section>
<div class="kerb" role="presentation"></div>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">What we do</p><h2>Three things, done properly</h2><p>From approved roadside hardware to one-off fabrication for walk-in customers and installation on site.</p></div>
    <div class="streams">
      <article class="stream"><img src="images/galvanised-footing-posts.jpg" width="346" height="450" alt="Galvanised steel footing posts and base plates stacked in the yard" loading="lazy"><div class="stream-b"><p><span class="tag">DIT approved</span></p><h3>Road &amp; traffic products</h3><p>More than 20 years supplying approved products for Department of Infrastructure and Transport projects.</p><ul><li>Slip base footings &amp; light pole bases</li><li>Traffic signal posts, brackets &amp; controller frames</li><li>Secure, lockable Class B steel pits &amp; lids</li></ul><a class="more" href="dit-products.html">See the product list {I['arrow']}</a></div></article>
      <article class="stream"><img src="images/bradford-way-directory-sign.jpg" width="343" height="450" alt="A tall navy City of Salisbury directory sign on yellow posts listing local businesses on Bradford Way" loading="lazy"><div class="stream-b"><p><span class="tag tag-y">Workshop</span></p><h3>Fabrication &amp; signage</h3><p>Light steel fabrication for walk-in customers, sign companies and councils, and signs we make and install ourselves.</p><ul><li>Bike racks, bin brackets, boom gates</li><li>Bridge railing, trash racks, bench frames</li><li>Suburb signs, banners, poles &amp; flag poles</li></ul><a class="more" href="fabrication.html">Fabrication &amp; signage {I['arrow']}</a></div></article>
      <article class="stream"><img src="images/boardwalk-installation.jpg" width="980" height="420" alt="Boardwalk with steel railings installed along the coast" loading="lazy"><div class="stream-b"><p><span class="tag">Since 2010</span></p><h3>Installation</h3><p>Installing recycled plastic and fibre composite structures since 2010.</p><ul><li>Boardwalks, bridges &amp; staircases</li><li>Recycled plastic products</li><li>Fibre composite structures</li></ul><a class="more" href="installation.html">Installation work {I['arrow']}</a></div></article>
    </div>
  </div>
</section>
<section class="sec band">
  <div class="wrap since">
    <p class="since-year" aria-hidden="true"><small>Family-owned</small>1923</p>
    <div>
      <p class="kicker">About Punch</p>
      <h2>A century of metalwork in Adelaide</h2>
      <p>Punch Manufacturing is a family business that has been doing metal fabrication in Adelaide since 1923. Today we make approved roadside products for DIT projects, fabricate for councils, sign companies and walk-in customers, and install recycled plastic and fibre composite structures.</p>
      <ul class="facts"><li><strong>Since 1923</strong>Metal fabrication in Adelaide</li><li><strong>20+ years</strong>Supplying DIT approved products</li><li><strong>Since 2010</strong>Recycled plastic &amp; composite installs</li></ul>
    </div>
  </div>
</section>
<section class="sec sec-white">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">Recent work</p><h2>Signs and steel around the north</h2><p>Suburb signs for the City of Salisbury, wetland and recreation precinct signage, bollards, bike racks and custom frames.</p></div>
    <div class="work">
      <figure><img src="images/parafield-gardens-suburb-sign.jpg" width="342" height="450" alt="Parafield Gardens suburb sign, a tall navy pylon with the City of Salisbury logo" loading="lazy"><figcaption>Parafield Gardens suburb sign</figcaption></figure>
      <figure><img src="images/watershed-panel-signs.jpg" width="600" height="450" alt="Five coloured panel signs on a stone wall reading caf&eacute;, function, trails, displays and waterwatch" loading="lazy"><figcaption>The Watershed, panel signs</figcaption></figure>
      <figure><img src="images/goodman-road-precinct-sign.jpg" width="384" height="450" alt="Dark grey Goodman Road recreation precinct directional sign" loading="lazy"><figcaption>Goodman Rd recreation precinct</figcaption></figure>
      <figure><img src="images/bike-racks-galvanised.jpg" width="596" height="450" alt="A row of galvanised hoop bike racks set into gravel" loading="lazy"><figcaption>Galvanised bike racks</figcaption></figure>
    </div>
    <p class="center" style="margin-top:2rem"><a class="btn btn-line" href="gallery.html">View the gallery {I['arrow']}</a></p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">Visit the workshop</p><h2>We&rsquo;ve moved to Salisbury South</h2><p>Find us at our new workshop at 21B Pentland Road. Walk-in customers welcome during opening hours.</p></div>
    <div class="visit">
      <div class="card"><h3>{I['pin']}Address</h3><p>21B Pentland Road<br>Salisbury South SA 5106</p><a class="btn btn-line" href="{MAPS}" rel="noopener">Get directions {I['arrow']}</a></div>
      <div class="card"><h3>{I['clock']}Hours</h3><table class="hours"><tbody><tr><th scope="row">Mon&ndash;Thurs</th><td>7am&ndash;4pm</td></tr><tr><th scope="row">Friday</th><td>7am&ndash;1:30pm</td></tr><tr><th scope="row">Weekends &amp; public holidays</th><td>Closed</td></tr></tbody></table></div>
      <div class="card"><h3>{I['phone']}Talk to us</h3><a class="big-phone" href="{TEL}">{PH}</a><p class="mt0"><a href="mailto:{EM}">{EM}</a></p></div>
    </div>
  </div>
</section>
'''
idx += cta() + foot()
write('index.html', idx)

# ---------- DIT products ----------
def spec(id_, title, tag, rows, img=None, note=None, h='h2'):
    lis = ''.join(f'<li><span class="item">{n}</span>' + (f'<span class="tag">{c}</span>' if c else '') + '</li>' for n, c in rows)
    fig = ''
    if img:
        fig = f'<figure><img src="images/{img[0]}" width="{img[1]}" height="{img[2]}" alt="{img[3]}" loading="lazy"><figcaption>{img[4]}</figcaption></figure>'
    n = f'<p class="note">{note}</p>' if note else ''
    return f'''<article class="spec" id="{id_}"><div class="spec-head"><{h}>{title}</{h}><span class="tag tag-y">{tag}</span></div><div class="spec-body{'' if img else ' no-img'}"><div>{n}<ul class="items">{lis}</ul></div>{fig}</div></article>
'''
d = head('dit-products.html', 'DIT Approved Road Lighting, Traffic Signal &amp; Pit Products | Punch Manufacturing',
  'DIT approved slip base footings, light pole bases, cable trays, traffic signal posts and brackets, controller frames and secure Class B steel pits and lids, made in Adelaide.')
d += f'''<section class="page-head"><div class="wrap"><p class="kicker">Department of Infrastructure and Transport</p><h1>DIT approved products</h1><p>Punch Manufacturing has supplied DIT approved products for more than 20 years. Every item below is made to its DIT drawing; the drawing number is shown beside it.</p>
<ul class="jump"><li><a href="#road-lighting">Road lighting</a></li><li><a href="#traffic-signals">Traffic signals</a></li><li><a href="#pits">Class B pits &amp; lids</a></li><li><a href="#other">Other products</a></li></ul></div></section>
<div class="kerb" role="presentation"></div>
<section class="sec"><div class="wrap">
'''
d += spec('road-lighting', 'Road lighting products', 'DIT approved', [
    ('Slip base type footing','PMAN-DPTI-2001'),('Slip base footing assembly','PMAN-DPTI-2000'),('Impact absorbing light pole base','PMAN-DPTI-2002'),('Circuit breaker mounting tray (cable tray)','PMAN-DPTI-2003'),('Weather proof insulated socket (DMR)','PMAN-DPTI-2004'),('Red light camera footing','')],
    ('galvanised-footing-posts.jpg',346,450,'Galvanised footing posts with welded base plates lying in the yard','Galvanised footings ready to go'),
    'The slip base footing assembly brings together everything needed for a complete slip base type footing.')
d += spec('traffic-signals', 'Traffic signal products', 'DIT approved', [
    ('Traffic signal posts (post types)','PMAN-DPTI-1002'),('Traffic signal mounting brackets','PMAN-DPTI-1004'),('Pavement mounted controller support frame','PMAN-DPTI-1005')],
    ('fabricated-hinge-bracket.jpg',600,450,'A hand holding a fabricated steel hinge bracket on top of a black post','A fabricated hinged mounting bracket'))
d += spec('pits', 'Secure &amp; lockable Class B steel pits and pit lids', 'Sizes P2&ndash;P9', [
    ('Secure and lockable Class B pit lids','PMAN-DPTI-3001'),('Secure and lockable pit assembly','PMAN-DPTI-3000')], None,
    'We supply DIT approved secure and lockable Class B steel pit lids and full assemblies, in sizes P2 to P9.')
d += spec('other', 'Other products for DIT projects', 'Also supplied', [
    ('Hand rails',''),('Knight sleeves',''),('Stobie pole service sleeve',''),('Stobie pole mounted single phase switchboard, wired','')], None,
    'Punch Manufacturing also supplies the following for DIT projects:')
d += '''<p class="prose">Need a drawing, quantities or a lead time for any of these? Call or email and we&rsquo;ll help you out.</p>
</div></section>
'''
d += cta('Need DIT approved parts?', 'Tell us the product, drawing number and quantity, and we&rsquo;ll come back to you.') + foot()
write('dit-products.html', d)

# ---------- Fabrication & signage ----------
f = head('fabrication.html', 'Light Steel Fabrication &amp; Signage, Adelaide | Punch Manufacturing',
  'Light steel fabrication for walk-in customers, sign companies and councils: bike racks, bin brackets, boom gates, bridge railing, trash racks. Suburb signs, banners, poles and flag poles supplied and erected.')
f += f'''<section class="page-head"><div class="wrap"><p class="kicker">Salisbury South workshop</p><h1>Fabrication &amp; signage</h1><p>Light steel fabrication for walk-in customers, signage companies and local councils, and signs we fabricate and install ourselves.</p>
<ul class="jump"><li><a href="#fabrication">Light steel fabrication</a></li><li><a href="#signage">Signage</a></li></ul></div></section>
<div class="kerb" role="presentation"></div>
<section class="sec" id="fabrication"><div class="wrap split">
  <div>
    <p class="kicker">Light steel fabrication</p>
    <h2>Made to suit the job</h2>
    <p>From council bike racks to frames for a joiner&rsquo;s bench, we fabricate light steel work for walk-in customers, signage companies and councils.</p>
    <ul class="checks">
      <li>{I['check']}<span>Bench frames to suit joinery</span></li>
      <li>{I['check']}<span>Bin brackets</span></li>
      <li>{I['check']}<span>Boom gates</span></li>
      <li>{I['check']}<span>Bridge railing</span></li>
      <li>{I['check']}<span>Trash racks</span></li>
      <li>{I['check']}<span>Bike racks</span></li>
    </ul>
    <a class="btn btn-red" href="contact.html">Ask about your job {I['arrow']}</a>
  </div>
  <div class="duo">
    <figure class="framed"><img src="images/hose-reel-frame.jpg" width="347" height="450" alt="A fabricated steel hose reel frame on a concrete floor" loading="lazy"><figcaption>Hose reel frame</figcaption></figure>
    <figure class="framed"><img src="images/galvanised-frame.jpg" width="451" height="450" alt="A galvanised rectangular steel frame sitting on dirt" loading="lazy"><figcaption>Galvanised frame</figcaption></figure>
    <figure class="framed"><img src="images/roadworks-sign-frame.jpg" width="600" height="450" alt="Roadworks and 50 km/h signs on a fabricated folding steel stand" loading="lazy"><figcaption>Sign stand</figcaption></figure>
    <figure class="framed"><img src="images/bike-racks-row.jpg" width="550" height="327" alt="A row of galvanised hoop bike racks beside a fence" loading="lazy"><figcaption>Bike racks</figcaption></figure>
  </div>
</div></section>
<section class="sec sec-white" id="signage"><div class="wrap split rev">
  <div>
    <p class="kicker">Signage</p>
    <h2>Signs, fabricated and installed</h2>
    <p>Punch Manufacturing is fully equipped to fabricate and install many types of signage. We have supplied and installed suburb signs for councils such as the City of Port Adelaide, and many larger signs listing local businesses and attractions for the City of Salisbury.</p>
    <ul class="checks">
      <li>{I['check']}<span>Banners &amp; poles</span></li>
      <li>{I['check']}<span>Corporate signage</span></li>
      <li>{I['check']}<span>Flag poles</span></li>
      <li>{I['check']}<span>Supply and erect</span></li>
    </ul>
    <a class="btn btn-red" href="contact.html">Talk to us about signage {I['arrow']}</a>
  </div>
  <div class="duo">
    <figure class="framed"><img src="images/watershed-pylon-sign.jpg" width="341" height="450" alt="Tall green and white pylon sign for The Watershed caf&eacute; and function centre" loading="lazy"><figcaption>The Watershed pylon</figcaption></figure>
    <figure class="framed"><img src="images/valley-view-suburb-sign.jpg" width="370" height="450" alt="Valley View suburb sign on a blue pole beside a rendered wall" loading="lazy"><figcaption>Valley View suburb sign</figcaption></figure>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head"><p class="kicker">Signage we&rsquo;ve made</p><h2>Councils, precincts &amp; wetlands</h2></div>
  <div class="work">
    <figure><img src="images/greenfields-wetlands-entry-sign.jpg" width="600" height="450" alt="Greenfields Wetlands entry sign in navy between two yellow posts" loading="lazy"><figcaption>Greenfields Wetlands entry sign</figcaption></figure>
    <figure><img src="images/salisbury-city-sign-wall.jpg" width="600" height="450" alt="Stone wall with coloured panels and a tall Salisbury pylon sign" loading="lazy"><figcaption>City of Salisbury sign wall</figcaption></figure>
    <figure><img src="images/greenfield-wetlands-interpretive-sign.jpg" width="600" height="450" alt="Wide interpretive sign about Greenfields Wetlands on two posts" loading="lazy"><figcaption>Interpretive sign, Greenfields Wetlands</figcaption></figure>
    <figure><img src="images/baulderstone-site-sign.jpg" width="600" height="450" alt="Baulderstone Dry Creek North site deliveries sign by a road" loading="lazy"><figcaption>Construction site signage</figcaption></figure>
  </div>
</div></section>
'''
f += cta() + foot()
write('fabrication.html', f)

# ---------- Installation ----------
n = head('installation.html', 'Boardwalk, Bridge &amp; Composite Structure Installation | Punch Manufacturing',
  'Installation of boardwalks, bridges and staircases, recycled plastic products and fibre composite structures across South Australia. Installing since 2010.')
n += f'''<section class="page-head"><div class="wrap"><p class="kicker">Installing since 2010</p><h1>Installation</h1><p>Since 2010 we&rsquo;ve installed recycled plastic and fibre composite structures, alongside the boardwalks, bridges and staircases we build.</p></div></section>
<div class="kerb" role="presentation"></div>
<section class="sec"><div class="wrap">
  <figure class="framed" style="max-width:980px;margin:0 auto 3rem"><img src="images/boardwalk-installation.jpg" width="980" height="420" alt="A long boardwalk with steel railings stretching along the coast" loading="lazy"><figcaption>Boardwalk installation</figcaption></figure>
  <div class="streams">
    <article class="stream"><div class="stream-b"><p><span class="tag">01</span></p><h2 style="font-size:1.75rem">Boardwalks, bridges &amp; staircases</h2><p>We install boardwalks, bridges and staircases.</p></div></article>
    <article class="stream"><div class="stream-b"><p><span class="tag">02</span></p><h2 style="font-size:1.75rem">Recycled plastic products</h2><p>We are a diamond installer for recycled plastic products, and have been installing them since 2010.</p></div></article>
    <article class="stream"><div class="stream-b"><p><span class="tag">03</span></p><h2 style="font-size:1.75rem">Fibre composite structures</h2><p>Installation of fibre composite structures, as a diamond installer for composite fibre products.</p></div></article>
  </div>
</div></section>
<section class="sec band"><div class="wrap split">
  <div><p class="kicker">Steel where it counts</p><h2>Fabrication and installation under one roof</h2><p>Punch fabricates steel in its own workshop and installs on site, so one family business can look after the steelwork and the installation.</p><a class="btn btn-yellow" href="{TEL}">{I['phone']}<span>Call {PH}</span></a></div>
  <figure class="framed" style="background:#2A2F33;border-color:#3a4045"><img src="images/parking-bollards.jpg" width="594" height="445" alt="White steel bollards installed across a gravel track between trees" loading="lazy"><figcaption style="color:#C9CDD1">Steel bollards</figcaption></figure>
</div></section>
'''
n += cta('Planning a boardwalk or bridge?', 'Call us or send through the plans and we&rsquo;ll talk it through.') + foot()
write('installation.html', n)

# ---------- Gallery ----------
G = [
 ('Signage', [
  ('watershed-pylon-and-wall.jpg',600,450,'The Watershed green pylon sign beside a stone wall sign','The Watershed, pylon and wall sign'),
  ('bradford-way-directory-sign.jpg',343,450,'Bradford Way business directory sign in navy on yellow posts','Bradford Way directory sign'),
  ('watershed-panel-signs.jpg',600,450,'Coloured panel signs on a stone wall','The Watershed, panel signs'),
  ('parafield-gardens-suburb-sign.jpg',342,450,'Parafield Gardens suburb pylon sign','Parafield Gardens suburb sign'),
  ('watershed-wall-sign.jpg',600,450,'The Watershed sustainability centre sign on a stone wall','The Watershed wall sign'),
  ('goodman-road-precinct-sign.jpg',384,450,'Goodman Road recreation precinct sign','Goodman Rd recreation precinct'),
  ('greenfields-wetlands-entry-sign.jpg',600,450,'Greenfields Wetlands entry sign between yellow posts','Greenfields Wetlands entry'),
  ('valley-view-suburb-sign.jpg',370,450,'Valley View suburb sign on a blue pole','Valley View suburb sign'),
  ('watershed-entry-signs.jpg',550,327,'The Watershed entry signage in a landscaped bed','The Watershed entry'),
  ('watershed-pylon-sign.jpg',341,450,'The Watershed caf&eacute; pylon sign','The Watershed caf&eacute; pylon'),
  ('salisbury-city-sign-wall.jpg',600,450,'City of Salisbury sign wall with coloured panels','City of Salisbury sign wall'),
  ('greenfield-wetlands-interpretive-sign.jpg',600,450,'Interpretive sign at Greenfields Wetlands','Greenfields Wetlands interpretive sign'),
  ('baulderstone-site-sign.jpg',600,450,'Baulderstone site deliveries sign','Construction site sign'),
  ('roadworks-sign-frame.jpg',600,450,'Roadworks signs on a fabricated stand','Roadworks sign stand'),
 ]),
 ('General products', [
  ('bike-racks-galvanised.jpg',596,450,'Galvanised hoop bike racks in gravel','Galvanised bike racks'),
  ('galvanised-footing-posts.jpg',346,450,'Galvanised footing posts and base plates','Galvanised footings'),
  ('parking-bollards.jpg',594,445,'White steel bollards across a gravel track','Steel bollards'),
  ('hose-reel-frame.jpg',347,450,'A steel hose reel frame','Hose reel frame'),
  ('fabricated-hinge-bracket.jpg',600,450,'A fabricated hinged steel bracket on a post','Hinged bracket'),
  ('galvanised-frame.jpg',451,450,'A galvanised steel frame','Galvanised frame'),
  ('bike-racks-row.jpg',550,327,'A row of bike racks beside a fence','Bike racks'),
 ]),
]
g = head('gallery.html', 'Gallery: Signage &amp; Steel Fabrication Work | Punch Manufacturing',
  'Photos of signage, suburb signs, bike racks, bollards, footings and custom steel fabrication by Punch Manufacturing, Salisbury South, Adelaide.')
g += '''<section class="page-head"><div class="wrap"><p class="kicker">Our work</p><h1>Gallery</h1><p>Signs, frames, racks and footings made in our workshop and installed around Adelaide.</p></div></section>
<div class="kerb" role="presentation"></div>
<section class="sec"><div class="wrap">
'''
for title, items in G:
    g += f'<div class="filter-h"><h2>{title}</h2></div>\n<div class="gallery">' + ''.join(f'<figure><img src="images/{a}" width="{w}" height="{h}" alt="{alt}" loading="lazy"><figcaption>{c}</figcaption></figure>' for a, w, h, alt, c in items) + '</div>\n'
g += '</div></section>\n' + cta() + foot()
write('gallery.html', g)

# ---------- Contact ----------
c = head('contact.html', 'Contact Punch Manufacturing | 21B Pentland Road, Salisbury South',
  'Call (08) 8162 9813 or email info@punchmanufacturing.com.au. Workshop at 21B Pentland Road, Salisbury South SA 5106. Open Mon to Thurs 7am to 4pm, Fri 7am to 1:30pm.')
c += f'''<section class="page-head"><div class="wrap"><p class="kicker">Get in touch</p><h1>Contact us</h1><p>Call the workshop, email us your drawings and quantities, or drop in at our new Salisbury South address.</p></div></section>
<div class="kerb" role="presentation"></div>
<section class="sec"><div class="wrap split" style="align-items:start">
  <div>
    <h2>Send an enquiry</h2>
    <p>Tell us what you need, including part numbers, sizes or quantities if you have them, and we&rsquo;ll get back to you.</p>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <div class="row2"><div><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div><label for="f-company">Company <span class="opt">(optional)</span></label><input id="f-company" name="company" autocomplete="organization"></div></div>
      <div class="row2"><div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
      <div><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div></div>
      <div><label for="f-type">What&rsquo;s it about?</label><select id="f-type" name="enquiry"><option>DIT approved products</option><option>Light steel fabrication</option><option>Signage</option><option>Installation</option><option>Something else</option></select></div>
      <div><label for="f-msg">Details</label><textarea id="f-msg" name="message" required></textarea></div>
      <button class="btn btn-red btn-lg" type="submit">Send enquiry {I['arrow']}</button>
    </form>
  </div>
  <div class="band card" style="padding:2rem">
    <h2>{I['phone']}Call the workshop</h2>
    <a class="big-phone" href="{TEL}">{PH}</a>
    <p><a href="mailto:{EM}">{EM}</a></p>
    <h2 style="margin-top:2rem">{I['pin']}Address</h2>
    <p>21B Pentland Road<br>Salisbury South SA 5106</p>
    <p><a class="btn btn-yellow" href="{MAPS}" rel="noopener">Get directions {I['arrow']}</a></p>
    <h2 style="margin-top:2rem">{I['clock']}Opening hours</h2>
    <table class="hours"><tbody><tr><th scope="row">Mon&ndash;Thurs</th><td>7am&ndash;4pm</td></tr><tr><th scope="row">Friday</th><td>7am&ndash;1:30pm</td></tr><tr><th scope="row">Weekends &amp; public holidays</th><td>Closed</td></tr></tbody></table>
  </div>
</div></section>
''' + foot()
write('contact.html', c)

t = head('thanks.html', 'Thanks for your enquiry | Punch Manufacturing', 'Thanks for contacting Punch Manufacturing. We will get back to you soon.')
t += f'''<section class="page-head"><div class="wrap"><p class="kicker">Message sent</p><h1>Thanks, we&rsquo;ve got it</h1><p>We&rsquo;ll get back to you soon. If it&rsquo;s urgent, call the workshop on <a href="{TEL}" style="color:#FFC72C">{PH}</a>.</p><div class="btns"><a class="btn btn-yellow" href="index.html">Back to home</a></div></div></section>
''' + foot()
write('thanks.html', t)
e = head('404.html', 'Page not found | Punch Manufacturing', 'Sorry, that page could not be found on the Punch Manufacturing website.')
e += f'''<section class="page-head"><div class="wrap"><p class="kicker">Error 404</p><h1>Page not found</h1><p>Sorry, we couldn&rsquo;t find that page. Try one of these instead, or call {PH}.</p><ul class="jump">{''.join(f'<li><a href="{h}">{tt}</a></li>' for h, tt in NAV)}</ul></div></section>
''' + foot()
write('404.html', e)

open(os.path.join(OUT,'script.js'),'w').write("""(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');if(!b||!n)return;b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});})();\n""")
pages=['','dit-products.html','fabrication.html','installation.html','gallery.html','contact.html']
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{DOM}{p}</loc></url>\n' for p in pages)+'</urlset>\n')
open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n')
print('ok')

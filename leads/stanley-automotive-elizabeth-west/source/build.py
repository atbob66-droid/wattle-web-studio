import json, os
OUT = '/home/user/wattle-web-studio/leads/stanley-automotive-elizabeth-west/site/'
DOM = 'https://www.stanleyautomotive.com.au/'
TEL = 'tel:+61882556556'
PH = '(08) 8255 6556'
EMAIL = 'stanleyauto@bigpond.com'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Stanley+Automotive+4+Ridgeway+Road+Elizabeth+West+SA+5113'
FB = 'https://www.facebook.com/Stanley-Automotive-218422058641250/'

I = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'pin': '<path d="M12 21s-7-6.3-7-12a7 7 0 0 1 14 0c0 5.7-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'wrench': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
 'gauge': '<path d="M4 17a9 9 0 1 1 16 0"/><path d="m12 13 4-5"/><circle cx="12" cy="13" r="1.2"/>',
 'boat': '<path d="M3 15h18l-2.5 4h-13z"/><path d="M6 15V9h7l4 6"/><path d="M12 9V5"/>',
 'flag': '<path d="M5 21V4"/><path d="M5 4h13l-2.5 4L18 12H5"/>',
 'check': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
 'fb': '<path d="M15 3h-2.5A3.5 3.5 0 0 0 9 6.5V9H7v3h2v9h3v-9h2.5l.5-3h-3V7a1 1 0 0 1 1-1h2z"/>',
}
def ic(n): return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'

NAV = [('index.html','Home'),('services.html','Services'),('dyno.html','Dyno tuning'),('about.html','About'),('gallery.html','Gallery'),('contact.html','Contact')]

def page(fn, title, desc, body, ld=None, nav=None):
    url = DOM + ('' if fn == 'index.html' else fn)
    navh = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == nav else ""}>{t}</a></li>' for h, t in NAV)
    ldh = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n' if ld else ''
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
<meta property="og:image" content="{DOM}images/og-image.jpg">
<meta name="theme-color" content="#111214">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900&family=Archivo:wght@400;700&display=swap">
<link rel="stylesheet" href="styles.css">
{ldh}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap topbar-in"><span>{ic('pin')}<a href="{MAPS}">4 Ridgeway Road, Elizabeth West SA</a></span><span class="t-hide">{ic('clock')}Mon&ndash;Fri 7:30am&ndash;5:00pm</span><span class="t-hide">{ic('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></span></div></div>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><span class="brand-n">Stanley Automotive</span><span class="brand-s">Est. 1981 &middot; <b>Stanley Racing Engines</b></span><span class="sr">, home</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{navh}</ul></nav>
    <a class="head-phone" href="{TEL}"><span class="hp-l">Call the workshop</span><span class="hp-n">{ic('phone')}{PH}</span></a>
  </div>
</header>
<main id="main">
{body}
</main>
<div class="checker thin" aria-hidden="true"></div>
<footer class="site-foot">
  <div class="wrap foot-in">
    <div class="foot-brand">
      <p class="brand-n">Stanley Automotive</p>
      <p>Family-run vehicle servicing, repairs and high-performance engine building in Elizabeth West, South Australia. Kevin &amp; Trevor Stanley, since 1981.</p>
      <p><a href="{FB}">{ic('fb')} Stanley Automotive on Facebook</a></p>
    </div>
    <div>
      <h2>Workshop</h2>
      <ul>
        <li><a href="{TEL}">{PH}</a></li>
        <li>Fax (08) 8287 4403</li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{MAPS}">4 Ridgeway Road<br>Elizabeth West SA 5113</a></li>
        <li>Monday&ndash;Friday 7:30am&ndash;5:00pm</li>
      </ul>
    </div>
    <div>
      <h2>Pages</h2>
      <ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
    </div>
  </div>
  <div class="wrap foot-base"><span>&copy; 2026 Stanley Automotive &middot; ABN 95 833 659 239</span><span>Elizabeth West, South Australia</span></div>
</footer>
<div class="callbar"><a class="c1" href="{TEL}">{ic('phone')}Call {PH}</a><a class="c2" href="contact.html">Enquire</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''
    open(OUT + fn, 'w').write(html)

def fig(img, alt, cap='', cls='frame native', w=None):
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="{cls}"><img src="images/{img}.jpg" alt="{alt}">{c}</figure>'

def phero(crumb, h1, p):
    return f'''<section class="page-hero"><div class="wrap"><p class="crumb"><a href="index.html">Home</a> / {crumb}</p><h1>{h1}</h1><p>{p}</p></div></section>
<div class="checker" aria-hidden="true"></div>'''

CTA = f'''<section class="cta"><div class="wrap cta-in"><div><h2>Book a service or talk engines</h2><p>Monday to Friday, 7:30am to 5:00pm. A family workshop since 1981.</p></div><div class="btns"><a class="btn btn-red btn-lg" href="{TEL}">{ic('phone')}Call {PH}</a><a class="btn btn-ghost btn-lg" href="contact.html">Send an enquiry {ic('arrow')}</a></div></div></section>'''

SLIP = f'''<div class="slip" role="group" aria-label="Stanley Automotive at a glance">
  <div class="slip-h"><strong>Stanley Automotive</strong><span>Elizabeth West &middot; SA &middot; time slip</span></div>
  <dl>
    <dt>Lane</dt><dd>4 Ridgeway Rd</dd>
    <dt>Established</dt><dd>1981</dd>
    <dt>Trevor joins</dt><dd>1983</dd>
    <dt>Engine dyno</dt><dd>2016</dd>
    <dt>Tuned up to</dt><dd>2500 HP+</dd>
    <dt>Agent Orange</dt><dd>555 cui blown BBC</dd>
    <dt>Open</dt><dd>Mon&ndash;Fri 7:30&ndash;5:00</dd>
  </dl>
  <p class="win">2&times; Australian champions</p>
</div>'''

LD = {"@context":"https://schema.org","@type":"AutoRepair","name":"Stanley Automotive","alternateName":["Stanley Automotive Services","Stanley Racing Engines"],
 "description":"Family-run vehicle servicing, log-book servicing, repairs, inboard-boat servicing, high-performance engine building and engine dyno tuning in Elizabeth West, South Australia, since 1981.",
 "url":DOM,"telephone":"+61 8 8255 6556","faxNumber":"+61 8 8287 4403","email":EMAIL,"taxID":"95 833 659 239","foundingDate":"1981",
 "founder":{"@type":"Person","name":"Kevin Stanley"},"image":DOM+"images/og-image.jpg",
 "address":{"@type":"PostalAddress","streetAddress":"4 Ridgeway Road","addressLocality":"Elizabeth West","addressRegion":"SA","postalCode":"5113","addressCountry":"AU"},
 "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"07:30","closes":"17:00"}],
 "sameAs":[FB]}

# ---------- HOME
home = f'''<section class="hero on-dark">
  <div class="wrap hero-in">
    <div>
      <p class="tag">Elizabeth West &middot; since 1981</p>
      <h1>Quality servicing &amp; repairs, <em>from genuine engine builders</em></h1>
      <p class="lead">Kevin and Trevor Stanley look after everything from late-model log-book services to 2500&nbsp;HP supercharged race engines, at competitive, reasonable prices.</p>
      <div class="btns"><a class="btn btn-red btn-lg" href="{TEL}">{ic('phone')}Call {PH}</a><a class="btn btn-ghost btn-lg" href="services.html">What we do {ic('arrow')}</a></div>
      <ul class="meta"><li>{ic('clock')}Mon&ndash;Fri 7:30am&ndash;5:00pm</li><li>{ic('pin')}4 Ridgeway Road, Elizabeth West</li></ul>
    </div>
    <figure class="hero-photo"><img src="images/workshop-floor-dragster.jpg" alt="Looking down on the Stanley workshop: a dragster chassis on red-bordered checkered floor tiles, an orange race car body and engines on stands"><figcaption>Inside the Ridgeway Road workshop</figcaption></figure>
  </div>
</section>
<div class="checker" aria-hidden="true"></div>

<section class="spec" aria-labelledby="spec-h"><div class="wrap">
  <h2 id="spec-h" class="sr">Specialists in</h2>
  <ul class="spec-list">
    <li><a href="services.html#servicing"><span class="num">01</span><h3>Servicing &amp; maintenance</h3><p>General servicing and late-model log-book servicing without voiding your warranty.</p></a></li>
    <li><a href="services.html#repairs"><span class="num">02</span><h3>Repairs</h3><p>Brakes, clutches, auto &amp; manual transmissions, diffs, drive-lines and suspension.</p></a></li>
    <li><a href="dyno.html"><span class="num">03</span><h3>Performance engines</h3><p>Engine builds, modification, change-overs and engine dyno tuning.</p></a></li>
    <li><a href="services.html#marine"><span class="num">04</span><h3>Inboard boats</h3><p>Inboard servicing, gearboxes, drivelines and propellers, plus trailer brakes and hubs.</p></a></li>
  </ul>
</div></section>

<section class="sec sec-steel"><div class="wrap split">
  <div class="prose">
    <p class="tag">Family run</p>
    <h2>Two brothers, one workshop, more than 40&nbsp;years</h2>
    <p>Aged 21, Kevin Stanley set up Stanley Automotive in 1981 after training at a major dealership, to give people quality repairs and servicing at fair prices. Brother Trevor joined in 1983.</p>
    <p>They&rsquo;ve run a bigger shop with more staff, and decided a better approach is a personal, caring result for fewer clients. That means work done properly, on time and fairly priced, which is why so many customers keep coming back.</p>
    <div class="values"><div class="value"><strong>Keep you informed</strong><span>Straight from the people working on your car.</span></div><div class="value"><strong>Honour our promises</strong><span>Quality results, on time and fairly priced.</span></div></div>
    <p class="mt"><a class="btn btn-line" href="about.html">Our story {ic('arrow')}</a></p>
  </div>
  <div class="pair">
    {fig('kevin-stanley-engine-build','Kevin Stanley working on a race engine in the dyno cell','Kevin Stanley','frame portrait')}
    {fig('trevor-stanley-dyno-console','Trevor Stanley at the engine dyno control console','Trevor Stanley','frame portrait')}
  </div>
</div></section>

<section class="sec sec-dark on-dark"><div class="wrap split rev">
  <div class="prose">
    <p class="tag">Stanley Racing Engines</p>
    <h2>A state-of-the-art engine dyno, right here in Adelaide&rsquo;s north</h2>
    <p style="color:#d6d9de">After three years of work, the brothers opened their engine dyno facility in 2016: a Land &amp; Sea dyno in a custom-built test cell running Dynomax software, giving excellent repeatability for engine development and tuning.</p>
    <p style="color:#d6d9de">Drag racing, speedway, circuit racing and powerboats: if it&rsquo;s a race engine, from a small cubic-inch carby engine to a 2500&nbsp;HP+ supercharged big block, they&rsquo;ve tuned it.</p>
    <div class="btns mt"><a class="btn btn-red" href="dyno.html">See the dyno facility {ic('arrow')}</a></div>
  </div>
  <div class="slip-wrap">{SLIP}</div>
</div></section>

<section class="quote-band"><div class="wrap"><blockquote><p>To finish first, first you have to finish.</p><footer>The Stanley engine-building theory: reliability and value for money.</footer></blockquote></div></section>

<section class="sec"><div class="wrap split">
  {fig('dyno-test-cell-big-block','A supercharged big block V8 running in the Stanley dyno test cell','The test cell')}
  <div class="prose">
    <p class="tag">Everyday cars too</p>
    <h2>Race-engine know-how for your daily drive</h2>
    <p>Kevin&rsquo;s years of carburettor development and tuning work underpin the workshop&rsquo;s skill with today&rsquo;s fuel-injected, computer-managed cars, as well as older models.</p>
    <p>So whether it&rsquo;s a log-book service on a late-model car, a clutch, brakes or the boat trailer&rsquo;s hubs, it&rsquo;s handled by the same people who build championship-winning engines.</p>
    <ul class="ticks"><li>Log-book servicing without voiding warranties</li><li>Brakes, clutch, transmission &amp; suspension</li><li>Engine repairs and change-overs</li></ul>
    <p class="mt"><a class="btn btn-dark" href="services.html">All services {ic('arrow')}</a></p>
  </div>
</div></section>

<section class="sec sec-steel"><div class="wrap">
  <div class="sec-head"><p class="tag">The workshop</p><h2>A look around</h2></div>
  <ul class="gal">
    <li><a href="gallery.html"><img src="images/stanley-racing-engines-sign.jpg" alt="Brushed steel Stanley Racing Engines sign with red lettering"></a></li>
    <li><a href="gallery.html"><img src="images/crankshafts.jpg" alt="A row of billet crankshafts ready for engine builds"></a></li>
    <li><a href="gallery.html"><img src="images/agent-orange-in-workshop.jpg" alt="Trevor Stanley's orange race boat Agent Orange in the workshop"></a></li>
    <li><a href="gallery.html"><img src="images/blown-engine-dragster.jpg" alt="Supercharged engine with chrome headers fitted to a dragster on the checkered floor"></a></li>
  </ul>
  <p class="mt"><a class="btn btn-line" href="gallery.html">View the gallery {ic('arrow')}</a></p>
</div></section>
{CTA}'''
page('index.html','Stanley Automotive | Car Servicing, Repairs &amp; Engine Dyno Tuning, Elizabeth West SA',
 'Family-run since 1981: log-book servicing, repairs, inboard boats, high-performance engines and engine dyno tuning in Elizabeth West, SA. Call (08) 8255 6556.', home, LD, 'index.html')

# ---------- SERVICES
svc = phero('Services','What we do','Servicing, repairs and engine work for cars, boats and trailers, plus high-performance builds and dyno tuning. Everything below is done in our Elizabeth West workshop.') + f'''
<section class="sec"><div class="wrap">
  <div class="svc-groups">
    <div class="svc-group" id="servicing"><h3>{ic('wrench')}Servicing &amp; repairs</h3><ul class="ticks">
      <li>Routine general servicing &amp; maintenance</li>
      <li>Late-model log-book servicing (without voiding vehicle warranties)</li>
      <li>Brake repairs &amp; servicing</li>
      <li>Clutch repairs &amp; servicing</li>
      <li>Automatic &amp; manual transmission repairs &amp; servicing</li>
      <li>Drive-line &amp; differential repairs &amp; maintenance</li>
      <li>Suspension repairs &amp; servicing</li></ul></div>
    <div class="svc-group" id="repairs"><h3>{ic('gauge')}Engines &amp; performance</h3><ul class="ticks">
      <li>Engine repairs &amp; modification</li>
      <li>Engine change-overs</li>
      <li>High-performance engines</li>
      <li>High-performance tuning</li>
      <li>Engine dyno tuning (<a href="dyno.html">see the dyno facility</a>)</li></ul></div>
    <div class="svc-group" id="marine"><h3>{ic('boat')}Boats &amp; trailers</h3><ul class="ticks">
      <li>Inboard-boat servicing</li>
      <li>Inboard-boat gearbox repairs &amp; servicing</li>
      <li>Inboard-boat driveline &amp; propeller repairs &amp; servicing</li>
      <li>Trailer brake servicing</li>
      <li>Trailer wheel &amp; hub servicing</li></ul></div>
  </div>
</div></section>

<section class="sec sec-steel"><div class="wrap split">
  <div class="prose">
    <p class="tag">How we work</p>
    <h2>Keep you informed. Honour our promises.</h2>
    <p>Stanley Automotive has always been about quality results delivered on time and fairly priced. These days the brothers deliberately focus on a personal, caring result for fewer clients, rather than a production-line workshop.</p>
    <p>They maintain all vehicles, from modern computer-managed cars to more basic earlier models, backed by long relationships with high-standard machine shops and suppliers.</p>
    <ul class="suppliers" aria-label="Brands we use"><li>Castrol</li><li>ULX110</li><li>Besco</li><li>GS Yuasa</li></ul>
  </div>
  {fig('engine-stand-moroso-wall','An engine on a stand in the workshop in front of the red Moroso wall','In the workshop')}
</div></section>

<section class="sec"><div class="wrap split rev">
  <div class="prose">
    <p class="tag">Log-book servicing</p>
    <h2>New car? Your warranty stays intact</h2>
    <p>Late-model log-book servicing is done to the manufacturer&rsquo;s schedule without voiding your vehicle&rsquo;s warranty, so you don&rsquo;t have to go back to the dealer.</p>
    <p>Call <a href="{TEL}">{PH}</a> to book, Monday to Friday between 7:30am and 5:00pm.</p>
  </div>
  {fig('ridgeway-road-workshop','The Stanley Automotive workshop on Ridgeway Road with its signs: engine tuning specialists, carburettors reconditioning and exchange','4 Ridgeway Road, Elizabeth West')}
</div></section>
{CTA}'''
page('services.html','Services | Log-Book Servicing, Brakes, Clutches, Boats | Stanley Automotive',
 'General and log-book servicing, brakes, clutches, transmissions, diffs, suspension, engine repairs, inboard boats and trailer servicing in Elizabeth West, SA.', svc, None, 'services.html')

# ---------- DYNO
dyno = phero('Dyno &amp; race engines','Stanley Racing Engines &amp; engine dyno tuning','Get the best out of what you&rsquo;ve got. Engine building and dyno tuning for drag racing, speedway, circuit racing and powerboats, from Elizabeth West.') + f'''
<section class="sec"><div class="wrap split">
  <div class="prose">
    <p class="tag">Opened 2016</p>
    <h2>One of the most advanced engine tuning facilities around</h2>
    <p>After three years of investing time and money into the project, in 2016 the Stanley brothers opened their brand-new, state-of-the-art engine dyno facility, a welcome development for many in Australian motor racing. Race teams now have access to one of the most advanced engine tuning facilities in the world.</p>
    <p>The Land &amp; Sea dyno and custom-built test cell with Dynomax software allow excellent repeatability for engine development and tuning.</p>
  </div>
  {fig('dyno-control-room','The dyno control room with its console and screen, looking through the window into the test cell','Control room and test cell')}
</div></section>

<section class="sec sec-dark on-dark"><div class="wrap">
  <div class="sec-head"><p class="tag">Experience</p><h2>From small carby engines to 2500&nbsp;HP+</h2><p>Stanley Racing Engines has a wealth of experience tuning everything from small cubic-inch carburettor engines to 2500&nbsp;HP+ supercharged big blocks.</p></div>
  <div class="split">
    <div class="prose">
      <p style="color:#d6d9de">Kevin and Trevor have a long association with all kinds of motorsport: drag racing, speedway, circuit racing and, for Trevor, many years of powerboat racing around Australia. Teams relying on their engines have achieved many successes and high reliability, a trait not often seen in motorsport.</p>
      <p style="color:#d6d9de">The workshop has excellent relationships with specialist engine machine shops, cylinder-head modification experts and high-performance parts suppliers, both here and in the United States. Engine projects are completed in the shortest time possible, so you&rsquo;re back on the street or the track sooner.</p>
    </div>
    <div class="pair">
      {fig('supercharged-engine-on-dyno','Supercharged V8 with chrome intake set up on the dyno','','frame')}
      {fig('dynomax-software-screen','Dynomax dyno software gauges on the control room screen','','frame')}
      {fig('forged-pistons','Close-up of forged race pistons','','frame')}
      {fig('crankshaft-and-rods','Crankshafts and connecting rods laid out for a build','','frame')}
    </div>
  </div>
</div></section>

<section class="sec sec-steel"><div class="wrap split rev">
  <div class="prose">
    <p class="tag">Agent Orange</p>
    <h2>Back-to-back Australian champions</h2>
    <p>The pinnacle for Trevor: two back-to-back Unlimited Displacement Australian Championships aboard his 21ft modified Everingham race boat <strong>Agent Orange</strong>, powered, of course, by a Stanley Racing Engines 555&nbsp;cui PSI supercharged big block Chev.</p>
    <div class="champ"><div><strong>2&times;</strong><span>Unlimited Displacement Australian Championships</span></div><div><strong>555</strong><span>cubic inches, PSI supercharged big block Chev</span></div><div><strong>21ft</strong><span>modified Everingham hull</span></div></div>
  </div>
  {fig('agent-orange-hull','The orange race boat Agent Orange in the Stanley workshop','Agent Orange in the workshop')}
</div></section>

<section class="quote-band"><div class="wrap"><blockquote><p>To finish first, first you have to finish.</p><footer>Reliability and value for money: the Stanley engine-building theory.</footer></blockquote></div></section>
{CTA}'''
page('dyno.html','Engine Dyno Tuning Adelaide | Stanley Racing Engines | Stanley Automotive',
 'Stanley Racing Engines: Land &amp; Sea engine dyno and custom test cell in Elizabeth West, SA. Race engine building and tuning from small carby engines to 2500 HP+.', dyno, None, 'dyno.html')

# ---------- ABOUT
about = phero('About','The Stanley brothers','Quality repairs and servicing at competitive, reasonable prices: the idea Kevin Stanley started with in 1981, and still the way the workshop runs.') + f'''
<section class="sec"><div class="wrap split">
  <div class="prose">
    <p class="tag">Our story</p>
    <h2>Started at 21, still on the tools</h2>
    <p>Aged 21, Kevin Stanley established Stanley Automotive in 1981. Having trained at a major dealership, he set out to provide quality automotive repairs and servicing at competitive and reasonable prices.</p>
    <p>The business opened at Smithfield, then expanded into its current location, and in 1983 brother Trevor joined. It grew to offer more specialised services: high-quality, high-performance engine building, late-model log-book servicing, and inboard-boat servicing and maintenance.</p>
    <p>Kevin developed specialist tuning skills and carried out extensive carburettor servicing and development work, which underpins the workshop&rsquo;s expertise in caring for modern fuel-injected vehicles.</p>
  </div>
  <ol class="timeline">
    <li><span class="yr">1981</span><p>Kevin Stanley, aged 21, opens Stanley Automotive at Smithfield.</p></li>
    <li><span class="yr">From Smithfield</span><p>The business outgrows its first premises and expands into its current location.</p></li>
    <li><span class="yr">1983</span><p>Brother Trevor joins the business.</p></li>
    <li><span class="yr">Racing years</span><p>Engines and support engineering for drag racing, speedway and powerboats.</p></li>
    <li><span class="yr">2016</span><p>The new engine dyno facility opens after three years of work.</p></li>
    <li><span class="yr">Today</span><p>Servicing, repairs, boats and race engines at 4 Ridgeway Road, Elizabeth West.</p></li>
  </ol>
</div></section>

<section class="sec sec-steel"><div class="wrap">
  <div class="people">
    <div class="person">{fig('kevin-stanley-engine-build','Kevin Stanley working on a race engine','','frame')}<h3>Kevin Stanley</h3><p class="role">Founder</p><p>Dealership-trained, a specialist tuner and the man behind years of carburettor development work.</p></div>
    <div class="person">{fig('trevor-stanley-dyno-console','Trevor Stanley at the dyno control console','','frame')}<h3>Trevor Stanley</h3><p class="role">With the business since 1983</p><p>A long-time powerboat racer and two-time back-to-back Unlimited Displacement Australian champion in Agent Orange.</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap split rev">
  <div class="prose">
    <p class="tag">Why people stay</p>
    <h2>A personal, caring result for fewer clients</h2>
    <p>Having a personal interest in competition, the brothers became builders of engines and support engineering in drags, speedway and powerboat racing over many years. That connection with high-performance development built relationships with high-standard machine shops, suppliers and technical knowledge.</p>
    <p>It also gives them the knowledge to maintain all vehicles, from modern computer-managed cars to more basic earlier models. Delivering quality results on time and fairly priced has underpinned their long-term success and repeat custom.</p>
    <p>They have operated with a larger customer base and more staff, but decided a better approach is to focus on a personal, caring result for fewer clients.</p>
  </div>
  {fig('stanley-team-dragster','The Stanley team with a dragster on the checkered workshop floor','On the workshop floor')}
</div></section>
{CTA}'''
page('about.html','About Kevin &amp; Trevor Stanley | Stanley Automotive, Elizabeth West',
 'Kevin Stanley founded Stanley Automotive in 1981; brother Trevor joined in 1983. Dealership-trained mechanics and race engine builders in Elizabeth West, SA.', about, None, 'about.html')

# ---------- GALLERY
def g(items): return '<ul class="gal">' + ''.join(f'<li><img src="images/{f}.jpg" alt="{a}"></li>' for f, a in items) + '</ul>'
gal = phero('Gallery','Inside the workshop','The engine dyno facility, race engines and the cars and boats they go into, photographed at our Ridgeway Road workshop.') + f'''
<section class="sec"><div class="wrap">
  <div class="gal-h"><h2>The dyno facility</h2><p>Land &amp; Sea dyno, test cell and control room</p></div>
  {g([('dyno-test-cell-big-block','Supercharged big block running in the test cell'),('dyno-test-cell-exhaust','Dyno test cell with large flexible exhaust duct'),('dyno-cell-engine-headers','Engine with long headers mounted in the test cell'),('engine-on-dyno-cart','V8 race engine on its dyno cart'),('dyno-control-room','The dyno control room'),('control-room-window','Control room window looking into the test cell'),('dynomax-software-screen','Dynomax software on the control room screen'),('dyno-wiring','Sensor wiring and hoses on the dyno'),('stanley-racing-engines-sign','The Stanley Racing Engines sign')])}
  <div class="gal-h"><h2>Engines &amp; parts</h2><p>Builds in progress</p></div>
  {g([('supercharged-engine-on-dyno','Supercharged V8 with chrome intake'),('crankshafts','Row of crankshafts'),('crankshaft-and-rods','Crankshaft and connecting rods'),('forged-pistons','Forged pistons close up'),('clutch-ring-gear','Clutch and ring gear close up'),('engine-stand-moroso-wall','Engine on a stand by the Moroso wall'),('turbo-part-workshop','Engine part being worked on in the workshop')])}
  <div class="gal-h"><h2>Race cars &amp; Agent Orange</h2><p>On the checkered floor</p></div>
  {g([('workshop-floor-dragster','Overhead view of the workshop floor and dragster'),('workshop-dragster-chassis','Dragster chassis on the checkered floor'),('blown-engine-dragster','Supercharged engine in a dragster'),('stanley-team-dragster','The team with the dragster'),('crower-dragster-chassis','Dragster chassis beneath the Crower sign'),('dragster-checkered-floor','Dragster on red-bordered checkered tiles'),('dragster-rear-wheels','Dragster rear slicks and engine'),('orange-funny-car-body','Orange race car body in the workshop'),('funny-car-mirror','Mirror on the orange race car body'),('race-cockpit','Race car cockpit and seat'),('agent-orange-hull','Agent Orange race boat'),('agent-orange-racing','Agent Orange racing on the water'),('agent-orange-pits','Agent Orange in the pits under team gazebos')])}
  <p class="credit">Workshop and dyno photos &copy; Paris Charles (parischarles.webs.com).</p>
</div></section>
{CTA}'''
page('gallery.html','Gallery | Dyno Facility, Race Engines &amp; Agent Orange | Stanley Automotive',
 'Photos of the Stanley Racing Engines dyno facility, race engine builds, dragsters and the Agent Orange race boat at the Elizabeth West workshop.', gal, None, 'gallery.html')

# ---------- CONTACT
contact = phero('Contact','Contact the workshop','The quickest way to book is a phone call during workshop hours. Or send an enquiry and we&rsquo;ll get back to you.') + f'''
<section class="sec"><div class="wrap contact-grid">
  <div class="cards">
    <div class="card"><h2>Phone</h2><a class="big-tel" href="{TEL}">{ic('phone')}{PH}</a><p>Fax (08) 8287 4403</p></div>
    <div class="card"><h2>Email</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    <div class="card"><h2>Workshop</h2><p>4 Ridgeway Road<br>Elizabeth West SA 5113</p><p><a href="{MAPS}">Get directions {ic('arrow')}</a></p></div>
    <div class="card"><h2>Hours</h2><table class="hours"><caption class="sr">Opening hours</caption><tbody>
      <tr><th scope="row">Monday</th><td>7:30am &ndash; 5:00pm</td></tr><tr><th scope="row">Tuesday</th><td>7:30am &ndash; 5:00pm</td></tr><tr><th scope="row">Wednesday</th><td>7:30am &ndash; 5:00pm</td></tr><tr><th scope="row">Thursday</th><td>7:30am &ndash; 5:00pm</td></tr><tr><th scope="row">Friday</th><td>7:30am &ndash; 5:00pm</td></tr></tbody></table></div>
  </div>
  <div>
    <h2>Send an enquiry</h2>
    <form class="enquiry" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <div class="two"><div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div></div>
      <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
      <div class="field"><label for="f-type">What&rsquo;s it about?</label><select id="f-type" name="enquiry-type"><option>Service or log-book service</option><option>Repairs</option><option>Engine build or dyno tuning</option><option>Inboard boat or trailer</option><option>Something else</option></select></div>
      <div class="field"><label for="f-vehicle">Vehicle, engine or boat (make, model, year)</label><input id="f-vehicle" name="vehicle"></div>
      <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" required></textarea></div>
      <button class="btn btn-red btn-lg" type="submit">Send enquiry {ic('arrow')}</button>
      <p class="form-note">We&rsquo;ll reply during workshop hours. For anything urgent, please call.</p>
    </form>
  </div>
</div></section>
<section class="sec sec-steel"><div class="wrap split">
  {fig('ridgeway-road-workshop','Stanley Automotive workshop on Ridgeway Road, Elizabeth West, with phone number 8255 6556 on the sign','Look for the Stanley Automotive sign on Ridgeway Road')}
  <div class="prose"><h2>Finding us</h2><p>The workshop is at 4 Ridgeway Road, Elizabeth West, in Adelaide&rsquo;s northern suburbs.</p><p><a class="btn btn-dark" href="{MAPS}">{ic('pin')}Open in Google Maps</a></p></div>
</div></section>'''
page('contact.html','Contact | Stanley Automotive, 4 Ridgeway Road, Elizabeth West SA',
 'Call Stanley Automotive on (08) 8255 6556, email stanleyauto@bigpond.com or visit 4 Ridgeway Road, Elizabeth West SA 5113. Open Monday to Friday 7:30am to 5:00pm.', contact, None, 'contact.html')

# ---------- THANKS / 404
page('thanks.html','Thanks for your enquiry | Stanley Automotive','Thanks for contacting Stanley Automotive in Elizabeth West. We will be in touch during workshop hours.',
 phero('Thanks','Thanks, we&rsquo;ve got your message','We&rsquo;ll get back to you during workshop hours, Monday to Friday 7:30am to 5:00pm.') + f'<section class="sec"><div class="wrap center"><p>Need us sooner? Call <a href="{TEL}">{PH}</a>.</p><p class="mt"><a class="btn btn-dark" href="index.html">Back to home</a></p></div></section>')
page('404.html','Page not found | Stanley Automotive','That page could not be found on the Stanley Automotive website.',
 phero('Not found','Wrong turn','That page isn&rsquo;t here. It may have moved when the site was updated.') + f'<section class="sec"><div class="wrap center"><div class="btns" style="justify-content:center"><a class="btn btn-dark" href="index.html">Home</a><a class="btn btn-line" href="services.html">Services</a><a class="btn btn-line" href="contact.html">Contact</a></div></div></section>')

open(OUT+'script.js','w').write("""(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');if(!b||!n)return;b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});})();\n""")
open(OUT+'robots.txt','w').write(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n")
urls=''.join(f'  <url><loc>{DOM}{"" if p=="index.html" else p}</loc></url>\n' for p in ['index.html','services.html','dyno.html','about.html','gallery.html','contact.html'])
open(OUT+'sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
print('ok')

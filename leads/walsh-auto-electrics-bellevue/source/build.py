import json
from pathlib import Path
OUT = Path('/home/user/wattle-web-studio/leads/walsh-auto-electrics-bellevue/site')
DOM = 'https://www.walshautoelectrics.com.au'
PHONE = '0439 989 766'; TEL = 'tel:+61439989766'; EMAIL = 'info@walshautoelectrics.com.au'
FB = 'https://www.facebook.com/walshautoelectrics'
MAPS = 'https://www.google.com/maps/search/?api=1&query=58a+Helen+St+Bellevue+WA+6056'

I_PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
I_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
I_ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I_BOLT = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>'
I_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/></svg>'
I_CLOCK = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'

CUR = ' aria-current="page"'
NAV = [('index.html', 'Home'), ('services.html', 'Services'), ('air-conditioning.html', 'Auto air con'), ('about.html', 'About'), ('contact.html', 'Contact')]

def head(fn, title, desc, extra=''):
    return f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOM}/{'' if fn=='index.html' else fn}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{DOM}/{'' if fn=='index.html' else fn}">
<meta property="og:image" content="{DOM}/images/og-walsh-auto-electrics.jpg">
<meta name="theme-color" content="#141517">
<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sofia+Sans+Condensed:wght@700;800&family=Sofia+Sans:wght@400;600&display=swap">
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="Walsh Auto Electrics home"><img src="images/walsh-logo-white.png" alt="Walsh Auto Electrics" width="350" height="99"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Main">
      <ul>
''' + ''.join(f'        <li><a href="{h}"{CUR if h==fn else ""}>{t}</a></li>\n' for h, t in NAV) + f'''      </ul>
      <a class="btn btn-call head-call" href="{TEL}">{I_PHONE}{PHONE}</a>
    </nav>
  </div>
</header>
'''

def foot():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <img class="foot-logo" src="images/walsh-logo-white.png" alt="Walsh Auto Electrics" width="350" height="99" loading="lazy">
        <p>Mobile auto electrical and air conditioning specialists. Workshop in Bellevue, mobile units across the Perth metro area and some country areas.</p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="{TEL}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>58a Helen St, Bellevue WA 6056</li>
          <li><a href="{MAPS}" rel="noopener">Get directions</a></li>
          <li><a href="{FB}" rel="noopener">Facebook</a></li>
        </ul>
      </div>
      <div>
        <h2>Pages</h2>
        <ul>
''' + ''.join(f'          <li><a href="{h}">{t}</a></li>\n' for h, t in NAV) + f'''        </ul>
      </div>
    </div>
    <div class="foot-base">
      <span>&copy; 2027 Walsh Auto Electrics Pty Ltd &middot; ABN 51 159 130 980</span>
      <span>PO Box 1397, Midland BC WA 6936</span>
    </div>
  </div>
</footer>
<div class="callbar">
  <a class="btn btn-call" href="{TEL}">{I_PHONE}Call {PHONE}</a>
  <a class="btn btn-ghost" href="contact.html" aria-label="Send a message">{I_MAIL}</a>
</div>
<script src="script.js" defer></script>
</body>
</html>
'''

def page(fn, title, desc, body, extra=''):
    (OUT / fn).write_text(head(fn, title, desc, extra) + '<main id="main">\n' + body + '\n</main>\n' + foot())

SERVICES = [
    ('diagnostics', 'Diagnostics and repair', 'Latest scanning tools for charging, starting, ignition, windows, ABS and SRS faults.'),
    ('emergency', 'Emergency breakdown service', 'A fleet of mobile units, after hours, 24 hours a day, 7 days a week.'),
    ('air-conditioning', 'Auto air conditioning', 'Full system checks, re-gas, servicing, repairs and custom-made hoses.'),
    ('plant', 'Plant equipment', 'Diggers and loaders, with a specialty in pavers and asphalt equipment.'),
    ('heavy-machinery', 'Heavy machinery', 'Prompt on-site repairs, from average loaders to large mining equipment.'),
    ('batteries', 'Batteries', 'Quality Bosch batteries, supplied and fitted. Usually sourced within 24 hours.'),
    ('truck-boat-caravan', 'Truck, boat and caravan', 'Trucks, trailers, heavy haulage, boats, caravans and motorhomes.'),
    ('lighting', 'Vehicle lighting', 'Hella, Bosch, Narva, OEX and Philips, up to mine-spec fit-outs and solar.'),
    ('starters-alternators', 'Starter motors and alternators', 'Supplied, rebuilt, replaced, and custom components fabricated.'),
]

def svc_href(k):
    return 'air-conditioning.html' if k == 'air-conditioning' else f'services.html#{k}'

jsonld = {
    "@context": "https://schema.org", "@type": "AutoRepair",
    "name": "Walsh Auto Electrics", "legalName": "Walsh Auto Electrics Pty Ltd",
    "url": DOM + "/", "image": DOM + "/images/og-walsh-auto-electrics.jpg", "logo": DOM + "/images/walsh-logo-white.png",
    "telephone": "+61 439 989 766", "email": EMAIL, "foundingDate": "2007",
    "founder": [{"@type": "Person", "name": "Des Walsh"}, {"@type": "Person", "name": "Amy Walsh"}],
    "address": {"@type": "PostalAddress", "streetAddress": "58a Helen St", "addressLocality": "Bellevue", "addressRegion": "WA", "postalCode": "6056", "addressCountry": "AU"},
    "areaServed": "Perth metropolitan area, Western Australia",
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "16:00"}],
    "sameAs": [FB], "taxID": "51 159 130 980",
}
LD = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + '</script>\n'

VAN = '''<div class="van" aria-label="What we do">
  <div class="wrap"><ul>
    <li>Air conditioning</li><li>Mobile</li><li>Prompt service</li><li>All areas</li><li>Earthmoving</li><li>Farm equipment</li><li>Cars</li><li>Trucks</li>
  </ul></div>
</div>'''

# ---------- index ----------
svc_rows = ''.join(f'''      <li><a href="{svc_href(k)}"><span class="svc-num">{i+1:02d}</span><span><strong>{t}</strong><span class="d">{d}</span></span>{I_ARROW}</a></li>
''' for i, (k, t, d) in enumerate(SERVICES))

page('index.html', 'Walsh Auto Electrics | Mobile Auto Electricians, Perth',
     'Mobile auto electrical and air conditioning specialists based in Bellevue, WA. Cars, 4WDs, trucks, boats, plant and heavy machinery across Perth. 24/7 breakdowns.',
     f'''<section class="hero on-dark">
  <div class="hero-media">
    <img src="images/walsh-fleet-workshop-bellevue.jpg" alt="The Walsh Auto Electrics fleet of signwritten utes and vans outside the Bellevue workshop" width="1800" height="641" fetchpriority="high">
  </div>
  <div class="wrap hero-in">
    <span class="tag"><span>Bellevue &middot; Perth metro &middot; since 2007</span></span>
    <h1>Mobile auto electricians, <em>we come to you</em></h1>
    <p class="lead">No job is too big or small. We repair personal vehicles as well as huge industrial machinery, in our Bellevue workshop or wherever you are.</p>
    <div class="hero-actions">
      <a class="btn btn-call" href="{TEL}">{I_PHONE}Call {PHONE}</a>
      <a class="btn btn-ghost" href="contact.html">{I_MAIL}Send a message</a>
    </div>
    <ul class="hero-note">
      <li>{I_BOLT}24/7 emergency breakdowns</li>
      <li>{I_PIN}Perth metro and some country areas</li>
    </ul>
  </div>
</section>
{VAN}
<section class="section">
  <div class="wrap svc-cols">
    <div class="intro">
      <span class="tag"><span>Services</span></span>
      <h2>From a bulb change to a full overhaul</h2>
      <p>Cars, utes, 4WDs, trucks, earthmovers, farm machinery and boats. If it has wiring, a battery or air conditioning, our team can diagnose it, fix it and get you moving.</p>
      <a class="btn btn-dark" href="services.html">All services{I_ARROW}</a>
    </div>
    <ul class="svc-list">
{svc_rows}    </ul>
  </div>
</section>
<section class="band" aria-labelledby="em-h">
  <div class="wrap band-in">
    <div>
      <h2 id="em-h">Broken down? We'll come out.</h2>
      <p>Whether you're at home or by the side of the highway, our mobile units are on call 24 hours a day, 7 days a week.</p>
    </div>
    <a class="btn btn-dark" href="{TEL}">{I_PHONE}{PHONE}</a>
  </div>
</section>
<section class="section paper">
  <div class="wrap split">
    <figure class="photo">
      <img src="images/walsh-van-perth-arena-site.jpg" alt="Walsh Auto Electrics service van on the Perth Arena construction site beside earthmoving equipment" width="960" height="450" loading="lazy">
      <figcaption>On site at the Perth Arena build.</figcaption>
    </figure>
    <div>
      <span class="tag"><span>Fully mobile</span></span>
      <h2>Our workshop travels</h2>
      <p>We're based at our factory unit in Bellevue but fully mobile. Our experienced tradesmen are deployed all over the Perth metro area and many rural areas, and we're called on by companies of all sizes as far away as Collie and Kalgoorlie.</p>
      <ul class="checks">
        <li>Workshop and vehicles equipped for just about anything</li>
        <li>Regular clients in transport, manufacturing, agriculture and mining</li>
        <li>Batteries ordered over the phone, then we come out and fit them</li>
      </ul>
    </div>
  </div>
</section>
<section class="section dark on-dark">
  <div class="wrap">
    <div class="split flip">
      <figure class="photo">
        <img src="images/walsh-vans-outside-workshop.jpg" alt="Three Walsh Auto Electrics vehicles parked outside the 58a Helen St workshop in Bellevue" width="960" height="451" loading="lazy">
      </figure>
      <div>
        <span class="tag"><span>Who we are</span></span>
        <h2>A family business with a name to keep</h2>
        <p>Walsh Auto Electrics was established in 2007 by Des and Amy Walsh. Des had already been working in and around Perth for years, and since forming the business he has built on his reputation for reliability, honesty and skill.</p>
        <p><a href="about.html">Meet the team and read our story</a></p>
      </div>
    </div>
    <div class="facts">
      <div><b>Since 2007</b><span>Same ownership from day one</span></div>
      <div><b>24/7</b><span>After-hours emergency service</span></div>
      <div><b>ARC licensed</b><span>Australian Refrigeration Council</span></div>
      <div><b>WA licensed</b><span>Licensed motor vehicle repairer</span></div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="intro">
      <span class="tag"><span>On the job</span></span>
      <h2>Big machines, small jobs, and the local track</h2>
    </div>
    <div class="strip">
      <figure><img src="images/mobile-crane-service.jpg" alt="Two yellow Freo mobile cranes in a yard" width="960" height="451" loading="lazy"><figcaption>Heavy vehicles and cranes, serviced on site.</figcaption></figure>
      <figure><img src="images/mobile-service-ute-driveway.jpg" alt="Walsh service ute with its toolbox open beside a car on a driveway" width="960" height="451" loading="lazy"><figcaption>A mobile call-out in a customer's driveway.</figcaption></figure>
      <figure><img src="images/flood-motorsport-rally-car.jpg" alt="Blue Flood Motorsport rally car carrying a Walsh Auto Electrics logo" width="960" height="450" loading="lazy"><figcaption>Proud sponsor of Flood Motor Sport and the Swan Valley Soccer Club.</figcaption></figure>
    </div>
  </div>
</section>
<div class="livery thin" role="presentation"></div>
<section class="section paper">
  <div class="wrap center">
    <h2>Need an auto electrician?</h2>
    <p style="margin-inline:auto">Call us, or send a message and we'll get back to you as soon as we can.</p>
    <div class="hero-actions" style="justify-content:center">
      <a class="btn btn-call" href="{TEL}">{I_PHONE}Call {PHONE}</a>
      <a class="btn btn-dark" href="mailto:{EMAIL}">{I_MAIL}Email us</a>
    </div>
  </div>
</section>''', LD)

# ---------- services ----------
def block(k, n, title, paras, pills=None, link=None):
    p = ''.join(f'<p>{x}</p>' for x in paras)
    pl = ('<ul class="pills">' + ''.join(f'<li>{x}</li>' for x in pills) + '</ul>') if pills else ''
    ln = f'<p><a href="{link[0]}">{link[1]}</a></p>' if link else ''
    return f'''    <article class="svc-block" id="{k}">
      <div><span class="n">Service {n:02d}</span><h2>{title}</h2></div>
      <div>{p}{pl}{ln}</div>
    </article>
'''

blocks = [
 block('diagnostics', 1, 'Diagnostics and repair', [
   'Vehicles are getting smarter and more dependent on technology, and our team keeps up. We carry the latest scanning technology and diagnostic equipment for everything from passenger cars to trucks and heavy machinery, so we can get to the bottom of even the most complex auto electrical issue.',
   'Our auto electricians are fully qualified and licensed, and kept up to date with the latest technology. Car, truck, caravan, ute, plant or farm equipment, or a boat: we diagnose and repair it.'],
   ['Charging systems', 'Starters', 'Batteries', 'Ignition', 'Power windows', 'ABS and SRS systems']),
 block('emergency', 2, 'Emergency breakdown service', [
   'We operate a fleet of mobile service vehicles providing full auto electrical and air conditioning services throughout the Perth metropolitan area and to some country areas, 24 hours a day, 7 days a week.',
   f'Whether you are at home or by the side of the highway, call <a href="{TEL}">{PHONE}</a> and we\'ll get your vehicle back up and running.']),
 block('air-conditioning', 3, 'Auto air conditioning', [
   'Installation, servicing and repair of air conditioning on cars, trucks, caravans, utes, heavy machinery, plant and farm equipment, and boats. Our staff are trained and certified by the Australian Refrigeration Council, and we fabricate hoses and parts to suit your system.'],
   ['Full system check', 'Re-gas', 'Servicing', 'Repairs', 'Spare parts and custom hoses'],
   ('air-conditioning.html', 'More about our auto air conditioning service')),
 block('plant', 4, 'Plant equipment', [
   'Your equipment is integral to the efficient running of your business, so we give your plant the same high-quality service. We work on all sorts of equipment, including diggers and loaders, and we specialise in pavers and asphalt equipment.',
   'We use the latest diagnostic technology available, so you can count on our efficiency and reliability.'],
   ['Diggers', 'Loaders', 'Pavers', 'Asphalt equipment']),
 block('heavy-machinery', 5, 'Heavy machinery', [
   'We specialise in the repair and maintenance of heavy machinery, and we\'re frequently called on throughout the metro area for our prompt on-site service. Our team has worked on all sorts of machines, from average-sized loaders to some of the largest mining equipment.',
   'We offer high-quality repairs and installations to suit the conditions your machine will be working in.']),
 block('batteries', 6, 'Batteries', [
   'We stock quality Bosch batteries for all sorts of applications. If we don\'t have the battery you need, our ordering process means we can usually have it within 24 hours.',
   f'If you know what you need, order your battery over the phone on <a href="{TEL}">{PHONE}</a> and we\'ll come out and fit it for you.'],
   ['Car', 'Truck', 'Tractor', 'Boat', 'Motorbike', 'Golf cart', 'Generators and stationary equipment', '4WD auxiliary systems', 'Caravan auxiliary systems']),
 block('truck-boat-caravan', 7, 'Truck, boat and caravan', [
   '<strong>Trucks:</strong> we\'re frequently called on to repair and maintain trucks, trailers, rubbish trucks and heavy haulage equipment.',
   '<strong>Boats and PWC:</strong> we have the knowledge to service and maintain your boat or personal watercraft. Navigation lights need checking regularly, and we can take care of that for you. We can also come to you to save you time.',
   '<strong>Caravans and motorhomes:</strong> we fit out, service and maintain caravans and motorhomes for your next big holiday. From brake control units, batteries and power sockets to solar panels and entertainment systems, we stock the best brands and can source specific components at competitive prices.']),
 block('lighting', 8, 'Vehicle lighting', [
   'From standard lighting system services through to complete fit-outs of mine-spec and recreational vehicles, including auxiliary power and solar systems. We also have the equipment and trained people for fault finding and computer diagnostics on more complex lighting issues.'],
   ['Hella', 'Bosch', 'Narva', 'OEX', 'Philips']),
 block('starters-alternators', 9, 'Starter motors and alternators', [
   'We source and supply almost any starter motor or alternator, genuine or aftermarket. Our experienced tradesmen specialise in rebuilding them, and will talk you through whether to repair or replace your unit.',
   'We can also fabricate components and customise starter motors and alternators for any vehicle, from passenger cars to trucks, machinery and generators.']),
]
jump = ''.join(f'<li><a href="#{k}">{t}</a></li>' for k, t, d in SERVICES)
page('services.html', 'Services | Walsh Auto Electrics, Perth',
     'Auto electrical diagnostics and repair, 24/7 breakdowns, auto air con, batteries, lighting, starters and alternators, plus trucks, boats, caravans, plant and heavy machinery.',
     f'''<section class="page-head on-dark">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Services</p>
    <h1>Auto electrical services</h1>
    <p>Everything electrical on cars, 4WDs, trucks, boats, caravans, plant and heavy machinery. In our Bellevue workshop or on site.</p>
  </div>
</section>
<section class="section paper" style="padding:var(--s4) 0">
  <div class="wrap"><ul class="svc-nav" aria-label="Jump to a service">{jump}</ul></div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">
{''.join(blocks)}  </div>
</section>
<section class="band" aria-labelledby="sv-h">
  <div class="wrap band-in">
    <div><h2 id="sv-h">Not sure what's wrong?</h2><p>Tell us what it's doing. We'll find the fault and talk you through the fix.</p></div>
    <a class="btn btn-dark" href="{TEL}">{I_PHONE}{PHONE}</a>
  </div>
</section>''')

# ---------- air con ----------
page('air-conditioning.html', 'Auto Air Conditioning Perth | Walsh Auto Electrics',
     'ARC-licensed auto air conditioning in Perth: system checks, re-gas, servicing, repairs and custom-made hoses for cars, trucks, plant, farm machinery and boats.',
     f'''<section class="page-head on-dark">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / <a href="services.html">Services</a> / Auto air con</p>
    <h1>Auto air conditioning</h1>
    <p>Keep your head and your vehicle cool. Installation, servicing and repairs on all types of vehicles and machinery.</p>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div>
      <span class="tag"><span>Specialists</span></span>
      <h2>Made to fit your system</h2>
      <p>A working, properly maintained air conditioner matters in any vehicle, especially in a Perth summer. We offer a full range of products and services to suit most makes and models: cars, trucks, caravans, utes, heavy machinery, plant and farm equipment, and boats.</p>
      <p>We specialise in fabricating parts and hoses, so each part is made to suit your vehicle's system. That gives you a tailored service that is still cost-effective.</p>
      <p>All our staff are trained and certified by the Australian Refrigeration Council in line with industry regulations, so your air conditioning is repaired to a high standard and the environment is in good hands.</p>
    </div>
    <figure class="photo">
      <img src="images/walsh-vans-outside-workshop.jpg" alt="Walsh vans signwritten with air conditioning, earthmoving and farm equipment outside the Bellevue workshop" width="960" height="451" loading="lazy">
    </figure>
  </div>
</section>
<section class="section dark on-dark">
  <div class="wrap">
    <div class="intro">
      <span class="tag"><span>What we do</span></span>
      <h2>Check, re-gas, service, repair</h2>
    </div>
    <ul class="steps">
      <li><h3>Full system check</h3><p>Diagnostics across the whole system to find leaks and other problems: belts, hoses, compressor, valves, pulleys, thermostat, wiring and refrigerant levels.</p></li>
      <li><h3>Re-gas</h3><p>We recharge the refrigerant, replace the lubricating oil and check the other system components.</p></li>
      <li><h3>Servicing</h3><p>We check every part of the system is working and maintained properly, and tune up parts to extend their service life.</p></li>
      <li><h3>Repairs</h3><p>In our fully equipped, modern workshop we bring your system back to top performance.</p></li>
      <li><h3>Spare parts and replacements</h3><p>A range of spare parts for car air conditioning, plus parts we fabricate for a custom, effective and affordable fix.</p></li>
      <li><h3>All vehicles and machinery</h3><p>Passenger cars to trucks, plant and farming equipment. If it has air conditioning, we can look after it.</p></li>
    </ul>
  </div>
</section>
<section class="section paper">
  <div class="wrap split">
    <div class="tip">
      <h3>Tip: change your cabin air filter</h3>
      <p>The cabin air filter sits on your ventilation system's outside air intake and filters pollutants out of the air in the cabin. Over time it clogs with dust, bugs, leaves and mould spores, which hurts your air conditioner's performance and the air you breathe.</p>
      <p style="margin:0">We recommend changing it every 15,000 km or every 6 months.</p>
    </div>
    <div>
      <h2>When to book a service</h2>
      <p>We suggest an air conditioning service at least once every 36 months. If it's not cooling as well as it used to, or something doesn't feel right when the cold air blows, let our specialists take a look.</p>
      <a class="btn btn-call" href="{TEL}">{I_PHONE}Call {PHONE}</a>
    </div>
  </div>
</section>''')

# ---------- about ----------
page('about.html', 'About Us | Walsh Auto Electrics, Bellevue WA',
     'Walsh Auto Electrics was established in 2007 by Des and Amy Walsh: a Bellevue workshop and a fleet of mobile units serving Perth, with ARC licensing and 24/7 breakdowns.',
     f'''<section class="page-head on-dark">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / About</p>
    <h1>About Walsh Auto Electrics</h1>
    <p>Established in 2007 by Des and Amy Walsh. Still under the same ownership today.</p>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div>
      <span class="tag"><span>Our story</span></span>
      <h2>Reliability, honesty and skill</h2>
      <p>Walsh Auto Electrics was established in 2007 by Des and Amy Walsh. Des had been working in and around Perth for many years before that, and since forming the business he has built on his existing reputation for reliability, honesty and skill.</p>
      <p>Today we have a team of dedicated, experienced auto electrical and air conditioning specialists working from a fully equipped, modern workshop in Bellevue, Western Australia.</p>
      <p>Our technicians are experienced in all makes and models of passenger vehicles, 4WDs and commercials. We are frequently called on to maintain and service heavy haulage equipment and specialist plant for regular clients in transport, manufacturing, agriculture and mining.</p>
    </div>
    <figure class="photo">
      <img src="images/walsh-fleet-workshop-bellevue.jpg" alt="The Walsh Auto Electrics fleet lined up outside the workshop" width="1800" height="641" loading="lazy" style="aspect-ratio:16/9">
    </figure>
  </div>
</section>
<section class="section dark on-dark">
  <div class="wrap">
    <div class="intro">
      <span class="tag"><span>How we work</span></span>
      <h2>A fleet of mobile service units</h2>
      <p>We provide full auto electrical and air conditioning services throughout the Perth metropolitan area and to some country areas, plus an after-hours emergency service 24 hours a day, 7 days a week.</p>
    </div>
    <div class="facts" style="margin-top:0">
      <div><b>Since 2007</b><span>Founded by Des and Amy Walsh</span></div>
      <div><b>Bellevue</b><span>Fully equipped, modern workshop</span></div>
      <div><b>ARC licensed</b><span>Dedicated to preserving the environment</span></div>
      <div><b>WA licensed</b><span>Licensed motor vehicle repairer</span></div>
    </div>
  </div>
</section>
<section class="section paper">
  <div class="wrap">
    <div class="intro">
      <span class="tag"><span>The owners</span></span>
      <h2>Meet Des and Amy</h2>
      <p>We have put a lot of effort into assembling a highly competent team of tradesmen and administrative staff.</p>
    </div>
    <div class="team">
      <div class="person"><img src="images/des-walsh.jpg" alt="Des Walsh in work uniform in front of a Walsh van" width="250" height="250" loading="lazy"><div><h3>Des Walsh</h3><p>Owner, founder and senior tradesman</p></div></div>
      <div class="person"><img src="images/amy-walsh.jpg" alt="Amy Walsh in front of a Walsh van" width="250" height="187" loading="lazy"><div><h3>Amy Walsh</h3><p>Owner and founder</p></div></div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap split flip">
    <figure class="photo">
      <img src="images/flood-motorsport-rally-car.jpg" alt="Flood Motorsport rally car sponsored by Walsh Auto Electrics" width="960" height="450" loading="lazy">
    </figure>
    <div>
      <span class="tag"><span>Community</span></span>
      <h2>Part of the community</h2>
      <p>We're always looking for ways to get involved in our community. We sponsor the Swan Valley Soccer Club and Flood Motor Sport.</p>
      <a class="btn btn-dark" href="contact.html">Get in touch{I_ARROW}</a>
    </div>
  </div>
</section>''')

# ---------- contact ----------
page('contact.html', 'Contact | Walsh Auto Electrics, Bellevue WA',
     f'Call Walsh Auto Electrics on {PHONE} or email {EMAIL}. Workshop at 58a Helen St, Bellevue WA; mobile service across Perth, 24/7 for breakdowns.',
     f'''<section class="page-head on-dark">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Contact</p>
    <h1>Contact us</h1>
    <p>We're based at our factory unit in Bellevue but fully mobile. Call for the quickest answer, or send a message below.</p>
  </div>
</section>
<section class="section">
  <div class="wrap contact-grid">
    <div class="cards">
      <div class="card">
        <h2>Phone</h2>
        <a class="big-link" href="{TEL}">{PHONE}</a>
        <p>24/7 for emergency breakdowns.</p>
      </div>
      <div class="card">
        <h2>Email</h2>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
      <div class="card">
        <h2>Workshop</h2>
        <p>58a Helen St, Bellevue WA 6056</p>
        <p><a href="{MAPS}" rel="noopener">Get directions</a></p>
        <p style="margin-top:.6rem">Postal: PO Box 1397, Midland BC WA 6936</p>
      </div>
      <div class="card">
        <h2>Workshop hours</h2>
        <table class="hours">
          <tr><th scope="row">Monday to Friday</th><td>8:00am to 4:00pm</td></tr>
          <tr><th scope="row">Sunday</th><td>Closed</td></tr>
          <tr><th scope="row">Emergency breakdowns</th><td>24/7</td></tr>
        </table>
      </div>
    </div>
    <div>
      <h2>Send us a message</h2>
      <p>We'll get back to you as soon as we can.</p>
      <form class="quote" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="row2">
          <div class="field"><label for="f-name">Name <span class="req" aria-hidden="true">*</span></label><input id="f-name" name="name" autocomplete="name" required></div>
          <div class="field"><label for="f-company">Company</label><input id="f-company" name="company" autocomplete="organization"></div>
        </div>
        <div class="row2">
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="field"><label for="f-email">Email <span class="req" aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        </div>
        <div class="field"><label for="f-vehicle">Vehicle or machine</label><input id="f-vehicle" name="vehicle" placeholder="e.g. 2015 HiLux, caravan, loader"></div>
        <div class="field"><label for="f-service">What do you need?</label>
          <select id="f-service" name="service">
            <option>Not sure yet</option>
''' + ''.join(f'            <option>{t}</option>\n' for k, t, d in SERVICES) + f'''          </select></div>
        <div class="field"><label for="f-msg">Question or comment <span class="req" aria-hidden="true">*</span></label><textarea id="f-msg" name="message" required></textarea></div>
        <button class="btn btn-call" type="submit">Send message{I_ARROW}</button>
      </form>
    </div>
  </div>
</section>''')

page('thanks.html', 'Message sent | Walsh Auto Electrics',
     'Thanks for contacting Walsh Auto Electrics. We will get back to you as soon as we can.',
     f'''<section class="page-head on-dark">
  <div class="wrap">
    <h1>Thanks, message sent</h1>
    <p>We'll get back to you as soon as we can. If it's urgent, call us on <a href="{TEL}" style="color:var(--hivis)">{PHONE}</a>.</p>
  </div>
</section>
<section class="section notfound"><div class="wrap"><a class="btn btn-dark" href="index.html">Back to home{I_ARROW}</a></div></section>''')

page('404.html', 'Page not found | Walsh Auto Electrics',
     'Sorry, that page could not be found on the Walsh Auto Electrics website.',
     f'''<section class="page-head on-dark">
  <div class="wrap">
    <h1>Page not found</h1>
    <p>Sorry, we couldn't find that page. It may have moved when our website was updated.</p>
  </div>
</section>
<section class="section notfound"><div class="wrap">
  <div class="hero-actions"><a class="btn btn-dark" href="index.html">Home{I_ARROW}</a><a class="btn btn-call" href="{TEL}">{I_PHONE}Call {PHONE}</a></div>
</div></section>''')

(OUT / 'script.js').write_text('''(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');if(!b||!n)return;b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);});})();
''')
(OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n')
urls = ['', 'services.html', 'air-conditioning.html', 'about.html', 'contact.html']
(OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{DOM}/{u}</loc><lastmod>2027-01-01</lastmod></url>\n' for u in urls) + '</urlset>\n')
print('ok')

import json, os, sys
SITE = sys.argv[1]
DOMAIN = "https://www.jamieroachjoinery.com.au/"
PHONE = "0408 120 878"; TEL = "tel:0408120878"
EMAIL = "info@jamieroachjoinery.com.au"
ADDR = "28 Hull St, Glenorchy TAS 7010"
MAPS = "https://www.google.com/maps/search/?api=1&query=Jamie+Roach+Joinery+28+Hull+St+Glenorchy+TAS+7010"
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@500&family=Source+Sans+3:wght@400;600&display=swap">'

MARK = ('<svg class="mark" viewBox="0 0 72 32" aria-hidden="true">'
        '<path class="c" d="M3 19.5h12V3h10v26H3z"/>'
        '<path class="k" d="M29 3h26.5v26H29z"/>'
        '<path class="cut" d="M14.5 2 52 31"/>'
        '<path class="cut" d="M40 2.5c-1 6-5 10-11.5 10.5"/>'
        '<path class="c" d="M65 3h4.6v15A11 11 0 0 1 58.6 29H58v-4.6h.6A6.4 6.4 0 0 0 65 18z"/>'
        '</svg>')

def I(name):
    p = {
      "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
      "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
      "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
      "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
      "quote": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13.5 6.5 4 4"/>',
      "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
      "award": '<circle cx="12" cy="9" r="6"/><path d="m8.5 13.5-1.5 7.5 5-3 5 3-1.5-7.5"/>',
      "ruler": '<path d="M3 17 17 3l4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/>',
      "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
      "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    }[name]
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'

NAV = [("index.html", "Home"), ("services.html", "Services"), ("gallery.html", "Gallery"), ("about.html", "About"), ("contact.html", "Contact")]

def page(fn, title, desc, body, current=None, og_img="images/kitchen-stainless-island-timber.jpg", jsonld=None, path=None):
    url = DOMAIN + ("" if fn == "index.html" else (path if path is not None else fn))
    nav = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></li>' for h, t in NAV)
    ld = f'<script type="application/ld+json">{json.dumps(jsonld)}</script>\n' if jsonld else ""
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
<meta property="og:image" content="{DOMAIN}{og_img}">
<meta property="og:locale" content="en_AU">
<meta name="theme-color" content="#231F20">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="Jamie Roach Joinery, home">{MARK}<span class="brand-txt">Jamie Roach Joinery<small>Pty Ltd</small></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{I("menu")}<span>Menu</span></button>
    <nav id="nav" class="nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="btn btn-copper head-cta" href="contact.html#quote">Free quote</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <p class="foot-brand">{MARK}<span>Jamie Roach Joinery</span></p>
        <p>Custom kitchens, vanities, wardrobes, stairs and custom-built furniture. Designed and built in Glenorchy, Tasmania, since 2000.</p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="{TEL}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{MAPS}">{ADDR}</a></li>
          <li>Mon&ndash;Fri, 8am&ndash;5pm</li>
        </ul>
      </div>
      <div>
        <h2>Pages</h2>
        <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}<li><a href="privacy.html">Privacy policy</a></li></ul>
      </div>
    </div>
    <div class="foot-base"><span>&copy; 2026 Jamie Roach Joinery Pty Ltd. All rights reserved.</span><span>HIA-CSR Tasmanian Housing Award Winner 2009</span></div>
  </div>
</footer>
<nav class="callbar" aria-label="Quick contact"><a href="{TEL}">{I("phone")}Call {PHONE}</a><a href="contact.html#quote">{I("quote")}Free quote</a></nav>
<script src="script.js" defer></script>
</body>
</html>
'''
    open(os.path.join(SITE, fn), "w").write(html)

def band():
    return f'''<section class="band">
  <div class="wrap band-in">
    <div>
      <h2>Thinking about a new kitchen?</h2>
      <p>Quotes are free, so there&rsquo;s no reason not to ask. Tell us about your space and we&rsquo;ll talk you through it.</p>
    </div>
    <div class="btns">
      <a class="btn btn-white" href="contact.html#quote">{I("quote")}Ask for a free quote</a>
      <a class="btn btn-light" href="{TEL}">{I("phone")}{PHONE}</a>
    </div>
  </div>
</section>'''

LD = {
  "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
  "name": "Jamie Roach Joinery", "legalName": "Jamie Roach Joinery Pty Ltd",
  "url": DOMAIN, "image": DOMAIN + "images/kitchen-stainless-island-timber.jpg", "logo": DOMAIN + "apple-touch-icon.png",
  "description": "Custom kitchen design and joinery in Glenorchy, Tasmania: full kitchen fit-outs, vanities, wardrobes, stairs, custom-built furniture, stone bench tops and bathrooms.",
  "telephone": "+61 408 120 878", "email": EMAIL, "foundingDate": "2000",
  "address": {"@type": "PostalAddress", "streetAddress": "28 Hull St", "addressLocality": "Glenorchy", "addressRegion": "TAS", "postalCode": "7010", "addressCountry": "AU"},
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "17:00"}],
  "award": "HIA-CSR Tasmanian Housing Award Winner 2009",
}

SERVICES = ["Full kitchen fit-outs", "Vanities", "Custom-built furniture", "Stairs", "Wardrobes", "Stone bench tops", "Bathrooms"]

# ---------- index ----------
svc_li = "".join(f'<li><span>0{i+1}</span>{s}</li>' for i, s in enumerate(SERVICES))
page("index.html", "Jamie Roach Joinery | Custom Kitchens, Glenorchy &amp; Hobart",
 "Designers of unique custom-made kitchens in Glenorchy, Tasmania, since 2000. Kitchens, vanities, wardrobes, stairs and furniture. Free quotes: 0408 120 878.",
 f'''<section class="hero">
  <div class="wrap hero-in">
    <div>
      <p class="dim">Glenorchy, Tasmania &middot; since 2000</p>
      <h1>Designers of unique, <span>custom-made kitchens.</span></h1>
      <p class="lede">From traditional to ultra-modern, we design kitchens to suit the space in your home, then organise the complete renovation, whatever the size of the project.</p>
      <div class="hero-actions">
        <a class="btn btn-copper" href="contact.html#quote">{I("quote")}Get a free quote</a>
        <a class="btn btn-line" href="{TEL}">{I("phone")}{PHONE}</a>
      </div>
      <ul class="hero-facts">
        <li>{I("award")}HIA-CSR award winner 2009</li>
        <li>{I("ruler")}3D plans before we build</li>
      </ul>
    </div>
    <div class="crop"><img src="images/kitchen-stainless-island-timber.jpg" alt="Kitchen by Jamie Roach Joinery with a long stainless-steel island, dark timber cabinetry and a pendant-lit dining area"></div>
  </div>
</section>

<section class="sec">
  <div class="wrap split">
    <div class="media"><div class="crop"><img src="images/kitchen-white-island-grey-gloss.jpg" alt="White island bench with stools in front of a wall of grey gloss cabinets and a wide rangehood"></div></div>
    <div class="body">
      <p class="dim">Our work</p>
      <h2>Not daunted by new products or adventurous designs</h2>
      <p>The team at Jamie Roach Joinery is known in the industry for high-quality work. We aim to give every home that individual touch, and we use the best products available to make sure the finish is top quality.</p>
      <p>We work for homeowners, builders, designers and architects, and we take the same care with every job, no matter the size of the contract.</p>
      <a class="btn btn-line" href="gallery.html">See the gallery {I("arrow")}</a>
    </div>
  </div>
</section>

<section class="sec sec-paper">
  <div class="wrap">
    <div class="sec-head center"><div class="narrow"><p class="dim">How a kitchen comes together</p><h2>Drawn first, then built</h2><p>You see your new kitchen before a single cabinet is made.</p></div></div>
    <ol class="process" role="list" style="list-style:none;padding:0;margin:0">
      <li class="step"><figure><img src="images/line-drawing-kitchen.png" alt="Line drawing of a kitchen layout with an island bench and three stools"></figure><div class="txt"><h3>Free quote and line drawings</h3><p>Tell us about your space. Quotes are free, and we start with line drawings of the layout.</p></div></li>
      <li class="step"><figure><img src="images/3d-plan-01.jpg" alt="3D plan of a white kitchen with a red splashback and an island with three red stools"></figure><div class="txt"><h3>3D plans to visualise it</h3><p>We draw your design in 3D so you can see the finished room and fine-tune it before it&rsquo;s made.</p></div></li>
      <li class="step"><figure><img src="images/kitchen-floating-cabinets-timber.jpg" alt="Finished kitchen with white floating drawers, timber-look tall cabinets and white bench tops"></figure><div class="txt"><h3>Built and fitted, start to finish</h3><p>We organise the complete renovation, supply all the trades you need and guarantee our workmanship.</p></div></li>
    </ol>
  </div>
</section>

<section class="sec dark">
  <div class="wrap svc-cols">
    <div>
      <p class="dim">What we make</p>
      <h2>Kitchens first, and plenty more</h2>
      <p>Kitchen design is our main focus, but we bring the same care to everything we design and produce, and we still take on maintenance and insurance work.</p>
      <a class="btn btn-light" href="services.html">All services {I("arrow")}</a>
    </div>
    <ul class="svc-list">{svc_li}</ul>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="dim">Recent kitchens</p><h2>A few of our finished kitchens</h2></div>
    <div class="mosaic">
      <div class="wide"><img src="images/kitchen-island-dining-grey-gloss.jpg" alt="Open-plan kitchen with a white island, stainless rangehood and grey gloss wall cabinets beside a dining table"></div>
      <div><img src="images/kitchen-traditional-cream.jpg" alt="Traditional cream kitchen with a tiled arch over the cooktop, black bench tops and glass-front cabinets"></div>
      <div><img src="images/kitchen-island-timber-benchtop.jpg" alt="Kitchen island with a grey base and a timber breakfast bar under a stainless rangehood"></div>
      <div><img src="images/kitchen-glass-splashback.jpg" alt="Grey and white kitchen with a pale green glass splashback and stainless oven"></div>
      <div><img src="images/kitchen-grey-pantry-sink.jpg" alt="White bench with an undermount sink in front of tall grey cabinets and a double-door fridge"></div>
    </div>
    <p style="margin-top:var(--s3)"><a href="gallery.html">See all kitchens and 3D plans</a></p>
  </div>
</section>

<section class="sec sec-paper">
  <div class="wrap split flip">
    <div class="media"><div class="crop"><img src="images/kitchen-light-timber-overheads.jpg" alt="Kitchen with light timber tall cabinets, glass-front overheads and a white bench top"></div></div>
    <div class="body">
      <p class="dim">About us</p>
      <h2>A Glenorchy joinery business since 2000</h2>
      <p>Jamie Roach Joinery started out doing maintenance for a national company, with the idea of making a few kitchens on the side. Demand for high-end kitchens grew quickly, and kitchen design soon became the main focus of the business.</p>
      <div class="award">
        <svg class="medal" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="9" r="6"/><circle cx="12" cy="9" r="3.2"/><path d="m8.5 13.5-1.5 7.5 5-3 5 3-1.5-7.5"/></svg>
        <p><strong>HIA-CSR Tasmanian Housing Award Winner 2009</strong></p>
      </div>
      <p style="margin-top:var(--s3)"><a class="btn btn-line" href="about.html">Our story {I("arrow")}</a></p>
    </div>
  </div>
</section>
{band()}''', current="index.html", jsonld=LD)

# ---------- services ----------
page("services.html", "Kitchens, Vanities, Wardrobes &amp; Stairs | Jamie Roach Joinery",
 "Full kitchen fit-outs, vanities, wardrobes, stairs, stone bench tops, bathrooms and custom-built furniture, with line drawings and 3D plans. Free quotes in Glenorchy, TAS.",
 f'''<section class="page-head">
  <div class="wrap">
    <p class="dim">Services</p>
    <h1>What we design and produce</h1>
    <p>From a single vanity to a complete kitchen renovation, we draw it, make it and fit it, and organise every trade along the way.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap split">
    <div class="media"><div class="crop"><img src="images/kitchen-white-bench-grey-pantry.jpg" alt="Kitchen with a white bench top and double sink in front of tall grey cabinets and a stainless fridge"></div></div>
    <div class="body">
      <p class="dim">Kitchens</p>
      <h2>Full kitchen fit-outs</h2>
      <p>Kitchen design is what we&rsquo;re known for. We design kitchens to suit the space in your home, in any style from traditional to the ultra-modern, and we can organise the complete renovation, no matter the size of the project.</p>
      <ul class="ticks">
        <li>Kitchen design and full fit-outs</li>
        <li>Stone bench tops</li>
        <li>Line drawings and 3D plans so you can see it first</li>
        <li>All necessary trades supplied</li>
      </ul>
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap svc-cols">
    <div>
      <p class="dim">Around the home</p>
      <h2>Beyond the kitchen</h2>
      <p>The same design and joinery skills go into the rest of the house: bathrooms and vanities, wardrobes, stairs and furniture built to fit.</p>
    </div>
    <ul class="svc-list">
      <li><span>01</span>Vanities</li>
      <li><span>02</span>Bathrooms</li>
      <li><span>03</span>Wardrobes</li>
      <li><span>04</span>Stairs</li>
      <li><span>05</span>Custom-built furniture</li>
      <li><span>06</span>And more: just ask</li>
    </ul>
  </div>
</section>

<section class="sec sec-paper">
  <div class="wrap split flip">
    <div class="media"><div class="crop"><img src="images/3d-plan-07.jpg" alt="3D plan of a white U-shaped kitchen with a timber-look floating shelf and a stainless rangehood"></div></div>
    <div class="body">
      <p class="dim">Plans</p>
      <h2>Line drawings and 3D plans</h2>
      <p>We can do line drawings and 3D plans to help you visualise your new design, so you can see how the room will look and make changes before anything is built.</p>
      <a class="btn btn-line" href="gallery.html#plans">See some of our 3D plans {I("arrow")}</a>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap split">
    <div class="body">
      <p class="dim">Also</p>
      <h2>Maintenance and insurance work</h2>
      <p>The business began in maintenance, and we still do maintenance and insurance work alongside our kitchens.</p>
      <h2 style="margin-top:var(--s5)">For builders, designers and architects</h2>
      <p>We work for builders, designers, architects and the renovation market, and we take pride in quality work whatever the size of the contract.</p>
    </div>
    <div class="body">
      <p class="dim">Our promise</p>
      <h2>Free quotes, guaranteed workmanship</h2>
      <ul class="ticks">
        <li>We supply all the trades your job needs</li>
        <li>We guarantee our workmanship</li>
        <li>Quotes are free, so there&rsquo;s no reason not to ask</li>
      </ul>
      <a class="btn btn-copper" href="contact.html#quote">{I("quote")}Ask for a free quote</a>
    </div>
  </div>
</section>
{band()}''', current="services.html")

# ---------- gallery ----------
photos = [
 ("kitchen-stainless-island-timber.jpg", "Stainless-steel island with dark timber cabinetry"),
 ("kitchen-white-island-grey-gloss.jpg", "White island and grey gloss wall cabinets"),
 ("kitchen-island-dining-grey-gloss.jpg", "Open-plan kitchen with a white island"),
 ("kitchen-floating-cabinets-timber.jpg", "Floating drawers and timber-look tall cabinets"),
 ("kitchen-floating-cabinets-timber-wide.jpg", "The same kitchen, wider view"),
 ("kitchen-island-timber-benchtop.jpg", "Island with a timber breakfast bar"),
 ("kitchen-grey-pantry-sink.jpg", "White bench and tall grey cabinets"),
 ("kitchen-white-bench-grey-pantry.jpg", "White bench top with double sink"),
 ("kitchen-glass-splashback.jpg", "Grey and white with a glass splashback"),
 ("kitchen-white-island-stools.jpg", "White island with stools"),
 ("kitchen-traditional-cream.jpg", "Traditional cream kitchen with a tiled arch"),
 ("kitchen-traditional-chandelier.jpg", "Traditional kitchen with a breakfast bar"),
 ("kitchen-light-timber-overheads.jpg", "Light timber and glass-front overheads"),
 ("grey-gloss-pantry-wall.jpg", "Wall of grey gloss cabinets"),
]
plans = [("line-drawing-kitchen.png", "Line drawing of a kitchen with an island")] + [
 (f"3d-plan-{n:02d}.jpg", c) for n, c in enumerate([
 "White kitchen with red splashback and island", "Corner kitchen with stone-look island", "Shaker-style L-shaped kitchen",
 "Galley view with tall fridge cabinet", "U-shaped kitchen with stainless rangehood", "Timber-look island and floating shelf",
 "U-shaped kitchen, window view", "White kitchen with timber-look shelf", "Long wall kitchen with full-height windows",
 "Tall cabinets and black splashback", "Floor plan view from above", "Kitchen with black tiled splashback",
 "Shaker-style kitchen with corner window", "U-shaped shaker kitchen"], start=1)]
def gal(items, kind):
    return "".join(f'<li><figure><a href="images/{f}"><img src="images/{f}" alt="{("3D plan: " if kind=="plan" and f.startswith("3d") else "")}{c}"></a><figcaption>{c}</figcaption></figure></li>' for f, c in items)
page("gallery.html", "Kitchen Gallery &amp; 3D Plans | Jamie Roach Joinery, Glenorchy",
 "Photos of custom kitchens by Jamie Roach Joinery in Tasmania, plus examples of the line drawings and 3D plans we draw before we build.",
 f'''<section class="page-head">
  <div class="wrap">
    <p class="dim">Gallery</p>
    <h1>Our kitchens, finished and on paper</h1>
    <p>Photos of finished kitchens, followed by some of the 3D plans and drawings we make so clients can see their new kitchen first. Tap any picture to see it larger.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="dim">Photos</p><h2>Finished kitchens</h2></div>
    <ul class="gal" role="list">{gal(photos, "photo")}</ul>
  </div>
</section>
<section class="sec sec-paper" id="plans">
  <div class="wrap">
    <div class="sec-head"><p class="dim">Plans</p><h2>3D plans and drawings</h2><p>These are design drawings, not photos: this is how we help clients picture a new kitchen before it&rsquo;s built.</p></div>
    <ul class="gal plans" role="list">{gal(plans, "plan")}</ul>
  </div>
</section>
{band()}''', current="gallery.html")

# ---------- about ----------
page("about.html", "About Us | Jamie Roach Joinery, Glenorchy, Tasmania",
 "Jamie Roach Joinery Pty Ltd was established in 2000 in Glenorchy, Tasmania. Kitchen design is our main focus. HIA-CSR Tasmanian Housing Award Winner 2009.",
 f'''<section class="page-head">
  <div class="wrap">
    <p class="dim">About</p>
    <h1>Quality work, no matter the size of the job</h1>
    <p>Jamie Roach Joinery Pty Ltd was established in 2000 and is based in Glenorchy, Tasmania.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap split">
    <div class="body">
      <p class="dim">Our story</p>
      <h2>From maintenance to high-end kitchens</h2>
      <p>The company started out doing maintenance for a national company, with the idea of producing a few individual kitchens on the side. Demand for high-end kitchens grew quickly, and soon overtook the maintenance side of the business.</p>
      <p>We still do maintenance and insurance work, but our main focus is kitchen design.</p>
      <p>We pride ourselves on quality work no matter the size of the contract, and we work for builders, designers, architects and the renovation market.</p>
    </div>
    <div class="media"><div class="crop"><img src="images/kitchen-traditional-cream.jpg" alt="Traditional cream kitchen with a tiled arch over the cooktop, black bench tops and glass-front cabinets"></div></div>
  </div>
</section>
<section class="sec sec-paper">
  <div class="wrap split flip">
    <div class="media"><div class="crop"><img src="images/kitchen-island-timber-benchtop.jpg" alt="Kitchen island with a grey base and a timber breakfast bar under a stainless rangehood"></div></div>
    <div class="body">
      <p class="dim">Awards</p>
      <h2>Recognised by the industry</h2>
      <div class="award">
        <svg class="medal" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="9" r="6"/><circle cx="12" cy="9" r="3.2"/><path d="m8.5 13.5-1.5 7.5 5-3 5 3-1.5-7.5"/></svg>
        <p><strong>HIA-CSR Tasmanian Housing Award Winner 2009</strong></p>
      </div>
      <p style="margin-top:var(--s3)">The team is known for high-quality work and isn&rsquo;t daunted by new products or adventurous designs.</p>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="dim">Who we work with</p><h2>Homeowners and the trade</h2></div>
    <ul class="ticks" style="columns:2 14rem;column-gap:var(--s5);max-width:48rem">
      <li>Homeowners renovating</li>
      <li>Builders</li>
      <li>Designers</li>
      <li>Architects</li>
      <li>Maintenance and insurance work</li>
    </ul>
  </div>
</section>
{band()}''', current="about.html")

# ---------- contact ----------
page("contact.html", "Contact &amp; Free Quotes | Jamie Roach Joinery, Glenorchy TAS",
 "Call Jamie Roach Joinery on 0408 120 878, email info@jamieroachjoinery.com.au or ask for a free quote online. 28 Hull St, Glenorchy TAS. Mon to Fri, 8am to 5pm.",
 f'''<section class="page-head">
  <div class="wrap">
    <p class="dim">Contact</p>
    <h1>Ask us for a free quote</h1>
    <p>Call, email or send the form below. If you have plans, measurements or photos of your space, mention them and we&rsquo;ll take it from there.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap contact-grid">
    <div>
      <ul class="details">
        <li>{I("phone")}<div><strong>Phone</strong><a href="{TEL}">{PHONE}</a></div></li>
        <li>{I("mail")}<div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{I("pin")}<div><strong>Find us</strong>{ADDR}<br><a href="{MAPS}">Get directions</a></div></li>
      </ul>
      <h2 style="font-size:var(--step-1)">Opening hours</h2>
      <table class="hours"><tbody>
        <tr><th scope="row">Monday to Friday</th><td>8am &ndash; 5pm</td></tr>
      </tbody></table>
    </div>
    <div id="quote">
      <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <h2 style="font-size:var(--step-2)">Free quote or enquiry</h2>
        <div class="row2">
          <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="f-type">What is it for?</label>
          <select id="f-type" name="project"><option>Kitchen</option><option>Vanity or bathroom</option><option>Wardrobes</option><option>Stairs</option><option>Custom-built furniture</option><option>Maintenance or insurance work</option><option>Something else</option></select></div>
        <div class="field"><label for="f-msg">Your enquiry</label><textarea id="f-msg" name="message" required></textarea></div>
        <button class="btn btn-copper" type="submit">Send enquiry</button>
        <p class="note">We use your details only to answer your enquiry. See our <a href="privacy.html">privacy policy</a>.</p>
      </form>
    </div>
  </div>
</section>''', current="contact.html")

# ---------- privacy ----------
page("privacy.html", "Privacy Policy | Jamie Roach Joinery",
 "How Jamie Roach Joinery Pty Ltd collects, uses and protects the personal information you give us through this website.",
 f'''<section class="page-head"><div class="wrap"><p class="dim">Privacy</p><h1>Privacy policy</h1><p>Your privacy is important to Jamie Roach Joinery Pty Ltd.</p></div></section>
<section class="sec"><div class="wrap prose narrow">
<p>This privacy statement explains what personal information Jamie Roach Joinery Pty Ltd collects, and how we use it.</p>
<h2>About this privacy statement</h2>
<p>We created this privacy statement with the help of a Contractology precedent available at www.freenetlaw.com.</p>
<h2>Personal information we collect</h2>
<p>We may collect and use the following kinds of personal information:</p>
<ul><li>information about your use of this website;</li><li>information you provide when placing an order or sending an enquiry (including your name, email and phone number);</li><li>any other information you send to us.</li></ul>
<h2>How we use personal information</h2>
<p>We may use your personal information to:</p>
<ul><li>supply the services you purchase;</li><li>send you statements and invoices;</li><li>answer your enquiries.</li></ul>
<p>Where we disclose your personal information to our agents or sub-contractors for these purposes, they are obliged to use it in line with this privacy statement.</p>
<p>As well as the disclosures reasonably needed for the purposes above, we may disclose your personal information where the law requires it, in connection with any legal proceedings or prospective legal proceedings, and to establish, exercise or defend our legal rights.</p>
<h2>Securing your data</h2>
<p>We take reasonable technical and organisational precautions to prevent the loss, misuse or alteration of your personal information.</p>
<h2>Updating this statement</h2>
<p>We may update this privacy policy by posting a new version on this website. Please check this page occasionally to make sure you&rsquo;re familiar with any changes.</p>
<h2>Other websites</h2>
<p>This website contains links to other websites. We are not responsible for the privacy policies or practices of any third party.</p>
<h2>Contact us</h2>
<p>If you have any questions about this privacy policy or how we handle your personal information, please write to us:</p>
<ul><li>by email to <a href="mailto:{EMAIL}">{EMAIL}</a>; or</li><li>by post to 28 Hull St, Glenorchy TAS 7010, Australia.</li></ul>
</div></section>''')

# ---------- thanks / 404 ----------
page("thanks.html", "Thanks for Your Enquiry | Jamie Roach Joinery",
 "Thanks for contacting Jamie Roach Joinery. We'll get back to you soon.",
 f'''<section class="simple"><div class="wrap narrow"><p class="dim">Message sent</p><h1>Thanks, we&rsquo;ve got your enquiry</h1><p class="lede">We&rsquo;ll be in touch soon. If it&rsquo;s urgent, call us on <a href="{TEL}">{PHONE}</a> (Monday to Friday, 8am to 5pm).</p><p><a class="btn btn-line" href="gallery.html">Browse the gallery {I("arrow")}</a></p></div></section>''')
page("404.html", "Page Not Found | Jamie Roach Joinery",
 "Sorry, that page couldn't be found. Head back to the Jamie Roach Joinery home page.",
 f'''<section class="simple"><div class="wrap narrow"><p class="dim">Error 404</p><h1>Sorry, we can&rsquo;t find that page</h1><p class="lede">It may have moved when we updated our website.</p><p><a class="btn btn-copper" href="index.html">Back to the home page</a> &nbsp; <a class="btn btn-line" href="contact.html">Contact us</a></p></div></section>''')
print("ok")

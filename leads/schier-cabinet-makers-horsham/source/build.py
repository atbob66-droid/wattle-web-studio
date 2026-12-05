#!/usr/bin/env python3
"""Generates site/*.html for Schier Cabinet Makers (shared header/footer)."""
from pathlib import Path
SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.schier.com.au/"
TEL = "tel:+61353811788"
PHONE = "03 5381 1788"
EMAIL = "reception@schier.com.au"
FB = "https://www.facebook.com/schiercabinetmakers/"
MAPS = "https://www.google.com/maps/search/?api=1&query=Schier+Cabinet+Makers+47+Hamilton+Road+Horsham+VIC+3400"

PH = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
ARR = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PIN = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
CLK = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
TOOL = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="1"/><path d="M12 4v16M9 11v2M15 11v2"/></svg>'
MAIL = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3 7 9 6 9-6"/></svg>'

MARK = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="2" y="2" width="26" height="26" rx="2" fill="#d6debd"/>'
        '<rect x="18" y="18" width="28" height="28" rx="2" fill="#893011"/>'
        '<rect x="10" y="10" width="22" height="22" rx="2" fill="none" stroke="#8a925c" stroke-width="2"/></svg>')

def brand(tag="a"):
    href = ' href="index.html" aria-label="Schier Cabinet Makers, home"' if tag == "a" else ""
    return (f'<{tag} class="brand"{href}>{MARK}<span class="brand-text"><span class="brand-main">SCHIER</span>'
            f'<span class="brand-sub">Cabinet Makers</span></span></{tag}>')

NAV = [("index.html", "Home"), ("showroom.html", "Showroom"), ("renovating.html", "Renovating"),
       ("about.html", "About us"), ("contact.html", "Contact")]

def head(page, title, desc, og_img="kitchen-island-timber-overheads.jpg", extra=""):
    url = DOMAIN + ("" if page == "index.html" else page)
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
<meta property="og:image" content="{DOMAIN}images/{og_img}">
<meta name="theme-color" content="#893011">
<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,wght@0,500;1,500&family=Instrument+Sans:wght@400;600&display=swap">
<link rel="stylesheet" href="styles.css">{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap head-row">
    {brand()}
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span>Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main"><ul>{''.join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{t}</a></li>' for h, t in NAV)}<li><a class="nav-cta" href="{TEL}">{PH} {PHONE}</a></li></ul></nav>
  </div>
</header>
<main id="main">
"""

FOOT = f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>{brand("div")}<p style="margin-top:1rem">Family-owned cabinet makers. Kitchens, laundries, bathrooms, wardrobes and corporate cabinetry for Western Victoria, made in our Murtoa factory.</p></div>
      <div><h2>Horsham showroom</h2><ul><li>47 Hamilton Road, Horsham VIC 3400</li><li><a href="{TEL}">Ph {PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Mon–Fri 8:30am–5pm</li><li>Saturday by appointment</li></ul></div>
      <div><h2>Murtoa factory</h2><ul><li>1468 Wimmera Highway, Murtoa VIC 3390</li><li><a href="tel:+61353852788">Ph 03 5385 2788</a></li></ul></div>
      <div><h2>Pages</h2><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}<li><a href="{FB}" rel="noopener">Facebook</a></li></ul></div>
    </div>
    <div class="foot-legal"><span>&copy; 2026 Schier Cabinet Makers &middot; ABN 38 370 726 368</span><span>Horsham &amp; Murtoa, Western Victoria</span></div>
  </div>
</footer>
<div class="callbar"><a href="{TEL}">{PH} Call {PHONE}</a><a href="contact.html">Get a quote</a></div>
<script src="script.js" defer></script>
</body>
</html>
"""

def fig(img, alt, cls="", w=1609, h=712, credit=True):
    cap = '<figcaption>Photo by Langdon Building</figcaption>' if credit else ''
    return f'<figure class="photo {cls}"><img src="images/{img}.jpg" alt="{alt}" width="{w}" height="{h}">{cap}</figure>'

def cta(title="Come and see the showroom", text="Talk to our team about your kitchen, laundry, bathroom or wardrobes. We&rsquo;re happy to help with product and design advice."):
    return f"""<section class="section"><div class="wrap"><div class="callout">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="btn-row"><a class="btn btn-primary" href="{TEL}">{PH} {PHONE}</a><a class="btn btn-line" href="contact.html">Ask for a quote {ARR}</a></div>
</div></div></section>
"""

JSONLD = f"""
<script type="application/ld+json">
{{
 "@context": "https://schema.org",
 "@type": "HomeAndConstructionBusiness",
 "name": "Schier Cabinet Makers",
 "description": "Family-owned cabinet makers with a showroom in Horsham and a factory in Murtoa: kitchens, laundries, bathrooms, wardrobes and corporate cabinetry across Western Victoria.",
 "url": "{DOMAIN}",
 "image": "{DOMAIN}images/kitchen-island-timber-overheads.jpg",
 "logo": "{DOMAIN}images/schier-cabinet-makers-logo.png",
 "telephone": "+61 3 5381 1788",
 "faxNumber": "+61 3 5382 7898",
 "email": "{EMAIL}",
 "taxID": "38 370 726 368",
 "areaServed": "Western Victoria",
 "sameAs": ["{FB}"],
 "address": {{"@type": "PostalAddress", "streetAddress": "47 Hamilton Road", "addressLocality": "Horsham", "addressRegion": "VIC", "postalCode": "3400", "addressCountry": "AU"}},
 "openingHoursSpecification": [{{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "08:30", "closes": "17:00"}}]
}}
</script>"""

pages = {}

# ---------- HOME ----------
pages["index.html"] = head("index.html", "Schier Cabinet Makers | Kitchens, laundries &amp; bathrooms, Horsham",
  "Family-owned cabinet makers with a showroom in Horsham and a factory in Murtoa. Kitchens, laundries, bathrooms, wardrobes and corporate cabinetry across Western Victoria.", extra=JSONLD) + f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Horsham <p class="eyebrow">Horsham showroom &middot; Murtoa factory</p>amp; Murtoa, Victoria</p>
      <h1>Cabinetry with <em>practicality</em>, workmanship and experience</h1>
      <p class="lead">High-quality kitchens, laundries, bathrooms and corporate cabinetry, designed and made by a country, family-owned business for homes and businesses across Western Victoria.</p>
      <div class="btn-row"><a class="btn btn-primary" href="{TEL}">{PH} Call {PHONE}</a><a class="btn btn-line" href="contact.html">Ask for a quote {ARR}</a></div>
      <ul class="facts"><li>{CLK} Mon–Fri 8:30am–5pm, Sat by appointment</li><li>{PIN} 47 Hamilton Road, Horsham</li></ul>
    </div>
    <div class="panel-frame">{fig("kitchen-island-timber-overheads", "Bright kitchen with timber-look overhead cupboards, white drawers and a long stone island bench")}</div>
  </div>
</section>

<section class="section section-white">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">In the showroom</p><h2>A mix of style and practicality, room by room</h2><p>Cabinets for corporate needs, creative kitchens and bathrooms. We have the experience and ingenuity to help with ideas and tough decisions.</p></div>
    <div class="doors">
      <a class="door" href="showroom.html#kitchens"><img src="images/kitchen-waterfall-island.jpg" alt="Kitchen with a white waterfall-edge island and timber-look overhead cupboards" width="1609" height="712"><div><span class="num">01</span><h3>Kitchens</h3><p>The efficient working heart of the home, without compromising style or space.</p></div></a>
      <a class="door" href="showroom.html#laundries"><img src="images/kitchen-timber-benchtop.jpg" alt="White cabinetry with long black handles and a timber-look benchtop" width="1608" height="712"><div><span class="num">02</span><h3>Laundries</h3><p>Expert advice and quality products to meet every laundry demand.</p></div></a>
      <a class="door" href="showroom.html#bathrooms"><img src="images/bathroom-double-vanity.jpg" alt="Bathroom with a wall-hung double vanity, timber-look top and two basins" width="1609" height="712"><div><span class="num">03</span><h3>Bathrooms</h3><p>A wide range of storage, appliance and layout options.</p></div></a>
      <a class="door" href="showroom.html#corporate"><img src="images/kitchen-galley-island.jpg" alt="Galley kitchen with stone island bench and pendant lights" width="1609" height="712"><div><span class="num">04</span><h3>Corporate</h3><p>Storage, kitchen and boardroom cabinetry for businesses.</p></div></a>
    </div>
  </div>
</section>

<section class="quote-band">
  <div class="wrap">
    <blockquote><p>&ldquo;Schier Cabinet Makers were professional, efficient and reliable. We now have a fantastic workable kitchen that suited our budget.&rdquo;</p><cite>Adam &amp; Linda, Horsham</cite></blockquote>
  </div>
</section>

<section class="section">
  <div class="wrap two-col text-right">
    <div>
      <p class="eyebrow">A country family business</p>
      <h2>Made in Murtoa, shown in Horsham</h2>
      <p>We&rsquo;re a &ldquo;country&rdquo;, family-owned business with a showroom in Horsham, a factory in Murtoa and a growing Australia-wide reputation for quality product design and finish.</p>
      <p>We have the expertise and flair to match the latest designs, products and colours with personal, domestic, trade and commercial needs.</p>
      <ul class="ticks">
        <li><strong>20+ years</strong><span>in business, designing and making cabinetry</span></li>
        <li><strong>Almost 20</strong><span>staff, with a strong emphasis on training apprentices</span></li>
        <li><strong>Wimmera</strong><span>based workforce, working closely with western Victorian businesses</span></li>
      </ul>
      <a class="link-arrow" href="about.html">More about us {ARR}</a>
    </div>
    <div class="panel-frame flip">{fig("kitchen-white-and-timber", "White kitchen drawers and cupboards with timber-look overheads and a freestanding oven")}</div>
  </div>
</section>

<section class="section section-sage">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Renovating?</p>
      <h2>Help with the choices and decisions</h2>
      <p>We specialise in helping people renovate their homes or offices. Our Renovator Pack covers kitchen styles, benchtops, accessories, appliances, guarantees and the other questions people ask.</p>
      <div class="btn-row"><a class="btn btn-primary" href="renovating.html">Renovating with us {ARR}</a></div>
    </div>
    <blockquote class="quote"><p>&ldquo;Great service. I have trouble making decisions and I never felt rushed or pressured.&rdquo;</p><cite>Cassie, Horsham</cite></blockquote>
  </div>
</section>

<section class="section section-white">
  <div class="wrap">
    <div class="visit">
      <div><p class="eyebrow">Visit us</p><h2>Horsham showroom</h2><p>Personalised service is our trademark. Our helpful team is ready to help you with product and design advice.</p>
        <div class="btn-row"><a class="btn btn-primary" href="{TEL}">{PH} {PHONE}</a></div></div>
      <div><h3>Where</h3><address>47 Hamilton Road<br>Horsham, Victoria 3400</address><a class="link-arrow" href="{MAPS}" rel="noopener">{PIN} Get directions</a>
        <h3 style="margin-top:1.25rem">Email</h3><a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div><h3>Opening times</h3><table class="hours"><tbody><tr><th scope="row">Monday–Friday</th><td>8:30am–5pm</td></tr><tr><th scope="row">Saturday</th><td>By appointment</td></tr><tr><th scope="row">Sunday</th><td>Closed</td></tr></tbody></table></div>
    </div>
  </div>
</section>
""" + FOOT

# ---------- SHOWROOM ----------
def service(id_, eyebrow, title, paras, img, alt, quote=None, flip=False):
    q = f'<blockquote><p>&ldquo;{quote[0]}&rdquo;</p><cite>{quote[1]}</cite></blockquote>' if quote else ''
    return f"""<section class="service" id="{id_}"><div class="wrap two-col{' text-right' if flip else ''}">
  <div><p class="eyebrow">{eyebrow}</p><h2>{title}</h2>{''.join(f'<p>{p}</p>' for p in paras)}{q}</div>
  <div class="panel-frame{' flip' if flip else ''}">{fig(img, alt)}</div>
</div></section>
"""

pages["showroom.html"] = head("showroom.html", "Kitchens, Laundries, Bathrooms &amp; Corporate Cabinetry | Schier Cabinet Makers",
  "Modern kitchens, laundries, bathrooms and corporate cabinetry designed and made by Schier Cabinet Makers. See the range at our Horsham showroom.", "kitchen-waterfall-island.jpg") + f"""
<section class="page-head"><div class="wrap">
  <p class="eyebrow">Our showroom</p><h1>Kitchens, laundries, bathrooms and corporate cabinetry</h1>
  <p>Practical, good-looking cabinetry for every room, with the latest designs, products and colours on display in Horsham.</p>
  <ul class="subnav"><li><a href="#kitchens">Kitchens</a></li><li><a href="#laundries">Laundries</a></li><li><a href="#bathrooms">Bathrooms</a></li><li><a href="#corporate">Corporate</a></li></ul>
</div></section>
""" + service("kitchens", "01 &middot; Kitchens", "The working heart of the home", [
  "Individual circumstances, practicality and personal taste are the key elements in creating the perfect modern kitchen.",
  "The beauty of contemporary kitchens is that they keep providing the efficient working heartbeat of a home without compromising style or space. In fact, a modern kitchen can be as much a fashion accessory for your house as it is a work centre.",
  "The kitchen essentials (food storage, preparation and cooking areas, cleaning necessities) are all included, with a style that works with the overall interior design of the home.",
  "Understanding what&rsquo;s needed for an efficient workspace (easy access to power points, cooking, clean-up, and food and appliance storage) is fundamental to kitchen design, along with ventilation, lighting and safety. Kitchen design is always evolving, and we keep in tune with the latest trends."],
  "kitchen-waterfall-island", "Kitchen with a white waterfall-edge island, gas cooktop and timber-look overhead cupboards",
  ("They certainly saved us from making mistakes in the design of our new kitchen, and the installation was quick and hassle free. Many thanks to the whole team at Schier&rsquo;s&hellip; It&rsquo;s an absolute pleasure to invite people around for a meal now, thanks guys.", "Robert &amp; Karen, Rainbow")) \
+ service("laundries", "02 &middot; Laundries", "Laundries that make the whole house work", [
  "Laundry design can be a blessing or a nightmare, depending on circumstances, and it can be crucial to the overall efficiency of a home. Yet it&rsquo;s often the last thing we consider when planning.",
  "Schier Cabinet Makers can provide expert advice and quality products to meet all laundry demands."],
  "kitchen-timber-benchtop", "White cabinetry with long black handles, a timber-look benchtop and a stainless sink",
  ("Schier&rsquo;s provided me with a totally stress free experience, they helped me every step of the way without being controlling or overbearing, and quickly tuned into my kitchen needs and wants. I look forward to working with them again on our laundry project&hellip; oh, and ensuite project&hellip; and built in robe project&hellip;", "Larissa, Horsham"), flip=True) \
+ service("bathrooms", "03 &middot; Bathrooms", "Bathrooms that look good and feel comfortable", [
  "We spend considerable time in bathrooms every day, so it&rsquo;s important they not only give us somewhere for our personal grooming needs but also look good and make us feel comfortable.",
  "Schier Cabinet Makers provide a wide range of storage, appliance and layout options for bathrooms and ensuites."],
  "bathroom-double-vanity", "Bathroom with a wall-hung double vanity, two round basins and a timber-look top") \
+ service("corporate", "04 &middot; Corporate", "Cabinetry for businesses", [
  "Presentation, practicality and efficiency are crucial in getting the right cabinetry for commercial and business needs.",
  "We use clever design and high-quality workmanship to meet storage, kitchen and boardroom requirements, experience and know-how we&rsquo;ve kept developing over more than 20 years in business."],
  "kitchen-galley-island", "Galley kitchen with a long stone island, white cabinetry and pendant lights", flip=True) \
+ cta() + FOOT

# ---------- RENOVATING ----------
pages["renovating.html"] = head("renovating.html", "Renovating Your Kitchen or Bathroom | Schier Cabinet Makers, Horsham",
  "Schier Cabinet Makers specialise in helping people renovate their homes and offices. Ask about our Renovator Pack: kitchen styles, benchtops, accessories, appliances and guarantees.", "kitchen-white-and-timber.jpg") + f"""
<section class="page-head"><div class="wrap">
  <p class="eyebrow">Renovating</p><h1>Renovating your home or office?</h1>
  <p>We specialise in helping people renovate, with advice, ideas and a Renovator Pack to make the decisions easier.</p>
</div></section>
<section class="section">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">The Renovator Pack</p>
      <h2>Everything you need to choose with confidence</h2>
      <p>Schier Cabinet Makers have a Renovator Pack designed to help people make choices and decisions. It gives you information on:</p>
      <ul class="ticks">
        <li><strong>Styles</strong><span>kitchen styles to suit your home</span></li>
        <li><strong>Benchtops</strong><span>benchtop options</span></li>
        <li><strong>Accessories</strong><span>accessories and storage fittings</span></li>
        <li><strong>Appliances</strong><span>appliances to plan around</span></li>
        <li><strong>Guarantees</strong><span>and the other questions people ask</span></li>
      </ul>
      <p style="margin-top:1.5rem">Ask our showroom team about the Renovator Pack, call <a href="{TEL}">{PHONE}</a> or <a href="contact.html">send us a message</a>.</p>
    </div>
    <div class="panel-frame">{fig("kitchen-white-and-timber", "Renovated kitchen with white drawers, timber-look overhead cupboards and a freestanding oven")}</div>
  </div>
</section>
<section class="section section-white">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">What our customers say</p><h2>No rush, no pressure</h2></div>
    <div class="quotes">
      <blockquote class="quote"><p>&ldquo;Great service. I have trouble making decisions and I never felt rushed or pressured.&rdquo;</p><cite>Cassie, Horsham</cite></blockquote>
      <blockquote class="quote"><p>&ldquo;Brendan, Tarni &amp; staff are fantastic, kept us up to date with every stage of our new kitchen. We are so very pleased with the look and service from Schier&rsquo;s&hellip;&rdquo;</p><cite>Jason &amp; Petena, Horsham</cite></blockquote>
    </div>
  </div>
</section>
""" + cta("Planning a renovation?", "Visit the Horsham showroom, Monday to Friday 8:30am&ndash;5pm or Saturday by appointment, or give us a call.") + FOOT

# ---------- ABOUT ----------
SUP = [("Lincoln Sentry", "http://www.lincolnsentry.com.au/"), ("Parbury", "http://www.parbury.com.au/"),
       ("Laminex", "http://www.laminex.com.au/"), ("Reece", "http://www.reece.com.au/"),
       ("Amerind", "http://www.amerind.com.au/"), ("Hettich", "http://www.hettich.com.au/"),
       ("H&auml;fele", "http://www.hafele.com.au/"), ("Tile Co", "http://www.tile.com.au/"),
       ("Carpet Choice", "http://www.carpetchoice.com.au/"), ("horshamdg.com.au", "http://www.horshamdg.com.au/")]
pages["about.html"] = head("about.html", "About Us, Careers &amp; Suppliers | Schier Cabinet Makers",
  "Schier Cabinet Makers is a country, family-owned business with a showroom in Horsham and a factory in Murtoa, a staff of almost 20 and a strong focus on training apprentices.", "kitchen-galley-island.jpg") + f"""
<section class="page-head"><div class="wrap">
  <p class="eyebrow">About us</p><h1>A country, family-owned cabinet maker</h1>
  <p>A showroom in Horsham, a factory in Murtoa and a growing Australia-wide reputation for quality product design and finish.</p>
</div></section>
<section class="section">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Who we are</p>
      <h2>Practicality, workmanship and experience</h2>
      <p>At Schier Cabinet Makers we draw on a combination of practicality, workmanship and experience to produce high-quality cabinetry across Western Victoria.</p>
      <p>Cabinets for corporate needs, creative kitchens and bathrooms featuring a mix of style and practicality: we have the experience and ingenuity to help with ideas and tough decisions, and the expertise and flair to match the latest designs, products and colours with personal, domestic, trade and commercial needs.</p>
    </div>
    <div class="panel-frame">{fig("kitchen-galley-island", "Galley kitchen with a stone island bench and white cabinetry")}</div>
  </div>
</section>
<section class="section section-white" id="employment">
  <div class="wrap two-col text-right">
    <div>
      <p class="eyebrow">Employment &amp; apprentices</p>
      <h2>Passing on what we know</h2>
      <p>High-quality staff are fundamental to the success of any business. As a family-owned business with an Australia-wide reputation for product design and finish, we pride ourselves on tapping into the skills of the best people available.</p>
      <p>That includes a strong training philosophy for consistent product development. We pass on what we know to budding apprentices, giving them life-long skills which they repay ten-fold with their enthusiasm.</p>
      <p>As a result, we have a staff of almost 20 working across our Murtoa factory and Horsham showroom. Interested in working with us? Call <a href="{TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </div>
    <blockquote class="quote"><p>&ldquo;Brendan, Tarni &amp; staff are fantastic, kept us up to date with every stage of our new kitchen. We are so very pleased with the look and service from Schier&rsquo;s&hellip;&rdquo;</p><cite>Jason &amp; Petena, Horsham</cite></blockquote>
  </div>
</section>
<section class="section" id="suppliers">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Our suppliers</p><h2>Working with western Victorian and Australian businesses</h2>
      <p>Schier Cabinet Makers employs a Wimmera-based workforce and works closely with western Victorian and other Australian businesses in making our products. Products from these businesses are on display in our Horsham showroom.</p></div>
    <ul class="suppliers">{''.join(f'<li><a href="{u}" rel="noopener">{n} {ARR}</a></li>' for n, u in SUP)}<li><span><span>Horsham Lighting and D&eacute;cor<small>41 Wilson Street, Horsham &middot; <a href="tel:+61353821573" style="display:inline;min-height:0;padding:0;color:inherit">03 5382 1573</a></small></span></span></li></ul>
  </div>
</section>
""" + cta() + FOOT

# ---------- CONTACT ----------
pages["contact.html"] = head("contact.html", "Contact Schier Cabinet Makers | Horsham Showroom &amp; Murtoa Factory",
  "Contact Schier Cabinet Makers: Horsham showroom at 47 Hamilton Road, phone 03 5381 1788, open Monday to Friday 8:30am–5pm and Saturday by appointment. Ask for a quote online.", "bathroom-double-vanity.jpg") + f"""
<section class="page-head"><div class="wrap">
  <p class="eyebrow">Contact us</p><h1>Talk to our team</h1>
  <p>Personalised service is a trademark of Schier Cabinet Makers. Our helpful staff are ready to help you with product and design advice.</p>
</div></section>
<section class="section">
  <div class="wrap contact-grid">
    <div>
      <div class="place">
        <h2>Horsham showroom</h2>
        <dl><dt>Address</dt><dd>47 Hamilton Road<br>Horsham, Victoria 3400</dd>
        <dt>Phone</dt><dd><a href="{TEL}">{PHONE}</a></dd>
        <dt>Fax</dt><dd>03 5382 7898</dd>
        <dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></dl>
        <table class="hours" style="margin-top:1.25rem"><caption class="eyebrow" style="text-align:left">Opening times</caption><tbody><tr><th scope="row">Monday–Friday</th><td>8:30am–5pm</td></tr><tr><th scope="row">Saturday</th><td>By appointment</td></tr></tbody></table>
        <a class="link-arrow" href="{MAPS}" rel="noopener">{PIN} Get directions</a>
      </div>
      <div class="place">
        <h2>Murtoa factory</h2>
        <dl><dt>Address</dt><dd>1468 Wimmera Highway<br>Murtoa, Victoria 3390</dd>
        <dt>Post</dt><dd>PO Box 157, Murtoa, Victoria 3390</dd>
        <dt>Phone</dt><dd><a href="tel:+61353852788">03 5385 2788</a></dd>
        <dt>Fax</dt><dd>03 5385 2798</dd></dl>
      </div>
      <blockquote class="quote"><p>&ldquo;We were amazed at how quickly our request for a quote and any questions we had been responded to&hellip; everything that was promised was met. Thankyou to Schier&rsquo;s for a very pleasant process to our cabinets.&rdquo;</p><cite>Karen, Telangatuk East</cite></blockquote>
    </div>
    <form class="enquiry" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <h2>Ask for a quote</h2>
      <p>Tell us a little about your project and we&rsquo;ll get back to you.</p>
      <div class="fields">
        <div><label for="f-name">Name <span class="req" aria-hidden="true">*</span></label><input id="f-name" name="name" autocomplete="name" required></div>
        <div><label for="f-town">City / town</label><input id="f-town" name="town" autocomplete="address-level2"></div>
        <div><label for="f-email">Email <span class="req" aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        <div><label for="f-state">State</label><select id="f-state" name="state"><option>VIC</option><option>NSW</option><option>SA</option><option>QLD</option><option>TAS</option><option>WA</option><option>NT</option><option>ACT</option></select></div>
        <div><label for="f-phone">Phone <span class="req" aria-hidden="true">*</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
        <div><label for="f-time">Best time to contact</label><input id="f-time" name="best-time"></div>
        <fieldset class="full"><legend>Cabinets required</legend><div class="checks">
          <label><input type="checkbox" name="cabinets" value="Kitchen"> Kitchen</label>
          <label><input type="checkbox" name="cabinets" value="Bathroom / ensuite"> Bathroom / ensuite</label>
          <label><input type="checkbox" name="cabinets" value="Laundry"> Laundry</label>
          <label><input type="checkbox" name="cabinets" value="New house, complete cabinetry"> New house, complete cabinetry</label>
          <label><input type="checkbox" name="cabinets" value="Wardrobes"> Wardrobes</label>
          <label><input type="checkbox" name="cabinets" value="Corporate / commercial"> Corporate / commercial</label>
        </div></fieldset>
        <div class="full"><label for="f-heard">How did you hear about us?</label><select id="f-heard" name="heard-about"><option value="">Please choose</option><option>Newspaper</option><option>Radio</option><option>Website</option><option>Yellow Pages</option><option>Word of mouth</option><option>Showroom</option><option>Other</option></select></div>
        <div class="full"><label for="f-msg">About your project</label><textarea id="f-msg" name="message"></textarea></div>
      </div>
      <button class="btn btn-primary" type="submit">Send my enquiry {ARR}</button>
      <p class="form-note"><span class="req">*</span> Required. Prefer to talk? Call <a href="{TEL}">{PHONE}</a>.</p>
    </form>
  </div>
</section>
""" + FOOT

pages["thanks.html"] = head("thanks.html", "Thanks for your enquiry | Schier Cabinet Makers",
  "Thanks for contacting Schier Cabinet Makers. We'll be in touch soon.") + f"""
<section class="notfound center"><div class="wrap">
  <p class="eyebrow" style="justify-content:center">Message sent</p><h1>Thanks, we&rsquo;ve got your enquiry</h1>
  <p class="lead">Our team will be in touch soon. If it&rsquo;s urgent, call the Horsham showroom on <a href="{TEL}">{PHONE}</a>.</p>
  <div class="btn-row" style="justify-content:center"><a class="btn btn-line" href="index.html">Back to home</a></div>
</div></section>
""" + FOOT

pages["404.html"] = head("404.html", "Page not found | Schier Cabinet Makers",
  "Sorry, that page couldn't be found on the Schier Cabinet Makers website.") + f"""
<section class="notfound center"><div class="wrap">
  <p class="eyebrow" style="justify-content:center">Error 404</p><h1>Sorry, we can&rsquo;t find that page</h1>
  <p class="lead">It may have moved. Try the showroom, or call us on <a href="{TEL}">{PHONE}</a>.</p>
  <div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="index.html">Home</a><a class="btn btn-line" href="showroom.html">Showroom</a></div>
</div></section>
""" + FOOT

for name, html in pages.items():
    (SITE / name).write_text(html, encoding="utf-8")
print("wrote", len(pages), "pages")

#!/usr/bin/env python3
"""Generates site/*.html for The Vinyl Tree. Run from the lead folder.
Kept in source/ (not deployed) so later runs can re-generate consistently."""
import sys, json
sys.path.insert(0, 'source')
from photos import P

DOMAIN = 'https://www.thevinyltree.com.au'
PHONE = '0404 481 040'
TEL = 'tel:+61404481040'
EMAIL = 'thevinyltree@gmail.com'
FB = 'https://www.facebook.com/pages/The-Vinyl-Tree/198197033624'
MAPS = 'https://www.google.com/maps/search/?api=1&query=7+Main+Road+Heddon+Greta+NSW+2321'
PH = {n: (c, a) for i, c, n, a in P}

NAV = [('index.html', 'Home'), ('signs.html', 'Signs &amp; vehicles'), ('clothing.html', 'Clothing'),
       ('pricing.html', 'Pricing'), ('gallery.html', 'Gallery'), ('faqs.html', 'FAQs'), ('contact.html', 'Contact')]

ICON = {
 'phone': '<path d="M6.6 10.8a15.2 15.2 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/>',
 'mail': '<path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm9 7.2L4 7.3V17h16V7.3zM5.4 7l6.6 4 6.6-4z"/>',
 'pin': '<path d="M12 2a7 7 0 0 1 7 7c0 5.2-7 13-7 13S5 14.2 5 9a7 7 0 0 1 7-7zm0 4.5A2.5 2.5 0 1 0 12 11.5 2.5 2.5 0 0 0 12 6.5z"/>',
 'clock': '<path d="M12 2a10 10 0 1 1 0 20 10 10 0 0 1 0-20zm0 2a8 8 0 1 0 0 16 8 8 0 0 0 0-16zm1 3v4.6l3.4 2-1 1.7L11 12.7V7z"/>',
 'fb': '<path d="M14 8V6.5c0-.7.2-1.2 1.3-1.2H17V2.2A22 22 0 0 0 14.6 2C12.2 2 10.6 3.5 10.6 6.1V8H8v3.2h2.6V22H14V11.2h2.6L17 8z"/>',
 'arrow': '<path d="M13.2 5.3 20 12l-6.8 6.7-1.4-1.4 4.3-4.3H4v-2h12.1l-4.3-4.3z"/>',
 'sign': '<path d="M3 4h18v11H3zm2 2v7h14V6zm6 10h2v5h-2z"/>',
 'car': '<path d="M5 11 6.6 6.5A2 2 0 0 1 8.5 5h7a2 2 0 0 1 1.9 1.5L19 11a2 2 0 0 1 2 2v4h-2v2h-3v-2H8v2H5v-2H3v-4a2 2 0 0 1 2-2zm2.1 0h9.8l-1.2-3.8H8.3zM6.5 15a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3zm11 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3z"/>',
 'tag': '<path d="M3 3h8.6l9.4 9.4-8.6 8.6L3 11.6zm4.5 2.5a2 2 0 1 0 0 4 2 2 0 0 0 0-4z"/>',
 'shirt': '<path d="M8 3h2a2 2 0 0 0 4 0h2l6 3.5-2.5 4.5L17 10v11H7V10l-2.5 1L2 6.5z"/>',
 'check': '<path d="M9.5 16.2 5.3 12l-1.4 1.4 5.6 5.6L21 7.5l-1.4-1.4z"/>',
 'scissors': '<path d="M9.6 8.2a3.5 3.5 0 1 0-1.4 1.4L10.6 12l-2.4 2.4a3.5 3.5 0 1 0 1.4 1.4L12 13.4l7 7h3L9.6 8.2zM6.5 8.5a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zm0 11a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zM22 3.6h-3l-5.6 5.6 1.5 1.5z"/>',
}

def icon(name, cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICON[name]}</svg>'

def img(name, cls='', sizes=None, eager=False):
    c, a = PH[name]
    extra = f' class="{cls}"' if cls else ''
    return f'<img src="images/work/{name}.jpg" alt="{a}"{extra}>'

def head(page, title, desc):
    url = DOMAIN + '/' + ('' if page == 'index.html' else page)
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
<meta property="og:image" content="{DOMAIN}/images/og-image.jpg">
<meta name="theme-color" content="#0e0e0e">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bungee&family=Work+Sans:wght@400;600;700&display=swap">
<link rel="stylesheet" href="styles.css">
'''

def header(page):
    links = ''.join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == page else ""}>{t}</a></li>' for h, t in NAV)
    return f'''</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap hdr">
    <a class="brand" href="index.html"><img src="images/the-vinyl-tree-logo.png" alt="The Vinyl Tree: signage &amp; clothing" width="560" height="124" loading="eager"></a>
    <nav class="nav" aria-label="Main">
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu"><span class="bars" aria-hidden="true"></span>Menu</button>
      <ul id="menu">{links}</ul>
    </nav>
    <a class="btn btn-lime hdr-call" href="{TEL}">{icon('phone')}<span>{PHONE}</span></a>
  </div>
</header>
'''

FOOT = f'''<footer class="site-footer">
  <div class="swatches" aria-hidden="true"></div>
  <div class="wrap foot">
    <div class="foot-brand">
      <img src="images/the-vinyl-tree-logo.png" alt="The Vinyl Tree" width="560" height="124" loading="lazy">
      <p>Custom signage, stickers and clothing, made in our own unique way since 2009.</p>
    </div>
    <div>
      <h2 class="foot-h">Get in touch</h2>
      <ul class="foot-list">
        <li><a href="{TEL}">{icon('phone')}{PHONE}</a></li>
        <li><a href="mailto:{EMAIL}">{icon('mail')}{EMAIL}</a></li>
        <li><a href="{MAPS}" rel="noopener">{icon('pin')}7 Main Road, Heddon Greta NSW 2321</a></li>
        <li><span>{icon('clock')}By appointment, Monday to Friday</span></li>
      </ul>
    </div>
    <div>
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-nav">{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>&copy; 2026 The Vinyl Tree. Heddon Greta, NSW. Installs in Newcastle and the Lower Hunter.</p>
    <a class="fb" href="{FB}" rel="noopener">{icon('fb')}Find us on Facebook</a>
  </div>
</footer>
<a class="call-bar" href="{TEL}">{icon('phone')}Call {PHONE} to book</a>
<script src="script.js" defer></script>
</body>
</html>
'''

def page(name, title, desc, body):
    html = head(name, title, desc) + header(name) + '<main id="main">\n' + body + '\n</main>\n' + FOOT
    open('site/' + name, 'w').write(html)

def page_hero(eyebrow, h1, lead, extra=''):
    return f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>{extra}
  </div>
</section>
<div class="cutline" aria-hidden="true"></div>'''

CTA = f'''<section class="cta">
  <div class="wrap cta-in">
    <div>
      <h2>Got an idea? Let&rsquo;s make it.</h2>
      <p>We&rsquo;re open by appointment, Monday to Friday. Give us a call to arrange a time at our place or yours.</p>
    </div>
    <div class="cta-btns">
      <a class="btn btn-lime btn-lg" href="{TEL}">{icon('phone')}Call {PHONE}</a>
      <a class="btn btn-ghost" href="mailto:{EMAIL}">{icon('mail')}Email us</a>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- HOME
ld = {
  "@context": "https://schema.org", "@type": "LocalBusiness", "name": "The Vinyl Tree",
  "description": "Custom signage, vehicle graphics, stickers and printed clothing in Heddon Greta, NSW.",
  "url": DOMAIN + "/", "telephone": "+61404481040", "email": EMAIL,
  "image": DOMAIN + "/images/og-image.jpg", "logo": DOMAIN + "/images/the-vinyl-tree-logo.png",
  "foundingDate": "2009",
  "address": {"@type": "PostalAddress", "streetAddress": "7 Main Road", "addressLocality": "Heddon Greta",
              "addressRegion": "NSW", "postalCode": "2321", "addressCountry": "AU"},
  "areaServed": ["Heddon Greta", "Newcastle", "Lower Hunter"],
  "sameAs": [FB],
}

home = f'''<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow">Heddon Greta &middot; Newcastle &amp; the Lower Hunter</p>
      <h1>Custom signs, stickers <span class="g">&amp; clothing</span></h1>
      <p class="lead">Creating custom signage and clothing in our own unique way since 2009. High quality, long lasting products that meet your needs, with no minimum order.</p>
      <div class="hero-btns">
        <a class="btn btn-lime btn-lg" href="{TEL}">{icon('phone')}Call {PHONE}</a>
        <a class="btn btn-ghost" href="gallery.html">See our work{icon('arrow')}</a>
      </div>
      <p class="hero-note">{icon('clock')}Open by appointment, Monday to Friday</p>
    </div>
    <div class="hero-art">
      <figure class="sticker hero-main">{img('ute-tailgate-all-care-car-services')}</figure>
      <figure class="sticker hero-tee">{img('tvt-black-tee')}</figure>
      <span class="peel-tag">Made in Heddon Greta</span>
    </div>
  </div>
</section>
<div class="swatches" aria-hidden="true"></div>

<section class="sec paper">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">What we make</p>
      <h2>If it&rsquo;s flat or curved, we can stick to it</h2>
      <p>Stickers and signage for trucks, utes, cars, boats, caravans, planes, bikes, skateboards and anything else with a surface for vinyl, plus printed clothing all year round.</p>
    </div>
    <ul class="makes">
      <li class="make">
        <a href="signs.html#business">
          <span class="sticker">{img('general-store-cold-beer-wine')}</span>
          <span class="make-t">{icon('sign')}Signs</span>
          <span class="make-d">Shopfronts, A-frames, Alumabond, corflute job-site and safety signs.</span>
        </a>
      </li>
      <li class="make">
        <a href="signs.html#vehicles">
          <span class="sticker">{img('rear-window-barn-buddies')}</span>
          <span class="make-t">{icon('car')}Vehicle graphics</span>
          <span class="make-d">Cars, utes, vans, trucks, trailers, boats and machinery.</span>
        </a>
      </li>
      <li class="make">
        <a href="signs.html#stickers">
          <span class="sticker">{img('hand-brake-turn-sticker')}</span>
          <span class="make-t">{icon('tag')}Stickers &amp; decals</span>
          <span class="make-d">Car decals, boat names, wall stickers and vinyl stencils.</span>
        </a>
      </li>
      <li class="make">
        <a href="clothing.html">
          <span class="sticker">{img('hi-vis-polos')}</span>
          <span class="make-t">{icon('shirt')}Clothing &amp; uniforms</span>
          <span class="make-d">T-shirts, polos, hoodies, hi-vis and sports gear, 2XS to 12/13XL.</span>
        </a>
      </li>
    </ul>
  </div>
</section>

<section class="sec split-sec">
  <div class="wrap split">
    <div class="split-art">
      <figure class="sticker tilt-l">{img('ute-window-top-coat-waterproofing')}</figure>
      <figure class="sticker tilt-r small">{img('newhaven-mechanical-tee')}</figure>
    </div>
    <div class="split-copy">
      <p class="kicker">Small business, sole traders &amp; tradies</p>
      <h2>Get noticed</h2>
      <p>You may only get a few seconds of someone&rsquo;s attention. A unique, professional design helps your business stick in their brain. We have a lot of experience helping small business owners, sole traders and tradespeople develop their own brand, with honest advice about signage that attracts attention.</p>
      <ul class="ticks">
        <li>{icon('check')}Don&rsquo;t know where to start with signage?</li>
        <li>{icon('check')}Don&rsquo;t have a logo or branding yet?</li>
        <li>{icon('check')}Have an old, worn logo that needs a new life?</li>
      </ul>
      <p>We can help with all of it: your workshop sign, vehicle signage that promotes you wherever you go, job-site corflutes and uniforms with your logo.</p>
      <a class="btn btn-dark" href="signs.html#tradies">How we help businesses{icon('arrow')}</a>
    </div>
  </div>
</section>

<section class="facts">
  <div class="wrap facts-in">
    <div class="fact"><span class="fact-big">2009</span><span>Making signs and clothing since</span></div>
    <div class="fact"><span class="fact-big">No min.</span><span>No minimum order on products</span></div>
    <div class="fact"><span class="fact-big">12 mths</span><span>Replacement warranty on our installs</span></div>
    <div class="fact"><span class="fact-big">We come to you</span><span>Installs at our workshop or across Newcastle &amp; the Lower Hunter</span></div>
  </div>
</section>

<section class="sec paper">
  <div class="wrap">
    <div class="sec-head row">
      <div>
        <p class="kicker">Recent work</p>
        <h2>Fresh off the plotter</h2>
      </div>
      <a class="more" href="gallery.html">See all {len(P)} photos{icon('arrow')}</a>
    </div>
    <div class="mosaic">
      <figure class="m1 sticker">{img('general-store-cold-beer-wine')}</figure>
      <figure class="m2 sticker">{img('benalla-coursing-club-hoodie-worn')}</figure>
      <figure class="m3 sticker">{img('boat-name-boomerang')}</figure>
      <figure class="m4 sticker">{img('racing-shirt-stanton-731')}</figure>
      <figure class="m5 sticker">{img('van-door-amar-mobile-mechanic')}</figure>
      <figure class="m6 sticker">{img('barn-buddies-banner')}</figure>
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap split rev">
    <div class="split-copy">
      <p class="kicker g">Custom clothing</p>
      <h2>Shirts, polos &amp; hoodies with your design</h2>
      <p>Uniforms for every season with your logo, club and charity shirts, kids&rsquo; tees and one-off funny shirts. Adult sizes run from 2XS right up to 12/13XL, and ladies&rsquo; sizes 6 to 24.</p>
      <ul class="price-tags">
        <li><span>Kids T-shirt</span><b>$45</b></li>
        <li><span>Adult T-shirt</span><b>$50</b></li>
        <li><span>Polo</span><b>$55</b></li>
        <li><span>Hoodie</span><b>$70</b></li>
      </ul>
      <p class="small">Base prices including the clothing and a 1-colour design. <a href="pricing.html">Full price list</a></p>
    </div>
    <div class="split-art">
      <figure class="sticker tilt-r">{img('benalla-coursing-club-hoodies')}</figure>
      <figure class="sticker tilt-l small">{img('lucys-crew-tee')}</figure>
    </div>
  </div>
</section>

<section class="sec paper">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">How it works</p>
      <h2>From a chat to a finished job</h2>
    </div>
    <ol class="steps">
      <li><span class="num">1</span><h3>Have a chat</h3><p>Call to arrange an appointment at our place or yours, or send through what you&rsquo;re after.</p></li>
      <li><span class="num">2</span><h3>Get your design</h3><p>Bring your own artwork, or we&rsquo;ll design something with you. We do up to 2 revisions on a design.</p></li>
      <li><span class="num">3</span><h3>We make it</h3><p>Cut from quality vinyl in solid colours, or heat-pressed onto clothing so it&rsquo;s permanently fused in.</p></li>
      <li><span class="num">4</span><h3>Install or collect</h3><p>We install at our Heddon Greta workshop or come to you in Newcastle and the Lower Hunter.</p></li>
    </ol>
  </div>
</section>
''' + CTA + f'''
<script type="application/ld+json">{json.dumps(ld, indent=1)}</script>'''
page('index.html', 'The Vinyl Tree | Signs, Stickers &amp; Custom Clothing, Heddon Greta',
     'Custom signage, vehicle graphics, stickers and printed T-shirts, polos and hoodies in Heddon Greta, serving Newcastle and the Lower Hunter since 2009. Call 0404 481 040.', home)

# ---------------------------------------------------------------- SIGNS
signs = page_hero('Signs, vehicles &amp; stickers', 'Signs, vehicle graphics &amp; stickers',
  'Signage for shopfronts and vehicles, job-site corflutes, safety signs, car and boat decals, wall stickers and stencils. Lettering and graphics come pre-spaced and perfectly aligned.') + f'''
<section class="sec paper" id="business">
  <div class="wrap split">
    <div class="split-copy">
      <p class="kicker">For your business</p>
      <h2>Business signage</h2>
      <ul class="ticks">
        <li>{icon('check')}Signage for shopfronts and workshops</li>
        <li>{icon('check')}Alumabond sheet signage boards and lettering for your office or shopfront</li>
        <li>{icon('check')}A-frames</li>
        <li>{icon('check')}Safety signs and stickers</li>
        <li>{icon('check')}Indoor and outdoor corflute signage for job sites, promoting your business and skills</li>
        <li>{icon('check')}Trading hours and window lettering</li>
      </ul>
    </div>
    <div class="split-art">
      <figure class="sticker tilt-r">{img('stock-and-supply-shopfront')}</figure>
      <figure class="sticker tilt-l small">{img('erica-bakery-a-frame-street')}</figure>
    </div>
  </div>
</section>

<section class="sec" id="vehicles">
  <div class="wrap split rev">
    <div class="split-copy">
      <p class="kicker">On the road</p>
      <h2>Vehicle signage &amp; graphics</h2>
      <p>Vehicle signage promotes your business wherever you go. We letter cars, utes, vans, trucks, machinery and trailers, and do custom decals, window graphics and boat names and numbers.</p>
      <ul class="chips">
        <li>Cars</li><li>Utes</li><li>Vans</li><li>Trucks</li><li>Trailers</li><li>Machinery</li><li>Boats</li><li>Caravans</li><li>Bikes</li>
      </ul>
    </div>
    <div class="split-art">
      <figure class="sticker tilt-l">{img('ute-tailgate-all-care-car-services')}</figure>
      <figure class="sticker tilt-r small">{img('boat-registration-numbers')}</figure>
    </div>
  </div>
</section>

<section class="sec paper" id="stickers">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">For you</p>
      <h2>Stickers, decals &amp; stencils</h2>
      <p>Car decals and graphics, boat name stickers, wall stickers and vinyl stencils for airbrushing. No minimum order, so one sticker is fine.</p>
    </div>
    <div class="strip">
      <figure class="sticker">{img('bad-medicine-window-lettering')}</figure>
      <figure class="sticker">{img('lest-we-forget-bonnet')}</figure>
      <figure class="sticker">{img('horse-head-decal')}</figure>
      <figure class="sticker">{img('cleanliness-wall-lettering')}</figure>
    </div>
  </div>
</section>

<section class="sec dark" id="tradies">
  <div class="wrap split">
    <div class="split-art">
      <figure class="sticker tilt-l">{img('trailer-panther-mowing')}</figure>
      <figure class="sticker tilt-r small">{img('truck-excavator-for-hire')}</figure>
    </div>
    <div class="split-copy">
      <p class="kicker g">Small business &amp; tradespeople</p>
      <h2>Get noticed</h2>
      <p>We have a lot of experience helping small business owners, sole traders and tradespeople develop their own brand, and giving professional advice about signage that will attract attention. Don&rsquo;t have a logo, or have an old worn one that needs a new life? We can design one with you.</p>
      <ul class="ticks">
        <li>{icon('check')}Signage for your business or workshop</li>
        <li>{icon('check')}Vehicle signage for cars, utes, vans, trucks, machinery and trailers</li>
        <li>{icon('check')}Corflute job-site signs</li>
        <li>{icon('check')}Uniforms, including hi-vis and PPE, to advertise your business all year round</li>
      </ul>
    </div>
  </div>
</section>

<section class="sec paper">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">Good to know</p>
      <h2>Vinyl, artwork &amp; installation</h2>
    </div>
    <div class="info-grid">
      <div class="info">
        <h3>Why vinyl?</h3>
        <p>Vinyl doesn&rsquo;t peel, crack, splinter or fade like paint, and it&rsquo;s removable with a little heat.</p>
        <p>Our intermediate signage vinyl has a minimum expected life of 2&ndash;5 years depending on weather and location. You can upgrade to a longer-lasting premium vinyl. We stock Avery and can order 3M, Oracal, Arlon and Hexis. <a href="faqs.html#colours">See the colour charts</a></p>
      </div>
      <div class="info">
        <h3>Your artwork</h3>
        <p>Bring your own design or examples of what you like, or we&rsquo;ll come up with ideas with you from our extensive image library.</p>
        <p>Signs and stickers are cut from solid-coloured vinyl in one to three colours, so designs can&rsquo;t include gradients or fades. Scalable files (.eps, .ai or .pdf) save time and money; other file types incur a small redraw fee.</p>
      </div>
      <div class="info">
        <h3>Installation &amp; warranty</h3>
        <p>We install at our Heddon Greta workshop or come to you in the Newcastle and Lower Hunter region. For other areas, please get in touch.</p>
        <p>Our installs carry a <strong>12-month replacement warranty</strong>: if the vinyl fails within 12 months, we replace it free. You can also install it yourself (self-installs aren&rsquo;t covered by the warranty).</p>
      </div>
    </div>
  </div>
</section>
''' + CTA
page('signs.html', 'Signs, Vehicle Graphics &amp; Stickers | The Vinyl Tree, Heddon Greta',
     'Shopfront and workshop signs, A-frames, Alumabond and corflute signs, vehicle lettering, boat names, car decals and wall stickers. Installed in Newcastle and the Lower Hunter.', signs)

# ---------------------------------------------------------------- CLOTHING
clothing = page_hero('Custom clothing', 'Custom T-shirts, polos &amp; hoodies',
  'Custom T-shirts and clothing all year round: business uniforms, club and community shirts, kids&rsquo; tees, winter wear and sports gear, with your design heat-pressed on.') + f'''
<section class="sec paper">
  <div class="wrap split">
    <div class="split-copy">
      <p class="kicker">Clothing we supply</p>
      <h2>Sizes for everyone</h2>
      <div class="size-tbl">
        <h3>T-shirts: adult (unisex) 2XS &ndash; 12/13XL</h3>
        <ul>
          <li><span>Black</span><b>up to 12/13XL</b></li>
          <li><span>Bottle, navy, white</span><b>up to 7XL</b></li>
          <li><span>All other colours</span><b>up to 5XL</b></li>
        </ul>
        <h3>Ladies&rsquo; sizes 6 &ndash; 24</h3>
        <ul>
          <li><span>Black</span><b>8 &ndash; 24</b></li>
          <li><span>White</span><b>6 &ndash; 20</b></li>
          <li><span>All other colours</span><b>8 &ndash; 20 (where available)</b></li>
        </ul>
      </div>
      <p>We can also order kids&rsquo; clothes, hi-vis workwear, classic workwear and winter wear. Our full clothing range is at <a href="https://www.jbswear.com.au" rel="noopener">jbswear.com.au</a>.</p>
    </div>
    <div class="split-art">
      <figure class="sticker tilt-r">{img('erica-general-store-polo')}</figure>
      <figure class="sticker tilt-l small">{img('alltek-hi-vis-shirt')}</figure>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">What we print</p>
      <h2>Uniforms to one-offs</h2>
    </div>
    <div class="cats">
      <div class="cat"><figure class="sticker">{img('bramble-farm-polo')}</figure><h3>Business &amp; uniform</h3><p>Polos, tees and hi-vis with your logo, phone and web address.</p></div>
      <div class="cat"><figure class="sticker">{img('lucys-crew-white-tee')}</figure><h3>Community &amp; causes</h3><p>Club, charity and awareness shirts for your crew.</p></div>
      <div class="cat"><figure class="sticker">{img('mr-personality-baby-tee')}</figure><h3>Kids &amp; babies</h3><p>Kids&rsquo; tees, and baby clothes you supply.</p></div>
      <div class="cat"><figure class="sticker">{img('cactus-hugger-tee')}</figure><h3>General &amp; funny</h3><p>Birthday, gag and one-off shirts. No minimum order.</p></div>
      <div class="cat"><figure class="sticker">{img('dyna-lowrider-hoodie')}</figure><h3>Winter wear</h3><p>Hoodies and jumpers with front and back designs.</p></div>
      <div class="cat"><figure class="sticker">{img('motocross-jersey-15')}</figure><h3>Racing &amp; sports</h3><p>Names and numbers on jerseys you supply.</p></div>
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap split rev">
    <div class="split-copy">
      <p class="kicker g">How it&rsquo;s made</p>
      <h2>Heat-pressed to last</h2>
      <p>We heat-press vinyl onto clothing, which permanently fuses it into the material. Our preferred heat transfer vinyls are Chemica and Siser, in a wide range of colours. <a class="lt" href="faqs.html#colours">See the colour chart</a></p>
      <a class="btn btn-lime" href="pricing.html">Clothing prices{icon('arrow')}</a>
    </div>
    <div class="split-art">
      <figure class="sticker tilt-l">{img('racing-shirt-stanton-731')}</figure>
      <figure class="sticker tilt-r small">{img('waterloo-cup-jumpers')}</figure>
    </div>
  </div>
</section>
''' + CTA
page('clothing.html', 'Custom T-shirts, Polos, Hoodies &amp; Uniforms | The Vinyl Tree',
     'Custom printed T-shirts, polos, hoodies, hi-vis and uniforms from Heddon Greta. Adult sizes 2XS to 12/13XL, ladies 6 to 24. Business, club, kids and sports clothing.', clothing)

# ---------------------------------------------------------------- PRICING
pricing = page_hero('Pricing', 'Pricing',
  'Clothing base prices, how stickers and signs are quoted, and our design service. Prices are subject to change with supplier increases.') + f'''
<section class="sec paper">
  <div class="wrap price-wrap">
    <div class="price-card">
      <h2>{icon('shirt')}Clothing</h2>
      <p class="small">Base prices. Unless noted, they include the clothing and a 1-colour design. They may vary with the style of clothing, the complexity of the design and the number of colours.</p>
      <table class="ptable">
        <caption class="sr">Clothing base prices</caption>
        <tbody>
          <tr><th scope="row">Kids T-shirts</th><td>$45</td></tr>
          <tr><th scope="row">Adult T-shirts</th><td>$50</td></tr>
          <tr><th scope="row">Long-sleeve T-shirts</th><td>$55</td></tr>
          <tr><th scope="row">Polo shirts <span>includes a small front pocket and back design</span></th><td>$55</td></tr>
          <tr><th scope="row">Hoodies <span>includes a 2-colour small front pocket and back design</span></th><td>$70</td></tr>
          <tr><th scope="row">Baby clothing <span>clothing supplied by you</span></th><td>$25</td></tr>
        </tbody>
      </table>
      <h3>Sporting clothing <span class="muted">(clothing supplied by you)</span></h3>
      <table class="ptable">
        <caption class="sr">Sporting clothing prices</caption>
        <tbody>
          <tr><th scope="row">Name and number in 1 colour</th><td>$25</td></tr>
          <tr><th scope="row">Name and number in 2 colours</th><td>$40</td></tr>
          <tr><th scope="row">Logos and other designs</th><td>Quote</td></tr>
        </tbody>
      </table>
      <p class="small">Workwear and hi-vis: please contact us for a quote.</p>
    </div>
    <div class="price-side">
      <div class="price-card alt">
        <h2>{icon('tag')}Stickers &amp; signs</h2>
        <p>The cost of stickers and signs depends on the size, the complexity of the design and the number of colours. Call or email with what you need and we&rsquo;ll give you a price.</p>
        <a class="btn btn-dark" href="{TEL}">{icon('phone')}Call {PHONE}</a>
      </div>
      <div class="price-card alt">
        <h2>{icon('scissors')}Design service</h2>
        <p class="rate"><b>$50</b> per hour</p>
        <p>The first half hour is free (terms and conditions apply based on artwork). After a chat about what you need, we send you some first design ideas and a quote to complete the design, with an estimate of the time it&rsquo;ll take. Depending on the complexity, a deposit may be needed before we continue.</p>
        <p>Up to 2 revisions of the original design are included before further design charges.</p>
      </div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap info-grid">
    <div class="info">
      <h3>Paying</h3>
      <p>Our preferred payment is direct deposit into our bank account (contact us for details). We also accept cash and all credit cards accepted by PayPal.</p>
    </div>
    <div class="info">
      <h3>Charities</h3>
      <p>Charities registered with the Australian Charities and Not-for-profits Commission (ACNC) may be eligible for a discount. Contact us for more info.</p>
    </div>
    <div class="info">
      <h3>Who owns the design</h3>
      <p>We keep ownership of all designs and elements created by The Vinyl Tree, and they mustn&rsquo;t be given to other signage, clothing or promotional companies without our permission. Designs can be purchased from us.</p>
    </div>
  </div>
</section>
''' + CTA
page('pricing.html', 'Prices: T-shirts, Polos, Hoodies &amp; Design | The Vinyl Tree',
     'The Vinyl Tree price list: kids T-shirts $45, adult T-shirts $50, polos $55, hoodies $70, sports names and numbers from $25, design service $50 an hour.', pricing)

# ---------------------------------------------------------------- GALLERY
CATS = [('vehicles', 'Vehicles &amp; boats'), ('signage', 'Business signage'), ('clothing', 'Clothing'), ('stickers', 'Stickers &amp; lettering')]
gal = ''
for key, label in CATS:
    items = [(n, a) for i, c, n, a in P if c == key]
    tiles = ''.join(f'<li><button class="tile" type="button" aria-label="Enlarge: {a}"><img class="g-img" src="images/work/{n}.jpg" alt="{a}"></button></li>' for n, a in items)
    gal += f'''<section class="gal-sec" id="{key}">
    <h2>{label} <span class="count">{len(items)}</span></h2>
    <ul class="gal">{tiles}</ul>
  </section>
'''
gallery = page_hero('Our work', 'Gallery',
  'A collection of our previous work. We happily cater to a broad range of people and groups, from tradies and shops to sports clubs and charities. Tap any photo to enlarge it.',
  '<ul class="jump">' + ''.join(f'<li><a href="#{k}">{l}</a></li>' for k, l in CATS) + '</ul>') + f'''
<div class="sec paper">
  <div class="wrap">
  {gal}
  </div>
</div>
<dialog class="viewer" aria-label="Photo viewer">
  <img src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" alt="">
  <p class="viewer-cap"></p>
  <button class="v-close" type="button" aria-label="Close">&times;</button>
  <button class="v-prev" type="button" aria-label="Previous photo">&lsaquo;</button>
  <button class="v-next" type="button" aria-label="Next photo">&rsaquo;</button>
</dialog>
''' + CTA
page('gallery.html', 'Gallery: Signs, Vehicle Graphics &amp; Clothing | The Vinyl Tree',
     f'{len(P)} photos of our work: vehicle lettering, boat names, shopfront and A-frame signs, printed uniforms, club hoodies and custom stickers.', gallery)

# ---------------------------------------------------------------- FAQS
faq = [
 ('What forms of payment do you accept?', '<p>Our preferred payment method is direct deposit into our bank account (please contact us for details). We also accept cash and all credit cards accepted by PayPal.</p>'),
 ('Why use vinyl instead of paint?', '<p>Vinyl doesn&rsquo;t peel, crack, splinter or fade, and it&rsquo;s removable.</p>'),
 ('Is the vinyl removable?', '<p><strong>Stickers and signs:</strong> yes. A little heat from a hairdryer or heat gun on low lets the vinyl come off easily. Clean any residue with a small amount of grease and wax remover (from any good auto store).</p><p><strong>Vinyl heat-pressed onto clothing:</strong> no. Heat pressing permanently fuses the vinyl into the material.</p>'),
 ('How long does the vinyl last?', '<p>According to the manufacturer of the intermediate vinyl we use for signage, the minimum expected life is 2&ndash;5 years, depending on weather conditions and location. It suits medium-term outdoor use. For an additional cost you can upgrade to a longer-lasting vinyl.</p>'),
 ('What colours are available?', '<p>There are many vinyl colours to choose from: see the <a href="#colours">colour charts</a> below. Shades can look slightly different on different screens.</p>'),
 ('Can I install the stickers and signs myself?', '<p>Yes. Lettering and graphics come pre-spaced and perfectly aligned, ready to apply to your window, door or vehicle. Most can easily be installed yourself, and we can give you advice and links to videos of the process. If you&rsquo;re not comfortable installing, we&rsquo;re happy to help. Please note that self-installation voids the 12-month warranty.</p>'),
 ('Do you install stickers and signs?', '<p>Yes, at our Heddon Greta workshop, or we can come to you in the Newcastle and Lower Hunter region. For other areas, please contact us.</p>'),
 ('What is the warranty?', '<p>We give a 12-month replacement warranty on signs and stickers that we install (not self-installs). If the vinyl fails within 12 months, we&rsquo;ll replace it free of charge. Failures after that aren&rsquo;t covered, but please contact us: depending on the issue, we may be able to suggest an easy fix.</p>'),
 ('Can I order online and have my stickers sent to me?', '<p>Yes. Contact us and we can add it to an online store for you.</p>'),
 ('Can I supply my own design, or can you create one?', '<p>Either. You can supply your own design, or examples of what you&rsquo;re looking for: email it, or bring it on a memory stick.</p><p>Designs can&rsquo;t include gradients or similar effects (like fade-outs): our signs and stickers are cut from solid-coloured vinyl, from one to three colours. If possible, send .eps, .ai or .pdf files, as these are scalable. That saves us time and you money. Other file types (.jpeg, .png, .bmp etc.) incur a small redraw fee.</p><p>No design yet? We&rsquo;re happy to sit down with you and come up with one. We have an extensive image library and can search for other images if needed.</p>'),
 ('Can I get a digital copy of the designs you make for me?', '<p>No. Custom designs created by The Vinyl Tree remain our intellectual property. This protects us against our designs being taken to other signage companies, or to someone with a vinyl cutter offering cheaper, substandard products. Designs can be purchased from us.</p>'),
 ('What about copyright?', '<p>We won&rsquo;t knowingly produce stickers or graphics that infringe copyright: trademarks, logos, licensed characters, sporting team logos and so on. If you can supply an original certified letter from the company giving you permission to use their trademark or logo, we&rsquo;ll happily make the stickers for you.</p>'),
 ('Do registered charities get a discount?', '<p>Charities registered with the Australian Charities and Not-for-profits Commission (ACNC) may be eligible for a discount. Please contact us for more info.</p>'),
]
faqs = page_hero('Questions', 'Frequently asked questions',
  'Answers to the questions we get asked most, plus our vinyl colour charts.') + f'''
<section class="sec paper">
  <div class="wrap narrow">
    <div class="faq">
      {''.join(f'<details><summary>{q}</summary>{a}</details>' for q, a in faq)}
    </div>
  </div>
</section>
<section class="sec" id="colours">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">Colour charts</p>
      <h2>Sign &amp; sticker vinyl colours</h2>
      <p>Examples of the colour charts for brands we stock. We can order more stock to suit your job, including 3M, Avery, Oracal, Arlon and Hexis vinyls. Colours may look slightly different on screen, so ask us if you&rsquo;re unsure.</p>
    </div>
    <div class="charts">
      <a class="chart" href="avery-500-colour-card.pdf"><span class="swatch-chip c1" aria-hidden="true"></span><b>5 year vinyl (intermediate)</b><span>Avery 500 colour card &middot; PDF, 584 KB</span></a>
      <a class="chart" href="avery-800-colour-card.pdf"><span class="swatch-chip c2" aria-hidden="true"></span><b>10 year vinyl (premium)</b><span>Avery 800 colour card &middot; PDF, 54 KB</span></a>
    </div>
    <div class="split htv">
      <div class="split-copy">
        <h2>T-shirt vinyl (HTV) colours</h2>
        <p>Our preferred heat transfer vinyls for clothing are Chemica and Siser. Here&rsquo;s the Chemica Hotmark colour range.</p>
      </div>
      <figure class="sticker chart-img"><img src="images/hotmark-htv-colour-chart.png" alt="Chemica Hotmark heat transfer vinyl colour chart showing about 50 colours"></figure>
    </div>
  </div>
</section>
''' + CTA
page('faqs.html', 'FAQs &amp; Vinyl Colour Charts | The Vinyl Tree, Heddon Greta',
     'Answers about vinyl life, removal, installing stickers yourself, our 12-month install warranty, artwork files, payment and charity discounts, plus vinyl colour charts.', faqs)

# ---------------------------------------------------------------- CONTACT
contact = page_hero('Contact', 'Contact us',
  'We&rsquo;re available by appointment, Monday to Friday. Please call to arrange a time at our place or yours, or send us a message below.') + f'''
<section class="sec paper">
  <div class="wrap contact">
    <div class="contact-info">
      <ul class="cards">
        <li><a href="{TEL}">{icon('phone')}<span><b>Phone</b>{PHONE}</span></a></li>
        <li><a href="mailto:{EMAIL}">{icon('mail')}<span><b>Email</b>{EMAIL}</span></a></li>
        <li><a href="{MAPS}" rel="noopener">{icon('pin')}<span><b>Workshop</b>7 Main Road, Heddon Greta NSW 2321<em>Get directions</em></span></a></li>
        <li><div>{icon('clock')}<span><b>Hours</b>By appointment, Monday to Friday</span></div></li>
      </ul>
      <figure class="sticker tilt-l">{img('the-vinyl-tree-fence-sign')}<figcaption>Our own sign: custom stickers, signs &amp; T-shirts.</figcaption></figure>
    </div>
    <div class="form-card">
      <h2>Send an enquiry</h2>
      <p class="small">Fields marked * are required.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <label for="f-topic">What are you interested in? *</label>
        <select id="f-topic" name="interest" required>
          <option value="">Choose one</option>
          <option>Custom T-shirts and clothing</option>
          <option>Custom vehicle graphics</option>
          <option>Custom stickers</option>
          <option>Signage</option>
          <option>Other</option>
        </select>
        <div class="two">
          <div><label for="f-first">First name *</label><input id="f-first" name="first-name" autocomplete="given-name" required></div>
          <div><label for="f-last">Last name</label><input id="f-last" name="last-name" autocomplete="family-name"></div>
        </div>
        <div class="two">
          <div><label for="f-email">Email *</label><input id="f-email" type="email" name="email" autocomplete="email" required></div>
          <div><label for="f-phone">Phone</label><input id="f-phone" type="tel" name="phone" autocomplete="tel"></div>
        </div>
        <label for="f-msg">Tell us about your job *</label>
        <textarea id="f-msg" name="message" rows="6" required></textarea>
        <button class="btn btn-lime btn-lg" type="submit">Send enquiry</button>
      </form>
    </div>
  </div>
</section>'''
page('contact.html', 'Contact The Vinyl Tree | 7 Main Road, Heddon Greta NSW',
     'Contact The Vinyl Tree in Heddon Greta: call 0404 481 040 or email thevinyltree@gmail.com. Open by appointment, Monday to Friday.', contact)

# ---------------------------------------------------------------- THANKS / 404
thanks = f'''<section class="page-hero tall">
  <div class="wrap">
    <p class="eyebrow">Message sent</p>
    <h1>Thanks, we&rsquo;ve got it</h1>
    <p class="lead">We&rsquo;ll get back to you soon. If it&rsquo;s urgent, give us a call on <a class="lt" href="{TEL}">{PHONE}</a>.</p>
    <div class="hero-btns"><a class="btn btn-lime" href="index.html">Back to home</a><a class="btn btn-ghost" href="gallery.html">See our work</a></div>
  </div>
</section>'''
page('thanks.html', 'Thanks for your enquiry | The Vinyl Tree', 'Thanks for contacting The Vinyl Tree. We will be in touch soon.', thanks)
nf = f'''<section class="page-hero tall">
  <div class="wrap">
    <p class="eyebrow">Error 404</p>
    <h1>That page has peeled off</h1>
    <p class="lead">We couldn&rsquo;t find the page you were after. Try one of these instead.</p>
    <div class="hero-btns"><a class="btn btn-lime" href="index.html">Home</a><a class="btn btn-ghost" href="gallery.html">Gallery</a><a class="btn btn-ghost" href="contact.html">Contact</a></div>
  </div>
</section>'''
page('404.html', 'Page not found | The Vinyl Tree', 'Sorry, that page could not be found on The Vinyl Tree website.', nf)

pages = ['', 'signs.html', 'clothing.html', 'pricing.html', 'gallery.html', 'faqs.html', 'contact.html']
open('site/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{DOMAIN}/{p}</loc></url>\n' for p in pages) + '</urlset>\n')
open('site/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n')
print('ok')

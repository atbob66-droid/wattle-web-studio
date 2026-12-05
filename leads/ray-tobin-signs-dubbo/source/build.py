#!/usr/bin/env python3
"""Generates leads/ray-tobin-signs-dubbo/site/*.html (Juno's build helper; not deployed)."""
import json, os, html
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
exec(open(os.path.join(HERE, '_icons.py')).read())
ICONS['bulb'] = '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>'
ICONS['magnet'] = '<path d="M6 3v8a6 6 0 0 0 12 0V3h-4v8a2 2 0 0 1-4 0V3z"/><path d="M6 7h4M14 7h4"/>'
ICONS['braille'] = '<circle cx="8" cy="6" r="1.6"/><circle cx="16" cy="6" r="1.6"/><circle cx="8" cy="12" r="1.6"/><circle cx="8" cy="18" r="1.6"/><circle cx="16" cy="18" r="1.6"/>'
ICONS['flag'] = '<path d="M4 21V4"/><path d="M4 4h13l-2 4 2 4H4"/>'
ICONS['hammer'] = '<path d="M14 4l6 6-3 3-6-6z"/><path d="M11 7L3 15l3 3 8-8"/>'
DOMAIN = 'https://raytobinsigns.com.au'
PHONE = '(02) 6884 2793'; TEL = 'tel:+61268842793'
MOB = '0418 638 138'; MTEL = 'tel:+61418638138'
EMAIL = 'ray@raytobinsigns.com.au'
HOURS = 'Mon–Fri 8:00am–5:30pm'
YEAR = 2026
IM = json.load(open(os.path.join(HERE, 'imgs.json')))
ALT = {f: a for f, a, sz in IM}; SIZE = {f: sz for f, a, sz in IM}
def img(f, lazy=True):
    w, h = SIZE[f]
    return f'<img src="images/{f}" alt="{html.escape(ALT[f])}" width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}>'

NAV = [('index.html', 'Home'), ('services.html', 'Services'), ('our-work.html', 'Our work'), ('about.html', 'About'), ('contact.html', 'Contact')]
def brand(link=True):
    inner = '<img src="images/giraffe.png" alt="" width="195" height="220"><span class="brand-text"><span class="brand-main">Ray Tobin <span>Signs</span></span><span class="brand-sub">Dubbo</span></span>'
    return f'<a class="brand" href="index.html" aria-label="Ray Tobin Signs, home">{inner}</a>' if link else f'<div class="brand">{inner}</div>'

def page(fname, title, desc, body, og_img='forty-winks-illuminated-signs.jpg', extra_head=''):
    url = DOMAIN + '/' + ('' if fname == 'index.html' else fname)
    nav = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == fname else ""}{" class=\"nav-cta\"" if h == "contact.html" else ""}>{t}</a></li>' for h, t in NAV)
    t = html.escape(title, quote=True); d = html.escape(desc, quote=True)
    ph = icon('phone', False).replace('<svg', '<svg width="14" height="14" style="vertical-align:-2px;fill:none;stroke:currentColor;stroke-width:2"')
    return f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/images/{og_img}">
<meta name="theme-color" content="#0f2a5c">
<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span>{HOURS}</span><a href="{TEL}">{ph} {PHONE}</a><a href="{MTEL}">{MOB}</a><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
<header class="site-header">
  <div class="wrap head-row">
    {brand()}
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span>Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main"><ul>{nav}</ul></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">{brand(False)}<p style="margin-top:1rem">Your complete sign service. Established 1984, locally manufactured in Dubbo, servicing the Orana region.</p></div>
      <div><h2>Contact</h2><ul>
        <li><a href="{TEL}">Phone {PHONE}</a></li><li><a href="{MTEL}">Mobile {MOB}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Unit 2 / 15 McKenzie Street, Dubbo NSW 2830</li><li>{HOURS}</li></ul></div>
      <div><h2>Pages</h2><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
    </div>
    <div class="foot-legal"><span>&copy; {YEAR} Ray Tobin Signs Pty Ltd</span><span>Dubbo, NSW</span></div>
  </div>
</footer>
<script src="script.js"></script>
</body>
</html>
'''
def write(f, s): open(os.path.join(SITE, f), 'w').write(s)
def cta(h='Need a sign?', t='Talk to Ray and the team about your signage design, manufacture and installation. Call, email or send us a message.'):
    return f'''<section class="section"><div class="wrap"><div class="cta">
  <div><h2>{h}</h2><p>{t}</p></div>
  <div class="btn-row"><a class="btn btn-primary" href="{TEL}">{icon('phone', False)} {PHONE}</a><a class="btn btn-ghost" href="contact.html">Get in touch {icon('arrow', False)}</a></div>
</div></div></section>'''

SERV = [
 ('bulb', 'Illuminated &amp; neon signs', 'Light up your shopfront or building with illuminated and neon signs.', 'forty-winks-illuminated-signs.jpg'),
 ('shop', 'Shop fronts', 'Fascias, awnings and shopfront signage that make your business stand out and help customers find you.', 'great-eastern-hotel-signs.jpg'),
 ('hammer', 'Signs built &amp; erected', 'Quality indoor and outdoor signs of any size, made in our Dubbo factory and installed by our team.', 'pylon-sign-installation.jpg'),
 ('print', 'Large format digital printing', 'Large format prints, like billboards, for marketing and promotion.', 'rex-billboard.jpg'),
 ('truck', 'Vehicle signage', 'We make cars, utes and work vehicles stand out.', 'ray-tobin-signs-ute.jpg'),
 ('sign', 'Metal &amp; 3D lettering', 'Signs made from aluminium, acrylic and stainless steel, including dimensional lettering.', 'abington-3d-lettering.jpg'),
]
SMALL = [
 ('flag', 'Banners', 'Banners for your marketing and promotional needs.'),
 ('pen', 'Engraved signs', 'Engraved signs, made in our Dubbo factory.'),
 ('warning', 'Safety signs', 'Safety signs to suit your requirements.'),
 ('braille', 'Braille signs', 'Signs in braille.'),
 ('print', 'Screen printing', 'Screen printing as part of our complete sign service.'),
 ('magnet', 'Fridge magnets', 'Promotional fridge magnets for your business.'),
]
serv_cards = ''.join(f'<a class="photo-card" href="services.html">{img(f)}<div><h3>{t}</h3><p>{d}</p></div></a>' for ic, t, d, f in SERV)

index_body = f'''
<section class="hero">
  <div class="wrap">
    <div>
      <span class="since">Dubbo &middot; Established 1984</span>
      <h1>Your complete <span class="hl">sign service</span></h1>
      <p class="lead">Ray Tobin Signs designs, manufactures and installs quality indoor and outdoor signs of any size, for small to large-scale clients throughout the Orana region.</p>
      <ul class="stats"><li>Locally manufactured</li><li>Design &middot; manufacture &middot; install</li><li>Illuminated &amp; neon</li></ul>
      <div class="btn-row"><a class="btn btn-primary" href="{TEL}">{icon('phone', False)} {PHONE}</a><a class="btn btn-ghost" href="contact.html">Ask for a quote {icon('arrow', False)}</a></div>
    </div>
    <div class="hero-photos">
      <figure class="big">{img('forty-winks-illuminated-signs.jpg', False)}</figure>
      <figure>{img('pylon-sign-installation.jpg', False)}</figure>
      <figure>{img('great-eastern-hotel-signs.jpg', False)}</figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap two-col wide-left">
    <div>
      <p class="eyebrow">Signs for every business</p>
      <h2>Make your brand stand out from the crowd</h2>
      <p>If you&rsquo;re trying to make your brand stand out from the crowd, or simply need your customers to find you, signage is the answer. We have been helping small to large-scale clients with their signage design, manufacture and installation throughout the Orana region for more than 30 years.</p>
      <p>From our factory in West Dubbo we are well equipped to meet the needs of businesses of all shapes and sizes. Our signwriters produce signs in aluminium, acrylic and stainless steel, as well as safety signs and even signs in braille. We make cars and shopfronts stand out, and can light up any building with neon signs.</p>
      <p class="note"><strong>We have the technology, and we know how to use it!</strong> From banners down to fridge magnets, we can meet all your marketing and promotional needs.</p>
    </div>
    <figure class="framed">{img('western-plains-windows-glass-building.jpg')}<figcaption>Building signage for Western Plains Windows &amp; Glass.</figcaption></figure>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">What we do</p><h2>Signage design, manufacture &amp; installation</h2></div>
    <div class="cards cards-3">{serv_cards}</div>
    <div class="btn-row"><a class="btn btn-dark" href="services.html">All our services {icon('arrow', False)}</a></div>
  </div>
</section>

<section class="section section-dark">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow" style="color:var(--gold)">Our work</p><h2>Signs around Dubbo and beyond</h2></div>
    <div class="strip">{img('bottle-shop-illuminated-sign.jpg')}{img('shopping-centre-kiosk-signs.jpg')}{img('tafe-dimensional-lettering.jpg')}{img('coles-shopfront-signs.jpg')}</div>
    <div class="btn-row"><a class="btn btn-primary" href="our-work.html">See more of our work {icon('arrow', False)}</a></div>
  </div>
</section>
{cta()}
'''
ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Ray Tobin Signs", "legalName": "Ray Tobin Signs Pty Ltd",
 "description": "Signwriters in Dubbo NSW: illuminated and neon signs, shop fronts, vehicle signage, large format digital printing, banners, safety and braille signs. Established 1984.",
 "url": DOMAIN + "/", "image": DOMAIN + "/images/forty-winks-illuminated-signs.jpg", "logo": DOMAIN + "/images/ray-tobin-signs-logo.png",
 "telephone": "+61 2 6884 2793", "email": EMAIL, "foundingDate": "1984", "areaServed": "Orana region, NSW",
 "address": {"@type": "PostalAddress", "streetAddress": "Unit 2 / 15 McKenzie Street", "addressLocality": "Dubbo", "addressRegion": "NSW", "postalCode": "2830", "addressCountry": "AU"},
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "17:30"}]}
write('index.html', page('index.html', 'Ray Tobin Signs | Signwriters in Dubbo, NSW since 1984',
  'Ray Tobin Signs, Dubbo: signage design, manufacture and installation since 1984. Illuminated and neon signs, shop fronts, vehicles, digital printing, banners and more.',
  index_body, extra_head='<script type="application/ld+json">\n' + json.dumps(ld, indent=1) + '\n</script>\n'))

def feature(f, eyebrow, h, p, flip=False):
    fig = f'<figure class="framed">{img(f)}<figcaption>{html.escape(ALT[f])}.</figcaption></figure>'
    txt = f'<div><p class="eyebrow">{eyebrow}</p><h2>{h}</h2><p>{p}</p></div>'
    return f'<div class="wrap two-col">{fig + txt if flip else txt + fig}</div>'
small_cards = ''.join(f'<div class="card">{icon(ic)}<h3>{t}</h3><p>{d}</p></div>' for ic, t, d in SMALL)
services_body = f'''
<section class="page-hero"><div class="wrap"><p class="eyebrow">Services</p><h1>Our services</h1>
<p class="lead">We design and manufacture signage to meet all your branding and marketing needs, and we install it too.</p></div></section>
<section class="section">{feature('bottle-shop-illuminated-sign.jpg', 'Illuminated &amp; neon signs', 'Light up your business', 'Illuminated signs and neon signs are among our specialities. We can light up any building, so your business is easy to find day and night.')}</section>
<section class="section section-alt">{feature('great-eastern-hotel-signs.jpg', 'Shop fronts', 'Shopfronts that stand out', 'Fascias, awnings and shopfront signs for shops, hotels and businesses of all shapes and sizes, to make your brand stand out from the crowd.', True)}</section>
<section class="section">{feature('pylon-sign-installation.jpg', 'Signs built &amp; erected', 'Made in Dubbo, installed by our team', 'We produce and install quality indoor and outdoor signs of any size or application, from our factory in West Dubbo. Our signwriters work in aluminium, acrylic and stainless steel.')}</section>
<section class="section section-alt">{feature('rex-billboard.jpg', 'Large format digital printing', 'Big, bold digital prints', 'Large format digital printing for billboards and banners: all your marketing and promotional needs.', True)}</section>
<section class="section">{feature('ray-tobin-signs-ute.jpg', 'Vehicle signage', 'Make your vehicles work for you', 'We make cars and work vehicles stand out, so your business is seen wherever you go.')}</section>
<section class="section section-alt"><div class="wrap">
  <div class="section-head"><p class="eyebrow">And also</p><h2>From banners down to fridge magnets</h2></div>
  <div class="cards">{small_cards}</div>
  <p class="note" style="margin-top:1.5rem">For firms with a national focus, we also provide consistent branding across locations.</p>
</div></section>
{cta('Tell us what you need', 'Whatever the sign, Ray and the team will help with the design, manufacture and installation.')}
'''
write('services.html', page('services.html', 'Signage Services | Ray Tobin Signs, Dubbo',
  'Illuminated and neon signs, shop fronts, signs built and erected, large format digital printing, vehicle signage, banners, engraved, safety and braille signs in Dubbo.',
  services_body, og_img='bottle-shop-illuminated-sign.jpg'))

gal = ''.join(f'<li><figure><a href="images/{f}" data-lightbox>{img(f)}</a><figcaption>{html.escape(a)}</figcaption></figure></li>' for f, a, sz in IM)
work_body = f'''
<section class="page-hero"><div class="wrap"><p class="eyebrow">Gallery</p><h1>Our work</h1>
<p class="lead">A selection of signs we have designed, made and installed. Tap any photo to see it larger.</p></div></section>
<section class="section"><div class="wrap"><ul class="gallery">{gal}</ul></div></section>
{cta('Like what you see?', 'Get in touch to talk about signage for your business.')}
'''
write('our-work.html', page('our-work.html', 'Our Work: Sign Gallery | Ray Tobin Signs, Dubbo',
  'Photos of signs by Ray Tobin Signs, Dubbo: illuminated and pylon signs, shopfronts, hotel signage, billboards, 3D lettering and vehicle signage.',
  work_body, og_img='great-eastern-hotel-signs.jpg'))

about_body = f'''
<section class="page-hero"><div class="wrap"><p class="eyebrow">About us</p><h1>Signwriters in Dubbo since 1984</h1>
<p class="lead">Old-fashioned, friendly service and a quality product, with the latest technology.</p></div></section>
<section class="section"><div class="wrap two-col wide-left">
  <div>
    <p>Ray Tobin Signs was established in 1984, back in the days when signwriting was a traditional art and signwriters used paint and brushes.</p>
    <p>Today we are called on to provide signs on a wide range of surfaces using computer-aided design, and we have a qualified team with a wide range of expertise and industry knowledge.</p>
    <p>While we now take advantage of the latest technology, one thing that hasn&rsquo;t changed over the years is Ray&rsquo;s insistence on providing our customers with old-fashioned, friendly service and a quality product.</p>
    <p>Ray and his team have one of the cleanest and tidiest workshops you will find.</p>
  </div>
  <figure class="framed">{img('abington-3d-lettering.jpg')}<figcaption>Metal 3D lettering.</figcaption></figure>
</div></section>
<section class="section section-alt"><div class="wrap"><div class="cards">
  <div class="card">{icon('brush')}<h3>Since 1984</h3><p>From paint and brushes to computer-aided design.</p></div>
  <div class="card">{icon('check')}<h3>Qualified team</h3><p>A wide range of expertise and industry knowledge.</p></div>
  <div class="card">{icon('pin')}<h3>Based in Dubbo</h3><p>We service the Orana region, and provide consistent branding for firms with a national focus.</p></div>
  <div class="card">{icon('hammer')}<h3>Locally manufactured</h3><p>Made in our factory in West Dubbo.</p></div>
</div></div></section>
{cta()}
'''
write('about.html', page('about.html', 'About Ray Tobin Signs | Dubbo Signwriters since 1984',
  'About Ray Tobin Signs: established in Dubbo in 1984, a qualified team offering old-fashioned, friendly service and quality signs across the Orana region.',
  about_body, og_img='abington-3d-lettering.jpg'))

contact_body = f'''
<section class="page-hero"><div class="wrap"><p class="eyebrow">Get in touch</p><h1>Contact us</h1>
<p class="lead">For more information, contact us by phone or email, or simply fill in the form. We look forward to hearing from you.</p></div></section>
<section class="section"><div class="wrap contact-grid">
  <div>
    <ul class="contact-list">
      <li>{icon('phone')}<div><strong>Phone</strong><a href="{TEL}">{PHONE}</a></div></li>
      <li>{icon('phone')}<div><strong>Mobile</strong><a href="{MTEL}">{MOB}</a></div></li>
      <li>{icon('mail')}<div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
      <li>{icon('pin')}<div><strong>Factory</strong>Unit 2 / 15 McKenzie Street, Dubbo NSW 2830</div></li>
      <li>{icon('clock')}<div><strong>Hours</strong>Monday to Friday, 8:00am to 5:30pm<br>After hours by appointment</div></li>
    </ul>
    <div class="findus"><p class="eyebrow" style="color:var(--gold)">Find us in West Dubbo</p><p class="findus-addr">Unit 2 / 15 McKenzie Street<br>Dubbo NSW 2830</p><a class="btn btn-primary" href="https://www.google.com/maps/dir/?api=1&amp;destination=15+McKenzie+Street+Dubbo+NSW+2830">{icon('pin', False)} Get directions</a></div>
  </div>
  <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
    <h2>Send us a message</h2>
    <input type="hidden" name="form-name" value="contact">
    <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
    <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
    <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
    <div class="field"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
    <div class="field"><label for="f-subject">Subject</label><input id="f-subject" name="subject" type="text"></div>
    <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" required></textarea></div>
    <button class="btn btn-primary" type="submit">Send message</button>
    <p class="small">We look forward to hearing from you soon.</p>
  </form>
</div></section>
'''
write('contact.html', page('contact.html', 'Contact Ray Tobin Signs | 15 McKenzie Street, Dubbo',
  'Contact Ray Tobin Signs in Dubbo: phone (02) 6884 2793, mobile 0418 638 138, email ray@raytobinsigns.com.au, or visit Unit 2 / 15 McKenzie Street.',
  contact_body))

for f, t, d, h, p in [('thanks.html', 'Message sent | Ray Tobin Signs', 'Thanks for contacting Ray Tobin Signs, Dubbo.', 'Thanks for your message', 'We&rsquo;ll be in touch soon. If it&rsquo;s urgent, call us on'),
                      ('404.html', 'Page not found | Ray Tobin Signs', 'This page could not be found on the Ray Tobin Signs website.', 'Sorry, that page isn&rsquo;t here', 'The page may have moved. Try the home page, or call us on')]:
    body = f'''<section class="section"><div class="wrap narrow center"><img class="big-mark" src="images/giraffe.png" alt="" width="195" height="220">
<h1>{h}</h1><p class="lead" style="margin-inline:auto">{p} <a href="{TEL}">{PHONE}</a>.</p>
<div class="btn-row" style="justify-content:center"><a class="btn btn-dark" href="index.html">Home</a><a class="btn btn-primary" href="our-work.html">See our work</a></div></div></section>'''
    out = page(f, t, d, body)
    if f == '404.html':
        out = out.replace('href="styles.css"', 'href="/styles.css"').replace('src="script.js"', 'src="/script.js"').replace('href="favicon.png"', 'href="/favicon.png"').replace('src="images/', 'src="/images/')
    write(f, out)
pages = ['', 'services.html', 'our-work.html', 'about.html', 'contact.html']
open(os.path.join(SITE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{DOMAIN}/{p}</loc></url>\n' for p in pages) + '</urlset>\n')
open(os.path.join(SITE, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n')
print('built')

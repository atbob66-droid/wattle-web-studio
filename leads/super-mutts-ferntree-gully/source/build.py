#!/usr/bin/env python3
"""Generates site/*.html for Super Mutts (shared header/footer). Run from repo root or anywhere."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
DOMAIN = 'https://www.supermutts.com.au'
PHONE = '(03) 9758 3458'; TEL = 'tel:+61397583458'
SMS = '0437 627 055'; SMSL = 'sms:+61437627055'
EMAIL = 'info@supermutts.com.au'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Super+Mutts+20+Alpine+Street+Ferntree+Gully+VIC+3156'
FB = 'https://www.facebook.com/supermuttsgrooming'
PDF = 'files/super-mutts-recurring-appointments-2027.pdf'

NAV = [('index.html', 'Home'), ('prices.html', 'Prices'), ('groomers.html', 'The groomers'),
       ('gallery.html', 'Gallery'), ('contact.html', 'Contact')]

I = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'sms': '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8M8 13h5"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'doc': '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
 'leaf': '<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><path d="M5 19 13 11"/>',
 'bag': '<path d="M5 8h14l-1 12H6z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
 'scale': '<path d="M4 20h16M6 20l1-9h10l1 9"/><path d="M12 11V6m-4 0h8"/>',
 'fb': '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8z"/>',
}
def ic(name, cls='i'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'

EYES = '<span class="peek" aria-hidden="true"><i></i><i></i><b></b></span>'

def scale(label=True):
    cls = ['XS', 'S', 'S/M', 'M', 'L', 'XL', 'Giant']
    kg = ['&lt;5', '5–10', '10–15', '15–20', '20–30', '30–40', '40+']
    cells = ''.join(f'<span><b>{c}</b>{k}<i> kg</i></span>' for c, k in zip(cls, kg))
    return f'<div class="scale" aria-hidden="true"><div class="ticks"></div><div class="marks">{cells}</div></div>'

def head(page, title, desc, extra_head=''):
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
<meta name="theme-color" content="#1a1a1a">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gabarito:wght@700;800&family=Mulish:wght@400;700&display=swap">
<link rel="stylesheet" href="styles.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><img src="images/super-mutts-logo-520.png" width="520" height="140" alt="Super Mutts, home"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{''.join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{t}</a></li>' for h, t in NAV)}</ul></nav>
    <a class="btn btn-dark head-cta" href="{TEL}">{ic('phone')}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
'''

def foot():
    return f'''</main>
<footer class="site-foot">
  <div class="wrap foot-in">
    <div class="f-brand">
      <img src="images/super-mutts-logo-light-520.png" width="520" height="140" alt="Super Mutts" loading="lazy">
      <p>The place for friendly dog loving people. Professional dog grooming and dog supplies in Ferntree Gully.</p>
    </div>
    <div>
      <h2 class="f-h">Visit &amp; book</h2>
      <ul class="f-list">
        <li>{ic('pin')}<a href="{MAPS}">20 Alpine Street,<br>Ferntree Gully VIC 3156</a></li>
        <li>{ic('phone')}<a href="{TEL}">{PHONE}</a></li>
        <li>{ic('sms')}<a href="{SMSL}">SMS {SMS}</a></li>
        <li>{ic('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul>
    </div>
    <div>
      <h2 class="f-h">Open</h2>
      <p class="f-hours">Tuesday to Saturday<br><strong>9am – 5pm</strong><br>Closed Sunday &amp; Monday</p>
      <p><a class="f-fb" href="{FB}">{ic('fb')}Super Mutts on Facebook</a></p>
    </div>
  </div>
  <div class="wrap f-base"><p>© 2026 Super Mutts, Ferntree Gully</p><nav aria-label="Footer"><a href="prices.html">Prices</a><a href="groomers.html">The groomers</a><a href="gallery.html">Gallery</a><a href="contact.html">Contact</a></nav></div>
</footer>
<div class="callbar"><a href="{TEL}">{ic('phone')}Call to book</a><a href="{SMSL}">{ic('sms')}SMS us</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''

# ---------------- price data (exactly from price-guide.html) ----------------
SIZES = [('Extra Small', 'Under 5kg'), ('Small', '5–10kg'), ('Small/Med', '10–15kg'), ('Medium', '15–20kg'),
         ('Large', '20–30kg'), ('X Large', '30–40kg'), ('Giant', 'Over 40kg')]
SERV = [
 ('wash-short', 'Wash &amp; Dry: short hair', [30, 35, 45, 55, 65, 70, 85]),
 ('wash-long', 'Wash &amp; Dry: long hair', [55, 60, 65, 75, 90, 100, 115]),
 ('wash-double', 'Wash &amp; Dry: double coat', [75, 85, 95, 110, 125, 140, 170]),
 ('tidy', 'Tidy Up', [70, 75, 85, 95, 110, 120, 140]),
 ('short', 'Short Clip', [85, 90, 100, 110, 130, 150, 170]),
 ('teddy', 'Teddy Bear', [95, 100, 120, 130, 150, 170, 190]),
]

import re as _re
def _webp(m):
    stem = m.group(2)
    return m.group(1) + (stem + '.webp' if os.path.exists(os.path.join(SITE, 'images', stem + '.webp')) else m.group(2) + m.group(3)) + '"'
def write(name, html):
    html = _re.sub(r'(src="images/)([\w-]+)(\.(?:jpg|png))"', _webp, html)
    with open(os.path.join(SITE, name), 'w') as f:
        f.write(html)

def pic(src, alt, w, h, cls=''):
    return f'<img src="images/{src}" alt="{alt}" width="{w}" height="{h}"' + (f' class="{cls}"' if cls else '') + '>'

# ---------------- index ----------------
jsonld = {
 "@context": "https://schema.org", "@type": "PetStore", "name": "Super Mutts",
 "description": "Professional dog grooming by Carolyn Mathew and team, plus dog food, treats, toys and natural Australian-made shampoos.",
 "url": DOMAIN + "/", "telephone": "+61 3 9758 3458", "email": EMAIL,
 "image": DOMAIN + "/images/og-image.jpg", "logo": DOMAIN + "/images/super-mutts-logo.png",
 "address": {"@type": "PostalAddress", "streetAddress": "20 Alpine Street", "addressLocality": "Ferntree Gully",
             "addressRegion": "VIC", "postalCode": "3156", "addressCountry": "AU"},
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
     "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "09:00", "closes": "17:00"}],
 "sameAs": [FB],
}
idx = head('index.html', 'Super Mutts | Dog Grooming &amp; Dog Supplies, Ferntree Gully',
  'Professional dog grooming by Carolyn Mathew and team at 20 Alpine Street, Ferntree Gully. Natural Aussie-made products, open Tuesday to Saturday. Call (03) 9758 3458.',
  '<script type="application/ld+json">' + json.dumps(jsonld) + '</script>\n')
idx += f'''<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-txt">
      <p class="eyebrow">Dog grooming &amp; supplies · Ferntree Gully</p>
      <h1>The place for friendly dog loving people</h1>
      <p class="lead">Professional dog grooming by Carolyn Mathew and team, with gentle, natural, Aussie-made products. <strong>Now taking on new clients.</strong></p>
      <div class="cta-row">
        <a class="btn btn-teal btn-lg" href="{TEL}">{ic('phone')}<span>Call {PHONE}</span></a>
        <a class="btn btn-line btn-lg" href="prices.html">See prices{ic('arrow')}</a>
      </div>
      <ul class="hero-facts">
        <li>{ic('clock')}Open Tue–Sat, 9am–5pm</li>
        <li>{ic('pin')}20 Alpine Street, Ferntree Gully</li>
        <li>{ic('sms')}Or SMS <a href="{SMSL}">{SMS}</a></li>
      </ul>
    </div>
    <figure class="hero-pic">
      {EYES}
      <div class="frame">{pic('rikki-maltese-teddy-bear-clip.jpg', 'Rikki, a Maltese cross, freshly groomed in a teddy bear clip with a tartan bow tie', 600, 800)}</div>
      <figcaption><b>Rikki</b> Maltese x · Teddy bear clip</figcaption>
    </figure>
  </div>
</section>
{scale()}
<section class="menu-sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">The groom menu</p>
      <h2>From a quick wash to a full teddy bear trim</h2>
      <p>Prices go by your dog’s weight and coat. An exact quote is given on the day, once we’ve had a look at your dog’s coat.</p>
    </div>
    <ol class="menu">
      <li><div><h3>Wash &amp; Dry</h3><p>Nail clipping, ear clean, a warm bath with suitable shampoo and a blow dry with warm air.</p></div><p class="from">from <b>$30</b></p></li>
      <li><div><h3>Tidy Up</h3><p>Between full grooms: trimming around the fringe, eyes, hygiene, feet and pads. Nothing off the rest of the body.</p></div><p class="from">from <b>$70</b></p></li>
      <li><div><h3>Short Clip</h3><p>Full clip with up to 13mm of hair left. Great for warmer months or easy maintenance, and we still style the face so they look cute.</p></div><p class="from">from <b>$85</b></p></li>
      <li><div><h3>Teddy Bear</h3><p>A cute, stylish trim: fluffy body and legs, or a short body with fluffy legs. Needs a coat in reasonably good condition.</p></div><p class="from">from <b>$95</b></p></li>
      <li><div><h3>Nails &amp; ears</h3><p>Nail clipping on its own, or a gentle ear clean with PAW Blackmores ear cleaner.</p></div><p class="from">from <b>$15</b></p></li>
    </ol>
    <a class="btn btn-teal" href="prices.html">Find the price for your dog’s weight{ic('arrow')}</a>
  </div>
</section>
<section class="ba-sec">
  <div class="wrap ba-in">
    <div class="ba-txt">
      <p class="eyebrow">Before &amp; after</p>
      <h2>Archie came in shaggy. He went home a Westie again.</h2>
      <p>If you’ve seen a clip or style you like, Carolyn has more than likely done it before and can help you get that look.</p>
      <a class="txt-link" href="gallery.html">See more groomed dogs{ic('arrow')}</a>
    </div>
    <div class="ba-pair">
      <figure>{pic('archie-westie-before.jpg', 'Archie, a West Highland White Terrier, before his groom with a long shaggy coat', 1066, 800)}<figcaption>Before</figcaption></figure>
      <figure>{pic('archie-westie-after.jpg', 'Archie after his groom, neatly clipped', 1066, 800)}<figcaption>After</figcaption></figure>
    </div>
  </div>
</section>
<section class="carolyn-sec">
  <div class="wrap car-in">
    <figure class="car-pic">{EYES}<div class="frame">{pic('harry-pugalier-undercoat-removed.jpg', 'Harry, a Pugalier, sitting on the grooming table next to the big pile of undercoat removed from his coat', 1066, 800)}</div><figcaption><b>Harry</b> Pugalier · undercoat removed</figcaption></figure>
    <div class="car-txt">
      <p class="eyebrow">Meet your groomer</p>
      <h2>Carolyn Mathew, owner and head groomer</h2>
      <p>Carolyn has been a professional dog groomer for over 15 years. She started in a busy rural clinic, doing everything from shaving down the farm dog to perfect breed clips, then groomed in clinics in Ormond and Prahran before taking over Super Mutts.</p>
      <p>Most importantly, she’s one of the biggest dog lovers you’ll ever meet, and loves working with dogs no matter how difficult they can be at times.</p>
      <a class="txt-link" href="groomers.html">More about Carolyn{ic('arrow')}</a>
    </div>
  </div>
</section>
<section class="shop-sec">
  <div class="wrap shop-in">
    <div class="shop-txt">
      <p class="eyebrow">In the shop</p>
      <h2>Natural, Aussie-made products, on the dog and on the shelf</h2>
      <ul class="ticks-list">
        <li>{ic('leaf')}<span>Shampoo, conditioner and cologne by <b>Smiley Dog</b>, made in Mentone, Victoria, including an all-natural flea shampoo.</span></li>
        <li>{ic('leaf')}<span>Shampoo by <b>Melanie Newman</b>, also made here in Australia.</span></li>
        <li>{ic('leaf')}<span>Gentle ear cleaner made in Australia by <b>PAW Blackmores</b>.</span></li>
        <li>{ic('bag')}<span>Most of these can be bought in store to use at home, along with quality food, treats, toys and other essentials for man’s best friend.</span></li>
      </ul>
    </div>
    <figure class="shop-pic">{pic('chewy-australian-shepherd-shop.jpg', 'Chewy, an Australian Shepherd, standing in the Super Mutts shop in front of shelves of dog food and treats', 874, 800)}<figcaption><b>Chewy</b> Australian Shepherd, checking out the shelves</figcaption></figure>
  </div>
</section>
<section class="recur-sec">
  <div class="wrap recur-in">
    {ic('doc', 'recur-ic')}
    <div>
      <h2>Recurring appointments for 2027</h2>
      <p>Want the same spot every few weeks? Fill in a recurring appointments form: pick how often, your preferred days (Tuesday to Saturday) and times. Forms are in store too.</p>
    </div>
    <a class="btn btn-dark" href="{PDF}">{ic('doc')}Download the form (PDF, 133 KB)</a>
  </div>
</section>
<section class="visit-sec">
  <div class="wrap visit-in">
    <div>
      <p class="eyebrow">Visit us</p>
      <h2>20 Alpine Street, Ferntree Gully</h2>
      <p>To book your dog in, call <a href="{TEL}">{PHONE}</a> or SMS <a href="{SMSL}">{SMS}</a>.</p>
      <div class="cta-row">
        <a class="btn btn-teal" href="{TEL}">{ic('phone')}Call to book</a>
        <a class="btn btn-line" href="{MAPS}">{ic('pin')}Get directions</a>
      </div>
    </div>
    <div class="hours-card">
      <h3>{ic('clock')}Opening hours</h3>
      <table class="hours"><tbody>
        <tr class="off"><th scope="row">Monday</th><td>Closed</td></tr>
        <tr><th scope="row">Tuesday</th><td>9am – 5pm</td></tr>
        <tr><th scope="row">Wednesday</th><td>9am – 5pm</td></tr>
        <tr><th scope="row">Thursday</th><td>9am – 5pm</td></tr>
        <tr><th scope="row">Friday</th><td>9am – 5pm</td></tr>
        <tr><th scope="row">Saturday</th><td>9am – 5pm</td></tr>
        <tr class="off"><th scope="row">Sunday</th><td>Closed</td></tr>
      </tbody></table>
    </div>
  </div>
</section>
'''
write('index.html', idx + foot())

# ---------------- prices ----------------
def page_hero(eyebrow, h1, lead):
    return f'''<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>
'''
picker = ''.join(
  f'<button type="button" class="pick" data-i="{i}" aria-pressed="{"true" if i == 1 else "false"}"><b>{n.replace("X Large", "X&nbsp;Large")}</b><span>{k.replace("Under ", "&lt;&nbsp;").replace("Over ", "&gt;&nbsp;")}</span></button>'
  for i, (n, k) in enumerate(SIZES))
def card_rows(i):
    return ''.join(f'<li><span>{lab}</span><b data-s="{key}">From ${vals[i]}</b></li>' for key, lab, vals in SERV)
data_js = json.dumps({key: vals for key, lab, vals in SERV})
pr = head('prices.html', 'Price Guide | Super Mutts Dog Grooming, Ferntree Gully',
  'Dog grooming prices by weight at Super Mutts, Ferntree Gully: wash & dry from $30, tidy up from $70, short clip from $85, teddy bear from $95, nails from $15.')
pr += page_hero('Price guide', 'Grooming prices by your dog’s weight',
  'Here at Super Mutts we only use natural and Aussie-made products. Prices below are a guide: an exact quote is given on the day, once we’ve assessed your dog’s coat.')
pr += f'''<section class="pick-sec">
  <div class="wrap">
    <div class="pick-panel">
      {EYES}
      <h2 id="pick-h">How much does your dog weigh?</h2>
      <div class="picker" role="group" aria-labelledby="pick-h">{picker}</div>
      <div class="pick-out" aria-live="polite">
        <p class="pick-for">Prices for a <b id="pick-name">Small</b> dog <span class="kg">(<span id="pick-kg">5–10kg</span>)</span></p>
        <ul class="pick-list" id="pick-list">{card_rows(1)}</ul>
        <p class="pick-note">Long hair and double coat prices include brushing; trimming feet, feathers and so on is extra. Nail clipping and ear cleaning are included in every Wash &amp; Dry.</p>
      </div>
    </div>
  </div>
</section>
<script>window.SM_PRICES={data_js};window.SM_SIZES={json.dumps(SIZES)};</script>
<section class="svc-sec">
  <div class="wrap">
    <div class="svc">
      <div class="svc-txt"><h2>Wash &amp; Dry</h2><p>Nail clipping, ear clean, a warm bath with suitable shampoo and a blow dry with warm air.</p><p class="small">Long hair and double coat include brushing. Plus extra for trimming feet, feathers etc. Removing tangles, matts and undercoat costs an extra $20 per 15-minute block.</p></div>
      <div class="tbl-wrap" tabindex="0" role="region" aria-label="Wash and dry prices"><table class="ptable">
        <thead><tr><th scope="col">Size</th><th scope="col">Short hair</th><th scope="col">Long hair</th><th scope="col">Double coat</th></tr></thead>
        <tbody>{''.join(f'<tr data-i="{i}"><th scope="row">{n}<span>{k}</span></th><td>From ${SERV[0][2][i]}</td><td>From ${SERV[1][2][i]}</td><td>From ${SERV[2][2][i]}</td></tr>' for i, (n, k) in enumerate(SIZES))}</tbody>
      </table></div>
    </div>
    <div class="svc">
      <div class="svc-txt"><h2>Tidy Up · Short Clip · Teddy Bear</h2>
        <p><b>Tidy Up:</b> suitable between full groom appointments for a great look all year round. Trimming around the fringe, eyes, hygiene, feet and pads. Nothing off the rest of the body.</p>
        <p><b>Short Clip:</b> full clipping with up to 13mm of hair left. Suitable for the warmer months or just for easy maintenance. We still style the face so they look cute.</p>
        <p><b>Teddy Bear:</b> a cute and stylish trim that leaves a fluffy body and legs, or a short body with fluffy legs. Suitable for cooler months, or for any dog that likes to look good all year round. This trim requires a coat in reasonably good condition.</p>
      </div>
      <div class="tbl-wrap" tabindex="0" role="region" aria-label="Tidy up, short clip and teddy bear prices"><table class="ptable">
        <thead><tr><th scope="col">Size</th><th scope="col">Tidy Up</th><th scope="col">Short Clip</th><th scope="col">Teddy Bear</th></tr></thead>
        <tbody>{''.join(f'<tr data-i="{i}"><th scope="row">{n}<span>{k}</span></th><td>From ${SERV[3][2][i]}</td><td>From ${SERV[4][2][i]}</td><td>From ${SERV[5][2][i]}</td></tr>' for i, (n, k) in enumerate(SIZES))}</tbody>
      </table></div>
    </div>
    <div class="svc svc-small">
      <div class="mini"><h2>Nail clipping</h2>
        <table class="ptable plain"><tbody><tr><th scope="row">Small</th><td>$15</td></tr><tr><th scope="row">Medium</th><td>$17.50</td></tr><tr><th scope="row">Large</th><td>$20</td></tr><tr><th scope="row">Giant</th><td>$22.50</td></tr></tbody></table>
        <p class="small">Difficult dog: extra cost depends on the degree of difficulty, usually $5 extra.</p></div>
      <div class="mini"><h2>Ear cleaning</h2><p class="big-price">$15</p><p>We only use gentle ear cleaner by PAW Blackmores.</p></div>
      <div class="mini"><h2>Tangles &amp; matts</h2><p class="big-price">$20 <small>per 15 min</small></p><p>Removing tangles, matts and undercoat costs extra, in 15-minute blocks.</p></div>
    </div>
  </div>
</section>
<section class="notes-sec">
  <div class="wrap notes-in">
    <h2>Good to know before you book</h2>
    <ul class="notes">
      <li>All prices are based on a correct, well-maintained coat type. If your dog’s coat is matted there may be additional charges.</li>
      <li>If your dog has fleas, please let us know when you book them in. Extra charges may apply.</li>
      <li>If your dog has any type of worms, including ringworm, please see a vet first before grooming.</li>
      <li>An exact quote is given on the day of your dog’s groom, once we assess your dog’s coat condition.</li>
    </ul>
    <a class="btn btn-teal" href="{TEL}">{ic('phone')}Book on {PHONE}</a>
  </div>
</section>
'''
write('prices.html', pr + foot())

# ---------------- groomers ----------------
gr = head('groomers.html', 'The Groomers | Carolyn Mathew at Super Mutts, Ferntree Gully',
  'Meet Carolyn Mathew, owner and head groomer at Super Mutts in Ferntree Gully: a professional dog groomer for over 15 years, from farm dogs to perfect breed clips.')
gr += page_hero('The groomers', 'Meet Carolyn Mathew',
  'Owner and head groomer at Super Mutts, and one of the biggest dog lovers you will ever meet.')
gr += f'''<section class="bio-sec">
  <div class="wrap bio-in">
    <div class="bio-txt">
      <p class="dropcap">Carolyn Mathew has worked as a professional dog groomer for over 15 years. She began in a busy rural clinic, which involved everything from shaving down the farm dog to perfect breed clips, and earned a reputation locally as an extremely competent groomer.</p>
      <p>She moved back to Melbourne, where she groomed successfully in clinics in Ormond and Prahran. After working at Super Mutts, she’s now proud to be the owner and head groomer.</p>
      <p>If you have seen a clip or style you like, Carolyn has more than likely had experience with it and can help achieve that look.</p>
      <blockquote>Most importantly, Carolyn is one of the biggest dog lovers you will ever meet, and absolutely loves working with dogs no matter how difficult they can be at times. Rest assured your best friend is in fantastic hands.</blockquote>
    </div>
    <aside class="path" aria-label="Carolyn's grooming background">
      <h2>Carolyn’s path</h2>
      <ol>
        <li><b>Rural clinic</b><span>Farm dogs to perfect breed clips</span></li>
        <li><b>Ormond &amp; Prahran</b><span>Grooming in Melbourne clinics</span></li>
        <li><b>Super Mutts</b><span>Owner and head groomer, Ferntree Gully</span></li>
      </ol>
      <p class="path-yrs"><b>15+</b> years grooming</p>
    </aside>
  </div>
</section>
<section class="strip-sec" aria-label="A few of Carolyn's grooms">
  <div class="wrap strip">
    <figure>{pic('meka-st-bernard.jpg', 'Meka the St Bernard lying on the salon floor after a groom, with a border collie friend', 600, 800)}<figcaption><b>Meka</b> St Bernard</figcaption></figure>
    <figure>{pic('elle-miniature-schnauzer.jpg', 'Elle, a Miniature Schnauzer, in a breed standard clip on the grooming table', 1066, 800)}<figcaption><b>Elle</b> Breed standard clip</figcaption></figure>
    <figure>{pic('yuki-brussels-griffon.jpg', 'Yuki, a Brussels Griffon, in a short clip with breed standard face', 464, 800)}<figcaption><b>Yuki</b> Breed standard face</figcaption></figure>
  </div>
</section>
<section class="recur-sec">
  <div class="wrap recur-in">
    {ic('phone', 'recur-ic')}
    <div><h2>Book your dog in with Carolyn</h2><p>Call <a href="{TEL}">{PHONE}</a> or SMS <a href="{SMSL}">{SMS}</a>. Open Tuesday to Saturday, 9am to 5pm.</p></div>
    <a class="btn btn-dark" href="{TEL}">{ic('phone')}Call to book</a>
  </div>
</section>
'''
write('groomers.html', gr + foot())

# ---------------- gallery ----------------
GAL = [
 ('rikki-maltese-teddy-bear-clip.jpg', 600, 800, 'Rikki', 'Maltese x', 'Teddy bear clip', 'Rikki, a Maltese cross in a teddy bear clip with a bow tie'),
 ('marley-cavoodle-anime-head.jpg', 953, 800, 'Marley', 'Cavoodle', 'Short clip with anime head', 'Marley, a Cavoodle with a short clipped body and a fluffy anime-style head'),
 ('chloe-maltese-short-clip.jpg', 600, 800, 'Chloe', 'Malt x', 'Short clip with fluffy legs', 'Chloe, a Maltese cross in a short clip with fluffy legs, on an orange mat'),
 ('penny-spoodle.jpg', 600, 800, 'Penny', 'Spoodle', 'Short face with long ears', 'Penny, a Spoodle with a short face and long ears'),
 ('harry-pugalier-undercoat-removed.jpg', 1066, 800, 'Harry', 'Pugalier', 'Removed undercoat', 'Harry, a Pugalier, beside the pile of undercoat removed from his coat'),
 ('elle-miniature-schnauzer.jpg', 1066, 800, 'Elle', 'Miniature Schnauzer', 'Breed standard clip', 'Elle, a Miniature Schnauzer in a breed standard clip'),
 ('yuki-brussels-griffon.jpg', 464, 800, 'Yuki', 'Brussels Griffon', 'Short clip with breed standard face', 'Yuki, a Brussels Griffon in a short clip with a breed standard face'),
 ('meka-st-bernard.jpg', 600, 800, 'Meka', 'St Bernard', '', 'Meka the St Bernard lying on the salon floor with a border collie friend'),
 ('chewy-australian-shepherd-shop.jpg', 874, 800, 'Chewy', 'Australian Shepherd', '', 'Chewy, an Australian Shepherd, standing in the shop'),
]
cards = ''.join(f'<li><figure>{pic(s, a, w, h)}<figcaption><b>{n}</b> {b}' + (f'<span>{c}</span>' if c else '') + '</figcaption></figure></li>' for s, w, h, n, b, c, a in GAL)
ga = head('gallery.html', 'Gallery | Dogs Groomed at Super Mutts, Ferntree Gully',
  'Photos of dogs groomed at Super Mutts in Ferntree Gully: teddy bear clips, short clips, breed standard clips and before and after grooms.')
ga += page_hero('Gallery', 'A few of our happy customers',
  'Teddy bears, short clips, breed standard trims and some impressive before and afters. If we’ve groomed your dog, you might see them on our Facebook page.')
ga += f'''<section class="pairs-sec">
  <div class="wrap pairs">
    <div class="pair">
      <h2><b>Archie</b> West Highland White Terrier</h2>
      <div class="ba-pair">
        <figure>{pic('archie-westie-before.jpg', 'Archie the Westie before his groom, with a long shaggy coat', 1066, 800)}<figcaption>Before</figcaption></figure>
        <figure>{pic('archie-westie-after.jpg', 'Archie the Westie after his groom, neatly clipped', 1066, 800)}<figcaption>After</figcaption></figure>
      </div>
    </div>
    <div class="pair">
      <h2><b>Spike</b> Chinese Crested (hairless)</h2>
      <div class="ba-pair">
        <figure>{pic('spike-chinese-crested-before.jpg', 'Spike the Chinese Crested before his groom, with long straggly hair', 1066, 800)}<figcaption>Before</figcaption></figure>
        <figure>{pic('spike-chinese-crested-after.jpg', 'Spike the Chinese Crested after his groom, clean and tidy with fluffy ears and feet', 1066, 800)}<figcaption>After</figcaption></figure>
      </div>
    </div>
  </div>
</section>
<section class="gal-sec">
  <div class="wrap">
    <ul class="gal">{cards}</ul>
    <p class="gal-more">For the latest photos, <a href="{FB}">visit our Facebook page</a>.</p>
  </div>
</section>
'''
write('gallery.html', ga + foot())

# ---------------- contact ----------------
co = head('contact.html', 'Contact &amp; Bookings | Super Mutts, Ferntree Gully',
  'Book a dog groom at Super Mutts, 20 Alpine Street, Ferntree Gully: call (03) 9758 3458 or SMS 0437 627 055. Open Tuesday to Saturday, 9am to 5pm.')
co += page_hero('Contact', 'Book a groom', 'To make a booking for your dog, please call or send an SMS. For any other enquiries, use the form below.')
co += f'''<section class="contact-sec">
  <div class="wrap contact-in">
    <div class="c-info">
      <a class="c-big" href="{TEL}">{ic('phone')}<span><small>Call to book</small>{PHONE}</span></a>
      <a class="c-big" href="{SMSL}">{ic('sms')}<span><small>Or SMS</small>{SMS}</span></a>
      <div class="c-block">
        <h2>{ic('pin')}Our shop</h2>
        <p>20 Alpine Street<br>Ferntree Gully VIC 3156</p>
        <p><a class="txt-link" href="{MAPS}">Get directions{ic('arrow')}</a></p>
      </div>
      <div class="c-block">
        <h2>{ic('mail')}Email</h2>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
      <div class="c-block">
        <h2>{ic('clock')}Opening hours</h2>
        <table class="hours"><tbody>
          <tr class="off"><th scope="row">Monday</th><td>Closed</td></tr>
          <tr><th scope="row">Tuesday – Saturday</th><td>9am – 5pm</td></tr>
          <tr class="off"><th scope="row">Sunday</th><td>Closed</td></tr>
        </tbody></table>
      </div>
      <div class="c-block">
        <h2>{ic('doc')}Recurring appointments 2027</h2>
        <p><a href="{PDF}">Download the request form (PDF, 133 KB)</a>, or pick one up in store.</p>
      </div>
    </div>
    <div class="form-card">
      {EYES}
      <h2>Send us an enquiry</h2>
      <p class="small">* Indicates required field</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="row2">
          <div class="field"><label for="f-first">First name *</label><input id="f-first" name="first-name" autocomplete="given-name" required></div>
          <div class="field"><label for="f-last">Last name *</label><input id="f-last" name="last-name" autocomplete="family-name" required></div>
        </div>
        <div class="field"><label for="f-email">Email *</label><input id="f-email" type="email" name="email" autocomplete="email" required></div>
        <div class="field"><label for="f-phone">Phone number *</label><input id="f-phone" type="tel" name="phone" autocomplete="tel" required></div>
        <div class="field"><label for="f-dog">Your dog’s name, breed and rough weight</label><input id="f-dog" name="dog"></div>
        <div class="field"><label for="f-msg">Comment *</label><textarea id="f-msg" name="comment" rows="5" required></textarea></div>
        <button class="btn btn-teal btn-lg" type="submit">Send enquiry</button>
      </form>
    </div>
  </div>
</section>
'''
write('contact.html', co + foot())

# ---------------- thanks / 404 ----------------
th = head('thanks.html', 'Thanks for your enquiry | Super Mutts', 'Thanks for getting in touch with Super Mutts in Ferntree Gully. We will get back to you soon.')
th += f'''<section class="page-hero msg">
  <div class="wrap">{EYES}
    <p class="eyebrow">Message sent</p>
    <h1>Thanks! We’ll be in touch soon.</h1>
    <p class="lead">To book a groom straight away, call <a href="{TEL}">{PHONE}</a> or SMS <a href="{SMSL}">{SMS}</a>. We’re open Tuesday to Saturday, 9am to 5pm.</p>
    <div class="cta-row"><a class="btn btn-teal" href="index.html">Back to home</a><a class="btn btn-line" href="prices.html">See prices</a></div>
  </div>
</section>
'''
write('thanks.html', th + foot())
nf = head('404.html', 'Page not found | Super Mutts', 'Sorry, that page could not be found. Visit the Super Mutts home page, price guide or contact page.')
nf += f'''<section class="page-hero msg">
  <div class="wrap">{EYES}
    <p class="eyebrow">Error 404</p>
    <h1>This page has wandered off</h1>
    <p class="lead">Sorry, we couldn’t find that page. Try one of these instead, or call us on <a href="{TEL}">{PHONE}</a>.</p>
    <div class="cta-row"><a class="btn btn-teal" href="index.html">Home</a><a class="btn btn-line" href="prices.html">Prices</a><a class="btn btn-line" href="contact.html">Contact</a></div>
  </div>
</section>
'''
write('404.html', nf + foot())

# sitemap / robots
pages = ['', 'prices.html', 'groomers.html', 'gallery.html', 'contact.html']
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      ''.join(f'  <url><loc>{DOMAIN}/{p}</loc><lastmod>2026-12-12</lastmod></url>\n' for p in pages) + '</urlset>\n')
write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n')
print('built')

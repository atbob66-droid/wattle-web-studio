#!/usr/bin/env python3
"""Generate J.V.S. Strappings site pages into leads/jvs-strappings-reservoir/site."""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1])
DOMAIN = "https://www.jvs.com.au"
PHONE = "0478 365 570"
TEL = "tel:+61478365570"
EMAIL = "info@jvs.com.au"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=16+Brex+Court+Reservoir+VIC+3073"
FB = "https://www.facebook.com/JvsStrappings"

def ic(path, size=18):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{path}</svg>')

PHONE_I = '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>'
MAIL_I = '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>'
PIN_I = '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>'
CLOCK_I = '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'
ARROW_I = '<path d="M5 12h14M13 6l6 6-6 6"/>'
MENU_I = '<path d="M3 6h18M3 12h18M3 18h18"/>'
BOX_I = '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>'
FB_I = '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>'

NAV = [("index.html", "Home"), ("products.html", "Products"), ("roll-slitting.html", "Roll slitting"),
       ("about.html", "About"), ("contact.html", "Contact")]

BRAND_SVG = ('<svg class="badge" width="54" height="40" viewBox="0 0 54 40" aria-hidden="true" focusable="false">'
             '<ellipse cx="27" cy="20" rx="26" ry="19" fill="#1c3260"/>'
             '<ellipse cx="27" cy="20" rx="22.5" ry="15.5" fill="none" stroke="#f7f0e4" stroke-width="1.2" stroke-dasharray="2.4 2"/>'
             '<text x="27" y="25.5" text-anchor="middle" font-family="Zilla Slab, Georgia, serif" font-weight="700" font-size="15" fill="#f7f0e4">JVS</text></svg>')


def head(page, title, desc, extra=""):
    url = DOMAIN + "/" + ("" if page == "index.html" else page)
    return f'''<!DOCTYPE html>
<html lang="en-AU" class="no-js">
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
<meta property="og:image" content="{DOMAIN}/images/og-jvs-strappings.jpg">
<meta name="theme-color" content="#2f1d14">
<link rel="icon" href="favicon.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Zilla+Slab:wght@600;700&display=swap">
<link rel="stylesheet" href="styles.css">
<script>document.documentElement.classList.remove('no-js')</script>{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap hdr">
    <a class="brand" href="index.html" aria-label="J.V.S. Strappings, home">{BRAND_SVG}<span class="brand-name">J.V.S. Strappings<small>Est. 1967 · Reservoir VIC</small></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{ic(MENU_I, 20)}<span>Menu</span></button>
    <nav class="nav" id="nav" aria-label="Main">
      <ul>{"".join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{t}</a></li>' for h, t in NAV)}</ul>
    </nav>
    <a class="btn btn-tan hdr-call" href="{TEL}">{ic(PHONE_I)} {PHONE}</a>
  </div>
</header>
<main id="main">
'''


def foot():
    return f'''</main>
<footer class="site-footer">
  <div class="strap" aria-hidden="true"></div>
  <div class="wrap foot-grid">
    <div>
      <p class="foot-name">J.V.S. Strappings</p>
      <p>Leather and synthetic strapping, bindings, belts and contract roll slitting. Family-owned and Australian made since 1967.</p>
    </div>
    <div>
      <p class="foot-h">Contact</p>
      <ul class="foot-list">
        <li><a href="{TEL}">{ic(PHONE_I, 16)} {PHONE}</a></li>
        <li><a href="mailto:{EMAIL}">{ic(MAIL_I, 16)} {EMAIL}</a></li>
        <li><a href="{MAPS}" rel="noopener">{ic(PIN_I, 16)} 16 Brex Court, Reservoir VIC 3073</a></li>
        <li><a href="{FB}" rel="noopener">{ic(FB_I, 16)} Facebook</a></li>
      </ul>
    </div>
    <div>
      <p class="foot-h">Pages</p>
      <ul class="foot-list">{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
    </div>
  </div>
  <div class="wrap foot-base">
    <p>© 2027 J.V.S. Strappings · ABN 64 713 075 340 · Postal: P.O. Box 2025, Preston VIC 3072</p>
  </div>
</footer>
<div class="callbar">
  <a href="{TEL}">{ic(PHONE_I)} Call</a>
  <a href="mailto:{EMAIL}">{ic(MAIL_I)} Email</a>
</div>
<script src="script.js" defer></script>
</body>
</html>
'''


def pic(src, w, h, alt, cls="", eager=False):
    pri = ' fetchpriority="high"' if eager else ' loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    src = src.rsplit('.', 1)[0] + '.webp'
    return f'<img{c} src="images/{src}" width="{w}" height="{h}" alt="{alt}" decoding="async"{pri}>'


def cta(heading="Got a job for us?", text="Tell us what you need made or cut. You’ll be talking straight to the owners, and we’ll tell you honestly what we can do and how quickly."):
    return f'''
<section class="cta">
  <div class="wrap cta-inner stitched">
    <div>
      <h2>{heading}</h2>
      <p>{text}</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-tan" href="{TEL}">{ic(PHONE_I)} Call {PHONE}</a>
      <a class="btn btn-line-light" href="mailto:{EMAIL}">{ic(MAIL_I)} {EMAIL}</a>
    </div>
  </div>
</section>
'''

pages = {}

# ---------------- HOME ----------------
jsonld = {
    "@context": "https://schema.org", "@type": "LocalBusiness",
    "name": "J.V.S. Strappings",
    "description": "Family-owned Australian manufacturer of leather and synthetic strapping, lacings, bindings, pipings and belts, with contract roll slitting, in Reservoir, Victoria.",
    "url": DOMAIN + "/", "telephone": "+61 478 365 570", "email": EMAIL,
    "image": DOMAIN + "/images/og-jvs-strappings.jpg", "logo": DOMAIN + "/images/jvs-strappings-logo.jpg",
    "foundingDate": "1967", "taxID": "64 713 075 340",
    "address": {"@type": "PostalAddress", "streetAddress": "16 Brex Court", "addressLocality": "Reservoir",
                "addressRegion": "VIC", "postalCode": "3073", "addressCountry": "AU"},
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "07:30", "closes": "16:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "07:30", "closes": "12:30"}],
    "sameAs": [FB],
}
home = head("index.html", "J.V.S. Strappings | Leather Strapping, Bindings &amp; Belts, Reservoir VIC",
            "Family-owned since 1967: leather and synthetic strapping, lacings, bindings, pipings and belts made in our Reservoir factory, plus contract roll slitting. Call 0478 365 570.",
            '\n<script type="application/ld+json">' + json.dumps(jsonld) + '</script>')
home += f'''
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow eyebrow-light">Family-owned · Australian made · Est. 1967</p>
      <h1>Strapping, bindings and belts, made in our Reservoir&nbsp;factory.</h1>
      <p class="lead">Leather and synthetic components for footwear, belts, hats, handbags and automotive and marine trimming, plus contract roll slitting. You deal directly with the owners.</p>
      <div class="hero-actions">
        <a class="btn btn-tan" href="{TEL}">{ic(PHONE_I)} Call {PHONE}</a>
        <a class="btn btn-line-light" href="mailto:{EMAIL}">{ic(MAIL_I)} Email us</a>
      </div>
      <ul class="hero-facts">
        <li>{ic(PIN_I, 16)} 16 Brex Court, Reservoir VIC</li>
        <li>{ic(CLOCK_I, 16)} Mon–Thu 7:30–4 · Fri 7:30–12:30</li>
      </ul>
    </div>
    <figure class="hero-photo">
      <div class="frame">{pic("padded-strapping.jpg", 469, 498, "Coils of brown padded vinyl strapping, folded and stitched, tied in a bundle", eager=True)}</div>
      <figcaption><span class="tag">Padded strapping</span></figcaption>
      <p class="seal" aria-hidden="true"><span>Since</span>1967</p>
    </figure>
  </div>
</section>

<section class="section intro">
  <div class="wrap intro-grid">
    <div>
      <p class="eyebrow">Our story in a sentence</p>
      <h2>Four brothers, one factory, nearly six decades.</h2>
    </div>
    <div class="intro-text">
      <p>In 1967 brothers John, Vittorio, Silvio and Vincenzo Mignone used their years of experience in the footwear and components trade to start their own business. The Australian footwear industry has changed a lot since then, but J.V.S. Strappings is still in family hands, and now makes components for a much wider range of industries.</p>
      <p><a class="link-arrow" href="about.html">More about us {ic(ARROW_I, 16)}</a></p>
    </div>
  </div>
</section>

<section class="section makes">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">What we make</p>
      <h2>Give us your leather or vinyl. We’ll cut it, fold it, stitch it and finish it.</h2>
    </div>
    <ul class="make-list">
      <li>
        <a href="products.html#strapping">
          {pic("folded-strapping.jpg", 469, 425, "Bundles of silver, red and pale blue folded strapping")}
          <span class="make-body"><span class="make-t">Footwear strapping &amp; lacing</span><span class="make-d">Folded, padded and stitched strapping from 2mm to 50mm, and fine leather lacing.</span></span>
        </a>
      </li>
      <li>
        <a href="products.html#belts">
          {pic("feather-edge-belts.jpg", 469, 393, "Feather edge belts in red, black and snake-print finishes, laid side by side")}
          <span class="make-body"><span class="make-t">Leather &amp; synthetic belts</span><span class="make-d">Strap cutting, holes, tips and slots, edge finishing, feather edge, sandwich and shaped belts.</span></span>
        </a>
      </li>
      <li>
        <a href="products.html#embossing">
          {pic("emboss-e11-scroll.jpg", 469, 498, "Tan leather belt strap with a scroll roller emboss pattern")}
          <span class="make-body"><span class="make-t">Belt embossing</span><span class="make-d">Croc, basketweave, scrolls, checker board and more roller emboss patterns.</span></span>
        </a>
      </li>
      <li>
        <a href="products.html#bindings">
          {pic("gimped-piping.jpg", 469, 379, "Reels of gimped vinyl piping in brown and black")}
          <span class="make-body"><span class="make-t">Bindings &amp; pipings</span><span class="make-d">Bias, leather and suede bindings; gimped and edge-to-edge pipings for auto and marine trimming.</span></span>
        </a>
      </li>
      <li>
        <a href="products.html#other">
          {pic("plaited-hat-bands.jpg", 469, 368, "Rolls of five-strand plaited hat bands")}
          <span class="make-body"><span class="make-t">Fringing, hat bands &amp; cutting</span><span class="make-d">Fringing, 5-strand plaited hat bands, shape cutting and leather splitting.</span></span>
        </a>
      </li>
      <li>
        <a href="roll-slitting.html">
          {pic("roll-slitting-machine.jpg", 748, 200, "Slitting machine cutting clear plastic film into narrow rolls")}
          <span class="make-body"><span class="make-t">Contract roll slitting</span><span class="make-d">Paper to tarpaulin: any material cut to any size. No order too big or small.</span></span>
        </a>
      </li>
    </ul>
  </div>
</section>

<section class="section why">
  <div class="wrap why-grid">
    <figure class="why-photo">{pic("brother-sewing-machine.jpg", 748, 200, "Industrial Brother sewing machine stitching red strapping in the J.V.S. factory")}</figure>
    <div class="why-copy">
      <p class="eyebrow eyebrow-light">Quality, service &amp; reliability</p>
      <h2>Made by us, in Reservoir.</h2>
      <ul class="ticks">
        <li><strong>You deal with the owners.</strong> Individual attention to what you need, from the first call.</li>
        <li><strong>Everything made here.</strong> All manufacturing is done by us in our Reservoir factory.</li>
        <li><strong>Quick turnaround.</strong> A fast production turnaround on your orders, by a well-trained team.</li>
        <li><strong>Australian made.</strong> High quality product, the way it’s been done since 1967.</li>
      </ul>
    </div>
  </div>
</section>

<section class="section serve">
  <div class="wrap">
    <div class="sec-head narrow">
      <p class="eyebrow">Who we work with</p>
      <h2>Components for the people who make things.</h2>
    </div>
    <ul class="serve-list">
      <li>Shoe and footwear makers</li>
      <li>Belt and leathergoods makers</li>
      <li>Hat makers</li>
      <li>Handbag makers</li>
      <li>Automotive trimmers</li>
      <li>Marine trimmers</li>
      <li>Pet collar and lead makers</li>
      <li>Anyone needing rolls slit to size</li>
    </ul>
  </div>
</section>
''' + cta()
home += foot()
pages["index.html"] = home

# ---------------- PRODUCTS ----------------
def row(img, w, h, alt, title, text):
    return f'''<article class="prod">
  {pic(img, w, h, alt)}
  <div><h4>{title}</h4><p>{text}</p></div>
</article>'''

prod = head("products.html", "Products: Strapping, Belts, Embossing, Bindings &amp; Pipings | J.V.S. Strappings",
            "Folded and padded strapping, stitched lacing, belt straps and finishing, roller emboss patterns, PVC, bias, leather and suede bindings and pipings, fringing and plaited hat bands.")
prod += f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">Products &amp; services</p>
    <h1>What we make for you</h1>
    <p class="lead">Most of our work is made to order from your own material: you tell us the width, finish and quantity, and we do the rest. Our online shop is closed, so please call or email to order.</p>
    <nav class="jump" aria-label="Product categories">
      <a href="#strapping">Strapping &amp; lacing</a><a href="#belts">Belts</a><a href="#embossing">Belt embossing</a><a href="#bindings">Bindings &amp; pipings</a><a href="#other">Other services</a><a href="roll-slitting.html">Roll slitting</a>
    </nav>
  </div>
</section>

<section class="section cat" id="strapping">
  <div class="wrap">
    <div class="cat-head">
      <p class="eyebrow">01 · Footwear</p>
      <h2>Leather &amp; synthetic footwear strapping</h2>
      <p>Where it all started in 1967: strapping and lacings for shoes, still made the same careful way.</p>
    </div>
    <div class="feature">
      {pic("folded-strapping.jpg", 469, 425, "Bundles of silver, red and pale blue folded strapping")}
      <div>
        <h3>Folded strapping</h3>
        <p>Give us your leather and we’ll make it into folded strapping. Widths range from <strong>2mm to 50mm</strong>. Strapping can be centre folded, edge folded or simply cut into lacing. You can also have a reinforcing tape inserted for added strength and to minimise stretching.</p>
      </div>
    </div>
    <div class="prod-rows">
      {row("padded-strapping.jpg", 469, 498, "Bundle of brown padded strapping", "Padded strapping", "Usually made from soft vinyl, folded around padding and then stitched to give a puffy effect.")}
      {row("stitched-lacing.jpg", 469, 498, "Bundles of fine stitched leather lacing in silver and grey", "Stitched lacing", "Mainly used for ankle ties or decorative bows. Your leather is folded around your choice of cord, then stitched and trimmed into a fine leather lacing.")}
    </div>
  </div>
</section>

<section class="section cat cat-alt" id="belts">
  <div class="wrap">
    <div class="cat-head">
      <p class="eyebrow">02 · Belts</p>
      <h2>Leather &amp; synthetic belts</h2>
      <p>Straps for ladies’, gents’ and children’s belts, cut and finished ready for your buckles.</p>
    </div>
    <div class="feature feature-rev">
      {pic("belt-straps.jpg", 469, 403, "Brown leather belt straps with pointed tips and punched holes, fanned out")}
      <div>
        <h3>Belt straps</h3>
        <p>Your leather is strap cut, then the straps are pointed, holed and slotted. You choose the tip shape, hole size and slot to suit your buckles. We can round, stain and polish the edges for a high quality, silky smooth edge, and shave down the buckle end to make stitching on a buckle easier.</p>
      </div>
    </div>
    <div class="prod-rows">
      {row("edge-finishing.jpg", 469, 320, "Black leather straps with rounded, polished edges", "Edge finishing", "Not happy with a raw, flat cut edge? We trim it to a rounded finish, then edge stain it, or use a wax ink polished to a silky smooth finish.")}
      {row("feather-edge-belts.jpg", 469, 393, "Feather edge belts in several colours and prints", "Feather edge belts", "In a class of their own, feather edge profile belts have stood the test of time. Straps are edge skived, filled and assembled, then holed, pointed, slotted and edge finished ready for your buckle.")}
      {row("foil-stamping-branding.jpg", 469, 495, "Leather belts foil stamped with a brand name", "Foil stamping &amp; branding", "We foil stamp the back of your belts with your company logo and details. For a logo on the front, a placement brand on the tip or back is another option. We can arrange stamping blocks to suit your artwork.")}
      {row("belt-perforations.jpg", 469, 412, "Suede belt straps with rows of decorative square perforations", "Perforations", "A selection of decorative perforations, plus perforations used as placement holes for rivets and pyramid studs.")}
      {row("sandwich-belts.jpg", 469, 498, "Leopard-print sandwich belts", "Sandwich belts", "If your leather isn’t thick enough for a belt on its own, we back it with another leather or a synthetic for extra body, then finish it ready for the buckle.")}
      {row("shaped-belts.jpg", 469, 363, "Tan shaped leather belt with a curved profile", "Shaped belts", "We can have your shaped pattern made into a knife, which then cuts your leather into shaped belts.")}
      {row("strap-cutting.jpg", 469, 361, "Long black leather straps cut from a hide", "Strap cutting", "Your belt leather strap cut to your choice of width, for handbag straps or to be finished as belts.")}
      {row("zipped-money-belts.jpg", 469, 347, "Brown leather money belt with a zip inserted along its length", "Zipped money belts", "Leather around 4mm thick is ideal. It’s strap cut, split open, then the zipper is inserted and stitched.")}
    </div>
  </div>
</section>

<section class="section cat emboss" id="embossing">
  <div class="wrap">
    <div class="cat-head">
      <p class="eyebrow eyebrow-light">03 · Embossing</p>
      <h2>Belt embossings</h2>
      <p>Roller emboss patterns for belt straps. Here are some of them; there are plenty more, so ask us to see the full range.</p>
    </div>
    <ul class="swatches">
      <li>{pic("emboss-baby-croc.jpg", 469, 498, "Baby croc roller emboss on tan leather")}<span>Baby Croc</span></li>
      <li>{pic("emboss-checker-board.jpg", 469, 498, "Checker board roller emboss on tan leather")}<span>Checker Board</span></li>
      <li>{pic("emboss-circles.jpg", 469, 498, "Circles roller emboss on tan leather")}<span>Circles</span></li>
      <li>{pic("emboss-creasing.jpg", 469, 498, "Creasing roller emboss on tan leather")}<span>Creasing</span></li>
      <li>{pic("emboss-crocodile.jpg", 469, 498, "Crocodile roller emboss on tan leather")}<span>Crocodile</span></li>
      <li>{pic("emboss-diagonal-rib.jpg", 469, 498, "Diagonal rib roller emboss on tan leather")}<span>Diagonal Rib</span></li>
      <li>{pic("emboss-e1-wings.jpg", 469, 498, "E1 Wings roller emboss on tan leather")}<span>E1 Wings</span></li>
      <li>{pic("emboss-e10-scroll.jpg", 469, 498, "E10 Scroll roller emboss on tan leather")}<span>E10 Scroll</span></li>
      <li>{pic("emboss-e11-scroll.jpg", 469, 498, "E11 Scroll roller emboss on tan leather")}<span>E11 Scroll</span></li>
      <li>{pic("emboss-e12-aztec.jpg", 469, 498, "E12 Aztec roller emboss on tan leather")}<span>E12 Aztec</span></li>
      <li>{pic("emboss-e15-basketweave.jpg", 469, 498, "E15 Basketweave roller emboss on tan leather")}<span>E15 Basketweave</span></li>
      <li class="swatch-more"><a href="contact.html"><strong>More patterns</strong><span>Ask us for the full range, including the 11mm Flat Roller</span></a></li>
    </ul>
  </div>
</section>

<section class="section cat" id="bindings">
  <div class="wrap">
    <div class="cat-head">
      <p class="eyebrow">04 · Bindings &amp; pipings</p>
      <h2>Bindings &amp; pipings</h2>
      <p>For hats, wallets, handbags and footwear, and pipings for automotive and marine trimming and bean bags.</p>
    </div>
    <div class="stock">
      <h3>{ic(BOX_I, 20)} PVC bindings in coils</h3>
      <table>
        <caption class="sr">PVC bindings we keep in coils</caption>
        <thead><tr><th scope="col">Binding</th><th scope="col">Size</th><th scope="col">Coil</th></tr></thead>
        <tbody>
          <tr><th scope="row">Dark Charcoal PVC (leather grain embossed)</th><td>0.8mm × 32mm</td><td>20 m</td></tr>
          <tr><th scope="row">Black PVC</th><td>1.0mm × 40mm</td><td>40 m</td></tr>
          <tr><th scope="row">Black PVC</th><td>1.0mm × 25mm</td><td>40 m</td></tr>
        </tbody>
      </table>
      <p>We can also make these up into piping. Please call us to discuss.</p>
    </div>
    <div class="prod-rows">
      {row("bias-binding.jpg", 469, 371, "Rolls of black PVC bias binding", "Bias binding", "PVC bias binding for hats, wallets, handbags or footwear. The backing stretches in all directions, so it binds around corners easily and sits flat. Available in black and chocolate only.")}
      {row("leather-binding.jpg", 469, 361, "Rolls of leather binding in brown, white and grey", "Leather binding", "Your leather is cut, joined and split, and returned in a continuous length ready to bind shoes, handbags and other leathergoods. You tell us the width, we cut it.")}
      {row("suede-binding.jpg", 469, 498, "A tall stack of tan suede binding rolls", "Suede binding", "Give us your suede skins and we’ll prepare, join and cut them to your choice of width, returned in continuous-length rolls ready to use.")}
      {row("gimped-piping.jpg", 469, 379, "Reels of brown and black gimped vinyl piping", "Gimped piping", "Vinyl pipings for automotive and marine trimming. Your choice of vinyl is folded around your choice of filler, then gimped to turn tight corners easily. Perfect for seats.")}
      {row("leather-piping.jpg", 469, 365, "Coils of tan leather edge-to-edge piping", "Leather edge-to-edge piping", "Your leather folded around your choice of cord, leaving an outer edge to stitch between layers of material. The edge can be gimped for easier corners.")}
      {row("single-edge-folded-piping.jpg", 469, 365, "Reels of black and white single edge folded piping", "Single edge folded piping", "Lightweight vinyl, neatly folded on one edge.")}
      {row("vinyl-piping.jpg", 469, 361, "Coil of cream vinyl edge-to-edge piping", "Vinyl edge-to-edge piping", "Your choice of vinyl folded around your choice of cord, leaving an outer edge for stitching. Perfect for piping on bean bags.")}
    </div>
  </div>
</section>

<section class="section cat cat-alt" id="other">
  <div class="wrap">
    <div class="cat-head">
      <p class="eyebrow">05 · Other services</p>
      <h2>Fringing, hat bands, cutting &amp; splitting</h2>
      <p>Plus dog and cat collars and leads, and binding and strapping for handbags.</p>
    </div>
    <div class="prod-rows">
      {row("leather-fringing.jpg", 469, 355, "Grey leather fringing panels", "Fringing", "Precut your leather panels, or give us full skins and we’ll cut the panels for you. Tell us the fringe width and we do the rest.")}
      {row("plaited-hat-bands.jpg", 469, 368, "Rolls of taupe five-strand plaited hat band", "Plaited hat bands, 5 strand", "5 strand × 5mm plaited bands. You supply the material, we cut and plait it into a continuous roll. Just cut to length and attach to your hats.")}
      {row("shape-cutting.jpg", 469, 355, "Flower shapes press cut from patterned fabric", "Shape cutting", "Press cutting of shaped pieces. Give us a pattern and we’ll have a knife made to suit your design, then cut your material.")}
      <article class="prod prod-noimg">
        <div class="prod-icon" aria-hidden="true">{ic('<path d="M4 7h16M4 12h16M4 17h16"/>', 34)}</div>
        <div><h4>Splitting service</h4><p>Leather too thick for the job? We’ll thin it down for you, whether it’s for covering buckles or buttons or trimming a classic car restoration.</p></div>
      </article>
    </div>
  </div>
</section>
''' + cta("Need something made to your spec?", "Send us the width, material and quantity, or give us a call and talk it through. We’ll let you know what we can do.")
prod += foot()
pages["products.html"] = prod

# ---------------- ROLL SLITTING ----------------
rs = head("roll-slitting.html", "Contract Roll Slitting, Melbourne | J.V.S. Strappings, Reservoir",
          "Contract roll slitting and roll cutting in Reservoir VIC: tarpaulin, vinyl, hooding, paper, canvas, polytarp and clear plastic cut to any size. No order too big or small.")
rs += f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">Contract roll slitting</p>
    <h1>Any material, cut to any size</h1>
    <p class="lead">Over 30 years’ experience cutting all types of materials, from paper to tarpaulin. No order too big or small.</p>
    <div class="hero-actions">
      <a class="btn btn-tan" href="{TEL}">{ic(PHONE_I)} Call {PHONE}</a>
      <a class="btn btn-line-light" href="mailto:{EMAIL}">{ic(MAIL_I)} Email the details</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap slit-grid">
    <figure class="slit-photo">{pic("roll-slitting-machines.jpg", 458, 220, "Six views of the J.V.S. slitting machines: white rolls being slit, clear film on shafts and finished rolls stacked on the factory floor")}</figure>
    <div>
      <p class="eyebrow">Our machines</p>
      <h2>Set up for short runs and long ones</h2>
      <ul class="machines">
        <li><span>01</span>Reel to reel machine</li>
        <li><span>02</span>Automatic slitting machine</li>
        <li><span>03</span>Strap cutting machine</li>
      </ul>
    </div>
  </div>
</section>

<section class="section materials">
  <div class="wrap">
    <div class="sec-head narrow">
      <p class="eyebrow">Materials we cut</p>
      <h2>From paper to tarpaulin</h2>
    </div>
    <ul class="mat-list">
      <li>Tarpaulin</li><li>Vinyl</li><li>Hooding</li><li>Paper</li><li>Canvas</li><li>Polytarp</li><li>Tarps</li><li>Clear plastic</li>
    </ul>
    <p class="center-note">Something not on the list? Ask us: we can help you cut almost any material to any size.</p>
  </div>
</section>

<section class="section">
  <div class="wrap strip-pair">
    <figure>{pic("roll-slitting-machine.jpg", 748, 200, "Clear plastic film slit into narrow rolls on the slitting machine")}<figcaption>Clear film slit into narrow rolls</figcaption></figure>
    <figure>{pic("binding-rolls-shelves.jpg", 748, 200, "Shelves of finished binding rolls in white, black, grey and red")}<figcaption>Finished rolls ready to go</figcaption></figure>
  </div>
</section>
''' + cta("Tell us what needs cutting", "The material, roll width you need and how many. So why not give us a call and see how we can help?")
rs += foot()
pages["roll-slitting.html"] = rs

# ---------------- ABOUT ----------------
ab = head("about.html", "About J.V.S. Strappings | Family Manufacturer Since 1967, Reservoir VIC",
          "Founded in 1967 by brothers John, Vittorio, Silvio and Vincenzo Mignone, J.V.S. Strappings is still family-owned, with all manufacturing done in our Reservoir factory.")
ab += f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">About us</p>
    <h1>Still in family hands since 1967</h1>
    <p class="lead">Quality, service and reliability: what every customer deserves.</p>
  </div>
</section>

<section class="section">
  <div class="wrap story">
    <div class="story-year" aria-hidden="true">1967</div>
    <div class="story-text">
      <h2>How it started</h2>
      <p>In 1967 brothers <strong>John, Vittorio, Silvio and Vincenzo Mignone</strong> saw the opportunity to use their many years of experience in the footwear and components sector to start their own business, in what was then a thriving Australian footwear industry. That was the start of J.V.S. Strappings, and of what is now a very successful family business.</p>
      <p>Although Australian footwear manufacturing is almost gone, J.V.S. Strappings is still in family hands, and now caters to a much wider range of industries.</p>
    </div>
  </div>
</section>

<section class="section today">
  <div class="wrap today-grid">
    <div>
      <p class="eyebrow">What we do today</p>
      <h2>Made for a wider range of industries</h2>
      <ul class="dash-list">
        <li>Leather and synthetic strapping and lacings for shoes</li>
        <li>Leather straps for ladies’, gents’ and children’s belts</li>
        <li>Bindings and plaited bands for hats</li>
        <li>Cutting, fringing and strapping</li>
        <li>Bindings and pipings for automotive and marine trimming</li>
        <li>Binding and strapping for handbags</li>
        <li>Roll cutting a wide range of material, from paper to tarpaulin</li>
        <li>Dog and cat collars and leads</li>
      </ul>
    </div>
    <figure class="today-photo">{pic("collars-plaits-binding-rolls.jpg", 748, 200, "Pink studded collar, plaited bands, binding rolls and a blue collar with flower studs")}<figcaption>Collars, plaits and binding from the factory</figcaption></figure>
  </div>
</section>

<section class="section why">
  <div class="wrap promise">
    <p class="eyebrow eyebrow-light">Our objective</p>
    <blockquote>
      <p>“To provide our customers with a high quality, Australian made product, and the highest quality of customer service.”</p>
    </blockquote>
    <div class="promise-cols">
      <div><h3>Individual attention</h3><p>It starts with individual attention to each customer’s needs. You deal with the owners of the business.</p></div>
      <div><h3>Quick turnaround</h3><p>A quick production turnaround on your orders, because everything is made by us in our Reservoir factory.</p></div>
      <div><h3>A team that cares</h3><p>Well-trained, enthusiastic staff who take pride in getting it right.</p></div>
    </div>
  </div>
</section>
''' + cta()
ab += foot()
pages["about.html"] = ab

# ---------------- CONTACT ----------------
ct = head("contact.html", "Contact J.V.S. Strappings | 16 Brex Court, Reservoir VIC | 0478 365 570",
          "Call 0478 365 570 or email info@jvs.com.au. J.V.S. Strappings, 16 Brex Court, Reservoir VIC 3073. Open Mon–Thu 7:30am–4pm, Fri 7:30am–12:30pm.")
ct += f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">Contact</p>
    <h1>Talk to us about your job</h1>
    <p class="lead">Call, email or send the form. Orders are taken by phone and email (our online shop is closed).</p>
  </div>
</section>

<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <a class="contact-big" href="{TEL}">{ic(PHONE_I, 22)}<span><small>Phone</small>{PHONE}</span></a>
      <a class="contact-big" href="mailto:{EMAIL}">{ic(MAIL_I, 22)}<span><small>Email</small>{EMAIL}</span></a>
      <div class="info-block">
        <h2 class="h-small">{ic(PIN_I)} Factory</h2>
        <p>16 Brex Court<br>Reservoir, Victoria 3073</p>
        <p><a class="link-arrow" href="{MAPS}" rel="noopener">Get directions {ic(ARROW_I, 16)}</a></p>
        <p class="muted">Postal: P.O. Box 2025, Preston, Victoria 3072</p>
      </div>
      <div class="info-block">
        <h2 class="h-small">{ic(CLOCK_I)} Opening hours</h2>
        <table class="hours">
          <caption class="sr">Opening hours</caption>
          <tbody>
            <tr><th scope="row">Monday – Thursday</th><td>7:30am – 4:00pm</td></tr>
            <tr><th scope="row">Friday</th><td>7:30am – 12:30pm</td></tr>
            <tr><th scope="row">Saturday – Sunday</th><td>Closed</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    <div class="form-card stitched-light">
      <h2>Send us an enquiry</h2>
      <p>Tell us the material, width, finish and quantity if you know them.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field"><label for="f-company">Business (optional)</label><input id="f-company" name="company" type="text" autocomplete="organization"></div>
        <div class="field-row">
          <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field"><label for="f-type">What do you need?</label>
          <select id="f-type" name="enquiry">
            <option>Footwear strapping or lacing</option>
            <option>Belts or belt embossing</option>
            <option>Bindings or pipings</option>
            <option>Fringing, hat bands or cutting</option>
            <option>Contract roll slitting</option>
            <option>Something else</option>
          </select>
        </div>
        <div class="field"><label for="f-msg">Details</label><textarea id="f-msg" name="message" rows="5" required></textarea></div>
        <button class="btn btn-tan" type="submit">Send enquiry</button>
      </form>
    </div>
  </div>
</section>
'''
ct += foot()
pages["contact.html"] = ct

# ---------------- THANKS / 404 ----------------
th = head("thanks.html", "Thanks for your enquiry | J.V.S. Strappings", "Thanks for contacting J.V.S. Strappings. We'll get back to you soon.")
th += f'''
<section class="page-hero page-hero-tall">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">Message sent</p>
    <h1>Thanks, we’ve got your enquiry</h1>
    <p class="lead">We’ll get back to you as soon as we can. If it’s urgent, give us a call on <a href="{TEL}">{PHONE}</a>.</p>
    <div class="hero-actions"><a class="btn btn-tan" href="index.html">Back to home</a><a class="btn btn-line-light" href="products.html">See our products</a></div>
  </div>
</section>
'''
th += foot()
pages["thanks.html"] = th

nf = head("404.html", "Page not found | J.V.S. Strappings", "Sorry, that page couldn't be found. Try our products, roll slitting or contact pages.")
nf += f'''
<section class="page-hero page-hero-tall">
  <div class="wrap">
    <p class="eyebrow eyebrow-light">Error 404</p>
    <h1>That page has come unstitched</h1>
    <p class="lead">Sorry, we couldn’t find that page. Try one of these instead, or call us on <a href="{TEL}">{PHONE}</a>.</p>
    <div class="hero-actions"><a class="btn btn-tan" href="index.html">Home</a><a class="btn btn-line-light" href="products.html">Products</a><a class="btn btn-line-light" href="contact.html">Contact</a></div>
  </div>
</section>
'''
nf += foot()
pages["404.html"] = nf

for name, html in pages.items():
    (OUT / name).write_text(html, encoding="utf-8")

(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
urls = ["", "products.html", "roll-slitting.html", "about.html", "contact.html"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{DOMAIN}/{u}</loc><lastmod>2027-01-02</lastmod></url>\n" for u in urls) + "</urlset>\n")
(OUT / "script.js").write_text("(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');if(!b||!n)return;b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false')});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus()}})})();\n")
print("ok", list(pages))

#!/usr/bin/env python3
"""Build Blackman Gallery site pages from one template. Run from the lead folder."""
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.blackmangallery.com.au/"
PHONE = "(08) 8842 1444"
TEL = "tel:+61888421444"
EMAIL = "info@blackmangallery.com.au"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=Blackman+Gallery+130A+Main+North+Road+Clare+SA+5453"

NAV = [("index.html", "Home"), ("framing.html", "Framing"), ("printing.html", "Printing"),
       ("artists.html", "Artists"), ("photographers.html", "Photographers"),
       ("restorations.html", "Restorations"), ("contact.html", "Contact")]

ICON_PHONE = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
ICON_PIN = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
ICON_MAIL = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
ICON_ARROW = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ARCS = '<svg class="arcs" viewBox="0 0 120 24" aria-hidden="true"><path d="M4 3h70a9 9 0 0 1 0 18H4"/><path d="M4 8h66a4 4 0 0 1 0 8H4"/><path d="M4 12.5h112" class="arc-rule"/></svg>'

JSONLD = ('{"@context":"https://schema.org","@type":"ArtGallery","name":"Blackman Gallery",'
          '"description":"Family-owned custom picture framers since 1995, with a gallery, giclée and fine-art printing, high-resolution art reproductions and photo restoration in Clare, South Australia.",'
          f'"url":"{DOMAIN}","telephone":"+61 8 8842 1444","email":"{EMAIL}",'
          f'"image":"{DOMAIN}images/og-image.jpg","logo":"{DOMAIN}apple-touch-icon.png",'
          '"address":{"@type":"PostalAddress","streetAddress":"130A Main North Road","addressLocality":"Clare","addressRegion":"SA","postalCode":"5453","addressCountry":"AU"},'
          '"founder":[{"@type":"Person","name":"Lyell Blackman"},{"@type":"Person","name":"Julie Blackman"}]}')


def head(file, title, desc):
    url = DOMAIN + ("" if file == "index.html" else file)
    ld = f'\n<script type="application/ld+json">{JSONLD}</script>' if file == "index.html" else ""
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
<meta property="og:image" content="{DOMAIN}images/og-image.jpg">
<meta name="theme-color" content="#f7f4ef">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&amp;family=Figtree:wght@400;600&amp;display=swap">
<link rel="stylesheet" href="styles.css">{ld}
</head>
"""


def header(file):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == file else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><img src="images/blackman-mark.png" width="136" height="206" alt=""><span class="brand-t"><span class="brand-n">blackman <span>gallery</span></span><span class="brand-s">Framing &middot; Printing &middot; Clare SA</span></span><span class="sr">, home</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{items}</ul></nav>
    <a class="btn btn-pink head-phone" href="{TEL}">{ICON_PHONE}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
"""


def footer():
    links = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f"""</main>
<footer class="site-foot">
  <div class="wrap foot-in">
    <div class="foot-brand">
      <p class="foot-name">Blackman Gallery</p>
      <p>Custom picture framing, fine-art printing, reproductions and photo restoration. Family owned; custom framers since 1995.</p>
    </div>
    <div>
      <h2 class="foot-h">Visit</h2>
      <p>130A Main North Road<br>Clare SA 5453</p>
      <p><a href="{MAPS}">Get directions</a></p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <p><a href="{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <nav aria-label="Footer"><h2 class="foot-h">Pages</h2><ul class="foot-links">{links}</ul></nav>
  </div>
  <div class="wrap foot-base"><p>&copy; 2026 Blackman Gallery &middot; 130A Main North Road, Clare SA 5453</p></div>
</footer>
<a class="call-bar" href="{TEL}">{ICON_PHONE}<span>Call the gallery &middot; {PHONE}</span></a>
<script src="script.js" defer></script>
</body>
</html>
"""


def framed(src, alt, title, medium, cls="", w=None, h=None):
    return f"""<figure class="work {cls}">
  <div class="frame"><div class="mat"><img src="images/{src}" alt="{alt}"></div></div>
  <figcaption class="label"><span class="label-t">{title}</span><span class="label-m">{medium}</span></figcaption>
</figure>"""


def page_hero(kicker, h1, lead, extra=""):
    return f"""<section class="page-hero">
  <div class="wrap">
    <p class="kicker">{kicker}</p>
    <h1>{h1}</h1>
    {ARCS}
    <p class="lead">{lead}</p>
    {extra}
  </div>
</section>
"""


def cta(h, p):
    return f"""<section class="cta">
  <div class="wrap cta-in">
    <div><h2>{h}</h2><p>{p}</p></div>
    <div class="btns"><a class="btn btn-pink btn-lg" href="{TEL}">{ICON_PHONE}<span>Call {PHONE}</span></a><a class="btn btn-line btn-lg" href="contact.html">{ICON_MAIL}<span>Send an enquiry</span></a></div>
  </div>
</section>
"""


BTNS = f'<div class="btns"><a class="btn btn-pink btn-lg" href="{TEL}">{ICON_PHONE}<span>Call {PHONE}</span></a><a class="btn btn-line btn-lg" href="{MAPS}">{ICON_PIN}<span>Get directions</span></a></div>'

pages = {}

# ---------------- HOME ----------------
pages["index.html"] = ("Blackman Gallery | Custom Picture Framing &amp; Fine-Art Printing, Clare SA",
"Family-owned custom picture framers in Clare, SA since 1995. Gallery, giclée and fine-art printing, art reproductions and photo restoration. Call (08) 8842 1444.",
f"""<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-text">
      <p class="kicker">Clare, South Australia &middot; Family owned</p>
      <h1>Quality custom framing, made with care in Clare</h1>
      <p class="lead">Lyell and Julie Blackman have been custom picture framers since 1995. Today our gallery on Main North Road also prints, reproduces and restores the images you treasure.</p>
      {BTNS}
    </div>
    <figure class="work hero-work">
      <div class="frame"><div class="mat"><img src="images/gallery-interior.jpg" alt="Inside Blackman Gallery: framed paintings on white walls, glassware on plinths and a polished timber floor"></div></div>
      <figcaption class="label"><span class="label-t">The gallery</span><span class="label-m">130A Main North Road, Clare &middot; photograph, Blackman Gallery</span></figcaption>
    </figure>
  </div>
</section>

<section class="strip" aria-label="What we do">
  <div class="wrap strip-in">
    <a class="strip-i" href="framing.html"><span class="strip-n">01</span><span class="strip-t">Custom framing</span></a>
    <a class="strip-i" href="printing.html"><span class="strip-n">02</span><span class="strip-t">Fine-art printing</span></a>
    <a class="strip-i" href="artists.html"><span class="strip-n">03</span><span class="strip-t">Art reproductions</span></a>
    <a class="strip-i" href="restorations.html"><span class="strip-n">04</span><span class="strip-t">Photo restoration</span></a>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="split-text">
      <p class="kicker">Our story</p>
      <h2>From The Gift Horse Gallery to Blackman Gallery</h2>
      {ARCS}
      <p>We began as The Gift Horse Gallery, producing quality custom picture framing. Devotion to our customers, to the quality and design of every piece and to our craft has built us an enviable reputation with artists, photographers and the general public alike.</p>
      <p>Our new gallery brings everything under one roof: a state-of-the-art framing facility, a digital printing and photographic studio, and a continuous exhibition of local and interstate artwork, with handmade glass, jewellery and craft you'll treasure for a lifetime.</p>
      <p>Our son Daniel has joined the business to lead the digital side, from giclée printing to restoration.</p>
      <p><a class="more" href="framing.html">About our framing {ICON_ARROW}</a></p>
    </div>
    <div class="split-media pair">
      {framed("gallery-gate.jpg", "The front gate and path leading to Blackman Gallery", "The front gate", "Main North Road, Clare", "tall")}
      {framed("frame-mouldings.jpg", "Close-up of mitred frame moulding samples in timber, black and gold", "Mouldings", "a few of our frame samples", "tall")}
    </div>
  </div>
</section>

<section class="section section-wall">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">Under one roof</p>
      <h2>Everything your pictures need</h2>
    </div>
    <ol class="services">
      <li><a href="framing.html"><span class="svc-n">Framing</span><span class="svc-d">Custom picture framing for artworks, photographs and keepsakes, using the latest materials and equipment. We'll work to meet your deadlines.</span><span class="svc-go">{ICON_ARROW}</span></a></li>
      <li><a href="printing.html"><span class="svc-n">Printing</span><span class="svc-d">Wide-format inkjet up to 1.1&nbsp;m (44") wide and as long as you need, on art papers, photo papers, canvas, fabrics and wallpaper.</span><span class="svc-go">{ICON_ARROW}</span></a></li>
      <li><a href="artists.html"><span class="svc-n">Artists</span><span class="svc-d">Giclée reproductions of your artwork from our 1200-megapixel scan camera, so close to the original it's hard to tell them apart.</span><span class="svc-go">{ICON_ARROW}</span></a></li>
      <li><a href="photographers.html"><span class="svc-n">Photographers</span><span class="svc-d">High-quality prints for professional and amateur photographers, with special rates for professionals.</span><span class="svc-go">{ICON_ARROW}</span></a></li>
      <li><a href="restorations.html"><span class="svc-n">Restorations</span><span class="svc-d">Old or damaged photographs rebuilt and renewed, from glass slides, film negatives or paper prints.</span><span class="svc-go">{ICON_ARROW}</span></a></li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker">From the walls</p>
      <h2>A few pieces we've framed</h2>
      <p>A continuous exhibition of local and interstate artwork, mixing many styles and mediums. Come in and see what's hanging now.</p>
    </div>
    <div class="hang">
      {framed("framed-colourful-buildings.jpg", "Framed painting of colourful buildings on a black background", "Colourful buildings", "framed artwork")}
      {framed("framed-orange-daisies.jpg", "Framed textured painting of white daisies on burnt orange", "Orange daisies", "framed artwork")}
      {framed("framed-seagulls.jpg", "Framed painting of seagulls in flight on blue", "Seagulls", "framed artwork")}
      {framed("framed-opera-house.jpg", "Framed naive painting of the Sydney Opera House with vintage cars", "Sydney Opera House", "framed artwork")}
      {framed("framed-purple-red-green.jpg", "Framed abstract painting in purple, red and green", "Purple, red, green", "framed artwork")}
      {framed("framed-yellow-olive-purple.jpg", "Framed abstract painting in yellow, olive and purple", "Yellow, olive, purple", "framed artwork")}
    </div>
  </div>
</section>

<section class="section section-ink">
  <div class="wrap split split-rev">
    <div class="split-text">
      <p class="kicker kicker-light">Photo restoration</p>
      <h2>Treasured images, renewed</h2>
      <p>Whether it's on a glass slide, a film negative or a paper print, we can restore your images from the past, then print them on archival papers with inks that are fade resistant for 200 years.</p>
      <p><a class="more more-light" href="restorations.html">See before and after {ICON_ARROW}</a></p>
    </div>
    <div class="ba">
      <figure><img src="images/restore-portrait-before.jpg" alt="Faded, stained studio portrait of a little girl in a red dress, before restoration"><figcaption>Before</figcaption></figure>
      <figure><img src="images/restore-portrait-after.jpg" alt="The same portrait after restoration, with clean colour and no stains"><figcaption>After</figcaption></figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap visit">
    <figure class="work visit-work">
      <div class="frame"><div class="mat"><img src="images/gallery-shopfront.jpg" alt="Blackman Gallery's modern building and forecourt on Main North Road, Clare"></div></div>
      <figcaption class="label"><span class="label-t">Find us</span><span class="label-m">130A Main North Road, Clare SA 5453</span></figcaption>
    </figure>
    <div class="visit-text">
      <p class="kicker">Visit the gallery</p>
      <h2>Drop in and meet us</h2>
      <p>Bring in your artwork, photos or ideas. We'd love to show you the gallery. Please call ahead if you're travelling a long way.</p>
      <dl class="facts">
        <div><dt>Address</dt><dd>130A Main North Road, Clare SA 5453</dd></div>
        <div><dt>Phone</dt><dd><a href="{TEL}">{PHONE}</a></dd></div>
        <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
      </dl>
      {BTNS}
    </div>
  </div>
</section>
""")

# ---------------- FRAMING ----------------
pages["framing.html"] = ("Custom Picture Framing in Clare SA | Blackman Gallery",
"Professional custom picture framers since 1995. Framing for artists, photographers and the public, with archival, museum-quality options. Blackman Gallery, Clare.",
page_hero("Framing", "Custom picture framing since 1995",
"Lyell and Julie Blackman have built a solid reputation as high-quality, personal framers, working with amateur and professional artists, photographers and the general public.") + f"""
<section class="section">
  <div class="wrap split">
    <div class="split-text prose">
      <h2>A full range, done properly</h2>
      <p>We offer a full and complete range of framing products, using the latest materials and equipment to make sure every piece is finished to the highest possible quality.</p>
      <p>Our experience means your every need is met, and we'll work to meet your deadlines.</p>
      <p>We've moved into our state-of-the-art gallery and framing facility so we can keep up with ever-increasing demand. Blackman Gallery, formerly The Gift Horse Gallery, reflects our commitment to our clients: we stand by our name and our reputation.</p>
      <h3>Museum-quality framing</h3>
      <p>For precious photographs, restorations and artworks, our museum-quality framing uses archival, acid-free materials, building a time capsule for your treasures.</p>
    </div>
    <div class="split-media">
      {framed("framing-workshop.jpg", "Blackman Gallery framing workshop with work tables, a framed stamp enlargement and racks of moulding samples", "The framing workshop", "where every frame is made", "tall")}
    </div>
  </div>
</section>

<section class="section section-wall">
  <div class="wrap">
    <div class="sec-head"><h2>Who we frame for</h2></div>
    <ul class="ticks">
      <li><strong>Artists</strong> framing work for exhibition or sale, amateur and professional</li>
      <li><strong>Photographers</strong> who want their prints presented properly</li>
      <li><strong>Families</strong> with photographs, certificates, keepsakes and heirlooms</li>
      <li><strong>Anyone</strong> with a print, poster or painting that deserves better than a ready-made frame</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head"><h2>Recent framing</h2></div>
    <div class="hang hang-3">
      {framed("framed-seagulls.jpg", "Framed painting of seagulls in flight", "Seagulls", "framed artwork")}
      {framed("framed-orange-daisies.jpg", "Framed textured painting of daisies on orange", "Orange daisies", "framed artwork")}
      {framed("framed-opera-house.jpg", "Framed naive painting of the Sydney Opera House", "Sydney Opera House", "framed artwork")}
    </div>
  </div>
</section>
""" + cta("Talk to us about your framing", "Bring your piece in to the gallery, or call Lyell or Julie to talk it through."))

# ---------------- PRINTING ----------------
PAPERS = [
 ("Art papers", [
  ("Highly Textured Elite Art Paper", "320gsm", "Archival, acid-free, 100% cotton rag French cold-press paper with a sharp random texture and a natural tone, without optical brighteners. Perfect for artwork reproductions."),
  ("Somerset Enhanced Velvet", "255gsm", "Softly textured 100% cotton mould-made paper with a natural white tone. A long-standing benchmark for reproductions, photography and consistent limited editions."),
  ("Museo Max Fine Art", "250gsm", "Medium-textured 100% cotton rag from one of the oldest paper makers in the world. Acid and lignin free, highest archival quality; optional protective coating so artists can add acrylics, pastels or pencil."),
  ("Museo Portfolio Rag", "300gsm", "Smooth 100% cotton paper for museum exhibition and portfolio prints. Neutral pH, acid and brightener free; optional protective coating."),
  ("Moab Lasal Matte", "230gsm", "A versatile brilliant-white matte paper for general photos, books, portfolios and proofs. pH neutral, acid and lignin free."),
 ]),
 ("Photographic papers", [
  ("Moab Lasal Exhibition Luster", "300gsm", "Triple resin-coated archival photo paper with a luminous white point for spectacular colour and deep blacks. Ozone and scuff resistant; the heavier weight resists kinks in large exhibition prints."),
  ("Moab Lasal Alpine Luster", "240gsm", "The medium-weight version of Exhibition Luster, with the same brilliant white satin finish and archival qualities."),
  ("Moab Lasal Proof-Photo Luster", "190gsm", "An economical everyday photographic paper with the same satin finish, pH neutral and acid free."),
  ("Professional Glossy Film", "225gsm", "Durable 100% archival polyester film with a super-gloss, almost metallic finish. Ideal for face-mounted acrylics, signage, banners and roll-up displays."),
  ("Moab Slickrock Metallic Pearl", "260gsm", "Archival metallic inkjet paper that gives images an almost 3D look. Black-and-white images shine, with deep blacks and bright highlights."),
 ]),
 ("Canvas, wallpaper and fabrics", [
  ("Premium Edition Canvas", "430gsm", "Bright white, archival, acid-free 70/30 cotton/polyester canvas with excellent water resistance and stretching qualities, finished with a Giclée protective coating."),
  ("Revivawall adhesive wallpaper", "polyester", "Permanent yet removable self-adhesive woven fabric for custom wallpaper. Won't strip paint or leave residue on most painted surfaces."),
  ("Belgian linen", "fabric", "Long considered the finest material for fine-art reproductions. Can be stretched like canvas, or used for quilting and cushions."),
  ("Pure cotton", "fabric", "The best fabric for intense colour; great for quilting, cushions, lampshades and bright displays. Optional clear coating."),
  ("Silk", "fabric", "Delicate in appearance yet durable, with soft colours from its open weave. Available in a couple of thicknesses."),
 ]),
]
paper_html = ""
for group, items in PAPERS:
    rows = "".join(f'<li><div class="paper-h"><h4>{n}</h4><span class="gsm">{g}</span></div><p>{d}</p></li>' for n, g, d in items)
    paper_html += f'<div class="paper-group"><h3>{group}</h3><ul class="papers">{rows}</ul></div>'

pages["printing.html"] = ("Fine-Art &amp; Wide-Format Printing, Clare SA | Blackman Gallery",
"Wide-format inkjet printing up to 1.1 m wide on archival art papers, photo papers, canvas, fabrics and wallpaper. Blackman Gallery, Clare, South Australia.",
page_hero("Printing", "Fine-art printing, up to 1.1&nbsp;m wide",
"We print on the highest quality papers, canvases and inks available, on a wide-format inkjet printer that handles images up to 1.1&nbsp;m (44&Prime;) wide and as long as you need.") + f"""
<section class="section">
  <div class="wrap split">
    <div class="split-text prose">
      <h2>A comprehensive range of media</h2>
      <p>Choose from numerous art papers, canvases, photographic papers and fabrics, as well as photographic plastic, wallpaper and metallic photo papers.</p>
      <p>We're always looking at new products. If you have a special request, we're happy to help find the perfect answer for your application.</p>
      <p class="note">All media are priced per square metre. Call us on <a href="{TEL}">{PHONE}</a> for current rates.</p>
    </div>
    <div class="split-media">
      {framed("adelaide-riverbank-print.jpg", "Night photograph of the Adelaide riverbank and city lights reflected in the Torrens", "Lake Torrens, Adelaide", "photographic print, Blackman Gallery photography")}
    </div>
  </div>
</section>

<section class="section section-wall">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">Print media</p><h2>Papers, canvas and fabrics</h2></div>
    <div class="paper-groups">{paper_html}</div>
  </div>
</section>

<section class="section">
  <div class="wrap narrow prose">
    <h2>Looking after digital prints</h2>
    <p>Because they're sensitive and water soluble, digital prints need the highest level of care when handling and framing. Always wear white gloves, and handle and transport prints on a clean rigid support sheet, such as archival corrugated plastic or foam centreboard. Never stack digital prints, covered or uncovered; store them in metal print drawers.</p>
    <p>Canvas prints should be handled the same way. They're treated with a Giclée archival protective coating, which helps protect against scratches, moisture and fungi, blocks ultraviolet light and gives a cleanable satin finish.</p>
  </div>
</section>
""" + cta("Ready to print?", "Tell us what you're printing and how big, and we'll suggest the right paper."))

# ---------------- ARTISTS ----------------
pages["artists.html"] = ("Giclée Prints &amp; Art Reproductions for Artists | Blackman Gallery Clare",
"Giclée reproductions of your artwork from a 1200-megapixel scan camera, printed on archival papers and canvas. Personal, in-house service in Clare, SA.",
page_hero("For artists", "Reproductions true to the original",
"We can reproduce your artwork with stunning accuracy, to the point where it's hard to tell the reproduction from the original.") + f"""
<section class="section">
  <div class="wrap split">
    <div class="split-text prose">
      <h2>Why the result depends on the process</h2>
      <p>You may have tried to reproduce your work and been disappointed. The end product relies on the resolution of the scan, the quality of the inks and print media, and above all the knowledge and skill of the person driving the software.</p>
      <h3>What we use</h3>
      <ul class="ticks ticks-tight">
        <li>A 1200-megapixel scan camera, hand made to order in Germany, with a Schneider APO-Componon lens</li>
        <li>The highest quality archival papers and printing substrates</li>
        <li>The highest quality inks</li>
        <li>A personal, in-house service from scan to final print</li>
      </ul>
      <p>That's 1200 megapixels, 20,000 &times; 20,000 pixels in red, green and blue. No, it's not a misprint.</p>
    </div>
    <div class="split-media">
      {framed("stamp-enlargement.jpg", "A huge enlargement of a 2/6 Australian postage stamp hanging in the gallery beside the tiny framed original", "Stamp super-enlargement", "scanned and printed in-house, with the original framed beside it")}
    </div>
  </div>
</section>

<section class="section section-wall">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">How it works</p><h2>From the original to the ultimate reproduction</h2></div>
    <ol class="steps">
      <li><span class="step-n">1</span><h3>Scan</h3><p>Your original is captured on our scan camera. We can scan any size original that fits through our door.</p></li>
      <li><span class="step-n">2</span><h3>Match</h3><p>Our monitor is constantly calibrated, so what we see is what we print. Every fine detail of colour and tone is kept in Photoshop.</p></li>
      <li><span class="step-n">3</span><h3>Print</h3><p>Large-format printing up to 1120&nbsp;mm wide and as long as you like, on the paper or canvas that best matches your original.</p></li>
      <li><span class="step-n">4</span><h3>Frame</h3><p>A one-stop shop: we can frame the finished prints too, leaving you more time in the studio.</p></li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap split split-rev">
    <div class="split-text prose">
      <h2>Our aims for you</h2>
      <ul class="ticks ticks-tight">
        <li>The highest quality Giclée prints at a competitive price, wherever you live in Australia or overseas</li>
        <li>More sales potential, with print media that closely match the original</li>
        <li>Solving your printing problems and framing issues</li>
        <li>Advice on your business ideas, and where you could create extra revenue</li>
      </ul>
      <p>You can be as involved as you like, right through to the final print. And if you're keen and the distance isn't too great, we'll come to you for a no-obligation chat.</p>
    </div>
    <aside class="card-note">
      <p class="kicker">Make an appointment</p>
      <p class="card-big">Talk to Daniel about reproductions</p>
      <p><a class="btn btn-pink" href="tel:+61439403023">{ICON_PHONE}<span>0439 403 023</span></a></p>
      <p>For framing, talk to Lyell or Julie at the gallery on <a href="{TEL}">{PHONE}</a>.</p>
    </aside>
  </div>
</section>
""" + cta("Let's reproduce your work", "Call the gallery or send us a message about your artwork."))

# ---------------- PHOTOGRAPHERS ----------------
pages["photographers.html"] = ("Printing for Photographers, Clare SA | Blackman Gallery",
"Archival photographic printing for professional and amateur photographers, with special rates for professionals. Blackman Gallery, Clare, South Australia.",
page_hero("For photographers", "Printing for photographers",
"We work with professional and amateur photographers alike, printing your images in the highest quality.") + f"""
<section class="section">
  <div class="wrap two-col">
    <div class="col-card">
      <p class="kicker">Professionals</p>
      <h2>A rate that suits your business</h2>
      <p>Please contact us to discuss your needs. We're happy to talk about a special printing rate that suits your business, and we make every effort to match competitors' prices on quantity, quality and service. Give us the opportunity to help you.</p>
    </div>
    <div class="col-card">
      <p class="kicker">Amateurs</p>
      <h2>Raise the bar with your photography</h2>
      <p>We'd love to print your images in the highest quality, to your complete satisfaction. We can also share helpful hints and techniques to expand your knowledge and abilities.</p>
    </div>
  </div>
</section>

<section class="section section-wall">
  <div class="wrap">
    <figure class="work pano">
      <div class="frame"><div class="mat"><img src="images/noarlunga-jetty-panorama.jpg" alt="Wide panorama of Port Noarlunga jetty and beach under a deep blue sky"></div></div>
      <figcaption class="label"><span class="label-t">Noarlunga Jetty</span><span class="label-m">panoramic print, Blackman Gallery photography</span></figcaption>
    </figure>
    <div class="pano-note">
      <h2>Long prints, no problem</h2>
      <p>Our wide-format printer handles prints up to 1.1&nbsp;m wide and as long as you need: ideal for panoramas. Choose from luster, metallic, glossy film, fine-art rag and canvas. <a href="printing.html">See all print media</a>.</p>
    </div>
  </div>
</section>
""" + cta("Let's print your photos", "Call us or send your enquiry, and tell us about the prints you have in mind."))

# ---------------- RESTORATIONS ----------------
def ba(slug, alt_b, alt_a, title, cls=""):
    return f"""<figure class="ba-pair {cls}">
  <div class="ba">
    <figure><img src="images/restore-{slug}-before.jpg" alt="{alt_b}"><figcaption>Before</figcaption></figure>
    <figure><img src="images/restore-{slug}-after.jpg" alt="{alt_a}"><figcaption>After</figcaption></figure>
  </div>
  <figcaption class="label"><span class="label-t">{title}</span></figcaption>
</figure>"""

pages["restorations.html"] = ("Photo Restoration in Clare SA | Blackman Gallery",
"Specialised photo restoration: old or damaged images on glass slide, film negative or paper print rebuilt, reprinted on archival papers and framed. Clare, SA.",
page_hero("Photo restoration", "Your old photos, rebuilt and renewed",
"Our specialised restoration service can rebuild and renew old or damaged photographs, whether they're on glass slide, film negative or paper print.") + f"""
<section class="section">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">Before and after</p><h2>Some of our restorations</h2></div>
    <div class="ba-list">
      {ba("street", "Faded, scratched panorama of an early country street", "The country street panorama restored", "Early country street", "wide")}
      {ba("portrait", "Studio portrait of a little girl, faded and stained", "The same portrait restored with clean, even colour", "Studio portrait")}
      {ba("wedding", "Wedding portrait badly flaked and damaged", "The wedding portrait fully restored", "Wedding portrait")}
      {ba("train", "Faded old photograph of a steam train at a station", "The steam train photograph restored with clear contrast", "Steam train at the station")}
    </div>
  </div>
</section>

<section class="section section-wall">
  <div class="wrap split">
    <div class="split-text prose">
      <h2>Built to last</h2>
      <p>We couple our restoration skills with printing on archival papers and materials, using high-quality inks that are fade resistant for 200 years, to keep your photographs safe for the future.</p>
      <p>Protect them with our museum-quality framing, using archival acid-free materials: a time capsule for your treasures.</p>
    </div>
    <aside class="card-note">
      <p class="kicker">Ask for advice</p>
      <p class="card-big">Talk to Daniel about your photos</p>
      <p><a class="btn btn-pink" href="{TEL}">{ICON_PHONE}<span>{PHONE}</span></a></p>
      <p>Or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </aside>
  </div>
</section>
""" + cta("Have a photo that needs saving?", "Bring it in to the gallery, or call us first to talk it over."))

# ---------------- CONTACT ----------------
pages["contact.html"] = ("Contact Blackman Gallery | 130A Main North Road, Clare SA",
"Contact Blackman Gallery in Clare, SA: phone (08) 8842 1444, email info@blackmangallery.com.au, or visit us at 130A Main North Road.",
page_hero("Contact", "Come and see us in Clare",
"Call, email or send an enquiry below. Better still, drop in and meet us. We'd love to show you the gallery.") + f"""
<section class="section">
  <div class="wrap contact">
    <div class="contact-info">
      <dl class="facts">
        <div><dt>Gallery</dt><dd><a href="{TEL}">{PHONE}</a></dd></div>
        <div><dt>Reproductions (Daniel)</dt><dd><a href="tel:+61439403023">0439 403 023</a></dd></div>
        <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
        <div><dt>Address</dt><dd>130A Main North Road<br>Clare SA 5453</dd></div>
      </dl>
      <p><a class="btn btn-line" href="{MAPS}">{ICON_PIN}<span>Get directions</span></a></p>
      <p class="note">Travelling from out of town? Give us a call before you visit.</p>
      {framed("gallery-shopfront.jpg", "Blackman Gallery building on Main North Road, Clare", "Blackman Gallery", "130A Main North Road")}
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <h2>Send an enquiry</h2>
      <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div class="field-row">
        <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      </div>
      <div class="field"><label for="f-about">What's it about?</label><select id="f-about" name="about"><option>Framing</option><option>Printing</option><option>Art reproductions</option><option>Photo printing</option><option>Photo restoration</option><option>Something else</option></select></div>
      <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="6" required></textarea></div>
      <button class="btn btn-pink btn-lg" type="submit">Send enquiry</button>
    </form>
  </div>
</section>
""")

pages["thanks.html"] = ("Thanks for your enquiry | Blackman Gallery",
"Thanks for contacting Blackman Gallery in Clare, SA. We'll be in touch soon.",
page_hero("Message sent", "Thank you, we'll be in touch",
f"Thanks for your enquiry. We'll get back to you as soon as we can. If it's urgent, call the gallery on <a href=\"{TEL}\">{PHONE}</a>.",
'<p><a class="btn btn-line" href="index.html">Back to the home page</a></p>'))

pages["404.html"] = ("Page not found | Blackman Gallery",
"Sorry, that page isn't here. Find framing, printing, reproductions and photo restoration at Blackman Gallery, Clare SA.",
page_hero("404", "This wall is empty",
"Sorry, we couldn't find that page. It may have moved when our website was updated.",
'<p><a class="btn btn-pink" href="index.html">Go to the home page</a> <a class="btn btn-line" href="contact.html">Contact us</a></p>'))

for f, (title, desc, body) in pages.items():
    (SITE / f).write_text(head(f, title, desc) + header(f) + body + footer(), "utf-8")

urls = "".join(f"<url><loc>{DOMAIN}{'' if f == 'index.html' else f}</loc></url>" for f in pages if f not in ("thanks.html", "404.html"))
(SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', "utf-8")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}sitemap.xml\n", "utf-8")
print("built", len(pages), "pages")

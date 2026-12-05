# Juno's page generator for this lead (not deployed). Run: python3 source/build.py
import json, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "site"
DOM = "https://www.toowoombapictureframing.com.au/"
OFFICE = '<a href="tel:+61746597330">(07) 4659 7330</a>'
RICH = '<a href="tel:+61421860425">0421 860 425</a>'
GAYLE = '<a href="tel:+61428306074">0428 306 074</a>'
EMAIL = '<a href="mailto:gaylesframing@bigpond.com">gaylesframing@bigpond.com</a>'
ADDR = "2 Kingston Street (corner of Gilbert Street), Toowoomba QLD 4350"
ICON_PHONE = '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
ICON_ARROW = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
NAV = [("index.html", "Home"), ("services.html", "Services"), ("why-gayles.html", "Why Gayle's"), ("gallery.html", "Gallery"), ("about.html", "About"), ("contact.html", "Contact")]
OG_IMG = DOM + "images/framed-rabbitohs-jersey.jpg"

def page(fn, title, desc, body, extra_head=""):
    url = DOM + ("" if fn == "index.html" else fn)
    nav = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == fn else ""}>{t}</a></li>' for h, t in NAV)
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
<meta property="og:image" content="{OG_IMG}">
<meta property="og:locale" content="en_AU">
<meta name="theme-color" content="#1d1f1c">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@500;600&family=Nunito+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span>Office {OFFICE}</span><span>{EMAIL}</span><span>2 Kingston St, Toowoomba</span></div></div>
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="index.html"><img src="images/gayles-framing-logo-dark.png" alt="Gayle's Framing home" width="765" height="373"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span class="menu-label">Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul>{nav}</ul>
      <a class="btn btn-primary" href="tel:+61746597330">{ICON_PHONE} 4659 7330</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <img class="foot-logo" src="images/gayles-framing-logo-white.png" alt="Gayle's Framing" width="765" height="373" loading="lazy">
        <p>Custom picture framing in Toowoomba, hand cut and assembled on our premises. Owned and operated by Gayle and Richard Ashton.</p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li>Office {OFFICE}</li>
          <li>Richard {RICH}</li>
          <li>Gayle {GAYLE}</li>
          <li>{EMAIL}</li>
          <li>{ADDR}</li>
        </ul>
      </div>
      <div>
        <h2>Pages</h2>
        <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
      </div>
    </div>
    <p class="foot-base">© 2026 Gayle's Framing, Toowoomba</p>
  </div>
</footer>
<script src="script.js"></script>
</body>
</html>
'''
    (OUT / fn).write_text(html, "utf-8")

def cta(heading="Have something special to frame?", text="Bring it in to our Kingston Street showroom for a design consultation, or give us a call."):
    return f'''<section class="cta">
  <div class="wrap cta-in">
    <div><h2>{heading}</h2><p>{text}</p></div>
    <div class="hero-actions">
      <a class="btn btn-light" href="tel:+61746597330">{ICON_PHONE} (07) 4659 7330</a>
      <a class="btn btn-outline-light" href="contact.html">Find us {ICON_ARROW}</a>
    </div>
  </div>
</section>'''

def head(eyebrow, h1, lead):
    return f'''<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>'''

# ---------- index ----------
ld = {"@context": "https://schema.org", "@type": "Store", "name": "Gayle's Framing", "url": DOM,
      "logo": DOM + "images/gayles-framing-logo-dark.png", "image": OG_IMG,
      "telephone": "+61 7 4659 7330", "email": "gaylesframing@bigpond.com",
      "address": {"@type": "PostalAddress", "streetAddress": "2 Kingston Street", "addressLocality": "Toowoomba",
                  "addressRegion": "QLD", "postalCode": "4350", "addressCountry": "AU"},
      "founder": [{"@type": "Person", "name": "Gayle Ashton"}, {"@type": "Person", "name": "Richard Ashton"}]}
page("index.html", "Gayle's Framing | Custom Picture Framing in Toowoomba",
     "Custom picture framing in Toowoomba: memorabilia and jersey framing, war medals, 3D shadow boxes, canvas stretching, mirrors and more. 2 Kingston Street. Call (07) 4659 7330.",
f'''<section class="hero">
  <div class="wrap hero-in">
    <div>
      <p class="eyebrow">Custom picture framing · Toowoomba</p>
      <h1>Turn your moments into lasting memories</h1>
      <p class="lead">"You never really know the importance of a moment until it becomes a memory." At Gayle's Framing, every frame is custom cut and assembled by hand on our premises, so your precious pieces never have to leave our site.</p>
      <p>Find us at 2 Kingston Street, on the corner of Gilbert Street in the Mort Estate.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="tel:+61746597330">{ICON_PHONE} Call (07) 4659 7330</a>
        <a class="btn btn-outline" href="gallery.html">See our framing {ICON_ARROW}</a>
      </div>
    </div>
    <div class="hero-pics frames">
      <figure><img src="images/framed-rabbitohs-jersey.jpg" alt="Rabbitohs rugby league jersey framed in a black shadow box" width="575" height="652"></figure>
      <figure><img src="images/framed-horse-artwork.jpg" alt="Ink horse artwork in a black frame with a white mat" width="505" height="645"></figure>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap split">
    <div class="framed"><img src="images/framing-a-jersey-in-the-workshop.jpg" alt="Gayle's Framing staff laying out a jersey for framing in the workshop" width="700" height="466" loading="lazy"></div>
    <div>
      <p class="eyebrow">Warm, friendly, made for you</p>
      <h2>A framing service tailored to you</h2>
      <p>At Gayle's Framing we believe we provide a custom framing service and environment that is warm, friendly and individually tailored to your framing requirements.</p>
      <p>Throughout the design consultation you get the most up-to-date advice on the framing best suited to your object, artwork or piece. Our products are sourced from around the world and are used to preserve, protect and enhance whatever you're framing.</p>
      <a class="btn btn-primary" href="about.html">About Gayle &amp; Richard {ICON_ARROW}</a>
    </div>
  </div>
</section>

<section class="block alt">
  <div class="wrap">
    <div class="intro center">
      <p class="eyebrow">What we frame</p>
      <h2>Whatever you collect, we can frame it</h2>
      <p>From holiday photos to the diploma you studied hard for, wedding memories, war medals and signed jerseys.</p>
    </div>
    <div class="cards">
      <article class="card">
        <img src="images/framed-war-medals-and-portrait.jpg" alt="War medals framed with a portrait and service details" width="295" height="573" loading="lazy" style="aspect-ratio:3/2;object-fit:contain;background:#eef0ea;padding:.5rem">
        <div class="card-body"><h3>Memorabilia &amp; medals</h3><p>War medals, sporting jerseys, cricket bats and balls, footy boots, collectables, awards and more.</p><a class="more" href="services.html">All services {ICON_ARROW}</a></div>
      </article>
      <article class="card">
        <img src="images/police-service-shadow-box.jpg" alt="Police service shadow box with epaulettes, badges, medals and a photo" width="442" height="497" loading="lazy" style="aspect-ratio:3/2;object-fit:contain;background:#eef0ea;padding:.5rem">
        <div class="card-body"><h3>3D shadow boxes</h3><p>Specially built frames that create a 3D effect around jerseys, instruments, baby clothes and keepsakes.</p><a class="more" href="why-gayles.html#shadow-box">About 3D framing {ICON_ARROW}</a></div>
      </article>
      <article class="card">
        <img src="images/framed-jacaranda-photograph.jpg" alt="Photograph of jacaranda blossom in front of a heritage building, framed" width="553" height="421" loading="lazy" style="aspect-ratio:3/2;object-fit:contain;background:#eef0ea;padding:.5rem">
        <div class="card-body"><h3>Art, photos &amp; canvas</h3><p>Picture and poster framing, canvas stretching and printing, mirrors, embroidery and tapestry.</p><a class="more" href="gallery.html">See the gallery {ICON_ARROW}</a></div>
      </article>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap split rev">
    <div class="framed small"><img src="images/framer-cutting-a-mat.jpg" alt="Framer measuring a mat board at the workbench in the showroom" width="315" height="325" loading="lazy"></div>
    <div>
      <p class="eyebrow">Hand made on site</p>
      <h2>Quality craftsmanship, without the long wait</h2>
      <ul class="ticks">
        <li>All frames custom cut and assembled by hand on our premises</li>
        <li>Plenty of mouldings to choose from</li>
        <li>Computerised mat cutter for unique corner cuts and designs</li>
        <li>Each finished piece checked before it goes home</li>
        <li>Usually completed within 5 working days (subject to material availability)</li>
      </ul>
      <a class="btn btn-outline" href="why-gayles.html">Why people choose Gayle's {ICON_ARROW}</a>
    </div>
  </div>
</section>

{cta()}''', extra_head='\n<script type="application/ld+json">' + json.dumps(ld) + '</script>')

# ---------- services ----------
SV = ["Picture framing", "Memorabilia framing", "Canvas stretching", "Mirror framing", "Football jersey framing", "Cricket bats and balls",
      "Graduation photos", "Diplomas and degrees", "Collectables", "Wedding, family and holiday photos", "Block mounting", "Laminating",
      "Poster framing", "Award framing", "War medal framing", "Musical instruments", "CDs and covers", "Baby clothes or a favourite cuddly toy",
      "Ballet shoes", "Footy boots", "Embroidery and tapestry specialist", "Corporate work", "Charity framing", "Gift vouchers",
      "Hanging systems and installation", "And much more"]
page("services.html", "Framing Services | Gayle's Framing Toowoomba",
     "Custom framing services at Gayle's Framing, Toowoomba: memorabilia, jerseys, medals, diplomas, canvas stretching, mirrors, embroidery and tapestry, hanging systems and gift vouchers.",
f'''{head("Our services", "Custom framing services", "Custom framing is all about choosing the right colours and styles to suit your decor and budget.")}
<section class="block">
  <div class="wrap split">
    <div>
      <h2>Made by hand, right here</h2>
      <p>All frames are individually custom cut and assembled by hand on our premises. This means your precious pieces never have to leave our site. The finished product is high quality and unique to your framing requirements.</p>
      <p>We have plenty of mouldings to choose from, and our computerised mat cutter allows for unique corner cuts and designs to give that individual touch.</p>
      <p>We can individualise a frame for any project you've created yourself, such as embroidery, tapestry, or coin and card collections. Whatever you collect, custom framing is a great way to display it for others to view and enjoy.</p>
    </div>
    <div class="framed"><img src="images/framed-junior-rugby-league-photos.jpg" alt="Collage of junior rugby league photos framed with a blue mat" width="501" height="645"></div>
  </div>
</section>
<section class="block alt">
  <div class="wrap">
    <h2>Popular services</h2>
    <p>We offer all aspects of framing and much more. Here are some of the most popular:</p>
    <ul class="svc-grid">{"".join(f"<li>{x}</li>" for x in SV)}</ul>
  </div>
</section>
<section class="block">
  <div class="wrap split rev">
    <div>
      <h2>Artwork, posters &amp; hanging systems</h2>
      <p>We also have artwork and posters for sale.</p>
      <p>If you like the idea of hanging artwork without damaging your walls, we stock a range of non-destructive picture hanging options to suit any size frame, and we can install them for you.</p>
      <a class="btn btn-primary" href="contact.html">Visit the showroom {ICON_ARROW}</a>
    </div>
    <div class="framed"><img src="images/framed-tail-light-photograph.jpg" alt="Photograph of a classic car tail light in a black frame with a white mat" width="563" height="327" loading="lazy"></div>
  </div>
</section>
{cta()}''')

# ---------- why ----------
R = [
 ("craft", "Quality craftsmanship", '''<p>Custom framing is a specialised craft that uses Australian and imported materials to create an individual frame for each item, providing you with a personalised service and something unique for your home or office.</p>
<p>The Australian custom framing industry is very individualised (there is no national association), so it pays to choose your framer carefully. Our framers plan their workloads so every item gets individual attention as it passes through the workshop, and each piece is checked to make sure it meets your requirements.</p>
<p>Our framing is completed within 5 working days (subject to material availability), so you don't have to wait too long.</p>'''),
 ("mouldings", "A large range of mouldings", '''<p>Moulding is the material the frame is made from. You'll choose from corner samples on our display boards during your consultation. Mouldings come in three kinds:</p>
<ul><li><strong>Timber:</strong> generally preferred, with a good range of colours and profiles, and a back surface that can be taped to seal the frame against dust, dirt and insects.</li>
<li><strong>Synthetic:</strong> has improved in recent years, though not always as strong for larger frames.</li>
<li><strong>Aluminium:</strong> available in a range of colours and styles and sometimes a good alternative to timber, but it needs extra care in handling and can't be sealed the way timber can.</li></ul>'''),
 ("mats", "Mat boards", '''<p>A mat board separates the item from the frame, enhances its presentation and, importantly, stops the glass touching the artwork (glass and artwork left in contact can bond together). Mats come in many colours and can be decorated with shaped corners, V-grooves or French lines.</p>
<p>Mat widths can be equal on all sides, or "bottom-weighted" with a wider bottom edge, a tradition from when pictures hung high on large walls. Two mats are most common: the top one sets the feeling of the piece, and a narrow under-mat picks out a colour in the image. If you don't want to enlarge the piece, there are also products that keep the glass off the artwork without a mat.</p>'''),
 ("glass", "Glass or acrylic covers", '''<p>Acrylic is lighter and doesn't break as easily, but scratches more easily. Glass is normally 2 mm clear float glass. Where reflection is a problem we use an American reflection-control glass etched on just one side for better clarity, and where UV light is the concern there are grades offering either 45% or 97% protection.</p>'''),
 ("conservation", "Conservation framing for works of value", '''<p>Conservation framing uses materials and techniques that preserve the item, so valuable artwork can be taken out of its frame in the same condition it went in. We'll advise whether your piece needs it, and explain the methods and products we propose so you can be sure they suit its value.</p>'''),
 ("shadow-box", "3D shadow box framing", '''<p>One of the most creative parts of custom framing. Sports jerseys, bats and balls, musical instruments, childhood memorabilia and company products can be framed in specially built frames that create a 3D effect around the item.</p>
<p>Options include a cabinet that opens so the item can be taken out, or an acrylic case that shows the object from every side.</p>'''),
 ("design", "Design help", '''<p>It's important you feel comfortable with your framer. Our staff are experienced in working with people just like you, and designing a unique arrangement for your pieces should be a time of mutual enjoyment, even if custom framing is new to you.</p>'''),
 ("service", "Customer service: our number one priority", '''<p>We've left this till last on purpose, even though it's the most important point: without good customer service, everything else is meaningless.</p>
<p>We work with you to design the most appropriate arrangement for each item, and we'll give you as much time as you need to be totally happy with your choice when you leave the showroom.</p>'''),
]
page("why-gayles.html", "Why Choose Gayle's Framing | Framing Guide, Toowoomba",
     "Why Toowoomba customers choose Gayle's Framing: hand-made frames, a large range of mouldings, mat boards, glass options, conservation and 3D shadow box framing.",
f'''{head("Why Gayle's", "Why people choose Gayle's Framing", "A plain-English guide to custom framing: what goes into a quality frame, and how we look after your pieces.")}
<section class="block">
  <div class="wrap">
    <div class="reasons">{"".join(f'<article class="reason" id="{i}"><h3>{t}</h3>{b}</article>' for i, t, b in R)}</div>
  </div>
</section>
{cta("Ready to talk about your framing?")}''')

# ---------- gallery ----------
G = [("framed-rabbitohs-jersey", "Rabbitohs jersey in a shadow box", 575, 652),
     ("framed-war-medals-and-portrait", "War medals with portrait and service details", 295, 573),
     ("framed-horse-artwork", "Ink horse artwork", 505, 645),
     ("police-service-shadow-box", "Police service shadow box", 442, 497),
     ("framed-jacaranda-photograph", "Jacaranda photograph", 553, 421),
     ("framed-junior-rugby-league-photos", "Junior rugby league photo collage", 501, 645),
     ("framed-tail-light-photograph", "Classic car tail light photograph", 563, 327),
     ("wedding-canvas-print", "Wedding photo on stretched canvas", 521, 654)]
items = "".join(f'<li><a href="images/{f}.jpg" data-lightbox="work" data-caption="{c}"><img src="images/{f}.jpg" alt="{c}" width="{w}" height="{h}" loading="lazy"><span class="cap">{c}</span></a></li>' for f, c, w, h in G)
page("gallery.html", "Framing Gallery | Gayle's Framing Toowoomba",
     "Examples of custom framing by Gayle's Framing, Toowoomba: framed jerseys, war medals, shadow boxes, artwork, photographs and canvas prints.",
f'''{head("Gallery", "Some of our framing", "Jerseys, medals, shadow boxes, artwork and canvas. Tap a photo to see it larger.")}
<section class="block">
  <div class="wrap">
    <ul class="gallery">{items}</ul>
  </div>
</section>
{cta("Like what you see?")}''')

# ---------- about ----------
page("about.html", "About Gayle &amp; Richard Ashton | Gayle's Framing Toowoomba",
     "Gayle's Framing is owned and operated by Gayle and Richard Ashton at 2 Kingston Street, Toowoomba, on the corner of Gilbert Street in the Mort Estate.",
f'''{head("About us", "Gayle &amp; Richard Ashton", "Gayle's Framing is owned and operated by Gayle and Richard Ashton, and is centrally located in Toowoomba.")}
<section class="block">
  <div class="wrap split">
    <div>
      <h2>A family-run framing shop</h2>
      <p>Our showroom and workshop are at 2 Kingston Street, on the corner of Gilbert Street in the Mort Estate. Every frame is cut and assembled by hand right here, so your pieces never have to leave our site.</p>
      <p>We believe in a custom framing service and environment that is warm, friendly and individually tailored to your framing requirements. Throughout your design consultation we'll give you the most up-to-date advice on the framing best suited to your object, artwork or piece.</p>
      <p>Our products are sourced from around the world and are used to preserve, protect and enhance whatever you bring us to frame.</p>
    </div>
    <div class="framed"><img src="images/gayles-framing-shop-kingston-street.jpg" alt="Gayle's Picture Framing sign at the gate of the Kingston Street premises" width="498" height="388"></div>
  </div>
</section>
<section class="block alt">
  <div class="wrap split rev">
    <div>
      <h2>Talk to us directly</h2>
      <p>Call the office on {OFFICE}, or reach Richard on {RICH} or Gayle on {GAYLE}. You can also email {EMAIL}.</p>
      <a class="btn btn-primary" href="contact.html">Contact &amp; directions {ICON_ARROW}</a>
    </div>
    <div class="framed"><img src="images/framing-a-jersey-in-the-workshop.jpg" alt="Laying out a jersey for framing in the workshop" width="700" height="466" loading="lazy"></div>
  </div>
</section>
{cta()}''')

# ---------- contact ----------
page("contact.html", "Contact Gayle's Framing | 2 Kingston Street, Toowoomba",
     "Contact Gayle's Framing, 2 Kingston Street (corner Gilbert Street), Toowoomba. Office (07) 4659 7330, Richard 0421 860 425, Gayle 0428 306 074, gaylesframing@bigpond.com.",
f'''{head("Contact", "Contact Gayle's Framing", "Call, email, send us a message or drop into the showroom.")}
<section class="block">
  <div class="wrap contact-grid">
    <div class="info" id="find-us">
      <h2>Visit or call</h2>
      <dl>
        <div><dt>Address</dt><dd>2 Kingston Street<br>Corner of Gilbert Street, Mort Estate<br>Toowoomba QLD 4350</dd></div>
        <div><dt>Office</dt><dd>{OFFICE}</dd></div>
        <div><dt>Richard</dt><dd>{RICH}</dd></div>
        <div><dt>Gayle</dt><dd>{GAYLE}</dd></div>
        <div><dt>Email</dt><dd>{EMAIL}</dd></div>
        <div><dt>Opening hours</dt><dd>Please call before you visit to check we're in.</dd></div>
      </dl>
    </div>
    <div>
      <h2>Send us a message</h2>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="field"><label for="f-subject">Subject</label><input id="f-subject" name="subject" type="text" required></div>
        <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" required></textarea></div>
        <button class="btn btn-primary" type="submit">Send message</button>
        <p class="form-note">Tell us what you'd like framed and roughly how big it is.</p>
      </form>
    </div>
  </div>
  <div class="wrap">
    <div class="map"><iframe title="Map showing 2 Kingston Street, Toowoomba" src="https://maps.google.com/maps?q=2%20Kingston%20Street%2C%20Toowoomba%20QLD%204350&amp;z=15&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>''')

page("thanks.html", "Thanks for Your Message | Gayle's Framing",
     "Thanks for contacting Gayle's Framing in Toowoomba. We'll be in touch soon.",
f'''<section class="block"><div class="wrap center intro">
  <h1>Thanks, we've got your message</h1>
  <p class="lead">We'll get back to you as soon as we can. If it's urgent, call the office on {OFFICE}.</p>
  <a class="btn btn-primary" href="index.html">Back to home</a>
</div></section>''')
page("404.html", "Page Not Found | Gayle's Framing",
     "Sorry, that page couldn't be found on the Gayle's Framing website.",
f'''<section class="block"><div class="wrap center intro">
  <h1>Sorry, that page isn't here</h1>
  <p class="lead">It may have moved when the website was updated. Try one of these instead:</p>
  <p><a class="btn btn-primary" href="/index.html">Home</a> <a class="btn btn-outline" href="/services.html">Services</a> <a class="btn btn-outline" href="/contact.html">Contact</a></p>
</div></section>''')

(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n")
locs = "".join(f"  <url><loc>{DOM}{'' if p == 'index.html' else p}</loc></url>\n" for p, _ in NAV)
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{locs}</urlset>\n')
(OUT / "_redirects").write_text("/contact-us  /contact.html  301\n/index.php  /  301\n")
print("built")

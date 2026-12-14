#!/usr/bin/env python3
"""Builds leads/keith-hall-bodyworks-clermont/site/*.html from one place.
Run source/make.sh (copies photos, builds, optimises images, self-hosts fonts)."""
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://www.keithhallbodyworks.com.au/"
NAME = "Keith Hall Bodyworks"
PHONE, PHONE_T = "(07) 4983 3483", "tel:+61749833483"
FAX = "(07) 4983 1982"
EMAIL = "info@keithhallbodyworks.com.au"
ADDR1, ADDR2 = "9 Frederick Street", "Clermont QLD 4721"
ABN = "70 088 749 771"
MAPS = "https://www.google.com/maps/search/?api=1&query=Keith+Hall+Bodyworks+9+Frederick+Street+Clermont+QLD+4721"
YEAR = 2026


def ic(name):
    p = {
        "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
        "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
        "car": '<path d="M3 16v-4l2-5h14l2 5v4"/><path d="M3 12h18M3 16h18v2h-3v-2M6 16v2H3"/>',
        "spray": '<path d="M7 10h6v11H7zM9 10V7h2v3M13 4h2M16 2v2M16 6v2M18 4h2"/>',
        "hammer": '<path d="m14 4 6 6-3 3-6-6zM11 7 3 15l3 3 8-8"/>',
        "people": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A5 5 0 0 1 21 19"/>',
        "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
        "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
        "check": '<path d="m5 12 4.5 4.5L19 7"/>',
        "cross": '<path d="M6 6l12 12M18 6 6 18"/>',
        "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
        "clockfast": '<circle cx="13" cy="13" r="8"/><path d="M13 9v4l3 2M3 6h4M2 10h3"/>',
        "quote": '<path d="M4 5h16v11H9l-5 4z"/>',
    }[name]
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'


# The KHB beetle from their roadside sign, redrawn (their sign photo is too soft to use).
def beetle(cls="beetle", title=None):
    t = f"<title>{title}</title>" if title else ""
    aria = 'role="img"' if title else 'aria-hidden="true"'
    return (f'<svg class="{cls}" viewBox="0 0 120 64" {aria}>{t}'
            '<path class="b-body" d="M8 46c0-7 3-12 10-14l10-3c6-12 18-20 34-20 17 0 28 9 35 21l9 3c5 2 8 7 8 13v3H8z"/>'
            '<path class="b-line" d="M31 29c6-9 16-14 31-14 14 0 24 6 30 15" fill="none"/>'
            '<circle class="b-wheel" cx="31" cy="49" r="10"/><circle class="b-hub" cx="31" cy="49" r="4"/>'
            '<circle class="b-wheel" cx="91" cy="49" r="10"/><circle class="b-hub" cx="91" cy="49" r="4"/>'
            '<text class="b-text" x="61" y="41" text-anchor="middle">KHB</text></svg>')


NAV = [("index.html", "Home"), ("services.html", "Services"), ("workshop.html", "Our workshop"),
       ("testimonials.html", "Testimonials"), ("quote.html", "Request a quote"), ("contact.html", "Contact")]


def head(page, title, desc, extra=""):
    url = DOMAIN + ("" if page == "index.html" else page)
    nav = "".join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else "") + f">{t}</a></li>" for h, t in NAV)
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
<meta name="theme-color" content="#141414">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Antonio:wght@700&amp;family=Public+Sans:wght@400;600&amp;display=swap">
<link rel="stylesheet" href="styles.css">{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="{NAME}, home">{beetle()}<span class="brand-txt"><span class="brand-name">Keith Hall</span><span class="brand-sub">Bodyworks · Clermont</span></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="btn btn-red head-cta" href="{PHONE_T}">{ic('phone')}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
"""


def foot(page):
    nav = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f"""</main>
<div class="ripple" aria-hidden="true"></div>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <p class="foot-name">{beetle('beetle beetle-foot')}<span>{NAME}</span></p>
      <p class="slogan-sm">You bend ’em. We mend ’em.</p>
      <p>Family-owned crash repairs and spray painting in Clermont, Central Queensland. Recommended repairer for all major insurance companies.</p>
    </div>
    <div>
      <h2 class="foot-h">Contact</h2>
      <ul class="foot-list">
        <li>{ic('phone')}<a href="{PHONE_T}">{PHONE}</a></li>
        <li>{ic('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{ic('pin')}<a href="{MAPS}" rel="noopener">{ADDR1}, {ADDR2}</a></li>
        <li>{ic('clock')}<span>Monday to Friday, 7:30am to 4:30pm</span></li>
      </ul>
    </div>
    <nav aria-label="Footer">
      <h2 class="foot-h">Pages</h2>
      <ul class="foot-nav">{nav}</ul>
    </nav>
  </div>
  <div class="wrap foot-base">
    <p>© {YEAR} Keith Hall Bodyworks Pty Ltd · ABN <span class="nowrap">{ABN}</span></p>
  </div>
</footer>
<div class="callbar">
  <a class="btn btn-red" href="{PHONE_T}">{ic('phone')}<span>Call now</span></a>
  <a class="btn btn-light" href="quote.html">{ic('camera')}<span>Get a quote</span></a>
</div>
<script src="script.js" defer></script>
</body>
</html>
"""


def page_header(kicker, h1, lead, img=None, alt=""):
    pic = (f'<figure class="ph-photo"><img src="images/{img}" alt="{alt}"></figure>' if img else "")
    return f"""<section class="page-head{' has-photo' if img else ''}">
  <div class="wrap ph-in">
    <div class="ph-txt">
      <p class="kicker">{kicker}</p>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </div>
    {pic}
  </div>
</section>
"""


def cta_band(h="Had a bump? Give us a call.", p="Talk to Keith Hall Bodyworks about your repair, or send us your VIN and a few photos for a quote."):
    return f"""<section class="cta-band">
  <div class="wrap cta-in">
    <div>
      <h2>{h}</h2>
      <p>{p}</p>
    </div>
    <div class="cta-btns">
      <a class="btn btn-red btn-lg" href="{PHONE_T}">{ic('phone')}<span>{PHONE}</span></a>
      <a class="btn btn-outline-light btn-lg" href="quote.html">{ic('camera')}<span>Request a quote</span></a>
    </div>
  </div>
</section>
"""


HOURS = """<table class="hours">
  <caption class="sr">Opening hours</caption>
  <tbody>
    <tr><th scope="row">Monday to Friday</th><td>7:30am – 4:30pm</td></tr>
    <tr><th scope="row">Saturday &amp; Sunday</th><td>Closed</td></tr>
  </tbody>
</table>"""

TESTIMONIALS = [
    "We are very happy with the service given by KHB. Everything has been problem-free and the quality of repairs is really excellent.",
    "Fantastic. I was not inconvenienced at all and the service exceeded my expectations.",
    "I have never been treated better by another company. You and the repairer are a credit to your industries.",
    "Wonderful service, thank you.",
    "I have always received great service from KHB. I wouldn’t take my car anywhere else!",
    "Thank you very much indeed for your great service.",
    "It’s the small touches that make the difference. You even vacuumed and cleaned the car before I picked it up!",
    "Your service was really excellent. I appreciate the speed and efficiency of your work.",
    "Thank you for your help and prompt attention when we needed it.",
]


def write(name, html):
    (SITE / name).write_text(html, encoding="utf-8")


# ---------------------------------------------------------------- home
jsonld = {
    "@context": "https://schema.org",
    "@type": "AutoBodyShop",
    "name": NAME,
    "url": DOMAIN,
    "image": DOMAIN + "images/og-image.jpg",
    "telephone": "+61 7 4983 3483",
    "faxNumber": "+61 7 4983 1982",
    "email": EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Clermont",
                "addressRegion": "QLD", "postalCode": "4721", "addressCountry": "AU"},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                   "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                                   "opens": "07:30", "closes": "16:30"}],
    "taxID": ABN.replace(" ", ""),
    "slogan": "You bend 'em, we mend 'em.",
}
home = head("index.html", "Keith Hall Bodyworks | Crash Repairs & Spray Painting, Clermont QLD",
            "Family-owned crash repairer in Clermont, Central Queensland. Panel beating and spray painting with the Debeer refinishing system. Recommended repairer for all major insurers.",
            f'\n<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>')
home += f"""<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-txt">
      <p class="slogan"><span>You bend ’em.</span> <span>We mend ’em.</span></p>
      <h1>Crash repairs and spray painting in Clermont</h1>
      <p class="lead">A family owned and run workshop with over 30 years in the industry, repairing your vehicle back to the manufacturer’s original fit and finish.</p>
      <div class="hero-btns">
        <a class="btn btn-red btn-lg" href="{PHONE_T}">{ic('phone')}<span>Call {PHONE}</span></a>
        <a class="btn btn-ghost btn-lg" href="quote.html">{ic('camera')}<span>Request a quote</span></a>
      </div>
      <ul class="hero-facts">
        <li>{ic('shield')}Recommended repairer for all major insurers</li>
        <li>{ic('check')}Complete warranty on all repairs</li>
      </ul>
    </div>
    <figure class="hero-photo signframe">
      <img src="images/workshop-front.jpg" alt="The Keith Hall Bodyworks workshop on Frederick Street, Clermont, with a car in the repair bay under the Crash Repairs sign">
      <figcaption>{ic('pin')}9 Frederick Street, Clermont</figcaption>
    </figure>
  </div>
</section>
<div class="ripple" aria-hidden="true"></div>

<section class="section intro">
  <div class="wrap intro-in">
    <div class="intro-txt">
      <p class="kicker">Welcome</p>
      <h2>A local crash repairer that treats your car like an investment</h2>
      <p>Keith Hall Bodyworks is a leading crash repairer in Clermont, Queensland. We’re a family owned and run business with over 30 years in the industry, a friendly service ethic and a commitment to quality workmanship.</p>
      <p>We understand how important your investment in your vehicle is, and we take pride in repairing it to the original manufacturer’s fit and finish.</p>
      <a class="link-arrow" href="services.html">What we do {ic('arrow')}</a>
    </div>
    <dl class="stat-board">
      <div><dt>30+</dt><dd>years in the industry</dd></div>
      <div><dt>Family</dt><dd>owned and run</dd></div>
      <div><dt>All major</dt><dd>insurers recommend us</dd></div>
    </dl>
  </div>
</section>

<section class="section why">
  <div class="wrap">
    <p class="kicker">Why choose us</p>
    <h2>Why choose Keith Hall Bodyworks?</h2>
    <ol class="why-list">
      <li>{ic('people')}<div><h3>Fully certified</h3><p>A fully certified spray painter and panel beater on every job.</p></div></li>
      <li>{ic('hammer')}<div><h3>Modern repair techniques</h3><p>To return your vehicle looking brand new.</p></div></li>
      <li>{ic('spray')}<div><h3>Debeer paint finishing system</h3><p>Industry-leading refinishing so your paint matches the factory finish.</p></div></li>
      <li>{ic('car')}<div><h3>High-quality equipment</h3><p>Paint and panel equipment that ensures a professional finish.</p></div></li>
      <li>{ic('check')}<div><h3>Friendly, professional service</h3><p>Straight answers from a local family business.</p></div></li>
      <li>{ic('shield')}<div><h3>Insurer recommended</h3><p>A recommended repairer for all major insurance companies.</p></div></li>
    </ol>
  </div>
</section>

<section class="section split dark">
  <div class="wrap split-in">
    <figure class="split-photo">
      <img src="images/panel-repair-in-progress.jpg" alt="A white sedan in the Keith Hall Bodyworks workshop with its bonnet up and a panel beater working under the front end">
    </figure>
    <div class="split-txt">
      <p class="kicker kicker-light">Our workshop</p>
      <h2>No compromise on quality</h2>
      <p>Today’s cars and their factory finishes use multiple layers of highly specialised paints and coatings. We keep a workshop built to an industry-leading standard, with the latest repair and refinishing equipment, including a Spray’n’Bake booth.</p>
      <a class="btn btn-outline-light" href="workshop.html">Inside the workshop {ic('arrow')}</a>
    </div>
  </div>
</section>

<section class="section quote-strip">
  <div class="wrap">
    <figure class="pull">
      <blockquote><p>It’s the small touches that make the difference. You even vacuumed and cleaned the car before I picked it up!</p></blockquote>
      <figcaption>A Keith Hall Bodyworks customer</figcaption>
    </figure>
    <a class="link-arrow" href="testimonials.html">Read more customer comments {ic('arrow')}</a>
  </div>
</section>

<section class="section visit">
  <div class="wrap visit-in">
    <div class="signboard">
      <p class="sb-top">Office hours</p>
      {HOURS}
      <p class="sb-big"><a href="{PHONE_T}">{PHONE}</a></p>
      <p class="sb-small">Fax {FAX}</p>
    </div>
    <div class="visit-txt">
      <p class="kicker">Find us</p>
      <h2>9 Frederick Street, Clermont</h2>
      <p>Our office and workshop are right in town. Drop in during opening hours, or call ahead and we’ll be ready for you.</p>
      <p><a class="btn btn-dark" href="{MAPS}" rel="noopener">{ic('pin')}<span>Get directions</span></a></p>
      <p class="small">Email <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
  </div>
</section>
"""
home += cta_band()
home += foot("index.html")
write("index.html", home)

# ---------------------------------------------------------------- services
svc = head("services.html", "Services | Keith Hall Bodyworks, Clermont QLD",
           "Crash repairs back to pre-accident condition, spray painting with the Debeer refinishing system, and a complete warranty on all repairs. Keith Hall Bodyworks, Clermont.")
svc += page_header("Services", "Crash repairs and spray painting",
                   "At Keith Hall Bodyworks we pride ourselves on repairs of the highest quality and workmanship. We always strive to meet and exceed our customers’ expectations, and we aim for 100% satisfaction.")
svc += f"""<section class="section">
  <div class="wrap">
    <h2 class="center-h">What we’re committed to</h2>
    <div class="commit">
      <article class="commit-item">
        <span class="num">01</span>
        <h3>Crash repairs</h3>
        <p>Crash repairs of the highest quality, back to the pre-accident condition.</p>
      </article>
      <article class="commit-item">
        <span class="num">02</span>
        <h3>On your timeframe</h3>
        <p>Repairs within the desired time-frame, so you can be back on the road at your convenience.</p>
      </article>
      <article class="commit-item">
        <span class="num">03</span>
        <h3>Professional service</h3>
        <p>The most professional levels of customer service, from your first call to picking up your car.</p>
      </article>
    </div>
  </div>
</section>
<div class="ripple" aria-hidden="true"></div>
<section class="section alt">
  <div class="wrap feature-rows">
    <div class="feature">
      <div class="feature-ic">{ic('hammer')}</div>
      <div>
        <h2>Quality workmanship</h2>
        <p>When it comes to repairs, Keith Hall Bodyworks delivers the utmost in quality workmanship, with your vehicle leaving the workshop in pristine condition. Our fully certified spray painter and panel beater use modern repair techniques to return your vehicle looking brand new.</p>
      </div>
    </div>
    <div class="feature">
      <div class="feature-ic">{ic('spray')}</div>
      <div>
        <h2>Spray painting: the Debeer system</h2>
        <p>We use industry-leading Debeer paint refinishing systems to make sure each vehicle’s paint matches the original manufacturer’s finish, sprayed in our Spray’n’Bake booth.</p>
      </div>
    </div>
    <div class="feature">
      <div class="feature-ic">{ic('shield')}</div>
      <div>
        <h2>Warranty</h2>
        <p>As our client you receive the finest quality repairs available, and a complete warranty on all repairs.</p>
      </div>
    </div>
    <div class="feature">
      <div class="feature-ic">{ic('doc')}</div>
      <div>
        <h2>Insurance repairs</h2>
        <p>We are a recommended repairer for all major insurance companies. Have your insurer and claim number handy when you call or request a quote.</p>
      </div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap steps-wrap">
    <div>
      <p class="kicker">Getting a quote</p>
      <h2>All we need is your VIN</h2>
      <p>To give an accurate quote, all we need is your vehicle’s VIN: the 17-digit code of numbers and letters on your rego sticker. Add a few photos of the damage and we can often quote your job straight away.</p>
      <a class="btn btn-red" href="quote.html">{ic('camera')}<span>Request a quote</span></a>
    </div>
    <figure class="signframe small-frame">
      <img src="images/spray-bake-booth.jpg" alt="The Spray'n'Bake paint booth doors inside the Keith Hall Bodyworks workshop">
    </figure>
  </div>
</section>
"""
svc += cta_band()
svc += foot("services.html")
write("services.html", svc)

# ---------------------------------------------------------------- workshop
ws = head("workshop.html", "Our Workshop | Keith Hall Bodyworks, Clermont QLD",
          "Inside the Keith Hall Bodyworks workshop at 9 Frederick Street, Clermont: modern repair and refinishing equipment and a Spray'n'Bake booth.")
ws += page_header("Our workshop", "Built so we never compromise on quality",
                  "When it comes to repairs, you cannot compromise on quality. Keith Hall Bodyworks is committed to maintaining a leading, industry-standard workshop with the latest repair and refinishing equipment available.")
ws += f"""<section class="section">
  <div class="wrap gallery">
    <figure class="signframe">
      <img src="images/workshop-front.jpg" alt="Front of the Keith Hall Bodyworks shed with the office door and an open repair bay">
      <figcaption>The workshop and office at 9 Frederick Street.</figcaption>
    </figure>
    <figure class="signframe">
      <img src="images/panel-repair-in-progress.jpg" alt="Panel beater working under the front of a white sedan with its bonnet raised">
      <figcaption>Panel work in progress.</figcaption>
    </figure>
    <figure class="signframe">
      <img src="images/spray-bake-booth.jpg" alt="The Spray'n'Bake paint booth with its doors closed">
      <figcaption>Our Spray’n’Bake booth.</figcaption>
    </figure>
    <figure class="g-sign signframe">
      <img src="images/roadside-sign.jpg" alt="The Keith Hall Bodyworks Pty Ltd sign with the red KHB car logo and the words Crash Repairs">
      <figcaption>Look for our sign out the front.</figcaption>
    </figure>
  </div>
</section>
<div class="ripple" aria-hidden="true"></div>
<section class="section alt">
  <div class="wrap two-col">
    <div>
      <p class="kicker">Paint</p>
      <h2>Factory finishes, matched</h2>
    </div>
    <div>
      <p>Today’s cars and their factory finishes incorporate multiple layers of highly specialised paints and coatings. Keith Hall Bodyworks uses industry-leading Debeer paint refinishing systems to make sure each vehicle’s paint matches the original manufacturer’s finish.</p>
      <ul class="ticks">
        <li>{ic('check')}Fully certified spray painter and panel beater</li>
        <li>{ic('check')}High-quality paint and panel equipment</li>
        <li>{ic('check')}Modern repair techniques</li>
      </ul>
    </div>
  </div>
</section>
"""
ws += cta_band("Come and see us on Frederick Street", "Open Monday to Friday, 7:30am to 4:30pm. Call ahead and we’ll be ready for you.")
ws += foot("workshop.html")
write("workshop.html", ws)

# ---------------------------------------------------------------- testimonials
quotes = "".join(f'<figure class="t-card{" t-feature" if i == 0 else ""}"><blockquote><p>{q}</p></blockquote></figure>'
                 for i, q in enumerate(TESTIMONIALS))
ts = head("testimonials.html", "Testimonials | Keith Hall Bodyworks, Clermont QLD",
          "What customers have said about Keith Hall Bodyworks, the family-owned crash repairer in Clermont, Central Queensland.")
ts += page_header("Testimonials", "Our goal is your satisfaction",
                  "Here are some of the comments we’ve received from happy customers.")
ts += f"""<section class="section">
  <div class="wrap t-grid">
    {quotes}
  </div>
</section>
"""
ts += cta_band("Add your car to the happy list", "Call us about your repair, or request a quote online with your VIN and a few photos.")
ts += foot("testimonials.html")
write("testimonials.html", ts)

# ---------------------------------------------------------------- quote
qt = head("quote.html", "Request a Quote | Keith Hall Bodyworks, Clermont QLD",
          "Request a crash repair quote from Keith Hall Bodyworks in Clermont. Send your VIN, rego, insurer details and photos of the damage.")
qt += page_header("Request a quote", "Get a repair quote online",
                  "To give an accurate quote, all we need is your vehicle’s VIN. Photos are optional, but suitable photos let us quote your job straight away.")
qt += f"""<section class="section">
  <div class="wrap quote-layout">
    <form class="form" name="quote" method="POST" action="/thanks.html" enctype="multipart/form-data" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="quote">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <fieldset>
        <legend>Your details</legend>
        <div class="field"><label for="q-name">Name</label><input id="q-name" name="name" autocomplete="name" required></div>
        <div class="row2">
          <div class="field"><label for="q-phone">Phone</label><input id="q-phone" name="phone" type="tel" autocomplete="tel" required></div>
          <div class="field"><label for="q-email">Email</label><input id="q-email" name="email" type="email" autocomplete="email" required></div>
        </div>
      </fieldset>
      <fieldset>
        <legend>Vehicle</legend>
        <div class="row2">
          <div class="field"><label for="q-vin">VIN <span class="hint">17 characters, on your rego sticker</span></label><input id="q-vin" name="vin" maxlength="17" autocapitalize="characters" spellcheck="false"></div>
          <div class="field"><label for="q-rego">Rego number</label><input id="q-rego" name="rego" autocapitalize="characters" spellcheck="false"></div>
        </div>
      </fieldset>
      <fieldset>
        <legend>Insurer <span class="hint">(optional)</span></legend>
        <div class="row2">
          <div class="field"><label for="q-insurer">Insurer</label><input id="q-insurer" name="insurer"></div>
          <div class="field"><label for="q-claim">Claim number</label><input id="q-claim" name="claim-number"></div>
        </div>
      </fieldset>
      <fieldset>
        <legend>Damage</legend>
        <div class="field"><label for="q-damage">Briefly describe the damage <span class="hint">Especially anything we can’t see in the photos</span></label><textarea id="q-damage" name="damage" rows="5"></textarea></div>
        <div class="field"><label for="q-photos">Photos <span class="hint">Optional, up to 3 images</span></label><input id="q-photos" name="photos" type="file" accept="image/*" multiple></div>
      </fieldset>
      <button class="btn btn-red btn-lg" type="submit">Send quote request</button>
    </form>
    <aside class="photo-tips" aria-labelledby="tips-h">
      <h2 id="tips-h">{ic('camera')}Photo tips</h2>
      <ol>
        <li>Take an overall picture of the car, with the complete car in frame and the damaged section in the centre.</li>
        <li>Don’t take the photos too close. We can always zoom in, and we need to see as much of the damage as possible.</li>
        <li>Shoot in natural sunlight where you can, and make sure the damaged area isn’t in shadow.</li>
      </ol>
      <p class="tips-sub">Good examples</p>
      <div class="tips-photos">
        <img src="images/photo-guide-whole-car.jpg" alt="Example: the whole rear of an SUV in frame with the damaged bumper in the centre, taken in daylight">
        <img src="images/photo-guide-damage-angle.jpg" alt="Example: a closer but still wide view of a damaged rear corner, taken in daylight">
        <img src="images/photo-guide-front-damage.jpg" alt="Example: front-end damage photographed from the side so the whole corner is visible">
      </div>
    </aside>
  </div>
</section>
"""
qt += cta_band("Rather talk it through?", "Call the workshop Monday to Friday, 7:30am to 4:30pm.")
qt += foot("quote.html")
write("quote.html", qt)

# ---------------------------------------------------------------- contact
ct = head("contact.html", "Contact | Keith Hall Bodyworks, 9 Frederick Street, Clermont QLD",
          "Contact Keith Hall Bodyworks: phone (07) 4983 3483, email info@keithhallbodyworks.com.au, 9 Frederick Street, Clermont QLD 4721. Open Monday to Friday 7:30am to 4:30pm.")
ct += page_header("Contact", "Contact Keith Hall Bodyworks",
                  "Call the workshop, drop in on Frederick Street, or send us a message below.")
ct += f"""<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-cards">
      <div class="signboard">
        <p class="sb-top">Call the workshop</p>
        <p class="sb-big"><a href="{PHONE_T}">{PHONE}</a></p>
        <p class="sb-small">Fax {FAX}</p>
      </div>
      <ul class="c-list">
        <li>{ic('mail')}<div><h2>Email</h2><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li>{ic('pin')}<div><h2>Workshop address</h2><p>{ADDR1}<br>{ADDR2}</p><a class="link-arrow" href="{MAPS}" rel="noopener">Get directions {ic('arrow')}</a></div></li>
        <li>{ic('clock')}<div><h2>Opening hours</h2>{HOURS}</div></li>
      </ul>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <h2>Send us a message</h2>
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <div class="field"><label for="c-name">Name</label><input id="c-name" name="name" autocomplete="name" required></div>
      <div class="row2">
        <div class="field"><label for="c-phone">Phone</label><input id="c-phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" autocomplete="email" required></div>
      </div>
      <div class="field"><label for="c-msg">Message</label><textarea id="c-msg" name="message" rows="6" required></textarea></div>
      <button class="btn btn-red btn-lg" type="submit">Send message</button>
      <p class="small">Need a repair quote? <a href="quote.html">Use the quote form</a> so you can add your VIN and photos.</p>
    </form>
  </div>
</section>
"""
ct += foot("contact.html")
write("contact.html", ct)

# ---------------------------------------------------------------- thanks / 404
th = head("thanks.html", "Thanks | Keith Hall Bodyworks", "Thanks for contacting Keith Hall Bodyworks in Clermont. We'll be in touch soon.")
th += f"""<section class="page-head simple">
  <div class="wrap ph-in">
    <div class="ph-txt">
      <p class="kicker">Message sent</p>
      <h1>Thanks, we’ve got it</h1>
      <p class="lead">We’ll get back to you as soon as we can during workshop hours (Monday to Friday, 7:30am to 4:30pm). If it’s urgent, give us a call on <a href="{PHONE_T}">{PHONE}</a>.</p>
      <p><a class="btn btn-dark" href="index.html">Back to the home page</a></p>
    </div>
  </div>
</section>
"""
th += foot("thanks.html")
write("thanks.html", th)

nf = head("404.html", "Page not found | Keith Hall Bodyworks", "That page couldn't be found on the Keith Hall Bodyworks website.")
nf += f"""<section class="page-head simple">
  <div class="wrap ph-in">
    <div class="ph-txt">
      <p class="kicker">Error 404</p>
      <h1>This page has had a bingle</h1>
      <p class="lead">We couldn’t find that page. Try the home page, or call us on <a href="{PHONE_T}">{PHONE}</a>.</p>
      <p><a class="btn btn-dark" href="index.html">Back to the home page</a></p>
    </div>
  </div>
</section>
"""
nf += foot("404.html")
write("404.html", nf)

# ---------------------------------------------------------------- sitemap / robots
pages = ["", "services.html", "workshop.html", "testimonials.html", "quote.html", "contact.html"]
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"  <url><loc>{DOMAIN}{p}</loc></url>\n" for p in pages) + "</urlset>\n")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
print("built")

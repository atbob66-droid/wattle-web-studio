import sys
from pathlib import Path
SITE = Path(sys.argv[1])
DOM = "https://www.goldmedalmeats.com.au/"
TEL = "tel:+61755234700"; PHONE = "(07) 5523 4700"
EMAIL = "goldmedalmeats@hotmail.com"
FB = "https://www.facebook.com/goldmedalmeatstweedcity/"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=Gold+Medal+Meats+Tweed+City+Shopping+Centre+54+Minjungbal+Drive+Tweed+Heads+South+NSW+2486"
FONTS = "https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&amp;family=Source+Sans+3:wght@400;700&amp;display=swap"

I = {
 'phone': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 'pin': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 'clock': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'mail': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5 12 13l8.5-6.5"/></svg>',
 'arrow': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'fb': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v7h4v-7h3l1-4h-4V8.5a.5.5 0 0 1 .5-.5z"/></svg>',
 'star': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l2.7 5.6 6.1.8-4.5 4.2 1.1 6.1L12 16.8 6.6 19.7l1.1-6.1-4.5-4.2 6.1-.8z"/></svg>',
}
LAUREL = '<svg class="laurel" viewBox="0 0 120 16" aria-hidden="true"><path d="M2 8h46M72 8h46" stroke="currentColor" stroke-width="1.5"/><g fill="currentColor"><ellipse cx="52" cy="5" rx="4" ry="1.8" transform="rotate(-30 52 5)"/><ellipse cx="52" cy="11" rx="4" ry="1.8" transform="rotate(30 52 11)"/><ellipse cx="68" cy="5" rx="4" ry="1.8" transform="rotate(30 68 5)"/><ellipse cx="68" cy="11" rx="4" ry="1.8" transform="rotate(-30 68 11)"/><circle cx="60" cy="8" r="3.2"/></g></svg>'

NAV = [("index.html","Home"),("about.html","About"),("wholesale.html","Wholesale"),("awards.html","Awards"),("reviews.html","Reviews"),("contact.html","Contact")]

HOURS = [("Monday","7:00am – 5:30pm"),("Tuesday","7:00am – 5:30pm"),("Wednesday","7:00am – 5:30pm"),("Thursday","7:00am – 7:30pm <span class=\"late\">Late night</span>"),("Friday","7:00am – 5:30pm"),("Saturday","7:00am – 4:00pm"),("Sunday","7:00am – 4:00pm")]
def hours_table(cls=""):
    rows = "".join(f'<tr data-day="{i}"><th scope="row">{d}</th><td>{h}</td></tr>' for i,(d,h) in enumerate(HOURS))
    return f'<table class="hours {cls}"><caption class="sr">Opening hours</caption>{rows}</table>'

def head(file, title, desc, extra=""):
    url = DOM if file == "index.html" else DOM + file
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
<meta property="og:image" content="{DOM}images/og-image.jpg">
<meta name="theme-color" content="#15120F">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="styles.css">{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def header(file):
    items = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==file else ""}>{t}</a></li>' for h,t in NAV)
    return f'''<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html"><img src="images/gmm-badge.webp" width="160" height="160" alt=""><span class="brand-t"><span class="brand-n">Gold Medal <em>Meats</em></span><span class="brand-s">Tweed City &middot; Tweed Heads South</span></span><span class="sr">, home</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{items}</ul></nav>
    <a class="head-phone" href="{TEL}">{I['phone']}<span>{PHONE}</span></a>
  </div>
</header>
<main id="main">
'''

def footer():
    links = "".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    return f'''</main>
<div class="stripe" aria-hidden="true"></div>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <p class="foot-name">Gold Medal <em>Meats</em></p>
      <p>Family-owned, multi-award-winning butcher. One cut at a time.</p>
      <p><a class="foot-fb" href="{FB}">{I['fb']}Gold Medal Meats on Facebook</a></p>
    </div>
    <div>
      <h2 class="foot-h">Visit</h2>
      <p>Shop 241, Tweed City Shopping Centre<br>54 Minjungbal Drive<br>Tweed Heads South NSW 2486</p>
      <p><a href="{MAPS}">Get directions</a></p>
    </div>
    <div>
      <h2 class="foot-h">Call or email</h2>
      <p><a href="{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p>Mon&ndash;Wed &amp; Fri 7:00am&ndash;5:30pm<br>Thu 7:00am&ndash;7:30pm<br>Sat&ndash;Sun 7:00am&ndash;4:00pm</p>
    </div>
    <nav aria-label="Footer"><h2 class="foot-h">Pages</h2><ul class="foot-links">{links}</ul></nav>
  </div>
  <div class="wrap foot-base"><p>&copy; 2026 Gold Medal Meats, Tweed Heads South NSW</p></div>
</footer>
<div class="callbar"><a href="{TEL}">{I['phone']}Call</a><a href="{MAPS}">{I['pin']}Directions</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''

def page(file, title, desc, body, extra=""):
    (SITE/file).write_text(head(file,title,desc,extra)+header(file)+body+footer(), "utf-8")

def pagehead(kicker, h1, lead, tone=""):
    return f'''<section class="page-head {tone}">
  <div class="wrap">
    <p class="kicker">{kicker}</p>
    <h1>{h1}</h1>
    {LAUREL}
    <p class="lead">{lead}</p>
  </div>
</section>
'''

def visit_block():
    return f'''<section class="visit" aria-labelledby="visit-h">
  <div class="wrap visit-in">
    <div class="visit-text">
      <p class="kicker">Come and see us</p>
      <h2 id="visit-h">We&rsquo;d love to have you visit soon</h2>
      {LAUREL}
      <p class="addr">{I['pin']}<span><strong>Shop 241, Tweed City Shopping Centre</strong><br>54 Minjungbal Drive, Tweed Heads South NSW 2486</span></p>
      <div class="btns"><a class="btn btn-red" href="{MAPS}">{I['pin']}<span>Get directions</span></a><a class="btn btn-line" href="{TEL}">{I['phone']}<span>{PHONE}</span></a></div>
    </div>
    <div class="ticket ticket-board hours-card">
      <h3 class="ticket-h">{I['clock']}Open 7 days</h3>
      {hours_table()}
      <p class="today" hidden></p>
    </div>
  </div>
</section>
'''

REVIEWS = [
 ("Best butcher by far and the best quality meat by far. Awesome owner and staff!", "Ange", "Facebook recommendation, June 2019"),
 ("Great service all round. Great product at an awesome price. Ben is always there for my every need as a business owner that asks for quality and gets it every time. Cheers guys.", "Drew", "5-star Facebook review"),
 ("Always a great selection of meat and the staff are always helpful with ways to cook the meat I buy.", "Aaron", "Review"),
 ("Quality meat, clean shop, the owner is a top bloke&hellip; what more could you want!", "Darren", "5-star Facebook review, 2015"),
 ("Thank you for reminding me to not be slack and take my time getting my meat. The Crumbed Cutlets were awesome and the Herb &amp; Garlic Schnitzels were yummy.", "Kathy", "Facebook recommendation"),
 ("Fresh, quality, beautiful tasting meat. Last year I bought barbecue beef ribs and my husband loved them so much that we regularly buy them every fortnight. I love their own recipe sausages; at one stage they had Thai green curry sausages which were absolutely delicious, and don&rsquo;t ask me about the lamb and rosemary ones. All I can say is OMG, so yummy. Good value for money too.", "Tara", "5-star Facebook review, 2015"),
 ("The Tropical Mango Bangalow Pork Chops are to die for. Will be ringing ahead to fill up the Engel.", "Mark", "5-star Facebook review, 2017"),
 ("I have been buying my meat for several years from Gold Medal Meats. Great service and quality meat.", "Andrew", "5-star Facebook review, 2017"),
 ("Great tasting meat, great prices and excellent service.", "Terina", "5-star Facebook review"),
 ("Customer service is always amazing! Great meat.", "Ruby", "Review, December 2019"),
 ("Great tasting meat and friendly staff. Very happy with our purchase, will definitely be shopping here again!", "Belinda", "5-star Facebook review, 2015"),
 ("If you&rsquo;re a coeliac, and believe me you don&rsquo;t want to be, then this is a good place to shop for gluten free sausages! Lovely creative flavours, great texture.", "Philip", "4-star Google review"),
 ("Great butcher with a good range of flavoured and prepared meats. Reasonably priced.", "Mat", "5-star Google review"),
 ("Great quality and better prices than supermarkets.", "Ian", "5-star Google review"),
 ("I&rsquo;m happy with my meat from them. They are very good customer service. Our meat is very nice and tasty.", "Bec", "Review"),
 ("Very good and meat is very tasty and nice.", "Chole", "Review"),
]

def quote(q, n, s, cls=""):
    return f'<figure class="quote {cls}"><blockquote><p>&ldquo;{q}&rdquo;</p></blockquote><figcaption><strong>{n}</strong><span>{s}</span></figcaption></figure>'

# ---------------- INDEX
jsonld = '''
<script type="application/ld+json">{"@context":"https://schema.org","@type":"ButcherShop","name":"Gold Medal Meats","description":"Multi-award-winning, family-owned butcher in Tweed City Shopping Centre, Tweed Heads South. Daily fresh-cut meats, award-winning sausages and burgers, and supply to restaurants, pubs and clubs.","url":"https://www.goldmedalmeats.com.au/","telephone":"+61 7 5523 4700","email":"goldmedalmeats@hotmail.com","image":"https://www.goldmedalmeats.com.au/images/og-image.jpg","logo":"https://www.goldmedalmeats.com.au/apple-touch-icon.png","sameAs":["https://www.facebook.com/goldmedalmeatstweedcity/"],"address":{"@type":"PostalAddress","streetAddress":"Shop 241, Tweed City Shopping Centre, 54 Minjungbal Drive","addressLocality":"Tweed Heads South","addressRegion":"NSW","postalCode":"2486","addressCountry":"AU"},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Friday"],"opens":"07:00","closes":"17:30"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Thursday","opens":"07:00","closes":"19:30"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Saturday","Sunday"],"opens":"07:00","closes":"16:00"}]}</script>'''

home = f'''<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-text">
      <p class="kicker kicker-gold">Tweed City &middot; Open 7 days</p>
      <h1>One cut at a time</h1>
      {LAUREL}
      <p class="lead">Daily fresh-cut meats and tasty meal ideas from a multi-award-winning, family-owned butcher in Tweed Heads South.</p>
      <div class="btns"><a class="btn btn-red btn-lg" href="{TEL}">{I['phone']}<span>Call {PHONE}</span></a><a class="btn btn-ghost btn-lg" href="{MAPS}">{I['pin']}<span>Get directions</span></a></div>
      <p class="hero-hours">{I['clock']}<span>Mon&ndash;Fri from 7:00am &middot; late night Thursday till 7:30pm &middot; Sat&ndash;Sun 7:00am&ndash;4:00pm</span></p>
    </div>
    <figure class="hero-photo">
      <img src="images/shop-counter-tweed-city.webp" width="1600" height="1067" alt="The Gold Medal Meats counter in Tweed City Shopping Centre: the lit Gold Medal Meats sign, timber panelling, hand-written specials tickets and full meat cabinets">
      <span class="hang hang-red" aria-hidden="true">Shop 241<br><small>Tweed City</small></span>
    </figure>
  </div>
</section>

<section class="pride" aria-labelledby="pride-h">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">Top quality meats</p>
      <h2 id="pride-h">We pride ourselves on top quality meat for locals, restaurants, pubs &amp; clubs</h2>
      {LAUREL}
    </div>
    <ul class="tickets">
      <li class="ticket ticket-red"><h3 class="ticket-h">Quality first</h3><p>The finest in quality beef, pork, lamb and poultry products.</p></li>
      <li class="ticket ticket-gold"><h3 class="ticket-h">Service</h3><p>A friendly team of motivated staff who will happily cater to your desired speciality cuts.</p></li>
      <li class="ticket ticket-board"><h3 class="ticket-h">Catering available</h3><p>Catering to many pubs, clubs and restaurants in your local area.</p></li>
    </ul>
  </div>
</section>

<section class="fix" aria-labelledby="fix-h">
  <div class="wrap fix-in">
    <div class="fix-photos">
      <figure class="snap s1"><img src="images/fresh-steaks-parsley.webp" width="288" height="361" alt="Thick-cut fresh steaks with parsley in the cabinet"></figure>
      <figure class="snap s2"><img src="images/rolled-pork-spit-roast.webp" width="345" height="328" alt="A rolled pork roast with crackling turning on a spit"></figure>
      <figure class="snap s3"><img src="images/sausages-and-steaks.webp" width="329" height="329" alt="Coils of gourmet sausages and steaks on a Gold Medal Meats board"></figure>
    </div>
    <div class="fix-text">
      <p class="kicker">Get your fix!</p>
      <h2 id="fix-h">Succulent steaks, gourmet sausages, tender roasts &amp; so much more</h2>
      {LAUREL}
      <p>We travel all over to make sure we only source the finest in top quality meats, available for you in our butcher shop today. Come in for daily fresh-cut meats and plenty of tasty meal ideas.</p>
      <ul class="sourced">
        <li>Bangalow Sweet Pork <span>2016 Australian Food Awards winner</span></li>
        <li>Lilydale Free Range Chickens</li>
        <li>Grass fed yearling beef</li>
        <li>Grass fed lambs</li>
        <li>Luv A Duck</li>
      </ul>
      <a class="text-link" href="about.html">About the Woodford family&rsquo;s butchery {I['arrow']}</a>
    </div>
  </div>
</section>

<section class="awards-band" aria-labelledby="awards-h">
  <div class="wrap awards-in">
    <div class="awards-text">
      <p class="kicker kicker-gold">Award-winning sausages &amp; burgers</p>
      <h2 id="awards-h">Regional Sausage King &amp; Best Burger Competition: three years of results</h2>
      {LAUREL}
      <p>From 2017 to 2019 our sausages and burgers placed again and again, including 1st places for our Lamb Sundried Tomato &amp; Olive, Lamb Rosemary &amp; Mint and BBQ Beef sausages. You&rsquo;ll find our award-winning sausages and burgers in the cabinet every day.</p>
      <a class="btn btn-gold" href="awards.html"><span>See every result</span>{I['arrow']}</a>
    </div>
    <ol class="medals">
      <li><span class="m m1">1st</span><span><strong>BBQ Beef Sausage</strong>Traditional Australian Beef, 2019</span></li>
      <li><span class="m m1">1st</span><span><strong>Lamb Rosemary &amp; Mint Sausage</strong>Australian Lamb / Open Class, 2019</span></li>
      <li><span class="m m1">1st</span><span><strong>Lamb Sundried Tomato &amp; Olive Sausage</strong>Australian Lamb / Open Class, 2018</span></li>
      <li><span class="m m2">2nd</span><span><strong>Bangalow Pork Sausage</strong>Australian Pork, 2019</span></li>
      <li><span class="m m2">2nd</span><span><strong>Rump Steak Burger</strong>Best Butchers Beef Burger, 2018</span></li>
    </ol>
  </div>
</section>

<section class="trade" aria-labelledby="trade-h">
  <div class="wrap trade-in">
    <figure class="snap trade-photo"><img src="images/catering-tray.webp" width="330" height="330" alt="A foil catering tray of prepared food topped with cheese, tomato and spring onion"></figure>
    <div>
      <p class="kicker">For your business</p>
      <h2 id="trade-h">Suppliers to restaurants, resorts, pubs, clubs, hotels, motels &amp; cafes</h2>
      {LAUREL}
      <p>Competitive prices and top quality meat products to help your business thrive. Get in touch any time and Ben will arrange to meet with you personally.</p>
      <a class="text-link" href="wholesale.html">Wholesale &amp; catering {I['arrow']}</a>
    </div>
  </div>
</section>

<section class="voices" aria-labelledby="voices-h">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">From our customers</p>
      <h2 id="voices-h">&ldquo;Best butcher by far&rdquo;</h2>
      {LAUREL}
    </div>
    <div class="voices-grid">
      {quote(REVIEWS[5][0],REVIEWS[5][1],REVIEWS[5][2],"quote-big")}
      <div class="voices-side">
        {quote(*REVIEWS[3])}
        {quote(*REVIEWS[1])}
      </div>
    </div>
    <p class="center"><a class="text-link" href="reviews.html">Read more reviews {I['arrow']}</a></p>
  </div>
</section>
''' + visit_block()

page("index.html", "Gold Medal Meats | Award-Winning Butcher, Tweed City, Tweed Heads South",
     "Family-owned, multi-award-winning butcher in Tweed City Shopping Centre, Tweed Heads South. Daily fresh-cut meats, award-winning sausages. Open 7 days. (07) 5523 4700.",
     home, jsonld)

# ---------------- ABOUT
about = pagehead("About us", "A local, family-owned butcher in the Tweed",
  "Gold Medal Meats is a multi-award-winning Australian local business, proudly owned and operated by the Woodford family.") + f'''
<section class="story">
  <div class="wrap story-in">
    <div class="prose">
      <h2>Why the Tweed</h2>
      <p>Owner Ben Woodford has lived in the Tweed area for more than 30 years and believes it is by far the best place to live. That&rsquo;s why Ben chose the area for his business: to give the Tweed and surrounding areas the best of the best in top quality meats.</p>
      <p>With over 90 years of experience in the butchering industry between Ben and his team, you&rsquo;re in good hands.</p>
      <h2>Who we supply</h2>
      <p>We&rsquo;re proud suppliers of top quality meat and chicken products to the public, restaurants, resorts, pubs, clubs, hotels, motels, cafes and IGA supermarkets.</p>
      <p>Find us in Tweed City Shopping Centre, Shop 241, open seven days a week.</p>
    </div>
    <figure class="clipping">
      <img src="images/newspaper-wham-bam-thank-you-lamb.webp" width="640" height="800" alt="Newspaper feature headlined Wham Bam Thank You Lamb: local butcher wins regional awards for a second year, with a photo of the Gold Medal Meats team holding trays of sausages and burgers">
      <figcaption>&ldquo;Wham Bam Thank You Lamb&rdquo;: our 2018 newspaper feature after winning regional awards for a second year.</figcaption>
    </figure>
  </div>
</section>

<section class="sourcing" aria-labelledby="src-h">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">Where our meat comes from</p>
      <h2 id="src-h">We&rsquo;ve travelled all over to source the best</h2>
      {LAUREL}
      <p class="lead">We bring the best quality meats on the market to the locals of the Tweed. Here&rsquo;s some of what we source:</p>
    </div>
    <ul class="tickets tickets-5">
      <li class="ticket ticket-red"><h3 class="ticket-h">Bangalow Sweet Pork</h3><p>The 2016 Australian Food Awards winner</p></li>
      <li class="ticket ticket-gold"><h3 class="ticket-h">Lilydale</h3><p>Free range chickens</p></li>
      <li class="ticket ticket-board"><h3 class="ticket-h">Yearling beef</h3><p>Grass fed</p></li>
      <li class="ticket ticket-cream"><h3 class="ticket-h">Lamb</h3><p>Grass fed lambs</p></li>
      <li class="ticket ticket-red"><h3 class="ticket-h">Luv A Duck</h3><p>Duck</p></li>
    </ul>
  </div>
</section>

<section class="fix" aria-labelledby="cab-h">
  <div class="wrap fix-in">
    <div class="fix-photos">
      <figure class="snap s1"><img src="images/rump-steak-tray.webp" width="270" height="360" alt="Trays of sliced rump steak garnished with parsley"></figure>
      <figure class="snap s2"><img src="images/fresh-steaks-parsley.webp" width="288" height="361" alt="Thick-cut fresh steaks with parsley in the cabinet"></figure>
      <figure class="snap s3"><img src="images/rolled-pork-spit-roast.webp" width="345" height="328" alt="A rolled pork roast with crackling turning on a spit"></figure>
    </div>
    <div class="fix-text">
      <p class="kicker">1st class quality</p>
      <h2 id="cab-h">Fresh meat &amp; poultry, cut every day</h2>
      {LAUREL}
      <p>Succulent steaks, gourmet sausages, tender roasts and plenty of tasty meal ideas. Our friendly team will happily cater to your desired speciality cuts, so just ask at the counter.</p>
      <a class="text-link" href="awards.html">Our award-winning sausages {I['arrow']}</a>
    </div>
  </div>
</section>
''' + visit_block()
page("about.html", "About Us | Gold Medal Meats, Family-Owned Butcher, Tweed Heads South",
     "Gold Medal Meats is owned by the Woodford family. Owner Ben Woodford has lived in the Tweed for over 30 years, with over 90 years of experience across the team.", about)

# ---------------- WHOLESALE
whole = pagehead("Wholesale &amp; catering", "Meat for your restaurant, pub, club or cafe",
  "In today&rsquo;s competitive market it pays to stay a cut above the rest. Our competitive prices and top quality meat products help your business thrive.") + f'''
<section class="story">
  <div class="wrap story-in">
    <div class="prose">
      <h2>Who we supply</h2>
      <p>Gold Medal Meats supplies top quality meat and chicken products to:</p>
      <ul class="check-list">
        <li>Restaurants and cafes</li>
        <li>Resorts, hotels and motels</li>
        <li>Pubs and clubs</li>
        <li>IGA supermarkets</li>
        <li>And, of course, the public, seven days a week</li>
      </ul>
      <h2>Talk to Ben</h2>
      <p>Feel free to contact us any time. Ben will arrange to meet with you personally to discuss how we can help your business with quality meats.</p>
      <div class="btns"><a class="btn btn-red" href="{TEL}">{I['phone']}<span>Call {PHONE}</span></a><a class="btn btn-line" href="contact.html#enquire">{I['mail']}<span>Send an enquiry</span></a></div>
    </div>
    <aside class="ticket ticket-board side-ticket">
      <h2 class="ticket-h">What we bring</h2>
      <ul class="plain">
        <li><strong>Quality first:</strong> the finest beef, pork, lamb and poultry</li>
        <li><strong>Service:</strong> speciality cuts to your requirements</li>
        <li><strong>Sourced well:</strong> Bangalow Sweet Pork, Lilydale free range chicken, grass fed yearling beef and lambs, Luv A Duck</li>
        <li><strong>Award-winning:</strong> sausages and burgers placed in the Regional Sausage King &amp; Best Burger Competition 2017&ndash;2019</li>
      </ul>
    </aside>
  </div>
</section>
<section class="fix alt" aria-labelledby="cat-h">
  <div class="wrap fix-in">
    <div class="fix-photos">
      <figure class="snap s1"><img src="images/catering-tray.webp" width="330" height="330" alt="A foil catering tray of prepared food topped with cheese, tomato and spring onion"></figure>
      <figure class="snap s2"><img src="images/rump-steak-tray.webp" width="270" height="360" alt="Trays of sliced rump steak garnished with parsley"></figure>
      <figure class="snap s3"><img src="images/sausages-and-steaks.webp" width="329" height="329" alt="Coils of gourmet sausages and steaks on a Gold Medal Meats board"></figure>
    </div>
    <div class="fix-text">
      <p class="kicker">Catering available</p>
      <h2 id="cat-h">Catering to many pubs, clubs &amp; restaurants in your local area</h2>
      {LAUREL}
      <p>From steaks and roasts to our award-winning gourmet sausages and burgers, tell us what your menu needs and we&rsquo;ll look after it.</p>
    </div>
  </div>
</section>
''' + visit_block()
page("wholesale.html", "Wholesale Meat Supplier for Restaurants, Pubs & Clubs | Gold Medal Meats Tweed Heads",
     "Gold Medal Meats supplies restaurants, resorts, pubs, clubs, hotels, motels, cafes and IGA supermarkets around the Tweed. Talk to Ben on (07) 5523 4700.", whole)

# ---------------- AWARDS
def year(y, intro, items, tone):
    lis = "".join(f'<li><span class="m m{p[0]}">{p}</span><span><strong>{w}</strong>{c}</span></li>' for p,w,c in items)
    return f'<article class="year ticket {tone}"><h2 class="year-h">{y}</h2><p>{intro}</p><ol class="medals">{lis}</ol></article>'
awards = pagehead("Award winners", "Your award-winning Tweed Heads butcher",
  "Our sausages and burgers have brought home results from the Regional Sausage King &amp; Best Burger Competition three years running.") + f'''
<section class="years">
  <div class="wrap years-grid">
    {year("2017","Some outstanding results in the 2017 Regional Sausage King &amp; Best Burger Competition:",[("2nd","BBQ Beef Sausage","Traditional Australian Beef"),("2nd","Rump Steak Sausage","Gourmet / Open"),("3rd","Rump Steak Burger","Best Butchers Beef Burger")],"ticket-cream")}
    {year("2018","In the 2018 competition, Gold Medal Meats won:",[("1st","Lamb Sundried Tomato &amp; Olive Sausage","Australian Lamb / Open Class"),("3rd","Lamb Rosemary &amp; Mint Sausage","Australian Lamb / Open Class"),("2nd","Rump Steak Burger","Best Butchers Beef Burger")],"ticket-gold")}
    {year("2019","Once again backing it up in the 2019 competition:",[("1st","Lamb Rosemary &amp; Mint Sausage","Australian Lamb / Open Class"),("1st","BBQ Beef Sausage","Traditional Australian Beef"),("2nd","Lamb Sundried Tomato &amp; Olive Sausage","Australian Lamb / Open Class"),("2nd","Bangalow Pork Sausage","Australian Pork")],"ticket-board")}
  </div>
</section>
<section class="press" aria-labelledby="press-h">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">In the paper &amp; in the shop</p>
      <h2 id="press-h">Posters, banners and press</h2>
      {LAUREL}
    </div>
    <figure class="banner-img"><img src="images/2017-2018-winners-banner.webp" width="1503" height="485" alt="Gold Medal Meats banner: 2017 and 2018 Regional Sausage King and Best Burger Competition winners, listing BBQ Beef Snag, Rump Steak Snags, Rump Steak Burgers, Lamb Sundried Tomatoes and Olives, and Lamb Rosemary and Mint"></figure>
    <div class="press-grid">
      <figure class="clipping"><img src="images/2019-winners-poster.webp" width="599" height="800" alt="2019 winners poster listing BBQ Beef Snag, Rump Steak Snags, Rump Steak Burgers, Lamb Sundried Tomato and Olive, Lamb Rosemary and Mint, and Bangalow Pork"><figcaption>Our 2019 winners poster</figcaption></figure>
      <figure class="clipping"><img src="images/newspaper-wham-bam-thank-you-lamb.webp" width="640" height="800" alt="Newspaper feature headlined Wham Bam Thank You Lamb about Gold Medal Meats winning regional awards for a second year"><figcaption>&ldquo;Wham Bam Thank You Lamb&rdquo;, 2018</figcaption></figure>
      <figure class="clipping"><img src="images/2017-newspaper-advert.webp" width="800" height="1067" alt="2017 newspaper feature: Start with top quality fresh meats from Gold Medal selection, with the 2017 Regional Sausage King and Best Burger Competition winners"><figcaption>&ldquo;Start with top quality fresh meats&rdquo;, 2017</figcaption></figure>
    </div>
  </div>
</section>
<section class="cta-band">
  <div class="wrap cta-in">
    <h2>Come in and grab some of our award-winning sausages and burgers</h2>
    <p>They&rsquo;re available every day. Visit and say hello to our friendly team in Tweed City.</p>
    <div class="btns"><a class="btn btn-gold" href="{MAPS}">{I['pin']}<span>Get directions</span></a><a class="btn btn-ghost" href="{TEL}">{I['phone']}<span>{PHONE}</span></a></div>
  </div>
</section>
'''
page("awards.html", "Award-Winning Sausages & Burgers | Gold Medal Meats Tweed Heads South",
     "Gold Medal Meats results in the Regional Sausage King & Best Burger Competition 2017, 2018 and 2019, including 1st places for lamb and beef sausages.", awards)

# ---------------- REVIEWS
qs = "".join(quote(*r) for r in REVIEWS)
rev = pagehead("Our customers", "What locals say about Gold Medal Meats",
  "A selection of reviews our customers have left for us on Facebook and Google.") + f'''
<section class="reviews">
  <div class="wrap">
    <div class="review-wall">{qs}</div>
  </div>
</section>
<section class="cta-band">
  <div class="wrap cta-in">
    <h2>Visit and say hello to our friendly team today</h2>
    <p>Shop 241, Tweed City Shopping Centre. Open 7 days from 7:00am.</p>
    <div class="btns"><a class="btn btn-gold" href="{MAPS}">{I['pin']}<span>Get directions</span></a><a class="btn btn-ghost" href="{FB}">{I['fb']}<span>Find us on Facebook</span></a></div>
  </div>
</section>
'''
page("reviews.html", "Customer Reviews | Gold Medal Meats, Butcher in Tweed Heads South",
     "Reviews from Gold Medal Meats customers: quality meat, friendly staff, award-winning sausages and great prices at Tweed City Shopping Centre.", rev)

# ---------------- CONTACT
contact = pagehead("Contact", "Visit, call or send us a message",
  "Find us at Tweed City Shopping Centre, open seven days. For orders, special cuts or wholesale enquiries, call or use the form.") + f'''
<section class="contact">
  <div class="wrap contact-in">
    <div class="contact-info">
      <ul class="info-list">
        <li>{I['pin']}<span><strong>Shop 241, Tweed City Shopping Centre</strong><br>54 Minjungbal Drive, Tweed Heads South NSW 2486<br><a href="{MAPS}">Get directions</a></span></li>
        <li>{I['phone']}<span><strong>Phone</strong><br><a href="{TEL}">{PHONE}</a></span></li>
        <li>{I['mail']}<span><strong>Email</strong><br><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
        <li>{I['fb']}<span><strong>Facebook</strong><br><a href="{FB}">Gold Medal Meats Tweed City</a></span></li>
      </ul>
      <div class="ticket ticket-board hours-card">
        <h2 class="ticket-h">{I['clock']}Opening hours</h2>
        {hours_table()}
        <p class="today" hidden></p>
      </div>
    </div>
    <div class="form-card" id="enquire">
      <h2>Send an enquiry</h2>
      <p>Special cuts, an order for the weekend, or supplying your business: tell us what you need and we&rsquo;ll get back to you.</p>
      <form name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
        <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="row2">
          <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="f-phone">Phone <span class="opt">(optional)</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="field"><label for="f-type">What&rsquo;s it about?</label><select id="f-type" name="enquiry"><option>A shop order or special cut</option><option>Wholesale or catering for my business</option><option>Something else</option></select></div>
        <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="5" required></textarea></div>
        <button class="btn btn-red btn-lg" type="submit"><span>Send enquiry</span>{I['arrow']}</button>
      </form>
    </div>
  </div>
</section>
'''
page("contact.html", "Contact & Opening Hours | Gold Medal Meats, Tweed City, Tweed Heads South",
     "Gold Medal Meats, Shop 241 Tweed City Shopping Centre, 54 Minjungbal Drive, Tweed Heads South. Open 7 days. Phone (07) 5523 4700.", contact)

# ---------------- THANKS / 404
thanks = f'''<section class="page-head plain-head">
  <div class="wrap">
    <p class="kicker">Message sent</p>
    <h1>Thanks, we&rsquo;ve got your message</h1>
    {LAUREL}
    <p class="lead">We&rsquo;ll get back to you soon. If it&rsquo;s urgent, give us a call on <a href="{TEL}">{PHONE}</a>.</p>
    <div class="btns"><a class="btn btn-red" href="index.html"><span>Back to home</span>{I['arrow']}</a></div>
  </div>
</section>
'''
page("thanks.html", "Thanks for your message | Gold Medal Meats", "Thanks for contacting Gold Medal Meats in Tweed Heads South. We'll be in touch soon.", thanks)
nf = f'''<section class="page-head plain-head">
  <div class="wrap">
    <p class="kicker">Page not found</p>
    <h1>Sorry, that cut&rsquo;s not on the menu</h1>
    {LAUREL}
    <p class="lead">The page you were after isn&rsquo;t here. Try the home page, or call us on <a href="{TEL}">{PHONE}</a>.</p>
    <div class="btns"><a class="btn btn-red" href="index.html"><span>Back to home</span>{I['arrow']}</a><a class="btn btn-line" href="contact.html"><span>Contact us</span></a></div>
  </div>
</section>
'''
page("404.html", "Page not found | Gold Medal Meats", "This page couldn't be found on the Gold Medal Meats website.", nf)

pages = ["index.html","about.html","wholesale.html","awards.html","reviews.html","contact.html"]
(SITE/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f'  <url><loc>{DOM if p=="index.html" else DOM+p}</loc></url>\n' for p in pages) + '</urlset>\n')
(SITE/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n")
print("built")

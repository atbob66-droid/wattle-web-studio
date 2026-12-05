import json, os, sys
OUT = sys.argv[1]
DOM = "https://waacksbakery.com.au/"
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,800&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">'
EMAIL = "enquiries@waacksbakery.com.au"

SHOPS = {
  "stawell": dict(name="Stawell", addr="56 Main Street, Stawell VIC 3380", street="56 Main Street", tel="+61353581238", phone="(03) 5358 1238",
     hours=[("Monday – Friday","7am – 4pm"),("Saturday","7am – 2.30pm"),("Sunday","8am – 2.30pm")],
     map="Waack%27s+Bakery+56+Main+Street+Stawell+VIC", note="Opposite the town hall"),
  "ararat": dict(name="Ararat", addr="168–172 Barkly Street, Ararat VIC", street="168–172 Barkly Street", tel="+61353521618", phone="(03) 5352 1618",
     hours=[("Monday – Friday","7am – 4pm"),("Saturday & Sunday","8am – 2.30pm")],
     map="Waack%27s+Bakery+Barkly+Street+Ararat+VIC", note="In the main street, seats over 100"),
  "horsham": dict(name="Horsham", addr="40 Firebrace Street, Horsham VIC", street="40 Firebrace Street", tel="+61353820957", phone="(03) 5382 0957",
     hours=[("Monday – Friday","8am – 4pm"),("Saturday & Sunday","8am – 2.30pm")],
     map="Waack%27s+Bakery+40+Firebrace+Street+Horsham+VIC", note="Opposite the post office"),
}

NAV = [("index.html","Home"),("stawell.html","Stawell"),("ararat.html","Ararat"),("horsham.html","Horsham"),
       ("our-food.html","Our food"),("catering.html","Catering"),("about.html","Our story"),("contact.html","Contact")]

ICON = {
 "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "award": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/></svg>',
 "cup": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h13v5a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6z"/><path d="M17 11h1.5a2.5 2.5 0 0 1 0 5H17"/><path d="M8 3c0 2 2 2 2 4M12 3c0 2 2 2 2 4"/></svg>',
 "box": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/></svg>',
 "file": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 17h6"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8.5a.5.5 0 0 1 .5-.5z"/></svg>',
}

def header(active):
    cur = ' aria-current="page"'
    lis = "".join(f'<li><a href="{h}"{cur if h==active else ""}>{t}</a></li>' for h,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap head-row">
    <a class="brand" href="index.html" aria-label="Waack's Bakery, home">
      <span class="brand-top">Waack&rsquo;s</span><span class="brand-main">Bakery</span>
    </a>
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span class="menu-label">Menu</span></button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul>{lis}</ul>
    </nav>
  </div>
</header>'''

def footer():
    shops = "".join(f'<li><a href="{k}.html"><strong>{s["name"]}</strong></a><br>{s["street"]}<br><a href="tel:{s["tel"]}">{s["phone"]}</a></li>' for k,s in SHOPS.items())
    return f'''<footer class="site-footer">
  <div class="wrap foot-grid">
    <div>
      <p class="foot-brand">Waack&rsquo;s Bakery</p>
      <p>Family-run bakery and café since 1995. Baked fresh every day in Stawell for our shops in Stawell, Ararat and Horsham.</p>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p><a href="https://www.facebook.com/waacksbakery/" rel="noopener">{ICON["fb"]} Waack&rsquo;s Bakery on Facebook</a></p>
    </div>
    <div>
      <h2 class="foot-h">Our shops</h2>
      <ul class="foot-shops">{shops}</ul>
    </div>
    <div>
      <h2 class="foot-h">Explore</h2>
      <ul class="foot-links"><li><a href="our-food.html">Our food</a></li><li><a href="catering.html">Catering &amp; lunch packs</a></li><li><a href="about.html">Our story</a></li><li><a href="contact.html">Contact us</a></li></ul>
    </div>
  </div>
  <div class="wrap foot-base"><p>&copy; 2026 Waack&rsquo;s Bakery &middot; ABN 37 659 191 367 &middot; Stawell &middot; Ararat &middot; Horsham</p></div>
</footer>
<script src="script.js"></script>'''

def page(fn, title, desc, body, extra_head="", og_img="images/shopfront-van.jpg"):
    url = DOM if fn=="index.html" else DOM+fn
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
<meta property="og:image" content="{DOM}{og_img}">
<meta name="theme-color" content="#d4531a">
<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">{extra_head}
</head>
<body>
{header(fn)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
    open(os.path.join(OUT, fn), "w").write(html)

def hours_table(s):
    rows = "".join(f'<tr><th scope="row">{d}</th><td>{h}</td></tr>' for d,h in s["hours"])
    return f'<table class="hours"><caption class="sr-only">Opening hours, {s["name"]}</caption><tbody>{rows}</tbody></table>'

def shop_card(k):
    s = SHOPS[k]
    return f'''<article class="shop-card">
  <h3><a href="{k}.html">{s["name"]}</a></h3>
  <p class="muted">{s["note"]}</p>
  <p>{ICON["pin"]} {s["street"]}</p>
  <p>{ICON["phone"]} <a href="tel:{s["tel"]}">{s["phone"]}</a></p>
  {hours_table(s)}
  <a class="text-link" href="{k}.html">About the {s["name"]} shop <span aria-hidden="true">&rarr;</span></a>
</article>'''

def fig(src, alt, cls="", w=None, h=None, cap=None, lazy=True):
    from PIL import Image
    im = Image.open(os.path.join(OUT, src)); W,H = im.size
    l = ' loading="lazy"' if lazy else ''
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="{cls}"><img src="{src}" alt="{alt}" width="{W}" height="{H}"{l}>{c}</figure>'

# ---------------- JSON-LD
def ld():
    days = {"Monday – Friday":["Monday","Tuesday","Wednesday","Thursday","Friday"],"Saturday":["Saturday"],"Sunday":["Sunday"],"Saturday & Sunday":["Saturday","Sunday"]}
    def t(x):
        x=x.replace("am","").replace("pm","")
        return x
    def conv(h):
        a,b = [p.strip() for p in h.split("–")]
        def c(v):
            pm = v.endswith("pm"); v=v[:-2]
            hh,mm = (v.split(".")+["00"])[:2]; hh=int(hh)
            if pm and hh!=12: hh+=12
            return f"{hh:02d}:{int(mm or 0):02d}" if mm!="3" else f"{hh:02d}:30"
        return c(a), c(b)
    locs=[]
    for k,s in SHOPS.items():
        spec=[]
        for d,h in s["hours"]:
            o,c = conv(h)
            spec.append({"@type":"OpeningHoursSpecification","dayOfWeek":days[d],"opens":o,"closes":c})
        street, rest = s["addr"].split(", ",1)
        addr={"@type":"PostalAddress","streetAddress":street,"addressLocality":s["name"],"addressRegion":"VIC","addressCountry":"AU"}
        if k=="stawell": addr["postalCode"]="3380"
        locs.append({"@type":"Bakery","name":f"Waack's Bakery {s['name']}","url":DOM+k+".html","telephone":s["tel"],"address":addr,"openingHoursSpecification":spec})
    data={"@context":"https://schema.org","@type":"Bakery","name":"Waack's Bakery","url":DOM,"logo":DOM+"images/waacks-logo.jpg","image":DOM+"images/shopfront-van.jpg",
          "email":EMAIL,"telephone":"+61353581238","foundingDate":"1995",
          "address":locs[0]["address"],"openingHoursSpecification":locs[0]["openingHoursSpecification"],
          "sameAs":["https://www.facebook.com/waacksbakery/"],"department":locs}
    return '\n<script type="application/ld+json">'+json.dumps(data, ensure_ascii=False)+'</script>'

# ---------------- HOME
home = f'''
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">Family-run bakery &amp; café since 1995</p>
      <h1>Fresh pies, bread and award-winning vanilla slice in Stawell, Ararat and Horsham.</h1>
      <p class="lead">Everything is baked fresh each day at our bakery in Stawell, then out to our three shops in Western Victoria. Pop in for a pie and a coffee, or let us cater your next meeting.</p>
      <div class="actions">
        <a class="btn" href="#shops">Find your nearest shop</a>
        <a class="btn btn-ghost" href="catering.html">Catering &amp; lunch packs</a>
      </div>
    </div>
    <div class="hero-photo">
      {fig("images/shopfront-van.jpg","Waack's Bakery shopfront with its orange Coffee, Pies, Cakes sign and the orange Waack's delivery van parked out the front","hero-fig",lazy=False)}
      <p class="sticker" aria-hidden="true"><span>It&rsquo;s very</span><span>very nice</span></p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap band-grid">
    <div class="band-item">{ICON["award"]}<p><strong>Australia&rsquo;s Best Vanilla Slice</strong><br>Ouyen Vanilla Slice Triumph</p></div>
    <div class="band-item">{ICON["award"]}<p><strong>Australia&rsquo;s Best Hot Cross Bun</strong><br>Easter in the Fruit Bowl, Shepparton</p></div>
    <div class="band-item">{ICON["award"]}<p><strong>Silver medal steak pie</strong><br>One of our much-loved pies</p></div>
  </div>
</section>

<section class="section" id="shops" aria-labelledby="shops-h">
  <div class="wrap">
    <p class="eyebrow">Three shops, one bakery</p>
    <h2 id="shops-h">Visit us</h2>
    <p class="section-lead">Grab-and-go or sit down with a coffee. All three shops have the full range of pies, pasties, sausage rolls, sandwiches, wraps, focaccia and cakes.</p>
    <div class="shop-grid">{shop_card("stawell")}{shop_card("ararat")}{shop_card("horsham")}</div>
  </div>
</section>

<section class="section alt" aria-labelledby="food-h">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Baked fresh every day</p>
      <h2 id="food-h">From the ovens</h2>
      <p>Chicken and leek pies, potato pies, lamb shank in red wine pies, chilli pies, pizza pies and our silver medal steak pies. Pasties and sausage rolls, focaccia, salad rolls and wraps. And on the sweet side: slices, donuts, eclairs, cream cakes and, of course, &lsquo;Australia&rsquo;s Best&rsquo; vanilla slice.</p>
      <p><a class="btn" href="our-food.html">See what we bake</a></p>
    </div>
    <div class="mosaic">
      {fig("images/pies.jpg","Three golden pies on a blue placemat","m1")}
      {fig("images/cream-eclairs.jpg","Tray of chocolate eclairs filled with fresh cream","m2")}
      {fig("images/vanilla-slice-coffee.jpg","A Waack's vanilla slice on a plate with a hot chocolate","m3")}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="cat-h">
  <div class="wrap split reverse">
    <div>
      <p class="eyebrow">Meetings, events and work crews</p>
      <h2 id="cat-h">Catering, big or small</h2>
      <p>Sandwich, wrap, focaccia, hot food, slice, muffin and fruit platters, plus individual lunch packs for groups on the move. Hot and cold, sweet and savoury, with gluten-free options. Tell us about any dietary needs and we&rsquo;ll do our best.</p>
      <p><a class="btn" href="catering.html">Catering menu &amp; order forms</a></p>
    </div>
    {fig("images/sandwich-platters.jpg","Five boxed Waack's sandwich platters garnished with parsley","rounded")}
  </div>
</section>

<section class="section story-teaser" aria-labelledby="story-h">
  <div class="wrap narrow center">
    <p class="eyebrow">Our story</p>
    <h2 id="story-h">&ldquo;Bakery for sale, suit family&rdquo;</h2>
    <p>In 1995 Chris Waack read that one-line advertisement in the Weekly Times. From humble beginnings it has grown into the well-known Waack&rsquo;s Bakery, now owned and locally managed by Shane and Kate Ratcliffe, with around 50 staff across Stawell, Ararat and Horsham.</p>
    <p><a class="btn btn-ghost" href="about.html">Read our story</a></p>
  </div>
</section>
'''
page("index.html","Waack's Bakery | Bakery & Café in Stawell, Ararat and Horsham",
     "Family-run since 1995: fresh pies, bread, cakes and award-winning vanilla slice at Waack's Bakery in Stawell, Ararat and Horsham. Catering available.",
     home, extra_head=ld())

# ---------------- SHOP PAGES
SHOPTXT = {
"stawell": dict(
  title="Waack's Bakery Stawell | 56 Main Street",
  desc="Waack's Bakery Stawell, 56 Main Street opposite the town hall. Open 7 days. Pies, coffee, wraps, focaccia and award-winning vanilla slice. Ph (03) 5358 1238.",
  h1="Waack&rsquo;s Bakery Stawell",
  intro="Our Stawell shop is in the main street opposite the town hall, with a wonderful view of the Grampians in the distance. It&rsquo;s the perfect backdrop for an Evolve North coffee, a freshly made wrap or focaccia and, of course, a slice of our award-winning vanilla slice.",
  more=["Pop in on a Saturday morning: along with our range of pies, pasties and sausage rolls you can pick up a ham and pickle twirl or an apple and cinnamon scroll, perfect for a mid-morning snack.",
        "Stawell is famous for hosting Australia&rsquo;s oldest and richest foot race, the Stawell Gift, held at Central Park, just a few minutes&rsquo; walk from the bakery. Learn more at the Hall of Fame at Central Park, or take a walk up the main street past the names of the Gift winners set in the pavement.",
        "Stawell is also home to our bakery, where everything for all three shops is made fresh each day."],
  img=("images/fresh-bread-rolls.jpg","Freshly baked bread rolls topped with cheese and bacon, straight from the oven"),
  img2=("images/sausage-rolls-rack.jpg","Racks of freshly baked sausage rolls cooling in the bakery")),
"ararat": dict(
  title="Waack's Bakery Ararat | Barkly Street Café",
  desc="Waack's Bakery Ararat, 168–172 Barkly Street. A café that seats over 100, Evolve North coffee, pies, cakes and grab-and-go. Ph (03) 5352 1618.",
  h1="Waack&rsquo;s Bakery Ararat",
  intro="Our Ararat bakery is right in the middle of the main street. It opened in 1999 as a small shop and is now three shops wide, seating over 100 people. A great stop for locals and for holiday-makers on their way to the magnificent Grampians National Park.",
  more=["Enjoy an Evolve North coffee with a freshly made sandwich, wrap or focaccia. Our full pastry range of pies, pasties and sausage rolls is here, along with freshly fried food like potato cakes, dim sims and chips.",
        "Something sweet? Our famous vanilla slice is a great pick, along with fresh cream cakes, eclairs, mocha rings and slices.",
        "Grab something quick to take away, take a seat in our spacious café, or enjoy the sunshine in our outdoor area."],
  img=("images/shopfront-van.jpg","Waack's Bakery shopfront with its long orange Coffee, Pies, Cakes sign and the Waack's van out the front"),
  img2=("images/cream-eclairs.jpg","Chocolate eclairs filled with fresh cream")),
"horsham": dict(
  title="Waack's Bakery Horsham | 40 Firebrace Street",
  desc="Waack's Bakery Horsham, 40 Firebrace Street opposite the post office. Amanti coffee, pies, toasties, wraps and our famous vanilla slice. Ph (03) 5382 0957.",
  h1="Waack&rsquo;s Bakery Horsham",
  intro="Our Horsham shop is in the main street opposite the post office, on the corner of Firebrace Street and Roberts Place. We bought this small bakery in 2006, and it&rsquo;s the perfect spot for shoppers and local workers to enjoy a cup of Amanti coffee and a pie.",
  more=["There&rsquo;s a wide selection of pies, pasties, slices, biscuits, rolls and toasties, all ready to grab and go, plus freshly made sandwiches, wraps and focaccia every day.",
        "If you prefer something sweet, come and try our famous vanilla slice, or one of our choc rolls, cream kisses, eclairs or rum balls.",
        "Grab something quick to take away, take a seat in our café, or enjoy the sunshine in our outdoor area."],
  img=("images/horsham-shop.jpg","Waack's Bakery Horsham shopfront with its orange Bakery sign and outdoor tables under Amanti umbrellas"),
  img2=("images/slices-assorted.jpg","A box of assorted slices")),
}
for k,t in SHOPTXT.items():
    s = SHOPS[k]
    others = " ".join(f'<a class="btn btn-ghost" href="{o}.html">{SHOPS[o]["name"]} shop</a>' for o in SHOPS if o!=k)
    paras = "".join(f"<p>{p}</p>" for p in t["more"])
    body = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Our shops</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["intro"]}</p>
  </div>
</section>
<section class="section">
  <div class="wrap shop-layout">
    <div class="shop-main">
      {fig(t["img"][0], t["img"][1], "rounded", lazy=False)}
      {paras}
      {fig(t["img2"][0], t["img2"][1], "rounded small-fig")}
    </div>
    <aside class="info-card" aria-label="{s["name"]} shop details">
      <h2>{ICON["clock"]} Opening hours</h2>
      {hours_table(s)}
      <h2>{ICON["pin"]} Find us</h2>
      <p>{s["addr"]}</p>
      <p><a class="text-link" href="https://www.google.com/maps/search/?api=1&amp;query={s["map"]}" rel="noopener">Open in Google Maps <span aria-hidden="true">&rarr;</span></a></p>
      <h2>{ICON["phone"]} Call the shop</h2>
      <p><a class="big-tel" href="tel:{s["tel"]}">{s["phone"]}</a></p>
      <h2>{ICON["mail"]} Email</h2>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p class="note">{ICON["cup"]} Coffee cards are available at all three shops.</p>
    </aside>
  </div>
</section>
<section class="section alt">
  <div class="wrap center">
    <h2>Ordering for a group?</h2>
    <p class="section-lead">Platters and lunch packs can be picked up from any of our shops, or delivered locally.</p>
    <div class="actions center-actions"><a class="btn" href="catering.html">Catering &amp; lunch packs</a> {others}</div>
  </div>
</section>
'''
    page(f"{k}.html", t["title"], t["desc"], body, og_img=t["img"][0])

# ---------------- OUR FOOD
food = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Baked fresh every day</p>
    <h1>Our food</h1>
    <p class="lead">We bake a large range of fresh products each day at our Stawell bakery, with a focus on innovative, quality food the whole family can enjoy, using the freshest ingredients.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="food-grid">
      <article class="food-card">
        {fig("images/pies.jpg","Three freshly baked pies","food-img",lazy=False)}
        <h2>Pies &amp; pastries</h2>
        <p>Chicken and leek, potato, lamb shank in red wine, chilli and pizza pies, plus our silver medal steak pies. Pasties and sausage rolls every day.</p>
      </article>
      <article class="food-card">
        {fig("images/vanilla-slice-hot-chocolate.jpg","A vanilla slice on a plate beside a tall hot chocolate","food-img",lazy=False)}
        <h2>Vanilla slice &amp; cakes</h2>
        <p>Our &lsquo;Australia&rsquo;s Best&rsquo; vanilla slice, fresh cream cakes, eclairs, mocha rings, choc rolls, cream kisses, rum balls and donuts.</p>
      </article>
      <article class="food-card">
        {fig("images/focaccia.jpg","Focaccias wrapped in paper ready to take away","food-img")}
        <h2>Lunch</h2>
        <p>Freshly made sandwiches, salad rolls, wraps and toasted focaccia, plus toasties. In Ararat: potato cakes, dim sims and chips too.</p>
      </article>
      <article class="food-card">
        {fig("images/slices-assorted.jpg","Box of colourful assorted slices","food-img")}
        <h2>Slices &amp; biscuits</h2>
        <p>A big range of slices and biscuits, ready to grab with a coffee or ordered by the platter for morning tea.</p>
      </article>
      <article class="food-card">
        {fig("images/fresh-bread-rolls.jpg","Bread rolls topped with cheese and bacon","food-img")}
        <h2>Bread &amp; scrolls</h2>
        <p>Fresh bread and rolls, plus weekend treats like ham and pickle twirls and apple and cinnamon scrolls.</p>
      </article>
      <article class="food-card">
        {fig("images/vanilla-slice-coffee.jpg","Vanilla slice and hot chocolate on a café table","food-img")}
        <h2>Coffee</h2>
        <p>Evolve North coffee in Stawell and Ararat, Amanti coffee in Horsham. Coffee cards are available at all three shops.</p>
      </article>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap split">
    <div>
      <h2>Award-winning baking</h2>
      <ul class="tick-list">
        <li>{ICON["award"]} <span><strong>Australia&rsquo;s Best Vanilla Slice</strong> at the Ouyen Vanilla Slice Triumph</span></li>
        <li>{ICON["award"]} <span><strong>Australia&rsquo;s Best Hot Cross Bun</strong> at &lsquo;Easter in the Fruit Bowl&rsquo;, run by the Baking Association of Australia in Shepparton</span></li>
        <li>{ICON["award"]} <span><strong>Silver medal</strong> steak pies</span></li>
      </ul>
      <p class="quote">&hellip;and of course, as Mable says, &ldquo;it was very very nice&rdquo;.</p>
    </div>
    {fig("images/pizza-pies-baking.jpg","Pies and pizza pies baking in the oven","rounded")}
  </div>
</section>
'''
page("our-food.html","Our Food | Pies, Cakes & Vanilla Slice | Waack's Bakery",
     "Pies, pasties, sausage rolls, sandwiches, wraps, focaccia, slices and Australia's best vanilla slice, baked fresh daily by Waack's Bakery.", food, og_img="images/pies.jpg")

# ---------------- CATERING
plat = [("Muffin platter","12 assorted muffins","$72.50"),("Cookie platter","16 assorted cookies","$33.00"),
 ("Standard sandwich platter, 2 fillings","8 rounds of sandwiches","$53.00"),("Standard sandwich platter, 3 fillings","8 rounds of sandwiches","$60.50"),
 ("Gourmet sandwich platter","8 rounds","$76.00"),("Vegetarian sandwich platter, 3 fillings","8 rounds","$59.50"),
 ("Hot party platter","30 pieces: party pies, mini sausage rolls and mini quiches","$79.00"),("Hot special platter","6 savoury muffins and 3 zucchini slice","$55.00"),
 ("Toasted focaccia platter","8 assorted focaccias","$92.00"),("Wrap platter","6 assorted wraps, cut in half","$69.50"),
 ("Slice platter","12 assorted slices, cut in half","$68.00"),("Award-winning vanilla slice platter","15 pieces, cut in half","$84.50"),
 ("Soft drink","2 litre bottle","$7.00")]
gf = [("Fruit platter","Seasonal fruit to cater for 6 people","$66.00"),("Salad bowl (large)","GF meat, salad and cheese","$11.50"),
 ("Wrap (single)","GF meat, salad and cheese","$10.50"),("Wrap platter","7 assorted wraps with GF meat, salad and cheese, cut in half","$79.50")]
packs = [("Salad roll pack","Salad roll (chicken, ham or silverside)","$23.00"),("Meat pie pack","Plain meat pie with sauce","$19.70"),
 ("Focaccia pack","Toasted focaccia","$24.00"),("Wrap pack","Wrap","$24.00"),("Sandwich pack","3-filling sandwich","$20.00"),
 ("Salad bowl pack","Ham or chicken and salad","$24.00"),("Double salad roll pack","2 salad rolls (chicken, ham or silverside)","$33.50"),
 ("Savoury pack","Zucchini slice","$18.10"),("Vegetarian pack","Salad roll","$22.60"),
 ("Dietary pack (specify restriction)","Wrap or salad bowl","$27.00"),("Dietary pack (specify restriction)","2 wraps or salad bowls","$37.50")]
def ptable(rows, cap):
    r = "".join(f'<tr><th scope="row">{a}<span>{b}</span></th><td>{c}</td></tr>' for a,b,c in rows)
    return f'<table class="price"><caption>{cap}</caption><thead><tr><th scope="col">Item</th><th scope="col">Price</th></tr></thead><tbody>{r}</tbody></table>'
cat = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Small and large orders</p>
    <h1>Catering &amp; lunch packs</h1>
    <p class="lead">Access our whole range for your meeting, event or work crew. We fill both small and large orders, with hot and cold, sweet and savoury options, and can make up individual lunch packs to go.</p>
    <div class="actions">
      <a class="btn" href="files/catering-order-form-2027.pdf">{ICON["file"]} Catering order form (PDF)</a>
      <a class="btn btn-ghost" href="files/lunch-travel-packs-2027.pdf">{ICON["file"]} Lunch pack order form (PDF)</a>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap cat-photos">
    {fig("images/hot-food-platters.jpg","Six foil-covered hot food platters in Waack's boxes","rounded",lazy=False)}
    {fig("images/muffin-platters.jpg","Two boxed platters of assorted muffins","rounded",lazy=False)}
    {fig("images/fruit-boxes.jpg","Two boxes of fresh cut seasonal fruit","rounded",lazy=False)}
  </div>
  <div class="wrap two-col">
    <div>
      <h2>Platters</h2>
      <p>For groups enjoying lunch together. Order on the <a href="files/catering-order-form-2027.pdf">catering order form</a>.</p>
      {ptable(plat,"Catering platters, 2027 prices")}
      <h3 class="table-h">Gluten-free options</h3>
      {ptable(gf,"Gluten-free catering options, 2027 prices")}
    </div>
    <div>
      <h2>Lunch travel packs</h2>
      <p>Individual packs for people eating on their own or on the run. Every pack also includes a 600 ml drink, a slice and a piece of fruit. Order on the <a href="files/lunch-travel-packs-2027.pdf">lunch pack order form</a>.</p>
      {ptable(packs,"Lunch travel packs, 2027 prices")}
      <p class="small">Lunch pack orders are emailed to <a href="mailto:shane@waacksbakery.com.au">shane@waacksbakery.com.au</a> 48 hours before they&rsquo;re needed. Pick-up from 9am each day; earlier pick-ups can be arranged at extra cost.</p>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <h2>Good to know</h2>
    <div class="info-grid">
      <div class="info-box">{ICON["clock"]}<h3>Two days&rsquo; notice</h3><p>Orders must be placed and paid for 2 full days before you need them. We&rsquo;ll always try to help with shorter notice, but with three busy shops it isn&rsquo;t always possible.</p></div>
      <div class="info-box">{ICON["box"]}<h3>Pick-up or delivery</h3><p>Local delivery covers a 10 km radius of our Stawell, Ararat and Horsham shops. Deliveries further out are $15.</p></div>
      <div class="info-box">{ICON["file"]}<h3>Payment</h3><p>Orders are paid before pick-up or local delivery, unless you have agreed terms of trade with us. Sunday orders have a 15% surcharge for the extra preparation and labour.</p></div>
      <div class="info-box">{ICON["award"]}<h3>Dietary needs</h3><p>If you have any special dietary requirements, let us know and we&rsquo;ll do our best to accommodate them. Gluten-free options are listed above.</p></div>
    </div>
    <p class="small">Prices include GST and are taken from our 2027 order forms.</p>
    <div class="actions"><a class="btn" href="contact.html">Ask about catering</a> <a class="btn btn-ghost" href="tel:+61353581238">{ICON["phone"]} (03) 5358 1238</a></div>
  </div>
</section>
'''
page("catering.html","Catering & Lunch Packs | Waack's Bakery Stawell, Ararat, Horsham",
     "Catering platters and individual lunch packs from Waack's Bakery: sandwiches, wraps, focaccia, hot food, slices, fruit and gluten-free options. 2027 order forms.", cat, og_img="images/sandwich-platters.jpg")

# ---------------- ABOUT
about = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Family-run since 1995</p>
    <h1>Our story</h1>
    <p class="lead">Waack&rsquo;s Bakery is built on a simple philosophy: always produce quality products and provide exceptional customer service, while still having a bit of fun along the way.</p>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div class="prose">
      <h2>&ldquo;Bakery for sale, suit family&rdquo;</h2>
      <p>In 1995 Chris Waack read a one-line advertisement in the Weekly Times: &ldquo;Bakery for sale suit family&rdquo;. From those humble beginnings it has grown into the well-known and respected Waack&rsquo;s Bakery, now owned and locally managed by Shane and Kate Ratcliffe.</p>
      <p>Today we run three retail shops with a major production bakery in Stawell, employing around 50 people, from shop staff to bakers, delivery drivers and office staff.</p>
    </div>
    {fig("images/shopfront-outdoor-seating.jpg","Waack's Bakery shop with outdoor tables and umbrellas on a sunny day","rounded",lazy=False)}
  </div>
</section>
<section class="section alt" aria-labelledby="tl-h">
  <div class="wrap narrow">
    <h2 id="tl-h">Milestones</h2>
    <ol class="timeline">
      <li><span class="yr">1995</span><p>Chris Waack buys the bakery in Stawell.</p></li>
      <li><span class="yr">1999</span><p>Waack&rsquo;s expands into <a href="ararat.html">Ararat</a> with a bakery in the middle of the main street. It started small and is now three shops wide, seating over 100 people.</p></li>
      <li><span class="yr">2000</span><p>Waack&rsquo;s is a major part of Stawell&rsquo;s record 501-metre lamington, and in 2001 helps defend the title with an even longer one: 521 metres!</p></li>
      <li><span class="yr">2004</span><p>A major organiser of the 59th Jazz Convention in Stawell.</p></li>
      <li><span class="yr">2006</span><p>Waack&rsquo;s expands into <a href="horsham.html">Horsham</a>, buying a small bakery on the corner of Firebrace Street and Roberts Place.</p></li>
      <li><span class="yr">2010</span><p>A long-term sponsor of the Stawell Gift, Waack&rsquo;s steps up to sponsor a final at the Gift in 2010 and 2011.</p></li>
    </ol>
  </div>
</section>
<section class="section">
  <div class="wrap two-col">
    <div class="prose">
      <h2>Our people and our community</h2>
      <p>A major key to our success is our wonderful staff and the hard work they do each day to bake the food our customers love. We enjoy giving young people the chance to learn new skills and build a career in baking and hospitality, so they go on to become valuable members of our communities.</p>
      <p>We&rsquo;re proud to be involved in our local communities, and to give people the opportunity to work and give back to their own town.</p>
      <h3>Awards</h3>
      <ul class="tick-list">
        <li>{ICON["award"]} <span>Australia&rsquo;s Best Vanilla Slice, Ouyen Vanilla Slice Triumph</span></li>
        <li>{ICON["award"]} <span>Australia&rsquo;s Best Hot Cross Bun, &lsquo;Easter in the Fruit Bowl&rsquo; (Baking Association of Australia, Shepparton)</span></li>
        <li>{ICON["award"]} <span>Silver medal steak pies</span></li>
      </ul>
    </div>
    <div class="values">
      <h2>What we stand for</h2>
      <p class="philosophy">To create great-tasting product each and every time, to provide a friendly and warm service, and to employ local people who take pride in our product and flourish in our bakery.</p>
      <h3>Mission</h3>
      <ul>
        <li>We aspire to excellence in baking and to be a leader in pastry, bread and cake production.</li>
        <li>We are a professional, innovative and sustainable community business, committed to fresh, quality products.</li>
        <li>We are committed to training, support, mentoring and encouragement for all of our staff.</li>
      </ul>
      <h3>Values</h3>
      <ul>
        <li>We respond to the needs of our customers; we only have a future by looking after them.</li>
        <li>We are a team with shared values and a united customer focus.</li>
        <li>We are a locally owned business serving all of the community.</li>
        <li>A commitment to quality products and service, and a culture of continuous improvement.</li>
      </ul>
    </div>
  </div>
</section>
'''
page("about.html","Our Story | Family-Run Since 1995 | Waack's Bakery",
     "How a one-line ad in the Weekly Times became Waack's Bakery: family-run since 1995, now three shops in Stawell, Ararat and Horsham, owned by Shane and Kate Ratcliffe.",
     about, og_img="images/shopfront-outdoor-seating.jpg")

# ---------------- CONTACT
cards = "".join(f'''<div class="contact-shop"><h3><a href="{k}.html">{s["name"]}</a></h3><p>{s["addr"]}</p><p><a href="tel:{s["tel"]}">{ICON["phone"]} {s["phone"]}</a></p></div>''' for k,s in SHOPS.items())
contact = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">We&rsquo;d love to hear from you</p>
    <h1>Contact us</h1>
    <p class="lead">For catering, questions or feedback, call your nearest shop, email us, or send a message below.</p>
  </div>
</section>
<section class="section">
  <div class="wrap contact-grid">
    <div>
      <h2>Our shops</h2>
      <div class="contact-shops">{cards}</div>
      <h2>Email &amp; fax</h2>
      <p><a href="mailto:{EMAIL}">{ICON["mail"]} {EMAIL}</a></p>
      <p>Fax: (03) 5352 1685</p>
    </div>
    <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <h2>Send us a message</h2>
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
      <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
      <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="f-shop">Which shop?</label><select id="f-shop" name="shop"><option>Any / not sure</option><option>Stawell</option><option>Ararat</option><option>Horsham</option></select></div>
      <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="6" required></textarea></div>
      <button class="btn" type="submit">Send message</button>
      <p class="small">For catering orders, please also see our <a href="catering.html">order forms</a>, as orders need 2 full days&rsquo; notice.</p>
    </form>
  </div>
</section>
'''
page("contact.html","Contact Waack's Bakery | Stawell, Ararat & Horsham",
     "Contact Waack's Bakery: phone numbers, addresses and hours for our Stawell, Ararat and Horsham shops, email enquiries@waacksbakery.com.au or send a message.", contact)

page("thanks.html","Thanks for your message | Waack's Bakery",
     "Thanks for contacting Waack's Bakery. We'll get back to you soon.",
     '''<section class="page-hero tall"><div class="wrap narrow center"><h1>Thanks, we&rsquo;ve got your message</h1><p class="lead">We&rsquo;ll get back to you as soon as we can. If it&rsquo;s urgent, please give your nearest shop a call.</p><div class="actions center-actions"><a class="btn" href="index.html">Back to home</a> <a class="btn btn-ghost" href="catering.html">Catering</a></div></div></section>''')
page("404.html","Page not found | Waack's Bakery",
     "Sorry, we couldn't find that page on the Waack's Bakery website.",
     '''<section class="page-hero tall"><div class="wrap narrow center"><h1>Sorry, that page has gone stale</h1><p class="lead">We couldn&rsquo;t find the page you were after. Try one of these instead.</p><div class="actions center-actions"><a class="btn" href="index.html">Home</a> <a class="btn btn-ghost" href="our-food.html">Our food</a> <a class="btn btn-ghost" href="contact.html">Contact</a></div></div></section>''')

pages = ["", "stawell.html","ararat.html","horsham.html","our-food.html","catering.html","about.html","contact.html"]
open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{DOM}{p}</loc></url>\n" for p in pages)+"</urlset>\n")
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n")
print("built")

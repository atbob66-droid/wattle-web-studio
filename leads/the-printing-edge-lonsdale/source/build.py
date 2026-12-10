import json, os
OUT = '/home/user/wattle-web-studio/leads/the-printing-edge-lonsdale/site/'
DOM = 'https://www.theprintingedge.com.au/'
TEL = 'tel:+61883261244'; PH = '(08) 8326 1244'
EM = 'sales@theprintingedge.com.au'
MAPS = 'https://www.google.com/maps/search/?api=1&query=The+Printing+Edge+Unit+4+7+Lindsay+Road+Lonsdale+SA+5160'
ADDR = 'Unit 4, 7 Lindsay Road, Lonsdale SA 5160'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700;800&family=Instrument+Sans:wght@400;600&display=swap">'

I = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.3-7-12a7 7 0 0 1 14 0c0 5.7-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'check': '<path d="m5 12 5 5L20 7"/>',
}
def ic(n, c='i'): return f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'

NAV = [('index.html','Home'),('products.html','Products'),('gallery.html','Our work'),('about.html','About'),('contact.html','Contact')]
REG = '<svg class="reg" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="9"/><path d="M20 2v36M2 20h36"/></svg>'

def logo():
    return ('<a class="brand" href="index.html"><span class="b-the">The</span><span class="b-printing">PRINTING</span><span class="b-edge">Edge</span>'
            '<span class="b-sub">Screen printers &middot; Lonsdale SA</span><span class="sr">, home</span></a>')

def page(fn, title, desc, body, h_extra='', ld=None, cur=None):
    canon = DOM + ('' if fn == 'index.html' else fn)
    nav = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a></li>' for h,t in NAV)
    ldj = f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ''
    html = f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOM}images/og-image.jpg">
<meta name="theme-color" content="#141414">
<link rel="icon" href="favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
{ldj}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="cbar" aria-hidden="true"><span></span><span></span><span></span><span></span></div>
<header class="site-head">
  <div class="wrap head-in">
    {logo()}
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span>Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="btn btn-red head-cta" href="contact.html">Get a quote</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap foot-in">
    <div class="f-brand">{logo()}<p>Screen printing and promotional merchandise for clubs, businesses, bands, schools and families, printed in our Lonsdale factory.</p></div>
    <div><h2 class="f-h">Contact</h2><ul class="f-list">
      <li>{ic("phone")}<a href="{TEL}">{PH}</a></li>
      <li>{ic("mail")}<a href="mailto:{EM}">{EM}</a></li>
      <li>{ic("pin")}<a href="{MAPS}">{ADDR}</a></li>
    </ul></div>
    <div><h2 class="f-h">Hours</h2><p class="f-hours">Monday&ndash;Friday<br><b>8:00am &ndash; 5:00pm</b></p></div>
    <div><h2 class="f-h">Pages</h2><ul class="f-nav">{''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)}</ul></div>
  </div>
  <div class="wrap f-base"><p>&copy; 2026 The Printing Edge &middot; ABN 46 297 626 081</p><p>Lonsdale, South Australia</p></div>
</footer>
<div class="callbar"><a href="{TEL}">{ic("phone")}Call</a><a href="contact.html">{ic("mail")}Get a quote</a></div>
<script src="script.js" defer></script>
</body>
</html>
'''
    open(OUT+fn,'w').write(html)

def img(name, alt, w=600, h=450, cls='', lazy=True):
    return f'<img src="images/{name}.jpg" alt="{alt}" width="{w}" height="{h}"{" class=%s" % chr(34)+cls+chr(34) if cls else ""}{" loading=%slazy%s" % (chr(34),chr(34)) if lazy else ""}>'

# ---------------- index
LD = {"@context":"https://schema.org","@type":"LocalBusiness","additionalType":"https://en.wikipedia.org/wiki/Screen_printing","name":"The Printing Edge",
 "description":"Screen printing and promotional merchandise company in Lonsdale, South Australia: stubby holders, clothing, stickers, fridge magnets, corflute signs, cooler bags, umbrellas, eskies and tote bags.",
 "url":DOM,"telephone":"+61 8 8326 1244","email":EM,"taxID":"46 297 626 081","image":DOM+"images/og-image.jpg",
 "address":{"@type":"PostalAddress","streetAddress":"Unit 4, 7 Lindsay Road","addressLocality":"Lonsdale","addressRegion":"SA","postalCode":"5160","addressCountry":"AU"},
 "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"}]}

PRODUCTS = [
 ('stubby','Stubby holders','Made on our premises, for cans, bottles, wine, water bottles, glasses and milk cartons.','stubby-holders-photo-printed','A stack of printed stubby holders with full-colour photos and logos'),
 ('clothing','Clothing','Tees, polos, singlets, caps and aprons: corporate, trade, sports and hospitality wear.','club-slick-tshirt-print','A black T-shirt printed with a colourful Club Slick 50s and 60s rock and roll design'),
 ('stickers','Stickers &amp; decals','Car stickers and shop-window decals on the right vinyl stock for the job.','stickers-assorted','An assortment of printed stickers for SES, The Advertiser, Southland Security and others'),
 ('magnets','Fridge magnets','Bold colours or a custom shape that stands out from the rest.','fridge-magnets','Printed promotional fridge magnets and cards'),
 ('corflute','Corflute signs','Large-format prints up to 1200 &times; 800&nbsp;mm, with eyelets for hanging.','corflute-aquaguard','A printed corflute sign for Aquaguard gutter guard and roller shutters'),
 ('bags','Cooler, sports &amp; tote bags','Your business or club logo heat-pressed onto bags of every kind.','cooler-bag-party-hire','A black cooler bag printed with the Budget Party Hire logo in green and white'),
 ('umbrellas','Umbrellas','Printed on multiple panels, plus market umbrellas up to 1000 &times; 700&nbsp;mm.','umbrella-monash-panel','A navy and white golf umbrella printed with the Monash University logo'),
 ('outdoor','Eskies, chairs &amp; aprons','Great for promoting your club at outdoor events, and a great personalised gift.','chairs-umbrella-bags-range','A range of printed camping chair, umbrella, cooler bags and drink bottle'),
]

hero = f'''
<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="kicker">{REG}Screen printers &middot; Lonsdale, Adelaide</p>
      <h1>Your logo on <span class="hl">almost anything</span>, printed to the highest standard.</h1>
      <p class="lead">Stubby holders, clothing, stickers, magnets, signs and bags for clubs, businesses, bands, schools and families. Orders small and large, and we&rsquo;ll walk you through the whole process.</p>
      <div class="btns"><a class="btn btn-red btn-lg" href="contact.html">Get a quote {ic("arrow")}</a><a class="btn btn-line btn-lg" href="{TEL}">{ic("phone")}{PH}</a></div>
      <ul class="hero-meta"><li>{ic("clock")}Mon&ndash;Fri 8am&ndash;5pm</li><li>{ic("pin")}Lindsay Road, Lonsdale</li></ul>
    </div>
    <div class="hero-pulls" aria-label="Examples of our printing">
      <figure class="pull p1"><img src="images/stubby-holders-photo-printed.jpg" alt="A stack of stubby holders printed with full-colour photos, logos and artwork" width="600" height="450" fetchpriority="high"><figcaption>Stubby holders</figcaption></figure>
      <figure class="pull p2"><img src="images/club-slick-tshirt-print.jpg" alt="A black T-shirt screen printed with a bright Club Slick rock and roll design" width="600" height="450"><figcaption>Clothing</figcaption></figure>
      <figure class="pull p3"><img src="images/umbrella-monash-panel.jpg" alt="A navy and white umbrella printed with the Monash University crest" width="600" height="450"><figcaption>Umbrellas</figcaption></figure>
    </div>
  </div>
</section>'''

swatches = ''.join(f'<li><a href="products.html#{k}"><span class="chip c{i%4}" aria-hidden="true"></span>{t}</a></li>' for i,(k,t,*_) in enumerate(PRODUCTS))
idx = hero + f'''
<section class="strip" aria-labelledby="spec-h"><div class="wrap">
  <h2 id="spec-h" class="strip-h">We specialise in</h2>
  <ul class="swatches">{swatches}</ul>
</div></section>

<section class="sec"><div class="wrap split">
  <div class="prose">
    <p class="eyebrow">Welcome to The Printing Edge</p>
    <h2>Quality printing at affordable prices, with a personal touch</h2>
    <p>We&rsquo;re a screen printing and merchandising company based in Lonsdale, South Australia. We have the latest machinery and technology to give you the best result in any type of screen printing, and a team skilled in every part of the printing industry.</p>
    <p>Many of the TPE team have been with the company for a considerable number of years and have grown with us, adapting as new technologies have come along. We&rsquo;re all dedicated to making sure the work that leaves our factory is of the highest possible standard.</p>
    <ul class="ticks"><li>{ic("check")}Multi-colour printing on a wide range of shapes and materials</li><li>{ic("check")}Stubby holders made on the premises</li><li>{ic("check")}Help with designing your stubby holder, magnet or sign</li></ul>
    <a class="textlink" href="about.html">More about us {ic("arrow")}</a>
  </div>
  <figure class="framed"><img src="images/sublimated-stubby-wall.jpg" alt="A wall of full-colour sublimated stubby holders printed with photos and business artwork" width="600" height="450" loading="lazy"><figcaption>Full-colour dye-sublimated stubby holders, great for photos and images</figcaption></figure>
</div></section>

<section class="sec sec-ink"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">What we print</p><h2>From one-off gifts to the whole club&rsquo;s kit</h2><p>Every product below is printed or finished in our Lonsdale factory. Not sure what suits your job? Send us an email and we&rsquo;ll help.</p></div>
  <ul class="prod-grid">{''.join(f'<li><a href="products.html#{k}"><span class="pg-img"><img src="images/{im}.jpg" alt="{alt}" width="600" height="450" loading="lazy"></span><span class="pg-t">{t}</span><span class="pg-d">{d}</span></a></li>' for k,t,d,im,alt in PRODUCTS)}</ul>
</div></section>
<div class="regline" aria-hidden="true">{REG}<span></span>{REG}</div>

<section class="sec"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">Who we print for</p><h2>Anyone who needs it printed, we&rsquo;re here for you</h2></div>
  <ul class="who">{''.join(f'<li>{w}</li>' for w in ['Bands','Apparel companies','Businesses','Artists','Schools','Non-profits','Sporting clubs','Families','Individuals'])}</ul>
</div></section>

<section class="sec sec-paper2"><div class="wrap work-in">
  <div class="work-copy"><p class="eyebrow">Our work</p><h2>See what we&rsquo;ve printed</h2><p>Footy trip singlets, club polos, band tees, sublimated stubbies, corflute signs and more, straight off our press.</p><a class="btn btn-ink" href="gallery.html">Browse the gallery {ic("arrow")}</a></div>
  <div class="work-row">
    {img("footy-trip-singlet","A white and navy singlet printed with SHOC Footy Trip 2010")}
    {img("drink-more-water-sticker","A long blue sticker reading Drink more Water in orange and blue lettering")}
    {img("printed-caps","Three printed caps, including a red and white NOVA cap")}
  </div>
</div></section>

<section class="cta"><div class="wrap cta-in">
  <div><h2>Ready to get your order going?</h2><p>Send us your idea, quantity and artwork (if you have it) and we&rsquo;ll take it from there.</p></div>
  <div class="btns"><a class="btn btn-red btn-lg" href="contact.html">Get a quote {ic("arrow")}</a><a class="btn btn-onink btn-lg" href="mailto:{EM}">{ic("mail")}Email us</a></div>
</div></section>
'''
page('index.html','The Printing Edge | Screen Printers in Lonsdale, Adelaide SA',
 'Screen printing and promotional merchandise in Lonsdale, Adelaide: stubby holders, clothing, stickers, fridge magnets, corflute signs, bags and umbrellas. Orders small and large.',
 idx, ld=LD, cur='index.html')

# ---------------- products
def phead(eb, h1, lead):
    return f'<section class="phead"><div class="wrap"><p class="kicker">{REG}{eb}</p><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'

PD = [
 ('stubby','Stubby holders',[ 'We have a wide range of stubby holder products, manufactured on our premises, to suit cans, bottles, wine bottles, water bottles, glasses, milk cartons and more.','We can help design your personalised stubby holder: screen printed, or dye-sublimation printed stubbies, which are great for photos and images in full colour.'],
   ['stubby-holders-sublimated-personal','A row of sublimated stubby holders: Sunday Beach The Lodge, a Bianca 21st with a baby photo, and a boxing photo'],['bottle-coolers-printed','Three neoprene bottle coolers printed for d&#8217;Arenberg, The Printing Edge and Police Health'], ['Screen printed','Dye sublimation (full colour)','Cans, bottles, wine, glasses &amp; cartons']),
 ('clothing','Clothing',['With the latest technology and techniques we can print virtually any image onto just about every type of clothing available.','We work very closely with our suppliers to make sure we can source any type of clothing, whether it be corporate and trade uniforms or sports and hospitality wear.'],
   ['drumming-monkeys-tshirt-print','A pink T-shirt printed with an oval Drumming Monkeys design'],['embroidered-style-hotel-polo','A black polo with the Old Noarlunga Hotel and The Mighty Shoes printed on the front'],['Corporate &amp; trade uniforms','Sports &amp; club wear','Hospitality wear']),
 ('stickers','Stickers &amp; decals',['If it&rsquo;s stickers you need for a car, or a decal for a shop window, we can help. We print and supply a huge range of stickers to suit a wide variety of surfaces and textures.','As well as design and creation, we can give you a choice of several different stocks depending on where the sticker is going. We work very closely with our vinyl supplier to make sure we use the most suitable product for the job.'],
   ['stickers-board','A board covered in printed stickers for local businesses, clubs and brands'],['drink-more-water-sticker','A long blue Drink more Water bumper sticker'],['Car stickers','Shop-window decals','Several vinyl stocks']),
 ('magnets','Fridge magnets',['Fridge magnets have proved incredibly popular over the years, and they still are, because they&rsquo;re so practical.','We can help design a fridge magnet to promote your business, product or event, using bold colours or a shape that makes it stand out from the rest.'],
   ['fridge-magnets','Printed promotional fridge magnets for health services, home delivery and outdoor living businesses'],None,['Promote a business, product or event','Custom shapes','Bold full colour']),
 ('corflute','Corflute signs',['Corflute is the material most commonly used for low-cost signs, for long or short-term use, or wherever a lightweight board is needed.','We have a large-format printer that prints up to 1200&nbsp;mm &times; 800&nbsp;mm, and an eyelet machine for signs that need to be hung or tied to a structure. We&rsquo;re also happy to help with the design of your sign.'],
   ['corflute-go-for-2-and-5','A corflute sign printed with the Go for 2 &amp; 5 fruit and veg face'],['corflute-fun-chick','A corflute sign printed with the Fun Chick Golden Fried Chicken cartoon'],['Up to 1200 &times; 800&nbsp;mm','Eyelets for hanging','Design help']),
 ('bags','Cooler, sports &amp; tote bags',['We can supply a huge range of sports and cooler bags, and with the latest heat press technology we can put your business or club logo onto just about any product.'],
   ['cooler-bag-norda','A black cooler bag with the Norda Civil &amp; Mining logo'],['tote-bag-domain','A black tote bag printed with the Domain Finance Solutions logo and phone number'],['Cooler bags','Sports bags','Tote bags']),
 ('umbrellas','Umbrellas',['Umbrellas are the perfect walking advertisement for your business. We offer a huge range of umbrellas in many styles and colours, and can print on multiple panels so your logo can be seen from every direction.','We can also print on large market umbrellas, with print sizes up to 1000&nbsp;mm &times; 700&nbsp;mm, to really make you stand out at outdoor events.'],
   ['umbrella-monash-open','An open navy and white umbrella with the Monash University logo on a panel'],['umbrella-monash-top','A navy and white umbrella seen from above, printed on alternate panels'],['Multi-panel printing','Market umbrellas up to 1000 &times; 700&nbsp;mm','Many styles &amp; colours']),
 ('outdoor','Eskies, chairs &amp; aprons',['Eskies, chairs and aprons are another great way to promote your business or club at an outdoor event or barbecue, and they make an excellent personalised gift too.'],
   ['chairs-umbrella-bags-range','A printed camping chair, umbrella, cooler bags and drink bottle'],['printed-apron','A black apron printed with the gogo buffalo Glynde Corner logo'],['Outdoor events &amp; barbecues','Club promotion','Personalised gifts']),
]
jump = ''.join(f'<li><a href="#{k}">{t}</a></li>' for k,t,*_ in PD)
blocks=''
for n,(k,t,ps,a,b,tags) in enumerate(PD):
    imgs = f'<figure class="framed f-a">{img(a[0],a[1])}</figure>' + (f'<figure class="framed f-b">{img(b[0],b[1])}</figure>' if b else '')
    blocks += f'''<section class="prod{' prod-alt' if n%2 else ''}" id="{k}" aria-labelledby="{k}-h"><div class="wrap prod-in">
  <div class="prod-copy"><span class="pnum">{n+1:02d}</span><h2 id="{k}-h">{t}</h2>{''.join(f'<p>{p}</p>' for p in ps)}
  <ul class="tags">{''.join(f'<li>{x}</li>' for x in tags)}</ul>
  <a class="textlink" href="contact.html">Ask for a quote {ic("arrow")}</a></div>
  <div class="prod-imgs{' one' if not b else ''}">{imgs}</div>
</div></section>'''
prod = phead('Products &amp; printing','What we can print for you','Screen printing, dye sublimation, heat press and large-format printing, all done in our Lonsdale factory.') + f'<nav class="jump" aria-label="Products on this page"><div class="wrap"><ul>{jump}</ul></div></nav>' + blocks + f'''
<section class="cta"><div class="wrap cta-in"><div><h2>Something not listed?</h2><p>We print on a wide range of shapes and materials. Ask us, chances are we can do it.</p></div><div class="btns"><a class="btn btn-red btn-lg" href="contact.html">Get a quote {ic("arrow")}</a><a class="btn btn-onink btn-lg" href="{TEL}">{ic("phone")}{PH}</a></div></div></section>'''
page('products.html','Products: Stubby Holders, Clothing, Stickers &amp; Signs | The Printing Edge',
 'Printed stubby holders made on site, clothing, stickers, fridge magnets, corflute signs up to 1200 x 800 mm, cooler and tote bags, umbrellas, eskies and chairs. Lonsdale SA.',
 prod, cur='products.html')

# ---------------- gallery
G = [
 ('Stubby holders',[('stubby-holders-photo-printed','Stubby holders printed with full-colour photos and logos'),('stubby-holders-sublimated-personal','Personalised sublimated stubby holders for a 21st and a business'),('sublimated-stubbies-photos','A wall of sublimated stubby holders with photos'),('sublimated-stubbies-artwork','Sublimated stubby holders with cartoon artwork and photos'),('stubby-holder-wall-colours','A wall of single-colour printed stubby holders in many colours'),('stubby-holder-wall-business','A wall of stubby holders printed with business logos'),('milk-carton-and-glass-coolers','Coolers for a milk carton and a glass, printed for Farmers Union Iced Coffee and Darwin North RSL'),('bottle-coolers-printed','Printed neoprene bottle coolers')]),
 ('Clothing',[('club-slick-tshirt','A black Club Slick rock and roll T-shirt'),('drumming-monkeys-tshirt-print','A Drumming Monkeys T-shirt print'),('norwood-flames-top','A navy and white Norwood Flames sports top'),('footy-trip-singlet','A SHOC Footy Trip 2010 singlet'),('embroidered-style-hotel-polo','An Old Noarlunga Hotel polo'),('birds-eye-tshirt','A black Birds Eye T-shirt with a full-colour cartoon print'),('city-to-bay-tshirt','A white City to Bay 2007 T-shirt'),('go-for-2-and-5-tshirt','A white Go for 2 &amp; 5 T-shirt'),('printed-caps','Printed caps'),('printed-apron','A printed black apron')]),
 ('Stickers, magnets &amp; signs',[('stickers-assorted','Assorted printed stickers'),('stickers-board','A board of printed stickers'),('drink-more-water-sticker','A Drink more Water sticker'),('fridge-magnets','Printed fridge magnets'),('corflute-go-for-2-and-5','A Go for 2 &amp; 5 corflute sign'),('corflute-fun-chick','A Fun Chick corflute sign'),('corflute-aquaguard','An Aquaguard corflute sign')]),
 ('Bags, umbrellas &amp; more',[('cooler-bag-party-hire','A Budget Party Hire cooler bag'),('cooler-bag-norda','A Norda cooler bag'),('tote-bag-domain','A Domain Finance Solutions tote bag'),('tote-bag-natural-gas','A navy Natural Gas tote bag'),('bag-gold-print','A black bag printed in metallic gold for Goundrey'),('umbrella-monash-top','A Monash University umbrella from above'),('umbrella-monash-open','An open Monash University umbrella'),('chairs-umbrella-bags-range','A range of printed chairs, umbrella and bags')]),
]
gal = phead('Our work','Fresh off the press','A selection of jobs we&rsquo;ve printed for clubs, businesses, events and families.')
for i,(h,items) in enumerate(G):
    gal += f'<section class="gsec{" gsec-alt" if i%2 else ""}" aria-labelledby="g{i}"><div class="wrap"><h2 id="g{i}" class="g-h"><span class="chip c{i%4}" aria-hidden="true"></span>{h}</h2><ul class="gallery">' + ''.join(f'<li><figure>{img(n,a)}<figcaption>{a}</figcaption></figure></li>' for n,a in items) + '</ul></div></section>'
gal += f'<section class="cta"><div class="wrap cta-in"><div><h2>Like what you see?</h2><p>Tell us what you&rsquo;d like printed and how many, and we&rsquo;ll get back to you with a quote.</p></div><div class="btns"><a class="btn btn-red btn-lg" href="contact.html">Get a quote {ic("arrow")}</a></div></div></section>'
page('gallery.html','Our Work: Printed Merchandise Gallery | The Printing Edge Lonsdale',
 'Photos of real jobs from The Printing Edge: sublimated stubby holders, club and band T-shirts, stickers, corflute signs, cooler bags, tote bags and umbrellas.',
 gal, cur='gallery.html')

# ---------------- about
ab = phead('About us','A screen printing &amp; merchandising company in Lonsdale','Highest-quality printing at the most affordable prices around, with a personal approach to customer service.') + f'''
<section class="sec"><div class="wrap split">
  <div class="prose">
    <h2>Big or small, we&rsquo;ll look after you</h2>
    <p>The Printing Edge is a screen printing and merchandising company based in Lonsdale, South Australia. We aim to bring our customers the highest quality printing at the most affordable prices around.</p>
    <p>We take a personal approach to customer service, and we&rsquo;re always working to help customers big or small with the highest quality service and merchandise.</p>
    <p>We can handle orders small and large, so feel free to send us an email or give us a call to get your order going. We&rsquo;ll walk you through the entire process from start to finish.</p>
  </div>
  <figure class="framed">{img("bottle-coolers-printed","Bottle coolers printed for d&#8217;Arenberg, The Printing Edge and Police Health")}<figcaption>Bottle coolers, including one with our own logo</figcaption></figure>
</div></section>

<section class="sec sec-ink"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">Our team &amp; factory</p><h2>Skilled people, up-to-date machinery</h2></div>
  <ul class="facts">
    <li><span class="f-n">01</span><h3>The latest machinery</h3><p>Up-to-date machinery and technology for the best result in any type of screen printing.</p></li>
    <li><span class="f-n">02</span><h3>An experienced team</h3><p>Skilled in all aspects of the printing industry and support services. Many have been with us a considerable number of years.</p></li>
    <li><span class="f-n">03</span><h3>Made here</h3><p>Stubby holders manufactured on our premises, plus large-format printing up to 1200 &times; 800&nbsp;mm.</p></li>
    <li><span class="f-n">04</span><h3>Highest standard</h3><p>We&rsquo;re all dedicated to making sure the work that leaves our factory is of the highest possible standard.</p></li>
  </ul>
</div></section>

<section class="sec"><div class="wrap split split-rev">
  <figure class="framed">{img("norwood-flames-top","A navy and white Norwood Flames sports top printed with the club logo")}</figure>
  <div class="prose">
    <h2>Who we print for</h2>
    <p>Our customers are bands, apparel companies, businesses, artists, schools, non-profits, families and individuals. Anyone who needs screen printed apparel, we&rsquo;re here for you.</p>
    <a class="btn btn-red" href="contact.html">Start your order {ic("arrow")}</a>
  </div>
</div></section>
'''
page('about.html','About The Printing Edge | Screen Printing &amp; Merchandise, Lonsdale SA',
 'The Printing Edge is a screen printing and merchandising company in Lonsdale, South Australia: quality printing at affordable prices, for orders small and large.',
 ab, cur='about.html')

# ---------------- contact
ct = phead('Contact','Get a quote','Tell us what you&rsquo;d like printed, roughly how many, and when you need it. We&rsquo;ll walk you through the rest.') + f'''
<section class="sec"><div class="wrap contact-in">
  <form class="form" name="contact" method="POST" action="/thanks.html" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="contact">
    <p hidden><label>Don't fill this out: <input name="bot-field"></label></p>
    <div class="row2"><p><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></p>
    <p><label for="f-org">Business, club or school <span class="opt">(optional)</span></label><input id="f-org" name="organisation" autocomplete="organization"></p></div>
    <div class="row2"><p><label for="f-email">Email</label><input id="f-email" type="email" name="email" autocomplete="email" required></p>
    <p><label for="f-phone">Phone</label><input id="f-phone" type="tel" name="phone" autocomplete="tel"></p></div>
    <div class="row2"><p><label for="f-product">What would you like printed?</label><select id="f-product" name="product"><option>Stubby holders</option><option>Clothing</option><option>Stickers or decals</option><option>Fridge magnets</option><option>Corflute signs</option><option>Cooler, sports or tote bags</option><option>Umbrellas</option><option>Eskies, chairs or aprons</option><option>Something else</option></select></p>
    <p><label for="f-qty">Roughly how many?</label><input id="f-qty" name="quantity" inputmode="numeric"></p></div>
    <p><label for="f-msg">Tell us about the job</label><textarea id="f-msg" name="message" rows="6" required placeholder="Colours, sizes, artwork, when you need it&hellip;"></textarea></p>
    <p class="form-note">Got artwork? Mention it here and email it to <a href="mailto:{EM}">{EM}</a>.</p>
    <button class="btn btn-red btn-lg" type="submit">Send my enquiry {ic("arrow")}</button>
  </form>
  <aside class="card-info" aria-labelledby="ci-h">
    <h2 id="ci-h">Talk to us</h2>
    <ul class="ci-list">
      <li>{ic("phone","i ci-i")}<div><span class="ci-l">Phone</span><a href="{TEL}">{PH}</a></div></li>
      <li>{ic("mail","i ci-i")}<div><span class="ci-l">Email</span><a href="mailto:{EM}">{EM}</a></div></li>
      <li>{ic("pin","i ci-i")}<div><span class="ci-l">Factory</span>{ADDR}<br><a class="textlink" href="{MAPS}">Get directions {ic("arrow")}</a></div></li>
    </ul>
    <h3>Opening hours</h3>
    <table class="hours"><tbody><tr><th scope="row">Monday&ndash;Friday</th><td>8:00am &ndash; 5:00pm</td></tr><tr><th scope="row">Sunday &amp; public holidays</th><td>Closed</td></tr></tbody></table>
  </aside>
</div></section>
'''
page('contact.html','Contact &amp; Quotes | The Printing Edge, Lonsdale SA',
 'Get a quote from The Printing Edge, Unit 4, 7 Lindsay Road, Lonsdale SA. Call (08) 8326 1244 or email sales@theprintingedge.com.au. Open Monday to Friday 8am to 5pm.',
 ct, cur='contact.html')

page('thanks.html','Thanks for your enquiry | The Printing Edge',
 'Thanks for getting in touch with The Printing Edge. We will get back to you soon.',
 phead('Message sent','Thanks, we&rsquo;ve got your enquiry','We&rsquo;ll get back to you as soon as we can, Monday to Friday. If it&rsquo;s urgent, give us a call.') + f'<section class="sec"><div class="wrap btns"><a class="btn btn-red btn-lg" href="{TEL}">{ic("phone")}{PH}</a><a class="btn btn-line btn-lg" href="index.html">Back to home</a></div></section>')
page('404.html','Page not found | The Printing Edge',
 'Sorry, that page could not be found on The Printing Edge website.',
 phead('Error 404','That page didn&rsquo;t make it off the press','The page you&rsquo;re after has moved or doesn&rsquo;t exist.') + f'<section class="sec"><div class="wrap btns"><a class="btn btn-red btn-lg" href="index.html">Go to the home page</a><a class="btn btn-line btn-lg" href="products.html">See our products</a></div></section>')

open(OUT+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{DOM}{"" if p=="index.html" else p}</loc></url>\n' for p in ['index.html','products.html','gallery.html','about.html','contact.html']) + '</urlset>\n')
open(OUT+'robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {DOM}sitemap.xml\n')
open(OUT+'script.js','w').write("(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('site-nav');if(!b||!n)return;b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});})();\n")
print('ok')

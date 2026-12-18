# The Famous Australian Sign Co — new site

- built: 2026-12-08 by Juno
- pages: index, services, work, about, contact, thanks, 404
- style: green & gold from their kangaroo-and-emu logo (gold #f8cf01, logo green, deep forest green, warm paper); Zilla Slab (signwriter's slab, like the "AUSTRALIAN SIGN" lettering) + Public Sans; "straight off the proof sheet" — a CSS-drawn sign board on posts in the hero with spec-sheet callouts, dimension-tag section labels, PMS colour chips from their own Snowy Valleys Way drawings, and their photos mounted like proofs on a white mat

## Improvements over their current site (plain English, 3–5)
- Works properly on phones (the current site has no mobile layout, 13px grey text and a table layout wider than the screen), with a "Call" bar always at hand.
- Phone number, email, address, hours and a "Get directions" link on every page; the current contact page is a captcha form with the details hard to find.
- Their portfolio (McDonald's, Beaurepaires, KFC, Lecky's, Malibu Boats, Snowy Valleys Way, Tumbafest…) grouped and captioned in one "Our work" page instead of unlabelled slideshows, plus a clear services page.
- No more repeated keyword lists on every page; proper titles, descriptions, business details and sitemap for Google; HTTPS-ready on their own domain instead of a websyte.com.au sub-domain.

## Suggested offer
$299 + $29/month (currently $50 setup until 31 December) — they have no hosting of their own (their domains just forward to Facebook), and they'll want new job photos added.

## Self-review (1–5 after fixes)
- first impression 4, phone first screen 5, typography 5, photos 4 (only 300px originals exist; shown at native size, never stretched), rhythm 4, distinctive 4, better than current 5
- Lighthouse (phone, site/): performance 99–100, accessibility 100, best practices 100, SEO 100

## Ask them for
- Recent photos of their work at full size (every photo on the old site is only 300px wide, and some date from around 2006) — especially vehicle signage, illuminated and neon signs.
- Photos of the workshop and team.

## Robert, please check
- Canonical/sitemap use https://www.famoussigns.com.au/ (the domain of their published email). Today famoussigns.com.au and famousaustraliansignco.com.au both forward to their Facebook page; confirm which domain they want at launch.
- Hours: their own site says Mon–Fri 8:30–5:30, weekends by appointment (used); Yellow Pages says 8:30–5:00.
- Portfolio photos are old and small (filenames suggest 2006-era jobs); captions only use the names in their own filenames ("KFC West End", "Lavington Panthers sign"). The six vehicle photos on their Vehicles page are hosted on communityguide.com.au, which no longer resolves, so they're not used.
- "Over 20 years" is their own wording (ABN active since 2000).
- Their captcha contact form is replaced by a Netlify form (enquiries go by email once live); the fax number is kept on the contact page only.

polished: 2026-12-18 (Lighthouse phone: perf 99 / a11y 100 / bp 100 / seo 100) — 'Trading hours' heading on home/about panels was white on white (now visible), decorative icon tiles hidden on phones (services ~575px shorter), footer page links 2 columns + no cream strip under footer on phones, fixed 'banners,' anchor id
preview: https://famous-australian-sign-co-albury--wattle-previews.netlify.app

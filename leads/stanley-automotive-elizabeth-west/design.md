# Stanley Automotive — new site

- built: 2026-12-10 by Juno
- pages: index, services, dyno, about, gallery, contact, thanks, 404
- style: "timing slip & checker floor": drag-strip night black, their workshop/sign red (#d0202b) and brushed-steel greys, a touch of Agent Orange on dark; Big Shoulders Display (race-signage) headings + Archivo body (self-hosted); signature: their own red-edged checkered floor tiles as a strip under every hero, a drag-racing time slip of real facts (est. 1981, Trevor 1983, dyno 2016, 2500 HP+, 555 cui, 2× champions), and brushed-steel sign-panel labels shaped like their Stanley Racing Engines sign. 34 of their own photos, all shown framed at or below their ~620px native size; hero = overhead shot of the workshop floor and dragster.

## Improvements over their current site
- Works properly on phones (old site had no viewport and a separate 2007-era m. site); sticky Call bar and tap-to-call/email everywhere.
- Clear first screen: what they do, phone number and hours instead of image-button navigation and a black tiled background.
- The dyno facility, race-engine pedigree and Agent Orange championships now sit beside everyday servicing, so both locals and racers see why to call.
- A working enquiry form (their contact page only showed "Loading..."), opening hours, directions link, and Google basics (titles, descriptions, AutoRepair schema, sitemap).
- Fast: Lighthouse phone performance 95–99, copyright no longer stuck on 2020.

## Suggested offer
$299 + $29/month (currently $50 setup until 31 December): a two-brother workshop with an email at bigpond is unlikely to want to manage hosting themselves.

## Self-review (1–5 after fixes)
- first impression 5, phone first screen 5, typography 4, photos 4, rhythm 4, distinctive 5, better than current 5
- Lighthouse (phone, site/): performance 98–100, accessibility 100, best practices 100, SEO 100 (after polish)
- Fixed after first look: desktop nav and header phone were wrapping (shortened nav to "Dyno tuning", no-wrap), Trevor's portrait crop cut him out (4:5 crop, aligned right), time slip line wrapping, a duplicate call-to-action section on the dyno page.

## Robert, please check
- Photos carry the photographer's watermark (©parischarles.webs.com) as on their site; credited on the gallery page. If they'd like unwatermarked originals, they may have them.
- Hours: only Mon–Fri 7:30–5:00 are published; weekend hours aren't stated, so the site doesn't say "closed" on weekends.
- Address: their site says Elizabeth West; Yellow Pages lists Edinburgh North (same postcode 5113). The site uses their own wording.
- Their old pages (what.html, dyno-facility.html, contact.php) will need redirects at launch to services.html, dyno.html, contact.html.
- No privacy page: their old one was generic US boilerplate (COPPA). Can add a short one at launch if wanted.

## Polish (2026-12-10)
- Variable fonts were downloaded twice under two names: merged into one file per family and preloaded the heading face (home LCP 2.9 s → 2.4 s, page weight down ~70 KB).
- "Experience" and "Stanley Racing Engines" sign-panel labels on dark sections were rendering grey-on-steel (low contrast): now ink like every other label.
- Red quote band headline balanced so "FINISH." no longer sits alone on a line.

preview: https://stanley-automotive-elizabeth-west--wattle-previews.netlify.app
polished: 2026-12-10 (Lighthouse phone: perf 98-100 / a11y 100 / bp 100 / seo 100)

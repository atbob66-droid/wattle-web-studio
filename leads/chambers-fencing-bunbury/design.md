# Chambers Fencing — new site

- built: 2026-12-04 by Juno
- pages: index, fencing, colorbond-fencing, hardifence (Hardifence & timber), storm-damage (insurance claims + asbestos removal), faq, about, contact, thanks, 404 (plus `_redirects` so their old URLs, e.g. /colorbond-fencing-bunbury.html and /contact-us.html, 301 to the new pages once live on Netlify)
- style: deep green from their logo (#1f4d2b) with a fresh light-green accent, off-white and charcoal; Outfit headings / Nunito Sans body; clean, trustworthy tradie feel built around their real fence photos
- generator: `source/build.py` produced the original HTML; since the 2026-12-25 polish, `site/` itself is the source (WebP images, self-hosted fonts, alt text and phone CSS were changed there). Don't re-run build.py without carrying those changes over.

## Improvements over their current site (plain English, 3–5)
- Their own fence photos lead the home page, instead of stock slider images (like the glass staircase) that had nothing to do with fencing.
- Works properly on phones, with a tap-to-call "Call Robin" / "Free quote" bar, and a real clickable email link instead of "chambersfencing [at] bigpond.com".
- Content tidied into clear pages: every fence type with a photo, Colorbond and Hardifence pages, storm damage / insurance / asbestos removal together, and an easy tap-to-open FAQ. Typos fixed ("verity", "alluvium", "Lovers", "plynth", "compliment").
- A simple "how it works" (free quote → written confirmation → install in 2–3 weeks → 50/50 invoice with your neighbour) and their two real customer reviews.
- Google basics done: HTTPS-ready, unique titles/descriptions, business details and FAQ data for Google, sitemap, and redirects so old links keep working. The outdated "2007 – 2017" footer and old IE6 scripts are gone.

## Suggested offer
$299 + $29/month — a one-man-band tradie (Robin) whose site hasn't been touched since 2017; hosting plus small updates suits him far better than handling files.

## Self-review (1–5 after fixes)
- first impression 4, phone first screen 4, typography 4, photos 4, rhythm 4, distinctive 4, better than current 5
- Lighthouse (phone, site/): performance 94-100, accessibility 100, best practices 100, SEO 100

polished: 2026-12-25 (Lighthouse phone: perf 94-100 / a11y 100 / bp 100 / seo 100): images WebP + srcset, fonts self-hosted as one variable file per family (were 6 files, 4 duplicates), header logo no longer lazy-loaded; colorbond heading order fixed (a11y was 98) and photo alt text now describes the photo instead of repeating the card heading; phones: home service cards with icon beside heading, trust strip 2 x 2, fence-type photo cards 16:9, footer page links 2 columns, no white strip under the footer (home ~590px shorter)

## Robert, please check
- Their site says both "Since 2003" and "over 15 years experience" (written around 2017); the new site uses "since 2003" only.
- Photos: I used the fence photos from their site and skipped the obvious stock ones (glass staircase banner, razor-wire close-up). I can't be sure every remaining photo is their own job (e.g. the decorative driveway gates), so captions describe the fence style rather than claiming "our work".
- Address "223 Picton Highway, Bunbury WA" is from their contact page (directories differ, as Wren noted). No ABN shown because their site doesn't publish one.
- Reviews from Emily Manifis and Joan Last-Kelly are copied from their own Colorbond page (lightly tidied punctuation).
- Their old site had download links (temporary fencing brochure, Dividing Fences Act, WA Health asbestos guidance, pool rules, Colorbond colour chart) hosted on their domain; these aren't copied (the files would disappear when the site is replaced). The topics are mentioned in plain text; the links can be added back if he sends the files.
- The "History of Colorbond" page (general Colorbond trivia, not about the business) was left out; the useful Colorbond facts (warranty, bushfire testing, colours) are on the new Colorbond page.

preview: https://chambers-fencing-bunbury-preview.netlify.app

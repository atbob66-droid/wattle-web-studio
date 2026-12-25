# IGM Constructions — new site

- built: 2026-12-04 by Juno
- pages: index, about, services, residential, commercial, awards, contact, thanks, 404 (plus `_redirects` so their old WordPress URLs like /team/, /portfolio-residential/ and /portfolio_page/... 301 to the new pages once live on Netlify)
- style: charcoal + slate with their logo red, Barlow Condensed headings / Source Sans 3 body; solid, architectural builder feel; large use of their own professional project photography (14 projects, ~75 photos) with a click-to-enlarge gallery
- generator: `source/build.py` + `source/projects.py` produced the original HTML; since the 2026-12-25 polish, `site/` itself is the source (WebP images, self-hosted fonts, preloads, heading and phone CSS changes were made there). Don't re-run build.py without carrying those changes over.

## Improvements over their current site (plain English, 3–5)
- Works properly on phones (their 2016 site has no mobile viewport), with a menu button and a tap-to-call / enquire bar.
- Their best asset — the project photography — is now front and centre: every residential and commercial project has its own gallery on one page, instead of being buried behind tiny thumbnails and separate pages.
- Clear explanation of how they work (research, concept, design, build, interiors, moving in) using their own words, plus Rob and Laura's team bios and their awards on dedicated, tidy pages.
- An enquiry form (with spam protection) and easy-to-tap phone, mobile and email on every page; the outdated "© 2016" and stale "35 years" counts are gone.
- Google basics done: unique titles and descriptions, LocalBusiness data, sitemap, and redirects so existing Google links keep working.

## Suggested offer
$299 + $29/month — a busy two-person family builder with no web person; hosting plus small updates (adding new projects/photos) suits them best.

## Self-review (1–5 after fixes, 2026-12-25 polish)
- first impression 4, phone first screen 4, typography 4, photos 5, rhythm 4, distinctive 4, better than current 5
- Lighthouse (phone, site/): performance 94-100, accessibility 100, best practices 100, SEO 100

## Robert, please check
- Their "more than 35 years" (home) and Rob's "20 years in the business" (team) were written in 2016, so the site uses "since 1981" and "second-generation builder" instead of stale numbers.
- Two portfolio entries were titled "Grand Canals By" (looks truncated) and "Port Geograph" on their site; shown as "Grand Canals Residence" and "Port Geographe Residence". Binningup "Property" is called "Binningup Residence" to match their awards page.
- Award badges (Master Builders WA – Bankwest South West winner 2009–2015 and 2017) are the images from their own awards page; we don't know which year matches which award, so they're shown separately from the award names.
- No hours or street address on their site (only PO Box 283, Bunbury), so none shown; Yellow Pages lists Mon–Fri 9–6 and a Roelands address — add only if they confirm.
- Testimonials (Ben Talbot; Bunbury Cemetery Board) are copied word for word from their home page. Team cards use initials (no portraits on their site).

polished: 2026-12-25 (Lighthouse phone: perf 94-100 / a11y 100 / bp 100 / seo 100)
preview: https://igm-constructions-bunbury-preview.netlify.app

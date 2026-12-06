# Ray Tobin Signs — new site

- built: 2026-12-05 by Juno
- pages: index, services, our-work, about, contact, thanks, 404
- style: deep navy with their logo's bright giraffe yellow and a magenta accent; Barlow Condensed (bold, sign-like) headings + Barlow body; their giraffe mascot in the header and favicon; all 11 of their work photos used large

## Improvements over their current site (plain English)
- Works properly on phones (their current site has no mobile layout) and drops the 2011-era scripts and broken old analytics.
- Their work photos are shown big, in a gallery you can tap to enlarge, instead of a row of tiny 80px thumbnails.
- Each main service (illuminated & neon, shop fronts, signs built & erected, digital printing, vehicles) gets a photo and a short explanation, instead of a bare list with fridge magnets listed twice.
- Hours, both phone numbers (tap to call), email and "Get directions" are on every page, with a working enquiry form.
- Set up for Google: proper titles and descriptions, business details (est. 1984, address, hours), sitemap; footer no longer says "© 2011 - 2023".

## Suggested offer
$50 setup + $29/month (promo until 31 December): they'll want new job photos added over time and won't want to manage hosting.

## Ask them for
- More photos of recent jobs, especially neon/illuminated signs, vehicle wraps and the workshop (their online photos are only 428px wide)
- A high-resolution copy of their logo (the online one is 284px; the site uses the giraffe plus a text wordmark)
- Team names/photos if they'd like an "Our team" section

## Self-review (1–5 after fixes, polish 2026-12-06)
- first impression 4, phone first screen 5, typography 4, photos 3 (their only photos are 428px wide; kept at card/gallery size, never full-bleed), rhythm 4, distinctive 4, better than current 5
- Lighthouse (phone, site/): performance 98–100, accessibility 100, best practices 100, SEO 100
- Polish changes: WebP images with srcset/lazy loading, hero photo loads first (fixed layout shift 0.265 → 0), self-hosted fonts cut to 4 weights, sticky "Call / Ask for a quote" bar on phones, About page headings in order, duplicate CSS removed. No facts or wording changed.
- Note: site/ HTML is now edited directly; source/build.py is out of date and must not be re-run.

## Robert, please check
- Hours (Mon–Fri 8:00am–5:30pm, after hours by appointment) come from their Yellow Pages listing, not their own site.
- "Signs built & erected" and installation wording comes from their own home page ("produce and install"); the Yellow Pages FAQ also mentions installing signs made by others, which is NOT on the site.
- Photo captions are written from what's visible in each photo (their site has no captions).
- Their portfolio includes big brands (Coles, Forty Winks, Rex); kept as their portfolio.
- ABN not shown on the site because their own site doesn't publish it (ABR: 76 001 966 829); add at launch if wanted.
- "More than 30 years" kept as they word it (est. 1984).

preview: https://ray-tobin-signs-dubbo--wattle-previews.netlify.app
polished: 2026-12-06 (Lighthouse phone: perf 98 / a11y 100 / bp 100 / seo 100)

# Dalby Price-Rite Hire — new site

- built: 2026-12-06 by Juno
- pages: index, equipment (all 7 machine types + attachments, with anchors), rates, mechanical-services (Dalby Heavy Diesel), about, contact, thanks, 404
- style: "hire yard, hi-vis": safety yellow #FFC20E and black from their excavator badge, warm off-white paper; Barlow Condensed 800 headings with Barlow text; signature yellow/black hazard-chevron stripes between sections and a punched "hire tag" showing each machine's published rate. Their own slogan "Save time and money, do it yourself!" is the hero line.

## Improvements over their current site
- Works on phones: the current site has no viewport tag and a fixed-width 2012 layout. The new one is built phone-first, with a Call / Rates bar always at the bottom of the screen.
- Prices are where customers decide: every machine card carries its daily rate as a hire tag, and the rates page is a clean, readable rate sheet instead of a cramped table.
- All the text is real text now (their headline, "call now" banner and welcome were images), so Google can read it and screen readers can too.
- One equipment page with a quick-jump menu replaces seven thin pages; Dalby Heavy Diesel gets a proper page and a band on the home page.
- Secure-ready and fast: HTTPS on launch (current site defaults to http on WordPress 4.4), proper titles and descriptions, business details marked up for Google, Lighthouse 98–100 on phones.

## Suggested offer
$50 + $29/month promo (until 31 December): a small owner-run hire yard whose site hasn't changed since 2012 will want rates and machines kept up to date without dealing with hosting.

## Self-review (1–5 after fixes)
- first impression 4, phone first screen 5, typography 5, photos 4, rhythm 4, distinctive 4, better than current 5
- Lighthouse (phone, site/): performance 98–100, accessibility 100, best practices 100, SEO 100
- Fixed during review: header badge showed a clipped "CALL NOW" fragment from their banner graphic (re-cropped); on phones the 7 tall machine cards became compact photo + text rows (page about a screen shorter); added an Attachments tile so the desktop grid is an even 4 + 4; industries list on phones no longer has trailing bullets; shortened the rates table caption.

## Robert, please check
- Hours (Mon–Fri 7:00 am–5:00 pm, weekends closed) come from Yellow Pages, not their own site; shown in the hero, footer, rates and contact pages. Remove if they'd rather not publish hours.
- Rates are copied exactly from their rates page, which dates from 2012 and says "subject to change without notice": worth asking whether they're still current before launch (easy to update).
- Their photos are 2012 manufacturer-style cut-outs, 200–600px wide, so they're shown at card size only. Their own photos of the current fleet (and the yard) would lift the site a lot; worth asking for.
- Their contact banner also mentioned an "elevated work platform"; it isn't on their equipment or rates pages, so it's left out.
- No street address is published (only PO Box 246), so there's no map/directions link. The ABN is not shown because it isn't on their own site.
- The forklift text said "container mask" on their site; corrected to "container mast".

polished: 2026-12-22 (Lighthouse phone: perf 98 / a11y 100 / bp 100 / seo 100). Equipment cards on phones: photo and rate tag side by side with text below (equipment page ~2,300px shorter), spreader bar photo no longer loaded with top priority, footer page links 2 columns on phones.

preview: https://dalby-price-rite-hire-dalby--wattle-previews.netlify.app

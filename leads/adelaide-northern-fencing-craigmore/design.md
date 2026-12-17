# Adelaide Northern Fencing — new site

- built: 2026-12-06 by Juno
- pages: index, services, gallery, about, contact, thanks, 404
- style: "steel & Colorbond": their logo's signal orange (#f47920) and charcoal on warm paperbark cream (the colour of most of their Colorbond jobs); Big Shoulders Display headings (stamped-steel signage feel) + IBM Plex Sans text; signature details are their own orange diamond service plaques redrawn as an icon set, a corrugated Colorbond sheet edge between sections, and a "laser line" eyebrow (they install with a laser level). Type-led, because all their real job photos are 200×150 thumbnails: shown as a pinned "contact sheet" in the hero and small tiles in a 47-photo gallery grouped by fence type, never stretched.

## Improvements over their current site
- No more dozens of raw PHP "Warning: preg_match()" error lines printed across the contact, services and testimonial pages.
- Works properly on phones, with a big call button in the first screen and a sticky "Call Dennis" bar.
- Clear services with the real heights table for Colorbond and tubular, the tubular design chart, and gates, instead of SEO filler text and duplicate gallery pages.
- One current email and phone everywhere (the old bigpond address, landline and "Adelaide Quality Fencing" links are gone), correct ABN, hours shown, a working quote form, and © 2026 instead of 2016 with Google+ links.
- Fast (Lighthouse phone performance 96–99) and set up for Google (titles, descriptions, LocalBusiness data, sitemap).

## Suggested offer
$299 + $29/month (currently $50 setup until 31 December): a one-man trade with an old WordPress site that's throwing errors; he's unlikely to want to host or edit it himself.

## Ask them for
- A few recent job photos taken on a phone (their current photos are only 200×150 px, so they can only be shown small)
- Their logo file in high resolution (the site uses a redrawn diamond mark in their orange)
- Suburbs they cover, if they'd like a service-area list

## Self-review (1–5 after fixes)
- first impression 4, phone first screen 5, typography 5, photos 3 (source photos are 200×150; shown at native size, nothing bigger exists), rhythm 4, distinctive 4, better than current 5
- Lighthouse (phone, site/): performance 96–99, accessibility 100, best practices 100, SEO 100

- polished: 2026-12-17 (Lighthouse phone: perf 96-99 / a11y 100 / bp 100 / seo 100): home service cards compact on phones with the diamond plaque beside the heading; services 'And the rest' items the same; tighter testimonials and work steps on phones; footer page links in 2 columns and no cream strip under the footer on phones (~1,000px shorter home page)

## Robert, please check
- Photos score 3/5 only because every real job photo on their site is a 200×150 thumbnail (the large slider images there are stock and were not used). Better photos from Dennis would lift the site a lot; worth mentioning in the pitch.
- Hours (Mon–Thu 7–5, Fri 9–5) come from Yellow Pages; they're not on their own site.
- ABN shown as 54 775 227 600 (ABR-verified); their own contact page prints it with a typo ("5477 5227 600").
- Old pages list a landline (08) 8284 1939 and adelaidequalityfencing@bigpond.com; both left out as stale. Only the mobile and anfencing@yahoo.com are used.
- Testimonials (Debra, Bill, Penny) are quoted from their own site (posted Aug 2015), first names only as published.
- Canonical domain: https://adelaidenorthernfencing.com.au/
- To rebuild: restore site/images/*.jpg from git, run `python3 source/build.py`, then optimise_images.py and selfhost_fonts.py again.

preview: https://adelaide-northern-fencing-craigmore--wattle-previews.netlify.app

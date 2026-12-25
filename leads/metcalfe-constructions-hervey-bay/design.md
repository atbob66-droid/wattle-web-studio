# Metcalfe Constructions — new site

- built: 2026-12-04 by Juno
- pages: index, about, services (What we build), projects, 42 project pages (project-*.html), testimonials, careers, contact, thanks, 404 (plus `_redirects` so their old URLs, e.g. /who_we_are.html, /contact_us.html and every /projects/<sector>/<name>/project_page.html, 301 to the new pages once live on Netlify)
- style: their logo maroon (#660033) with charcoal, warm sand and a teal accent; Archivo headings / Figtree body; solid, established family-builder feel. Their photos are small (about 470px wide), so the design uses photo mosaics, cards and galleries instead of stretching any image into a big blurry hero
- source: `site/` itself (since the 2026-12-25 polish). `source/build.py` is retired: re-running it would undo the image optimisation, self-hosted fonts and hand edits

## Improvements over their current site (plain English, 3–5)
- Works properly on phones (their site has no mobile viewport and a fixed early-2010s layout), with a menu button and a tap-to-call / enquire bar.
- Their 42 completed projects are now easy to browse: one projects page grouped by sector (homes, commercial, medical, educational, community), and a clean page per project with the details panel and a tap-to-enlarge photo gallery, instead of tiny thumbnails and a "Quick Find" drop-down.
- The family story, the four Metcalfes, their values, community support and testimonials are laid out in tidy, readable sections instead of walls of text; the "© 2011" footer and stale 2013 turnover/staff figures are gone, and typos ("loyaty", "tradesmenship", "Principle", "Christain") are fixed.
- A simple enquiry form (with spam protection) plus phone, mobile, email, address and office hours on every page; a clear careers page.
- Google basics done: unique titles and descriptions for all 51 pages, GeneralContractor business data, sitemap, and redirects so existing Google links keep working.

## Suggested offer
$299 + $29/month — a busy multi-sector builder that clearly hasn't had time to update its site since 2015; hosting plus small updates (adding new projects and photos) suits them best.

## Self-review (1–5 after fixes, 2026-12-25 polish)
- first impression 4, phone first screen 4, typography 4, photos 4, rhythm 4, distinctive 4, better than current 5
- Lighthouse (phone, site/, 11 pages incl. 3 project pages): performance 99–100, accessibility 100, best practices 100, SEO 100
- Polish: phones: home sector cards icon beside heading, project cards photo beside text on home and projects (home ~2,000px shorter, projects ~9,200px shorter, about half its old length), services sector cards compact, team headshots beside name and role, project details in 2 columns, gallery's last photo no longer left alone at half width, footer page links 2 columns, white strip under footer removed; "Get directions" link on the contact page; space above "See projects in each sector"; images WebP + srcset (6.5 MB to 5.4 MB), fonts self-hosted as one variable file per family (Google Fonts link removed)

## Robert, please check
- Their site mixes "QBSA Act Licence No. 1072636" (contact page) and "QBCC Act Licence No. 1072636" (footer). The new site uses QBCC (the current body).
- Stale numbers were softened: Peter's "over 35 years" became "decades of experience"; Wade's "18 years" and "30 year history" counts were dropped (the "since 1978" date and the "projects valued up to $5 million" line are kept as published).
- Kate Gallagher (Administration Manager) is listed on their old Key People page but left off the new team section, because we can't tell whether she's still there; easy to add back.
- Contract values are shown on every old project page but are left out of the new ones (they're 2006–2015 prices). Private home projects show the suburb only — no owner names or street numbers. Two project pages on their site (St James Science Building, St Matthews Cornubia) have broken photos, so those show a sector icon instead; two empty project pages (commonwealth, kalangh) were skipped.
- The standard inclusions list on their site has 2011-era brands and dollar allowances, so the new site lists only the "preliminaries" and says "ask us for the current list".
- Community sponsorships were dated 2015 on their site; shown without years. The Tender Login isn't copied; the contact page says tenderers should call or email.
- Office hours are 5am–5pm Mon–Fri exactly as published (early, but builders' hours).

preview: https://metcalfe-constructions-hervey-bay-preview.netlify.app
polished: 2026-12-25 (Lighthouse phone: perf 99-100 / a11y 100 / bp 100 / seo 100)

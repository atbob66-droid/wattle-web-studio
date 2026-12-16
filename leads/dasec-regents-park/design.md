# Dasec Pty Ltd — new site

- built: 2026-12-16 by Juno
- pages: index, machines, industries, service, about, contact, terms, thanks, 404
- style: "technical datasheet / machine nameplate": logo Dasec blue + the red of the logo's "D" on graphite ink and steel greys; Barlow Condensed (model numbers, headings) + IBM Plex Sans; red lockstitch seam dividers with needle holes, riveted nameplate panels, brochure-rack catalogue

## Improvements over their current site (plain English)
- A proper phone layout: a real menu, a sticky Call / Book a service bar, and the phone number in the first screen (their phone menu is a grey "Home" dropdown).
- All 55 machines in one catalogue, grouped into 7 families (M-Type, H-Type, CNC/automatic, lockstitch, SMRE cutting, SMRE welding, ZEMAT), each with its brochure cover and a Download link; on their site they're scattered across 17 "Search Result" pages.
- Each of the 17 industries now lists the machines Dasec recommends, linking straight to them.
- A service booking route that's easy to find: what to have ready (model, serial, fault) and one short form with a "What do you need?" choice; their form makes you pick a country from a long list.
- Their Service & Support page currently shows Latin placeholder text (lorem ipsum); the © 2015 footer, old IE upgrade links and broken "No Search Result Found" medical page are all gone. Fast (Lighthouse phone 92–99) and set up for Google.

## Suggested offer
$50 setup (promotion until 31 December) + $29/month: a big machine catalogue and service details that will need regular small updates, so hosting with updates suits them better than a one-off hand-over.

## Self-review (1–5 after fixes)
- first impression 4, phone first screen 5, typography 4, photos 4, rhythm 5, distinctive 4, better than current 5
- Lighthouse (phone, site/): performance 92–99, accessibility 100, best practices 100, SEO 100 (index 92, machines 95, service 97, terms 98, industries 96, about 99, contact 99)

## Robert, please check
- **Brochure and spare-parts PDFs are linked at their current addresses on dasec.com.au** (~60 PDFs, about 160 MB in total: too big for the preview). Before launch on their domain, copy them into the new site (e.g. /docs/) and update the links, or they'll break when the domain moves.
- Two brochure links on their site are wrong, so the preview says "Ask for a brochure" instead: 867-M Premium (their PDF link is a 404) and 867-M AE (links to the 867-70 brochure). Habraken HM866, ZEMAT Tarpa Pro and Boxmat Pro reuse other machines' cover images on their site, so they show a plain blue panel; their own PDFs are still linked.
- Opening hours Mon–Fri 8am–5pm come from their Yellow Pages listing (not their own site): confirm with them.
- Their contact page also publishes a Victorian office email (estowermann@…) and parts+service@dasec.com.au; per lead.md only info@dasec.com.au is used. The Victorian office mobile 0412 443 683 is shown.
- "Sam Caudo, Managing Director" comes from the caption on the photo on their About page; the photo is small (250 px) so it's shown small. Worth asking if he's still MD and for a better photo.
- All product photos and brochure covers are Dürkopp Adler / SMRE / ZEMAT marketing images that they already use as distributor. Their industry photos (Depositphotos stock) were left out.
- "Since 1964", "over 50 years", "sole distributor in the Oceania region", "only accredited Dürkopp Adler specialist in the region", "over 40 years" with Dürkopp Adler, the M-Type "No.1 selling triple feed machine in the world" and "free trial (conditions apply)" are all quoted from their own pages.
- "Brands we supply" is from the logo carousel on their home page (Dürkopp Adler, M-Type, H-Type, SMRE, ZEMAT, KSL, Habraken, Strobel, Groz-Beckert, Minerva, Beisler, SunStar).
- Terms & conditions page is their own text, tidied into headings only.

## Ask them for
- Photos of their Regents Park showroom/workshop, team and installs at customers (none on their current site).
- A higher-resolution logo (theirs is 256 px wide).
- Copies of the brochure and parts-list PDFs (or permission to move them) for launch.

preview: https://dasec-regents-park--wattle-previews.netlify.app
polished: 2026-12-16 (Lighthouse phone: perf 92 / a11y 100 / bp 100 / seo 100; perf range 92–99 across pages. Machines page SEO showed 92 in quality.py twice for "robots.txt not valid" with no error lines; a standalone Lighthouse run of the same page scores robots.txt valid, so it's a test-harness flake. Changes: home featured machines are a swipe row on phones with a "Swipe for more" hint, home industry list is 2 columns on phones, compact machine catalogue cards on phones, "See all 50+ machines" button centred on desktop, Victorian office sentence tidied with a tap-to-call link; home phone page ~1,400px shorter)

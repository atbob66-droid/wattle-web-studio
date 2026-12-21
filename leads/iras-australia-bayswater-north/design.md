# Iras Australia — new site

- built: 2026-12-19 by Juno
- pages: index, products, metallic-foil, cello, gift-wrapping, brown-kraft, tissue-paper, shredded-filling, party-lines, ordering, contact, thanks, 404
- polished: 2026-12-21 (Lighthouse phone: perf 92 / a11y 100 / bp 100 / seo 100; other pages 96-99): home range tiles all 2 to a row on phones, Christmas/Easter cards with photo beside the text, shorter cello photo (home ~1,100px shorter on phones); product photos 4:3 and tighter spec lists on phones (metallic foil ~680px shorter); phone image sizes corrected (home 808 to 659 KB)
- style: "the wrapping counter": IRAS logo blue + ribbon red on kraft and paper neutrals, Bricolage Grotesque / Figtree, product codes on kraft swing tags, a red ribbon across the hero photo with a "Since 1982" tag, kraft-paper bands, red/white/blue ribbon edge on the footer

## Improvements over their current site
- Works properly on phones (their 2009 site is a fixed 1004px table with no viewport), with a sticky "Call / Order" bar
- Every one of their ~90 product lines is now readable: real product photo, code number on a tag, format and sizes, grouped into Everyday / Christmas / Easter, instead of tiny thumbnails in scroll boxes and "click on the image"
- Fixes their broken pieces: the 404 nav images, the empty "online order" page (now a clear How to order page with their PDF order form) and the 2009 copyright
- Clear ordering path everywhere: phone, email, fax, PDF order form, plus "we sheet, roll or split to size" explained with their real cut-to-size cello sizes
- Google basics: titles, descriptions, WholesaleStore JSON-LD with hours/ABN, sitemap, HTTPS-ready, `_redirects` from their old .html/.php URLs and the old order-form PDF address

## Suggested offer
$299 + $29/month (currently $50 setup under the promotion until 31 December): a 7-range product catalogue with seasonal lines will need regular code/size updates, which the monthly plan covers.

## Self-review (1–5 after fixes)
- first impression 4, phone first screen 4, typography 4, photos 4, rhythm 4, distinctive 4, better than current 5
- Lighthouse (phone, site/): performance 92–99 (home 92), accessibility 100, best practices 100, SEO 100

## Robert, please check
- Product data is copied from their 2009-era site (codes, sizes, pack quantities, seasonal lines); some lines may be discontinued. Worth saying in the pitch that they can tell us what's current.
- Fixed one obvious typo: EM25 Easter metallic foil folded sheets were listed as "70 cm x 50 metres". Shown as 70cm × 50cm, like every other folded sheet.
- Lines that were commented out in their HTML (hidden on their live site, e.g. XMPS 5/C Christmas cello) are left out.
- Hours are from their own site (Mon–Thu 8.30–4.30, Fri 8.00–4.00). Yellow Pages shows slightly different hours. Weekends aren't listed, so the site doesn't say anything about them.
- The site doesn't say "wholesale only" or "trade only" because their site never says that (their order form asks for business name and ABN). Prices and freight aren't shown because they don't publish them.
- The logo is redrawn as an SVG from the small IRAS oval in their background image. The favicon and JSON-LD logo use a crop of the original.
- "Online order" on their site goes to an empty page (online_order.php returns nothing). The new site uses their PDF order form plus email/phone/fax instead.

preview: https://iras-australia-bayswater-north--wattle-previews.netlify.app

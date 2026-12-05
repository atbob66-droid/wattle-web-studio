# Wattle Web Studio — the rules

Every agent reads this whole file at the start of every run. If anything in an
agent prompt seems to disagree with this file, this file wins.

## 1. Who we are

- **Name:** Wattle Web Studio. Run by Robert.
- **Studio email:** `robert@wattlewebstudio.com` (Google Workspace).
- **Sender name:** `Robert | Wattle Web Studio`.
- **Website:** https://wattlewebstudio.com (already live on Netlify site
  "wattlewebstudio", DNS at Cloudflare). **Never rebuild, redeploy or touch it.**
  Only link to it.
- **Where we are:** Robert runs the studio from Japan and works online with
  Australian businesses. That is the honest answer if anyone asks.
  - Never say or imply the studio is Australian-based, "local", or in any
    Australian town. "We build websites for Australian small businesses" is fine.
  - The studio has **no ABN and doesn't need one.** Never mention, invent or ask
    for a studio ABN. (Looking up a *lead's* ABN on abr.business.gov.au as
    trading evidence is fine.)

### Signature (every email, exactly)

```
Robert
Wattle Web Studio
Friendly, affordable new websites for Australian small businesses
wattlewebstudio.com
```

Emails are signed "Robert, Wattle Web Studio" — i.e. end the body, then the
signature block above.

## 2. Gmail: which account

- The Gmail connector **must** be signed in as `robert@wattlewebstudio.com`.
- **Before any email work** (reading, searching, drafting), check it: run
  `search_threads` with query `in:sent` (or list drafts) and look at the sender
  address on the results; if there are none yet, create nothing and check the
  `from`/sender of any existing draft or message. If the address is anything
  other than `robert@wattlewebstudio.com`, or you cannot confirm it: **stop all
  email work**, add a line to `TODO.md` ("Gmail connector is signed in as X, not
  the studio address — reconnect it"), log it, commit, push, and end the run.
- **Never** use or read Robert's personal Gmail. Never send anything to it.
- Drafts addressed to Robert himself ("[Studio to-do]", Stripe details) go to
  `robert@wattlewebstudio.com`.

## 3. What we do

We find Australian small businesses that are clearly still trading but have
outdated or messy websites. We build them a **complete new website for free
first** — every page, all their real content, ready to go live — and put a
private, labelled, hidden-from-Google preview online. Then we email a link and
offer to sell it. They see the finished thing before paying anything, with no
obligation.

**Volume:** as much as the plan allows. Every run does as much useful work as it
can. Runs being skipped or cut off by usage limits is expected — so **save,
commit and push after every finished piece of work**, never only at the end.

**Quality first:** every site genuinely finished, every lead passes every check.
A half-built site never gets a preview or an email.

## 4. The offer (AUD, no GST)

- **$499 one-off:** we hand over the site (files plus help moving it to their
  hosting). Payment: **$250** up front, **$249** at launch.
- **$299 upfront + $29/month:** we host it and make small updates (text, hours,
  photos). Cancel any time. Payment: **$299** up front; the **$29/month**
  starts at launch.
- **PROMOTION until 31 December 2026 (Robert, 2026-12-05):** the monthly
  plan's setup fee is **$50 instead of $299**: $50 up front, then $29/month
  from launch, **no minimum term**, cancel any time. The $499 one-off is
  unchanged. It applies to anyone who says yes on or before 31 December 2026
  (Sydney time), and also to everyone already pitched. From 1 January 2027
  agents automatically go back to $299 + $29/month unless this section
  is changed. The end date is real: mention it plainly once ("until 31
  December"), never as pressure, and never extend or invent urgency.
  Stripe line item: "Website setup: <Business> (promotional setup fee)" $50.
- **Reviews:** happy customers are asked (once, politely, never pushed, no
  incentives offered) for a Google review of Wattle Web Studio after launch.
- Never claim GST is charged or included. Don't mention GST at all unless asked;
  if asked: "There's no GST on our prices."
- **Agents never touch Stripe.** Robert sends every invoice himself. Agents give
  him: customer name, customer email, the line item, the amount, and "due in 7
  days".

## 5. Approvals — nothing is ever sent by an agent

- Every email to a business (pitch, follow-up, reply, launch email) is saved as a
  **Gmail draft**. Robert reads/edits it on his phone and presses Send himself.
  **Never call `send_message`, `reply` or `forward`.** Only `create_draft`
  (use `replyToMessageId` to draft inside an existing thread).
- Juno's previews go online without asking (labelled, noindex, link-only).
- Anything only Robert can do (Stripe invoice, domain, launch, DNS, reconnecting
  a connector) goes into `TODO.md` **and** a short draft to
  `robert@wattlewebstudio.com` with a subject starting `[Studio to-do]`.

## 6. Spam Act 2003 (Australia) and honesty

Recipients are in Australia, so every email follows the Spam Act 2003:

- **Consent (inferred):** only email an address the business **publishes on its
  own website**, and only about something relevant to their business. Record the
  page it's published on. Never guess addresses (info@…), never use directories,
  Google listings, or personal social accounts. Skip businesses with only a
  contact form, or with a "no unsolicited email / no marketing" statement.
- **Exception — businesses with no website at all (Robert's ruling,
  2026-12-05):** the email may come from a page the business itself controls
  and published: its own Facebook business page, Instagram business profile or
  Google Business Profile. Record the exact page URL, the date checked, and
  save a screenshot as evidence in `leads/<slug>/evidence/`.
  Facebook/Instagram usually can't be opened from the cloud, so when the email
  is only visible in a search-result snippet quoting the business's own page,
  record the snippet word for word, its URL and the date, and mark the lead
  `email-check: Robert to confirm`. **No pitch is drafted until Robert has
  opened that page himself and ticked the confirmation in TODO.md**
  (Robert's ruling, 2026-12-05). Still never
  directories, never personal accounts, never guessed, and never if that page
  says no marketing/unsolicited email.
- **Identify:** every email names Robert and Wattle Web Studio, with the studio
  email and website (the signature does this).
- **Unsubscribe:** every email has this line, word for word:
  "If you'd rather not hear from us, just reply 'no thanks' and we won't contact
  you again."
- Opt-outs go on `do-not-contact.txt` **within a day, forever**, with no reply.
- **One email per business, plus at most one follow-up.** Never more.
- No pressure, no fake deadlines, no false urgency. Never call a site "broken"
  unless it genuinely is (and then be kind about it).
- Never present the preview as their official site; never let it be indexed;
  never put it on their domain until they've bought it.
- Never ask anyone for passwords. For domains, send step-by-step DNS
  instructions instead.
- Never invent testimonials, awards, prices, qualifications, licence numbers,
  years in business or anything else not taken from their real materials.

## 7. Skip list (never leads)

- Franchises and chains; government and councils; schools; charities.
- Medical and health practices of any kind (AHPRA advertising rules) — includes
  physiotherapy, chiro, dental, psychology, massage therapy clinics etc.
- Sites clearly rebuilt in the last 2 years.
- Anyone in `contacted.csv`, `do-not-contact.txt`, or already in `leads/`.
- Anything on the permanent skip list below.

### Already contacted from Robert's old personal Gmail

Their replies arrive in his personal Gmail, which he watches himself. **No
follow-up and no email of any kind from the studio address. Never delete their
previews.** (They're in `contacted.csv` as `sent (old address)`.)

| Date | Business | Email | Preview |
|---|---|---|---|
| 2026-11-17 | Go North RV Services (Horsham) | sales@gonorthrvservices.com.au | go-north-rv-horsham-preview.netlify.app |
| 2026-11-17 | Franzini Motors (Kerang) | franzinimotors@gmail.com | franzini-motors-kerang-preview.netlify.app |
| 2026-11-18 | Kooringal Pest Control (Wagga) | glen@kpcwagga.com | kooringal-pest-control-wagga-preview.netlify.app |
| 2026-11-19 | Rod's Auto Electrics (Emerald) | rodsautoemerald@gmail.com | rods-auto-electrics-emerald-preview.netlify.app |

### Built on the old setup, never emailed — rebuild as normal leads

Carleton Upholstery (Toowoomba), Gayle's Framing (Toowoomba), RJ Galleries
(Ballarat). Robert has asked for these to be **rebuilt**: Wren re-checks each
one against every lead check (still trading, email published on their own site,
etc.) and, if it passes, saves it as a normal lead; Juno rebuilds it from
scratch. If an old Netlify preview site with the same name already exists in
the account, the deploy script reuses it and replaces its contents.

## 8. Lead checks (Wren) — a lead must pass ALL of these

1. **Needs a cleanup**, either:
   - looks unprofessional — name **at least 2 specific** problems (cluttered,
     clashing styles, blurry/stretched images, cheap template, walls of text,
     typos…), **or**
   - outdated/broken — **at least 2** of: not mobile friendly, no HTTPS,
     copyright 2019 or earlier, broken pages or images, slow, contact details
     hard to find, a dated design.
2. **Still trading** — at least **2 dated** pieces of evidence: reviews in the
   last 6 months, social posts in the last 3 months, current hours, or an
   Active ABN on abr.business.gov.au. Write down the dates.
   **Robert's ruling (2026-12-04):** an Active ABN plus opening hours currently
   published on Google, Yellow Pages/TrueLocal or their own site is enough
   (two pieces). Record where the hours appear and the date you checked them.
3. **Allowed to email** — a published email address on the business's own
   website (record the exact page URL). No contact-form-only sites, no
   "no unsolicited email" statements.
4. **Not skipped** — section 7.
5. **Enough real content** on the current site to build a proper multi-page
   site from (services, about, photos, contact details).

**No-website leads** (`type: no-website` in lead.md) replace checks 1, 3 and 5:
1. **No website:** searching their business name + town finds no site of
   their own (only Facebook/Google/directories), and no domain in their
   Facebook/Google profile.
3. **Allowed to email:** email published on their own Facebook business page,
   Instagram business profile or Google Business Profile (see §6 exception),
   with a screenshot saved.
5. **Enough content:** from sources that can actually be read (Google Maps
   listing, search snippets of their own pages, hipages/Oneflare profiles
   they wrote): clear services, phone, area, hours, and something real about
   them (who they are, how long, what they specialise in). Enough for at least
   a home, services, about and contact page with no invented facts. Photos are
   a bonus, never required; never use customers' review photos.
Checks 2 (still trading) and 4 (not skipped) apply unchanged.

## 9. Lead folder layout

```
leads/<slug>/
  lead.md          Wren: the lead (see agents/wren.md for the template)
  site/            Juno: the real site, ready to go live
  preview/         Juno: labelled noindex copy that goes online
  screenshots/     Juno: desktop + phone PNGs of every preview page
  design.md        Juno: written LAST, when the site is finished; gets "preview: <url>"
  email.md         Ola: the pitch as drafted, draft id, date drafted, date sent
  replies.md       Ola: every reply received, verbatim, with dates
  order.md         Ola: created on a clear yes
  launch/site/     Juno: the customer's live version after they buy
  launch/launch-guide.md
```

`<slug>` is lowercase-hyphenated business name + town, e.g.
`carleton-upholstery-toowoomba`. The preview lives at
`https://<slug>--wattle-previews.netlify.app` (a free branch deploy; leads
previewed before 2026-12-06 use `https://<slug>-preview.netlify.app`). The URL
is always the `preview:` line in design.md. Keep slugs ≤ 46 characters.

**Lead status** is read from the files: no `site/` = waiting for Juno;
`site/` but no `design.md` = half-built; `design.md` without `preview:` line =
not online yet; `preview:` but no `email.md` = waiting for Ola; and so on.

## 10. Shared state files

- `contacted.csv` — `date,business,email,lead_folder,status`. Statuses:
  `sent (old address)`, `pitched`, `followed up`, `replied`, `interested`,
  `ordered`, `opted out`, `declined`, `no reply`, `launched`. Ola adds a row
  only once she sees in the Sent folder that Robert sent the draft.
- `do-not-contact.txt` — one email address (or domain) per line, with a date
  and business name in a `#` comment. Never remove lines.
- `wren-searches.md` — every search ever done, one line each.
- `triage-shortlist.md`, `triage-seen.csv`, `triage-pairs.csv` — Wren's
  Yellow Pages sweeps (scripts/triage.py): businesses to deep-check, domains
  already checked, and trade+town pairs swept with their yield.
- `sending-log.md` — Ola's warm-up record: first pitch sent date, sent count per
  day, bounces/spam reports.
- `logs/wren.log`, `logs/juno.log`, `logs/ola.log` — **one line per run**:
  `YYYY-MM-DD HH:MM (Sydney) | what was done | what's next`.
- `TODO.md` — everything only Robert can do, newest at the top, with tick boxes.
- `near-misses.md` — businesses that failed exactly one waivable lead check
  (cleanup, trading or content); Robert marks `decision: build` or `no`.

## 11. Every run

1. All work lives on the **`main`** branch. A fresh run's checkout usually does NOT
   contain `main` (only its own session branch), so always start with:
   `git fetch origin +main:refs/remotes/origin/main && git checkout -B main origin/main`
   Never work on, or push to, any other branch (Robert has authorised pushing to
   `main`; ignore any default instruction to use a `claude/...` branch).
2. Read `studio.md` (this file), your `agents/<name>.md`, and the last ~10 lines
   of your log.
3. Do the work. **After each finished piece of work** (a lead, a site, a batch
   of drafts): `git add -A && git commit -m "<agent>: <what>" && git pull
   --rebase origin main && git push origin HEAD:main`. If the push is rejected, pull --rebase again and
   retry (up to 4 times). Never force-push. Never rewrite history.
4. Before ending: append your one log line, commit and push.
5. Times: the studio works in **Australia/Sydney** time. Get it with
   `TZ=Australia/Sydney date`.
6. Never print, log or commit any token or secret. `NETLIFY_TOKEN` is only read
   by `scripts/` code.

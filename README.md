# Wattle Web Studio — automated pipeline

Three cloud agents run on schedules (Australia/Sydney time), so your computer
can be off. You manage everything from your phone: Gmail drafts to approve,
`TODO.md` for things only you can do.

| Agent | Job | When (Sydney) | Model |
|---|---|---|---|
| **Wren** — scout | Finds and checks leads → `leads/<slug>/lead.md` | every hour, 6:25am–10:25pm | Sonnet |
| **Juno** — designer | Builds a complete site + private preview on Netlify | every hour 8am–11pm | Opus |
| **Ola** — outreach | Gmail **drafts** of pitches, replies, follow-ups; records; opt-outs | every 2 h 8am–8pm | Sonnet |

- `studio.md` — every rule (the agents read it each run).
- `agents/wren.md`, `agents/juno.md`, `agents/ola.md` — each agent's instructions.
- `scripts/` — `deploy_preview.py` (Netlify preview, with safety checks),
  `delete_preview.py`, `make_preview.py`, `check_site.py`, `screenshot.mjs`,
  `screenshot-url.mjs`, `dns_check.py`, `status.py`, `make_zip.py`.
- State: `leads/`, `contacted.csv`, `do-not-contact.txt`, `wren-searches.md`,
  `sending-log.md`, `logs/*.log`, `TODO.md`.

## Your daily loop (phone)

1. Open Gmail (robert@wattlewebstudio.com) → **Drafts**. Read/edit each pitch
   and press Send — up to the "safe sending number" at the top of `TODO.md`.
2. Read `[Studio to-do]` drafts (they're addressed to you; just delete them
   after reading — no need to send them).
3. Tick boxes in `TODO.md` on GitHub when you've done something (e.g. "Deposit
   paid — <slug>"); Juno starts the launch build when she sees it.

## Cloud environment (you set this up — never paste keys in chat)

In the Claude app: the session's cloud environment menu → the
**wattle-web-studio** environment → Edit.

1. **Network access: Full** (any host). Wren and Juno must open arbitrary
   small-business websites and download their photos, so a fixed allowlist
   won't work. This covers `api.netlify.com`, `*.netlify.app`, `dns.google`
   (SPF/DKIM/DMARC check) and `abr.business.gov.au`.
2. **Environment variable:** `NETLIFY_TOKEN=<your Netlify personal access
   token>` (Netlify → User settings → Applications → Personal access tokens →
   New access token; give it a long expiry). Type it into the settings
   yourself. Only `scripts/netlify_api.py` reads it and it is never printed.
   - Alternative: save it under **Network secrets** for host `api.netlify.com`
     (Authorization: Bearer). The script works either way.
3. **Connectors on the routines:** Gmail must be attached to the Ola routine
   (and is harmless on the others), signed in to **robert@wattlewebstudio.com**.
   Every Ola run checks this and stops if it's signed in as anything else.

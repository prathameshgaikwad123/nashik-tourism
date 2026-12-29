# Analytics loader, consent and privacy (ENG-001, foundation)

Status: **proposed — not for deployment until the site owner approves** (and, for the consent mode, takes legal advice).
The consent design below is the engineering proposal; the `STEP-02` specification file was not supplied, so every
choice that was filled in is listed under "Decisions for the owner".

## What was wrong before

| Finding | Effect |
|---|---|
| GA4 snippet hard-coded in `tools/chrome.py`; loaded on every host | Cloudflare `*.pages.dev` previews, localhost and any unguarded browser could send to the production property |
| No consent mechanism | Cookies set and data sent on the first page view |
| 22 of 146 pages had no analytics (17 guides, `/blog/`, `/about/`, `/contact/`, `/disclaimer/`) | Blind spots, including the blog index and the guides that earn most impressions |
| GA4 `page_location` carried the full query string | `/search/?q=<anything typed>` (an email, a phone number) went to Google verbatim |
| `site.js` rewrote the search page address to `?q=…` | Campaign (`utm_*`) parameters were lost on that page |
| Every event called `gtag` directly | No single place to scrub, de-duplicate or block |
| `ai_referral` re-fired on every reload | Inflated AI-referral counts |

## How it works now

```
page  ─ inline block (tools/nt/analytics.py) ─►  dataLayer + queue (window.NTA) + config (window.NT_ANALYTICS)
                                                   Consent Mode v2 defaults: ad_storage, ad_user_data,
                                                   ad_personalization, analytics_storage = DENIED
      ─ /analytics.js (deferred, cached)       ─►  1. may anything be sent from here?   (host, automation, owner flag)
                                                   2. consent notice (Accept / Decline, equal weight)
                                                   3. load Google's library (mode-dependent)
                                                   4. NTA.track(): the one gate every event passes through
```

* **Single definition.** `tools/nt/analytics.py` builds the block; `tools/chrome.py` (`chrome.GA`), `pagekit`, `build-destinations` and
  `apply-chrome` all use it. `apply-chrome` replaces the old hard-coded snippet on every page and (with `analytics.sitewide`) adds it
  to the pages that had none. `/embed/` is excluded (`analytics.excludePaths`).
* **Nothing is sent from** a hostname not in `analytics.hosts` (so previews, localhost and CI), an automated browser
  (`navigator.webdriver`), or a browser flagged as the owner's (`?nt_internal=1`; `?nt_internal=0` clears it). On those, the consent
  notice still appears so it can be reviewed, but Google is never contacted.
* **Consent.** `localStorage.nt_consent = {"v":1,"a":true|false,"t":"<ISO time>"}`. Bumping `analytics.consent.version` asks everyone again.
  "Privacy choices" in the footer (and a button on `/privacy/`) reopens the notice; Escape closes it; focus returns to the control.
  A browser that sends Global Privacy Control counts as Decline (no notice). Advertising permissions are never granted; Google
  signals and ad personalisation are switched off in the config.
* **Consent mode** (`data/site-config.json > analytics.consent.mode`)
  * `basic` *(ships as this)* — no Google script is requested until the visitor accepts. Declining means no data at all.
  * `advanced` — the script loads at once with everything denied; Google receives cookieless pings (no cookies, no identifiers) until
    Accept. More complete modelled data, but "decline" no longer means "nothing sent". The notice and `/privacy/` change wording to match.
* **Address and referrer.** `page_location` is `origin + path` plus only `utm_source|medium|campaign|term|content`; query strings,
  fragments and everything else are dropped. It is read by the inline block before any other script runs, so the search page's own
  address rewrite cannot lose campaign parameters. `page_referrer` is cleaned the same way. An arrival from an Android app (`android-app://…`, e.g. the Google app)
  is sent as the app name only. `page_view` is sent once, by hand
  (`send_page_view:false`), after the consent decision.
* **The event gate (`NTA.track(name, params, opts)`).** Drops events when blocked or without consent; scrubs parameters (URLs lose
  query strings and fragments; emails → `[email]`; runs of 6+ digits and phone-shaped runs → `[number]`; strings capped at 100
  characters; objects dropped); drops an identical event within 400 ms; `opts.once` = `'page'` or `'session'` (with `opts.key`);
  `opts.defer` holds an event until the visitor accepts (used for the arrival events: `ai_referral`).
* **Enquiries.** On server acceptance, the consent gate can record the form type, a fixed topic and an allowlisted ad format. Privacy requests are excluded. No free text or contact details are sent.

## Decisions for the owner

1. **Consent mode.** `basic` (stricter, lower numbers) or `advanced`. Needs legal advice (India DPDP Act 2023; EU/UK visitors if you
   serve them). Change one value in `data/site-config.json` and rebuild.
2. **Notice wording** (`nashiktourism/analytics.js` → `TEXT`) and **privacy text** (`tools/build-enquiry.py` → `PRIVACY`, "Analytics and
   cookies") are drafts. They describe what the code does; they have not had legal review.
3. **Marathi/Hindi.** The notice is English-only on `/mr/` and `/hi/`, and those footers carry no "Privacy choices" control, because
   translations need a native-speaker proofread and those pages may not link into the English graph. Supply proofread text to localise.
4. **Sitewide.** `analytics.sitewide: true` (reporting needs the blog index and legacy guides). Set `false` to return to the old coverage.
5. **GA4 property settings** (retention, Enhanced Measurement, internal-traffic filter, data streams): see `docs/analytics/GA4-OWNER-SETUP.md`
   (in the reporting PR).

## Rollback

* Instant, no code: set `analytics.enabled` to `false` in `data/site-config.json` and rebuild — no analytics block, no notice and no footer
  "Privacy choices" link on any page.
* Full: revert this PR. The old hard-coded GA block returns.
* The stored choice (`nt_consent`) is harmless if the feature is removed.

## Tests

`tools/tests/test_analytics_foundation.py` (static: one block per page, defaults denied, no hard-coded GA, config sanity) and
`node tools/qa/analytics.js` (browser: hosts, automation, owner flag, GPC, consent flow, cookie removal, scrubbing, de-duplication,
advanced mode, 360px layout). Google's library is replaced by a stub; nothing leaves the machine.

# GA4 owner setup: exact steps

For the site owner. **None of this can be done from the repository**; it is configuration inside your Google Analytics 4 account.
I have no access to your property, so these steps are written from GA4's documented interface and have **not been checked against
your account**: menu names move occasionally. Do them **after** the three code PRs (#86 foundation, #87 events, this one) are approved
and deployed, except step 1, which is safe to do first.

Property: measurement ID `G-H04PTE8QL1` (`data/site-config.json > analytics.measurementId`).

## 1. Before deployment (safe, do first)

1. **Admin → Data collection and modification → Data streams → your web stream → Configure tag settings**: confirm the stream URL is `https://nashiktourism.com`.
2. **Enhanced measurement → ⚙ (gear).** Switch these **OFF** (they would duplicate, inflate or leak what the site already sends properly):

   | Setting | Set to | Why |
   |---|---|---|
   | Site search | **Off** | it reads the `q` address parameter, i.e. whatever a visitor typed, and duplicates our own `search` event (which removes emails and numbers) |
   | Outbound clicks | **Off** | duplicates `partner_click`, `official_source_click` and `accommodation_click` with different counts |
   | Form interactions | **Off** | duplicates and invents form events; the real success signal is `generate_lead` |
   | Page changes based on browser history events | **Off** | a static site: nothing to measure |
   | Video engagement | Off | no embedded video |
   | File downloads | Off (optional) | none are tracked or reported |
   | Page views | On | required |
   | Scrolls | On (optional) | GA4's 90% scroll; our own `section_scroll_75` is separate |

3. **Admin → Data collection and modification → Data collection**: **Google signals data collection: Off.** (The site also turns it off in code.)
4. **Admin → Data collection and modification → Data retention**: **Event data retention: 14 months**; **Reset user data on new activity: On**. Keep this consistent with the privacy notice, which says retention is "a limited period set in our account".
5. **Admin → Product links**: do not link Google Ads (advertising features are not used and the notice says so).

## 2. Traffic filters (so the owner, developers and tests do not count)

The site already refuses to send from preview hosts, localhost, CI and automated browsers, and silences a browser you flag yourself. These filters are the belt to those braces.

1. **Mark your own browser**: open `https://nashiktourism.com/?nt_internal=1` once in each browser you use to edit or review the site. It stops that browser sending anything and survives restarts (`?nt_internal=0` undoes it).
2. **Admin → Data collection and modification → Data streams → Configure tag settings → Define internal traffic**: add a rule `office` with `traffic_type` = `internal` and your fixed IP address(es), if you have them. (The site does not set `traffic_type`; this rule is by IP.)
3. **Admin → Data collection and modification → Data filters**: **Internal traffic** filter: set **State: Active** after you have seen it work in Testing; **Developer traffic** filter: **Active**.

## 3. Custom definitions (register once; takes up to 24 h to appear)

**Admin → Data display → Custom definitions → Create custom dimension.** Scope **Event** unless stated. Event parameter names are exact.

| Dimension name | Scope | Event parameter | Used for |
|---|---|---|---|
| Sponsor ID | Event | `sponsor_id` | all sponsor reporting |
| Content ID | Event | `content_id` | one piece of sponsored content |
| Placement | Event | `placement` | card vs listing vs article, phone/WhatsApp location, or chosen ad format on advertising leads |
| Link domain | Event | `link_domain` | which partner site was clicked |
| Destination path | Event | `item_id` | which page/path (partner clicks, destinations) |
| Lead type | Event | `lead_type` | trip enquiry vs contact |
| Lead topic | Event | `topic` | contact form topic |
| WhatsApp intent | Event | `intent` | chat vs channel |
| AI source | Event | `ai_source` | which AI answer engine |
| Section | Event | `section` | engagement events |
| Search term | Event | `search_term` | site search (our own event) |
| AI referrer | **User** | `ai_referrer` | segment AI-referred visitors |

Do **not** register `page_path` (GA4 already has the page path) or any other parameter. No custom metric is needed.

## 4. Key events (conversions)

**Admin → Data display → Events**: after each event has been seen once, toggle **Mark as key event** for:
`generate_lead` (the real lead), `partner_click`, `sponsor_click`, `whatsapp_click`, `phone_click`.
Leave everything else unmarked. (`whatsapp_click` and `phone_click` will not appear until such a link exists on the site.)

## 5. AI assistants as a channel

> **17 Dec 2026:** GA4's Default Channel Group now has its own **AI Assistant** channel (e.g. `chatgpt.com / ai-assistant`). The custom group below is **not needed**; the `ai_referral` event and `ai_referrer` property still give the second view.

**Admin → Data display → Channel groups → Create new channel group** "Default + AI assistants": add a channel **AI assistants** with condition *Source matches regex*
`chatgpt\.com|chat\.openai\.com|perplexity|gemini\.google|claude\.ai|copilot\.microsoft|deepseek|you\.com`, and drag it **above** *Referral*.
The `ai_referral` event and the `ai_referrer` user property give you a second, independent view (once per session).

## 5a. Counting every visit and every lead (consent stays `basic`)

GA4 sees only visitors who accept. For totals that do not depend on consent:
* **Visits:** Cloudflare Web Analytics has been on since about April 2026 (Web Analytics → nashiktourism.com → *Enable, excluding visitor data in the EU*; automatic setup). Cloudflare injects its own cookieless beacon into compressed HTML responses; `tools/nt/deploy.py` already ignores that line when comparing deploys. Keep the filter *Exclude bots = Yes* when reading it. Do **not** also set `NT_CF_BEACON_TOKEN` (that would load the beacon twice).
* **Leads:** the Formspree inbox is the complete count. `generate_lead` in GA4 is the consented subset.

## 6. Campaign links (UTM)

The site passes through only `utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `utm_content`; everything else in an address is removed before it is sent.
Convention for links you give to partners or post yourself: `utm_source=<where>` (e.g. `beecodes`, `whatsapp`, `newsletter`), `utm_medium=<how>` (`sponsored`, `social`, `email`), `utm_campaign=<what>` (e.g. `kumbh-2027-launch`). Lower case, no spaces, never a person's name or number.

## 7. Check that it works (DebugView)

1. Open `https://nashiktourism.com/?nt_debug=1` in a browser that is **not** flagged internal (`?nt_internal=0` if unsure). Choose **Accept analytics**.
2. **Admin → Data display → DebugView**: you should see `page_view` once, with a clean address (no `?q=…`), then events as you click.
3. Run through the table below. **Pass** means exactly the events shown and nothing else.

| Do this | Expect |
|---|---|
| Open a sponsored guide | one `sponsor_article_view` (`sponsor_id=beecodes`, `content_id=…`) |
| Click a sponsor link in it | one `partner_click` (`link_domain` = the sponsor's site), **no** `accommodation_click` |
| Open `/blog/`, leave the sponsored cards on screen for 2 s | one `sponsor_impression` per card |
| Click a sponsored card | one `sponsor_click` |
| Search the site for a word | `search` with the shortened term; the address in `page_view` has no `?q=` |
| Submit the Kumbh trip enquiry (use a test entry you will delete) | one `generate_lead` (`lead_type=trip_enquiry`) **only after** the success message, and no name/number anywhere |
| Choose **Decline** (footer → Privacy choices) and click around | nothing further arrives |

4. In Tag Assistant (tagassistant.google.com) check **Consent** shows all four types *denied* before you accept, and `analytics_storage` *granted* after.

## 8. Consent decision (needs your call; legal advice recommended)

`data/site-config.json > analytics.consent.mode` ships as **`basic`**: no Google script loads until a visitor accepts. Expect GA4 to show only the
visitors who accept (often a minority), so treat every number as a **lower bound**. `advanced` loads Google's script at once with all storage denied;
GA4 can then model some of the missing traffic, but Google receives cookieless pings from visitors who decline. If you switch, the notice and the privacy page change automatically; tell your legal adviser.
Also approve (or change) the draft wording in `nashiktourism/analytics.js` (`TEXT`) and in `/privacy/` (`tools/build-enquiry.py`).

## 9. Reporting to advertisers

See `ADVERTISER-REPORTING.md`: a private export from GA4 → `tools/advertiser-report.py` → a totals-only report in the git-ignored `reports/advertisers/`.
For a live view, build one **Looker Studio** report from the GA4 connector: filter *Event name* in (`sponsor_impression`, `sponsor_click`, `sponsor_article_view`, `partner_click`) and *Content ID* = the advertiser's id; scorecards for each event count; a table by *Placement* and *Link domain*; calculated fields *Card click rate* = `sponsor_click ÷ sponsor_impression` and *Partner click rate* = `partner_click ÷ sponsor_article_view`.
Share a **copy filtered to that advertiser's Content ID**, with viewer access only; never give an advertiser access to the GA4 property.

## 10. Rollback

Code: set `analytics.enabled` to `false` in `data/site-config.json` and rebuild, or revert the PRs. GA4: nothing here needs undoing; unregistered custom dimensions simply stop filling.

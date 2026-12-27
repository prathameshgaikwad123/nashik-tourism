# Event dictionary (GA4, property in `data/site-config.json > analytics.measurementId`)

Every event passes through one gate (`NTA.track` in `nashiktourism/analytics.js`): nothing is sent without consent (see
`CONSENT-AND-PRIVACY.md`), from non-production hosts, from automated browsers or from the owner's flagged browser; URLs lose query
strings and fragments; emails and phone-shaped numbers are replaced; strings are cut at 100 characters; an identical event within
400 ms is dropped. **One click is one event.** No event ever carries a name, phone number, email address, message text or any free-text form field. Only allowlisted topic and advertising format codes can accompany a lead.

`page_path` is always the page's path only (never a query string). `Key event` = mark as a key event in GA4 (owner step).

| Event | Sent when | Parameters | Key event | Notes |
|---|---|---|---|---|
| `page_view` | once per page, after the consent decision | `page_location` (cleaned), `page_referrer` (cleaned) | no | sent by hand; GA4's automatic page_view is off (`send_page_view:false`) |
| `sponsor_article_view` | a sponsored article is opened | `sponsor_id`, `content_id`, `page_path` | no | once per page; held until the visitor accepts |
| `sponsor_impression` | a sponsored card or listing has been ≥50% on screen for 1 continuous second, tab visible | `sponsor_id`, `content_id`, `placement`, `page_path` | no | once per page per placement. `placement`: `blog_card`, `stay_listing` |
| `sponsor_click` | click on a sponsored **card** (a link to sponsored content on this site) | `sponsor_id`, `content_id`, `placement`, `page_path` | yes (sponsor CTR) | |
| `partner_click` | click from sponsored content **out to the sponsor's own website** (`rel="sponsored"` link inside a sponsored placement) | `sponsor_id`, `content_id`, `placement`, `link_domain`, `item_id` (destination path), `page_path` | yes | stay-directory listing links are the same event with `placement=stay_listing` |
| `accommodation_click` | click on an affiliate hotel-search link (`rel="sponsored"`, **outside** a sponsored placement) | `link_domain`, `page_path`, `item_id` (CJ placement SID when present) | no | Booking.com links report the logical domain and placement SID; sponsor clicks remain separate |
| `whatsapp_click` | click on any WhatsApp link (`wa.me`, `api.whatsapp.com`, `whatsapp.com`, `chat.whatsapp.com`) | `placement`, `intent` (`chat`/`channel`), `page_path` | yes | no WhatsApp link exists on the site today (the channel component renders nothing until `NT_WHATSAPP_CHANNEL_URL` is set); fires automatically when one is added. `placement`: `footer`, `header`, `sidebar`, `content` or a `data-track-placement` |
| `phone_click` | click on a `tel:` link | `placement`, `page_path` | yes | the number is never sent. No `tel:` link exists today; fires automatically when one is added |
| `generate_lead` | the form server **accepted** the submission (HTTP success), never on click or submit; if the visitor has not answered the consent notice yet, it is held and sent once only if they then accept on the same page | `lead_type` (`trip_enquiry`/`contact`), `topic` (contact only, from a fixed list: `travel_query`, `business_listing`, `press`, `advertising`, `kumbh_updates`, `content`, `other`), optional `placement` (advertising only, one of `annual`, `kumbh-banner`, `sponsored-guide`, `featured-listing`, `newsletter`), `page_path` | **yes** | once per page. Contact requests about privacy are not recorded. A filled spam trap (`_gotcha`) is not a lead |
| `ai_referral` | arrival from an AI answer engine (referrer or `utm_source`) | `ai_source`, `page_path` (+ user property `ai_referrer`) | no | once per browser session; held until the visitor accepts |
| `destination_click` | click on a link to a destination page | `item_id` (slug), `page_path` | no | |
| `itinerary_click` | click on an itinerary / planner link | `item_id`, `page_path` | no | |
| `event_click` | click on an events link | `item_id`, `page_path` | no | |
| `update_click` | click on a link to /updates/ | `item_id`, `page_path` | no | |
| `update_view` | an update card was ≥50% on screen | `item_id`, `page_path` | no | |
| `official_source_click` | click on an official-source link | `item_id`, `link_domain`, `page_path` | no | |
| `kumbh_block_enquiry` | click on the Kumbh enquiry block | `item_id`, `link_domain`, `page_path` | no | a click, not a lead |
| `enquiry_cta` | click on an enquiry call-to-action | `item_id`, `link_domain`, `page_path` | no | a click, not a lead |
| `stay_saved` | first save in Stay Finder | `page_path` only | no | once per page |
| `stay_enquiry_opened` | saved stays enquiry link clicked | `page_path` only | no | once per page |
| `stay_enquiry_selected` | visitor chooses a saved stay to include | `page_path` only | no | once per page |
| `stay_finder_used` | filter, shortlist or browse more stays | `page_path` only | no | once per page; no property, selections or search text |
| `stay_source_click` | click on an independent Stay Finder source link | `page_path` only | no | not a booking or affiliate click; no property name or destination URL |
| `trip_budget_calculated` | valid visitor-entered trip budget calculation | `page_path` only | no | once per page; no rates, amounts, group size or inputs sent |
| `snan_calendar_download` | click on the verified Amrut Snan calendar download | `item_id`, `link_domain`, `page_path` | no | a click, not proof of a successful import or a lead |
| `signup_contact` | click on a signup/contact link | `item_id`, `link_domain`, `page_path` | no | |
| `section_engaged` | 30 s visible on a section page | `section`, `seconds`, `page_path` | no | |
| `section_scroll_75` | scrolled to 75% of a section page | `section`, `page_path` | no | |
| `search` | the visitor searched (3+ characters) | `search_term` (lower-case, 60 characters, emails and 6+ digit strings replaced) | no | GA4's own site-search measurement must be **off** (it reads `?q=`); see the owner guide |
| `search_result_click` | click on a search result | `search_term`, `content_type`, `item_id` | no | |

## Retired or never sent

| Name | Why |
|---|---|
| `enquiry_submit` | was declared on the `<form>` but the click listener only reads links, so it never fired. Replaced by `generate_lead` on confirmed success |
| `signup_whatsapp` | the channel button never rendered (no channel configured); replaced by `whatsapp_click` |
| `listing_click` | the stay directory has no listings yet; replaced by `partner_click` (`placement=stay_listing`) |
| `signup_submit` | declared on the dormant newsletter `<form>` and never sent (same reason as `enquiry_submit`); the signup feature is off. Not an event until it is built to report confirmed success |

## Duplicate and leakage rules (tested)

* One click → at most one event (`tools/qa/analytics-events.js`).
* Links inside the closure notice on a sponsored page are not partner clicks.
* Sponsored links are never `accommodation_click`.
* Event names here must match the code: `tools/tests/test_analytics_events.py` fails if one is added or removed without the other.

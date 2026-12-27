# Advertiser reporting

Purpose: give a sponsor an honest, totals-only account of how its sponsored content performed, without exposing any visitor, any
commercial term or the analytics property. Raw exports and the finished reports hold commercial data: they stay **outside Git**
(`reports/` is git-ignored; the script refuses to read or write a path git would track).

## What is measured (see `EVENT-DICTIONARY.md`)

| Number | From | Meaning |
|---|---|---|
| Card impressions | `sponsor_impression` | the sponsored card/listing was ≥50% on screen for a continuous second (once per visit) |
| Card clicks, card click rate | `sponsor_click` ÷ `sponsor_impression` | people who chose the sponsored card |
| Article views | `sponsor_article_view` | people who opened the sponsored article |
| Partner-site clicks, partner click rate | `partner_click` ÷ `sponsor_article_view` | clicks on the sponsor's own links in the article; by destination domain |

Not measurable from this site, and never claimed: what happens on the sponsor's own website (enquiries, bookings, revenue). Phone and WhatsApp clicks
are tracked (`phone_click`, `whatsapp_click`) once such links exist on a page, but no sponsored page has one today.

**Every figure is a lower bound**: only visitors who accepted analytics are counted (in `basic` consent mode), and automated traffic, previews and the owner's own visits are excluded at source.
Say so to advertisers; the generated report does.

## Make a report (monthly)

1. Complete `GA4-OWNER-SETUP.md` §3 (custom dimensions) once.
2. GA4 → **Explore → Blank → Free form**. Dimensions: **Event name**, **Content ID**, **Placement**, **Link domain** (add **Date** only if you want a daily view). Metrics: **Event count**, **Total users**.
   Rows: Event name, Content ID, Placement, Link domain. Values: Event count, Total users. Filter: *Event name* matches exactly one of `sponsor_impression`, `sponsor_click`, `sponsor_article_view`, `partner_click`. Set the date range to the period.
3. **Download → CSV.** Save it **outside the repository**, e.g. `~/private/ga4-sponsored-2026-12.csv`.
4. Run:

   ```bash
   python3 tools/advertiser-report.py --sponsor beecodes --period 2026-12 --input ~/private/ga4-sponsored-2026-12.csv
   ```

5. Open `reports/advertisers/beecodes-2026-12.md` (and `.csv`). Read the **Data checks** section yourself (it is for you, not the advertiser): it flags unknown content ids, partner links to domains not in the registry, and content with no events.
6. Send the advertiser the report body only. Do not send the export, the GA4 property link, or this repository.

Unique users are shown only for exports **without** a Date column (daily users cannot be added up).

## Adding a sponsor or a placement

1. Add it to `data/sponsors.json` (`id`, `contentId`, `path`, `partnerDomains`; identifiers only, **no prices or terms**: the file is public). A `contentId` never changes after launch.
2. Rebuild (`python3 tools/build-all.py`): `apply-sponsor-tracking.py` marks the article and its `/blog/` card. Stay-directory listings are marked automatically from `data/listings.json`.
3. `python3 -m unittest discover -s tools/tests` and `node tools/qa/analytics-events.js` must pass.

## Privacy

Reports contain counts only. No event carries a name, number, email, message or free-text field; GA4 holds no personal identifiers we can see. If an advertiser asks for visitor-level data, the answer is no.

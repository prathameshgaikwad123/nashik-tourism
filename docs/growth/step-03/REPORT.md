# Step 03: GSC-informed SEO/AEO execution, report

Date: 15 Dec 2026 · Base: `main` `63c3d5c` (rechecked, still HEAD) · Branch: `claude/busy-turing-povbme` · Status: **local, uncommitted, not merged, not deployed; waiting for owner approval**

Earlier reports (Step 01, `../step-01/REPORT.md`) are untouched. No GA4 account change, no GSC re-export, no indexing request, no Ads/Keyword Planner step.

**Private files (not committed; they hold query-level Search Console data):** `reports/step-03/` is git-ignored.

| File | What it holds |
|---|---|
| `keyword-page-mapping.csv` | All 211 Query IDs (preserved). Columns prefixed `OBS` are observed Search Console numbers; `EDIT` columns are our editorial mapping. Blank OBS = not in the capped exports, not zero demand. No volumes invented. |
| `gsc-query-variants.csv` | 1,348 real query variants from the property exports, each linked to a family, a seed cluster and a page. |
| `overlap-decisions.csv` | Eight overlap decisions with the evidence and its caveat. |
| `page-actions.csv` | The ten pages: title, H1, baseline, observed queries, delta, files, approval notes. |
| `exact-match-reconciliation.csv` | Why 3 exact matches vs 2. |

## 1. Evidence used

* Search Console Web exports of 15 Dec 2026 (28 days 15 Nov-12 Dec; 3 months 13 Sep-12 Dec). Baselines in the brief were checked against `Pages_28d`: all ten match.
* **The Authority's own site, opened on 15 Dec 2026** (pages show "last updated 11 December 2026"): Snan Calendar, FAQ, Directions to Ghats and Parking, Park-and-ride, Local Transport Guide, How to Reach, Ghat Register. This is what changed pages 1-4, 7-10. Everything taken from it is shown as **Reported** with that date, not Verified (Verified needs a named editor).
* Trust notice of the Trimbakeshwar closure (already published by the owner on 14 Dec).

## 2. Mapping

No Step 03 mapping existed, so it was completed here: all 211 IDs have a preferred existing URL or a justified gap.

| Final action | Rows | Note |
|---|---|---|
| KEEP | 56 | |
| IMPROVE | 29 | most are the ten pages' clusters |
| OVERLAP REVIEW | 2 | elderly guides (Q0073, K25); food guides (Q0166, N19) |
| NEW | 1 (Q0151, wine route) | proposed only, not built |
| DEFER | 123 | mostly locale gaps (no Marathi/Hindi/Gujarati/Telugu/Tamil/Kannada/Bengali page for the intent; no automatic translation) |

* Locales: 24 Marathi/Hindi rows map to an existing `/mr/` or `/hi/` page; 20 Roman-script rows (mr-Latn, hi-Latn) go to the English page and are flagged as language-ambiguous; 20 rows in five other languages are DEFER.
* `/blog/nashik-kumbh-mela-2027-complete-guide/` was a candidate URL in the seed file but is already a 301 to `/kumbh-mela-2027/`; the mapping uses the target.
* **Biggest finding:** the seed list has no distance intent, but distance queries are most of the measured demand. By family (sums of exported query rows, not unique impressions): Nashik-Trimbak 26.6k, Nashik Road station 20.5k, Shirdi 3.3k, Ramkund 2.7k (90d). Linked to the nearest seed cluster and flagged "not in the 211 seeds".
* **3 exact matches vs 2:** Q0001 (28d and 90d), Q0112 (90d only), Q0139 (28d only). The enriched CSV has 90d columns only, so it shows two. Q0139 must exist in the 90d data but fell below that export's 1,000-row cap.
* Strategic Kumbh demand is labelled "not measured" and kept apart from measured demand; no 2027 volume is implied.

## 3. The ten pages (existing pages only; no title, canonical, hreflang or schema change)

Baseline = canonical row, all countries, last 28 days: clicks / impressions / position. All ten were changed, each small; none was skipped, but several items inside them were (see "Not done").

| # | Page | Baseline | Delta | Evidence |
|---|---|---|---|---|
| 1 | `/blog/trimbakeshwar-to-nashik-distance-route/` | 29 / 15,129 / 7.23 | "Which Nashik: city or station?" 3-row table from the same data rows, links to each route guide; Mela-day bullets and FAQ cite the Authority. Title not rewritten. | Station-intent queries are most of its impressions |
| 2 | `/transport/shirdi-to-trimbakeshwar/` | 8 / 4,504 / 2.06 | "Break the journey" (Sinnar guides, Nashik-Shirdi bus guide); Kumbh note. Distance still a cab operator figure. | Position ~2, mostly zero-click |
| 3 | `/transport/nashik-road-station-to-trimbakeshwar/` | 3 / 192 / 20.82 | "Which station do you mean?" (Authority lists four other stations); link to the hub table. No fares or timings. | No page-filtered export exists for it |
| 4 | `/transport/trimbakeshwar-to-panchavati-ramkund/` | 16 / 2,314 / 7.26 | Panchavati/Ramkund/Ramtirth note, Authority Mela guidance; **closure notice added**. | ~93% of its intent queries were on this page in 28d vs 44% in 90d |
| 5 | `/blog/ramkund-ghat-nashik-guide/` | 1 / 476 / 9.97 | Fixed an internal contradiction (8 km in text, 8-14 km "sources differ" in table); Authority name Ramtirth, ghat register, parking page. | "nashik railway station to ramkund distance" 442 impressions (90d) |
| 6 | `/discover-nashik/` | 0 / 20 / 15.90 | "Which places go together?" route table (links to existing guides, no distances); **closure notice added** (hub lists the temple first). | No export for this URL |
| 7 | `/kumbh-mela-2027/` | 0 / 79 / 26.41 | Points to the Authority's further dates; park-and-ride fact first in the parking section; portal/pass facts re-read. | Authority pages |
| 8 | `/blog/kumbh-mela-2027-all-snan-dates/` | 0 / 254 / 13.01 | **Authority's 65 + 41 Parvakal Muhurat dates**, by month, from `data/kumbh-calendar.json`; removed "other bathing days not announced" (description, body, FAQ). The three Amrut Snan dates are unchanged. | Authority calendar, updated 11 Dec |
| 9 | `/blog/nashik-kumbh-mela-e-pass-registration-2027/` | 2 / 94 / 9.88 | Re-read: the Authority's FAQ and calendar describe no visitor pass or registration, and warn against paying for one. No portal claimed. Conclusion unchanged. | Protects 44 clicks / 1,264 impressions (90d) |
| 10 | `/blog/where-to-stay-nashik-kumbh-mela/` | 2 / 129 / 19.26 | Tips carry the Authority's booking advice; parking tip no longer contradicts the page's own area table. No prices; stay directory not linked (noindex, empty). | Queries "hotels near kumbh mela 2026-28", "accommodation" |

**Not done, on purpose:** rewriting any title (1, 2, 9 already work); fares, timings, hotel prices, a Google Maps distance (none can be verified here); linking the stay directory; new pages; schema changes.

## 4. Technical follow-ups

* **`/trirashmi-caves`**: proposed 301 to `/discover-nashik/pandavleni-caves/` (the guide itself places the caves on Trirashmi hill). Added both slash forms to `data/redirects.json`; `check-redirects` passes (307 rules).
* **`/wine-route`**: **not redirected.** Nothing on the site covers a multi-winery route: the Sula page is one estate, the wine-capital page is an industry explainer. Left as a 404; a wine-route page is a proposed NEW (cluster N14).
* The four deliberate 404s and `/404-check-x` are untouched; no blanket home redirect.
* **GA4 on `/preview/`: the guard was missing.** `analytics.excludePaths` held only `/embed/`; the page renderer ignored it, and `analytics.js` checked only the host, so a `/preview/bc-…/` page on the production host would send `page_view`. (Both sponsored previews, e.g. `bc-b13c960b2fd4`, existed on 14 Dec; none is in the build now.) Fixed at source: `/preview/` added to `excludePaths`; `pagekit.render` and `apply-chrome` skip excluded paths; `analytics.js` refuses them at runtime (`blocked: 'path'`, case-insensitive).
  * Proof: 5 new unit tests fail on the old code (4 of 5) and pass now. New browser test `tools/qa/analytics-preview-guard.js` aborts every Google endpoint and counts attempts: against the **old** `analytics.js` it records the gtag library request and `page_view` on `/preview/`; against the new one, 0 requests; a control path still tries to load the library. No HTTP request reached production. (A first draft of the script made Node resolve the real hostname and try a TCP connection to port 8099 on the live IP; it was refused, and the script now only talks to a throw-away local server.)
  * This is an analytics exclusion, not access control. A preview URL is still reachable by anyone holding it; confidential previews need real protection.

## 5. Tests and checks (before: 373 tests, seo-check 0 errors / 30 warnings)

| Check | Result |
|---|---|
| `python3 -m unittest discover -s tools/tests` | **378 pass**, 5 skipped (the same 5 as before) |
| `tools/seo-check.py` (canonical, robots, links, anchors, JSON-LD) | 0 errors, 30 warnings (same count as baseline, all length warnings) |
| `check-redirects`, `check-sitemap-links`, `url-inventory --baseline HEAD`, `schema-audit`, `check-event-jsonld` | clean; 146 URLs, none added or removed |
| `tools/qa/overflow-scan.js` on the ten pages at 320/390/768/1280 | no overflow |
| `tools/qa/analytics-preview-guard.js` | 18/18 pass |

Two existing tests pinned `dateModified` to the previous edit date and one pinned the site-alert layout; I updated them to the new real edit date and to the places-hub layout. Not run: `verify-live` and `seo_public_audit` (they crawl production). `blog/index.html` fails the HTML-balance script exactly as it does at HEAD.

## 6. Risks and approval blockers (owner)

1. **Everything from the Authority's site is Reported, not Verified.** Dates, parking and "no visitor pass" are high-risk (dates, roads, passes): a named editor should read the Authority pages and sign off (`kumbh.snan.parvakal`, `kumbh.portal.status`, `kumbh.pass.general`).
2. **Closure notice on two more pages** (4 and 6). I did not add it to `/transport/trimbakeshwar-to-sula-vineyards/` or the Ramkund guide (which suggests a Trimbakeshwar day trip); your call.
3. **Stale statements outside the ten pages**, not changed: the Marathi and Hindi snan pages still say other bathing days are not announced (needs proofreading); `/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/` and `/blog/nashik-kumbh-mela-for-senior-citizens-2027/` still say no official parking plan was located; 7 other pages use "not announced in sources we could locate" wording on topics the Authority may now cover. Next-batch candidate: the parking guide.
4. **`/trirashmi-caves` redirect** needs your approval; check that GA4 really showed demand for it.
5. **Side effects of the changelog entries:** `lastmod` and `dateModified` moved to 15 Dec on the ten pages and `/transport/` (its parking fact was re-read). No other page was touched; the daily countdown text and two date-stamped pages (`/privacy/`, `/nashik-now/`) were put back to HEAD.
6. Generated pages that list changelog entries (`/about/editorial-team/`, `/editorial-policy/`, the blog index, `llms-full.txt`) changed for that reason too. All of this is in the diff.

## 7. Measurement

* Baseline (all countries, Web): **15 Nov-12 Dec 2026: 124 clicks, 29,215 impressions, CTR 0.4244%**; previous 28 days 99 / 28,524. 91 days: 354 / 95,349. India 28d: 119 / 27,992.
* After release: compare the **first full 28 days after deploy** (start the day after; allow about 3 days of Search Console lag) like for like: Web, all countries, canonical page rows, anchors excluded. Do not sum page-filtered rows with property rows.
* Early regression watch at about day 7: pages 1 and 2 (clicks and position). Also export GSC for `Page contains /transport/nashik-road-station-to-trimbakeshwar/` (missing evidence for overlap O2).
* Use GA4 only for real engagement, enquiries and sponsor clicks where data exists. No traffic, ranking, citation or revenue claim is made.
* AEO: the 30 prompts in `docs/aeo-tracking.md` stay the monthly baseline; none added. No claim about ChatGPT demand.

# Step 01: technical SEO and AEO foundation, report

Date: 14 Dec 2026 · Scope: Step 01 only · Status: **local implementation complete and final review applied; ready for owner approval; not committed, not deployed**

Companion files: [`URL-INVENTORY.csv`](URL-INVENTORY.csv) (one row per route, redirect and crawler file) and
[`OWNER-CHECKLIST.md`](OWNER-CHECKLIST.md) (deploy, Search Console and Bing steps).
Raw evidence, which is bulky and git-ignored, is in `reports/step-01/` (see section 3.3).

**Headline.** The site already had a mature, working SEO system, and production matched the repository byte for byte. The audit found **no P0 defect**:
nothing blocked discovery or indexing, and there were no broken links, accidental noindex, wrong canonicals or sitemap mismatches.
Step 01 fixed six real P1/P2 defects at generator level and closed a blind spot in the existing checker. It also added regression rules
so the guarantees hold as guides keep being published. No URL, redirect, robots rule, sitemap entry, visible text, layout, date or fact status changed
in the Step 01 work. The final review (section 0) then listed three existing guides on `/blog/` and prepared an **urgent Trimbakeshwar closure notice** as a draft.

---

## 0. Final review (14 Dec 2026): decisions applied and release status

Applies `STEP-01-FINAL-REVIEW.md` to this branch. **`STEP-01-GSC-DATA-ADDENDUM.md` and the GSC exports it refers to were not available in this session**
(only the original brief, the repo addendum and the final review were supplied). So no GSC data was analysed. The figures the review quotes
(14 "Excluded by noindex", 9 "Crawled – currently not indexed", 5 "Not found (404)") are **reported by the owner and not verified here**.
OWNER-CHECKLIST C.4 explains how to compare those example URLs with the inventory.

**Acceptance status per item**

| # | Decision | Status | What was done / evidence |
|---|---|---|---|
| 1 | List the three existing guides on `/blog/` | **Fixed and tested** | `posts.json` +3 entries using each page's exact `<title>`, meta description and `datePublished` (1, 1 and 8 Dec 2026). Categories follow existing practice: Hotels, Hotels, Travel Guide. Card images are 960×640 centre crops of each guide's own hero, per the repo's hero/og/card convention, registered in `docs/IMAGE-REGISTER.md`. `/blog/` now reads "87 guides"; each guide has exactly one card; the ItemList has 87 unique items. Unchanged: home cards (newest three are 14 Dec), sitemap, `lastmod`, feeds, llms files. Side effects checked: the editorial-team page now shows proper titles instead of raw URL paths for these three (a bug fix). A precedence bug in `apply-seo.py` would have replaced Igatpuri's descriptive `og:image:alt` with the page title; fixed, so that page is unchanged. New `seo-check` rule: every indexable `/blog/` guide must be listed on `/blog/` (mutation-tested). |
| 2 | Preserve URLs and canonicals; overlap only with query-to-page GSC data | **Verified pass / blocked for analysis** | 145/145 URLs retained (`url-inventory.py`), canonicals unchanged, no merge or redirect. The overlap analysis needs a **query-to-page** export (Performance > filter by page > Queries, per URL, or the Search Console API). Property-level Queries and Pages exports cannot show cannibalisation. Distance hub and e-pass guide untouched. |
| 3 | Sitewide analytics as a goal, deferred | **Not applicable to Step 01 (deferred)** | `analytics.sitewide` stays `false`. Facts for Step 02 are in section 6. Previews must never be tracked: the preview page loads GA today (see item 7). |
| 4 | Kumbh dates only with a named editor; check closures, especially Trimbakeshwar | **Escalated: urgent; correction prepared, needs a named approver** | **The official Shri Trimbakeshwar Devasthan Trust site (trimbakeshwartrust.com, read 14 Dec 2026) states that, under the Nashik Collector's order of 2 Dec 2026 (Chairman, District Disaster Management Authority), the temple is closed to all devotees from 5 Dec 2026 to 31 Jan 2027.** The site's Trimbakeshwar guides do not say so. Under the site's risk policy a closure is high-risk and needs a named approver, so Claude created a **draft** update with the CMS (`2026-12-14-trimbakeshwar-temple-closed-to-devotees-until-31`, category Government, expires 1 Feb 2027, related to the Trimbakeshwar pages). It is invisible until published. A dry run (publish, build, inspect, restore byte-exact) showed that once published it appears on `/discover-nashik/trimbakeshwar/`, the home page, `/updates/`, `/nashik-now/` and the Kumbh hub, with its own `/updates/<id>/` page, and `seo-check` stays at 0 errors. Kumbh dates: unchanged; the official FAQ still lists them (re-verification is the editor's job). Harihar Fort: only the 19 Aug 2026 forest order is official; a Dec 2026 travel blog says "open", so this stays unresolved and the site wording is unchanged. The source registry's `trimbakeshwar-devasthan` URL is still `to_be_confirmed`; it is for an editor to set. |
| 5 | Fix stale Browser QA expectations | **Fixed and tested** | `tools/qa/interactions.js`: guide and Kumbh counts now come from `posts.json` plus live sponsored posts (88 and 13 today). The submenu test now checks the behaviour that ships (≥1200 px: chevrons hidden by design; dropdown opens on keyboard focus and hover; links reachable; closes when focus leaves), replacing a click on a control that no longer renders at any width. Result: **62 PASS, 0 FAIL** (before: 25 PASS, 2 FAIL, then a crash, so about 37 checks had never run). Pre-existing and separate: `search-test.js` 13/14 ("Nashik to Trimbakeshwar" ranks the distance hub 5th), unchanged. Finding, not fixed (UI behaviour): Escape closed the dropdown only via the old chevron, so a keyboard-opened dropdown cannot be dismissed with Escape (WCAG 1.4.13). |
| 6 | Reconcile weak-link counts and the "at least two links" claim | **Corrected** | 30 sitemap URLs have ≤2 contextual inbound links (excluding links from `/`, `/blog/` and `/search/`): **25 content pages** flagged for Step 04, plus **5 explicit exclusions**: 4 utility/legal pages (`/disclaimer/`, `/nashik-now/`, `/press/`, `/privacy/`), where no links are forced, and the sponsored post (linked only from `/blog/` by policy). The earlier "every prepared module has at least two" was **wrong**: the ad-hoc check had counted the `/search/` browse list. Correct figure: every generated guide has ≥1 contextual inbound link, **10 have exactly one**, none has zero. Each exclusion is recorded in the inventory's `review_flags`. |
| 7 | Do private previews have real access control? | **Escalated (no confidential exposure found)** | `/preview/bc-b13c960b2fd4/` returns **HTTP 200 to anyone with the URL**. robots Disallow, the noindex meta and the X-Robots-Tag only keep it out of search results; they are not authentication. The **GitHub repository is public**, so the page, its URL ID and its source (`data/beecodes-post2.json`, `tools/build-beecodes-post2.py`) are already public. Content check: a finished sponsored article with sponsor links (`rel="sponsored nofollow"`), no emails, phone numbers, prices or payment terms. Not linked anywhere on the site. The retired preview #1 returns 404. If previews must be truly private: Cloudflare Access on `/preview/*` (owner, dashboard), and never commit confidential sponsor material to this public repo. |

**Release gate results (final source, 14 Dec 2026):** build exit 0 and repeatable (a second build is byte-identical); unit tests 310/310 (5 skipped);
`validate-data` 0 errors / 2 warnings; `check-redirects` 303 OK; `seo-check` 0 errors, with the same 28 length warnings as the baseline; `schema-audit`
rules hold; `check-event-jsonld` 5 Events, 0 problems; `check-sitemap-links` 0 problems; URLs 145/145 retained; browser QA `interactions` 62/62,
`no-javascript` unchanged except `/blog/` +3 links, `viewports` (320/390/768/1280) no overflow or load failures with warnings identical to the baseline (`/blog/` CLS unchanged, image transfer +111 KB from the lazy card images), `search-test` 13/14 (pre-existing). No new technical SEO errors, broken
internal links or indexing restrictions. Forms were not submitted. Ad and affiliate markup is unchanged (no diff in those blocks).

**Pre-existing defects found during the release gate and fixed:** `tools/tests/test_news.py` assumed every record in `updates.json` has its own page
and sitemap entry, so the first draft created with the documented `cms.py update new` workflow broke CI. It now selects exactly the statuses
`build-updates.py` gives pages (published, updated, archived). Not fixed: `build-updates.py` does not delete a per-update page if an update goes
back to draft, so the dry run's page had to be removed by hand (P2; only matters when unpublishing).

## 1. Stack, deployment, routes and baseline

| | Finding (evidence) |
|---|---|
| Stack | Static HTML in `nashiktourism/`, generated by Python 3 standard-library scripts in `tools/` from JSON in `data/`. One `site.js`. No framework, no package manager, no runtime server. |
| Hosting | Cloudflare Pages (response headers `server: cloudflare`, `_redirects` and `_headers` in the web root). www -> apex and http -> https are Cloudflare rules, not in the repo. |
| Production origin | `https://nashiktourism.com/`, trailing-slash URLs. Verified: `http://` -> 301 https; `www.` -> 301 apex (path and query kept); `/about` -> 301 `/about/`; `/x.html` -> 301 `/x/`; `/about/index.html` -> 308 `/about/`; `?utm_*` -> 200 with the clean canonical; unknown path -> real **404**. |
| SEO system already present (reused, not rebuilt) | `build-sitemap.py` (walks the built pages, skips noindex, real lastmod), `build-seo-files.py` (robots.txt, `_redirects`, `_headers`, llms files, IndexNow key), `data/redirects.json`, `nt/aeo.py` (quick answer, byline, Article/FAQ/Breadcrumb JSON-LD), `seo-check.py` (canonical, noindex, sitemap, links, anchors, JSON-LD), `schema-audit.py`, `check-event-jsonld.py`, `check-redirects.py`, `url-inventory.py`, `verify-live.py`, `content-health.py`, browser QA in `tools/qa/`. |
| Git | Branch `claude/dazzling-ptolemy-u8c34j` at `9bd180b` (= `main`, "Add batch 10..."). The working tree was clean at the start. The branch name came from the session, so no `seo/step-01-foundation` branch was created. Nothing committed. |
| Repo vs production | **Identical**: live `robots.txt`, `sitemap.xml`, `llms.txt` and 5 sampled pages (home, Kumbh hub, distance hub, updates, a route page) are byte-identical to the committed build. A clean rebuild reproduced the committed output with zero diff. |
| CI and schedules (actual runs, GitHub API) | CI: green on every recent push. Daily rebuild: runs daily (fires hours after its 00:10 IST cron; GitHub delay) and succeeds. Monitor sources: succeeds. IndexNow: succeeds after pushes to `main`. **Browser QA (weekly): failed on 30 Nov and 7 Dec** (pre-existing, see 4). Verify live site: last run 24 Nov (manual). |

**Pre-existing failures and warnings (recorded, not fixed: outside Step 01):**
- `tools/qa/interactions.js`: 25 PASS, 2 FAIL (it still expects "18 guides" and "Kumbh filter -> 9", but the site now has 85 and 13), then a timeout clicking a desktop menu chevron that is no longer visible. **Fixed in the final review (section 0, item 5): 62/62.** Test-script drift; this is why the weekly Browser QA workflow fails.
- `tools/qa/search-test.js`: 13/14. "Nashik to Trimbakeshwar" puts the distance hub 5th (expected top 4). The result is identical before and after Step 01.
- `seo-check.py`: 28 warnings, all title (>70 chars) or description (>170 chars) length notes, plus one link to the noindex embed card from `/press/`. Left alone on purpose: the brief rules out mechanical character limits and bulk title rewrites without GSC evidence.
- `validate-data.py`: 2 warnings (two sources set to manual monitoring).

## 2. Before and after

**Environments.** "Production (before)" = live `https://nashiktourism.com`, crawled read-only with the supplied `seo_public_audit.py` (0.5 s delay, 144 URLs) and with the repo's `verify-live.py`.
"Local" = the committed build (`HEAD`, identical to production) and the rebuilt tree, each served by `tools/qa/serve.py` (real 404s), using the same auditor and the same checks.
The after state is **not live**.

| Measure (denominator) | Before | After | Evidence |
|---|---|---|---|
| Routes in the build | 144 | 144 | web root walk; `url-inventory.py --baseline HEAD`: 145 HTML files retained, 0 new, 0 removed |
| Intended public, indexable routes | 140 | 140 | `URL-INVENTORY.csv` (`classification`) |
| Intentionally excluded routes | 4 | 4 | `/search/`, `/embed/kumbh-2027-dates/`, `/kumbh-mela-2027/stay-directory/` (noindex until it has 5 listings), `/preview/bc-b13c960b2fd4/` (unlisted, not access-controlled; section 0, item 7) |
| Audited URLs | 144 production; 144 local | 144 local | supplied auditor (the preview URL is out of the auditor's scope by design) |
| Sitemap entries | 140 (production = repo) | 140 | every indexable route is in it, and nothing else |
| Non-200 among routes and sitemap URLs | 0 | 0 | production crawl; `verify-live.py` 0 failures |
| Redirect sources (`data/redirects.json`) | 19, all 301 -> 200 | 19 unchanged | `verify-live.py`, `check-redirects.py` (303 generated rules) |
| Unintended noindex | 0 | 0 | 3 intentional noindex plus the unlisted preview |
| Missing, duplicate or wrong canonicals | 0 | 0 | production crawl; `seo-check.py` (exactly one self-referencing canonical on the production origin) |
| Missing or duplicate titles and descriptions | 0 | 0 | `seo-check.py` (28 length advisories, unchanged) |
| Broken internal links and anchors | 0 | 0 | `seo-check.py` (every link and #anchor); production crawl |
| JSON-LD parse errors | 0 | 0 | auditor, `seo-check.py`, `check-event-jsonld.py` (145 blocks, 5 valid Events) |
| **JSON-LD identity conflicts (one @id, two names)** | **2** (author vs Organization on 117 pages; duplicate AboutPage node) | **0** | new `seo-check` rule |
| **Article/NewsArticle without `image`** | **4** (Trimbakeshwar, Panchavati, Igatpuri, Sula destination pages) | **0** | new `seo-check` rule |
| **Indexable pages missing from site search and the `/search/` browse list** | **32** (all 9 route pages, Kumbh guides, Marathi/Hindi pages, ...) | **0** (the sponsored post stays out by policy) | new `seo-check` rule |
| **First viewport image lazy-loaded (Kumbh band)** | **29 pages** | **0** | Playwright LCP element + inventory |
| Orphan candidates (no inbound link) | 0 | 0 | `seo-check.py`; crawl |
| Sitemap URLs with ≤2 contextual inbound links (excluding links from `/`, `/blog/`, `/search/`) | 30 | 30 | 25 content pages for Step 04 + 5 explicit exclusions (4 utility/legal, 1 sponsored); section 0, item 6 |
| `/blog/` guides missing from the `/blog/` index | 3 | **0** | owner decision 1 applied; new `seo-check` rule |
| Search crawlers blocked from content or CSS/JS | 0 | 0 | `robotparser` over all sitemap URLs + assets for Googlebot, Bingbot, OAI-SearchBot (new `seo-check` rule) |

**Robots policy (unchanged).** One shared group allows search engines, AI retrieval crawlers (OAI-SearchBot, ChatGPT-User, Perplexity, Claude-SearchBot...)
and the training crawlers the owner had already allowed (GPTBot, ClaudeBot, Google-Extended, CCBot...). Step 01 kept that policy as it was. It disallows only
`/preview/`, account-style paths and tracking/sort parameters, and names the sitemap. A spoofed user-agent test would not prove what real crawlers see,
so none was run. The note about Cloudflare's "Managed robots.txt" in `docs/DEPLOYMENT.md` still applies: the live file matched the repo on 14 Dec.

**Unknowns (not zero):** actual Google and Bing index counts, rankings, impressions, field Core Web Vitals and AI citations. These need the owner's
Search Console and Bing exports (OWNER-CHECKLIST C, D). Localhost lab timings are not field data.

### Important URLs

| URL | Evidence | Step 01 change |
|---|---|---|
| `/blog/trimbakeshwar-to-nashik-distance-route/` | 200, self canonical, Article + FAQ + Breadcrumb, in sitemap. LCP = text H1. Historically about 80% of impressions (GSC-HANDOFF) | author entity only. URL and intent preserved. Possible overlap with `/transport/nashik-cbs-to-trimbakeshwar/` flagged |
| `/kumbh-mela-2027/` | 200, self canonical. The first band image was lazy and inside the first viewport on desktop | band image eager. Already in search |
| `/blog/kumbh-mela-2027-all-snan-dates/`, `/blog/how-to-reach-nashik-for-kumbh-mela/` | mobile LCP element **was** the lazy band image | band image eager (lab: see 3.2) |
| `/discover-nashik/trimbakeshwar/` (+ Panchavati, Igatpuri, Sula) | Article had no image | image = the page's own hero/og:image |
| `/transport/*` (9 route pages) | missing from site search | added to search and the `/search/` browse list |
| `/about/editorial-team/` | duplicate AboutPage node | declares the `#editorial-team` author entity |
| `/updates/`, `/kumbh-mela-2027/plan-my-trip/`, `/advertise/` | 200, self canonical, no issue found. The enquiry form was not submitted | none |
| `/404` (host alias) | Cloudflare serves `404.html` at `/404` with **200**; it carries noindex and is not linked | none (P2 host behaviour; a new rule keeps the 404 page noindex) |

### Newly published guides: all verified

Derived from `tools/build-articles.py` (73 modules, 72 pages built; `p3` updates an existing page) and from git history (batches 01 to 10 published
11 to 14 Dec 2026, plus 4 route pages and the G4/G5 pages). **There are no unpublished drafts in the repository:** every prepared module is wired in
and built. For every one of them: 200 on production, self canonical, indexable, in the sitemap, `lastmod` equal to `dateModified`, Article with
image, quick answer, at least one contextual inbound link, unique title and description. Exceptions: 6 were missing from site search
(dharamshalas, hotels near Trimbakeshwar, Kushavarta Kund, things to do in Trimbakeshwar, the elderly/children/wheelchair guide, Ramkund or
Trimbakeshwar snan; fixed); 2 `/blog/` guides were not on the `/blog/` index (listed after owner decision 1); **10 have exactly one** contextual
inbound link and 12 have two (counted without links from `/`, `/blog/` and `/search/`; Step 04). *Corrected in the final review: an earlier draft said
"at least 2" because that check counted the `/search/` browse list.*
This is now enforced by `tools/tests/test_crawl_foundation.py`, which reads the list from `build-articles.py`, so a new guide is covered automatically.

## 3. What changed and why

### 3.1 Files changed

Source (12 files modified, 2 added). All generated output is rebuilt from these files and nothing is hand-edited:

| File | Change | Why |
|---|---|---|
| `tools/nt/aeo.py` | `author_id()` now returns `…/#editorial-team`; new `author_ld()`; `article_ld()` uses it | One `@id` (`#organization`) carried two names ("NashikTourism.com" as publisher, "…Editorial Team" as author) on 117 pages. The author is now its own Organization node (no personal name), with `url` = the byline's `rel="author"` page and `parentOrganization` -> `#organization`. The publisher is unchanged. |
| `tools/build-about-pages.py` | Editorial-team page declares the author node; the duplicate AboutPage node no longer carries a second name | The entity has a home; one name per `@id`. |
| `tools/build-destinations.py`, `tools/dest_extra/{igatpuri,panchavati,sula_vineyards,trimbakeshwar}.py` | Pass the page's own hero image (`og_img`, already its og:image and TouristAttraction image) into the Article | 4 Articles had no image. The Sula image is an illustration already labelled as such on the page, and it is not presented as a photograph. |
| `tools/apply-kumbh.py` | First image of the "two Kumbh sites" band is no longer `loading="lazy"`; the other two stay lazy | It sits in the first mobile viewport and was the LCP element on several Kumbh guides. No `fetchpriority`, because on desktop and on most pages the LCP is the text heading. |
| `tools/build-search.py` | `add_unlisted_pages()`: any indexable page without a search record gets one from its own `<title>` and meta description, at a lower weight than curated records. Paid posts (`data-sponsored-disclosure`) and noindex pages are skipped. | 32 indexable pages were unfindable in site search and missing from the `/search/` browse list (which the builder claims links every page). New generators no longer need to remember to register pages. |
| `tools/seo-check.py` | (a) robots meta: **every** `robots`/`googlebot`/`bingbot` tag is evaluated, and more than one is an error. (b) New `crawl_and_identity_checks()`: see 3.3. | (a) **Blind spot:** the parser kept only the last robots tag, so an injected `noindex` followed by the normal `index, follow` passed as indexable, although crawlers apply the most restrictive. (b) Regression gates for this step. |
| `data/seo.json` | The author `_note` describes the new author node | Documentation only; it does not change any generated file (the rebuild is byte-identical) |
| `tools/tests/test_news.py` | Assert the author is `#editorial-team` with parent `#organization`, and publisher `#organization` | It pinned the old shared `@id`; the change is deliberate. |
| `tools/tests/test_crawl_foundation.py` (new) | 6 tests: every generated article is built, indexable, in the sitemap with honest lastmod, in search, with an Article image; author identity; Kumbh band loading; search fallback excludes noindex and sponsored pages and keeps curated ranking first; local server gives a real 404 and a slash 301 | Repeatable checks without hard-coded counts. |
| `tools/seo_public_audit.py` (new) | The supplied auditor, unmodified | Kept for the post-deploy comparison (OWNER-CHECKLIST B). |
| `docs/growth/step-01/` (new) | This report, the inventory, the owner checklist | Deliverables. |

Generated output: **120 files** in `nashiktourism/` (+630 / −272 lines). Every changed line was classified mechanically: author node (117 article pages),
first band image (29 pages), Article image (4), editorial-team page nodes, `search-index.json`, `/search/` browse list. **0 unexplained lines.**
Two consecutive builds are byte-identical. Visible text, layout, nav, ads/affiliate/analytics markup, URLs, redirects, robots.txt, sitemap.xml and llms files are unchanged.

### 3.1b Files changed by the final review

| File | Change | Why |
|---|---|---|
| `nashiktourism/posts.json` | +3 entries (existing 84 entries byte-identical) | Decision 1 |
| `nashiktourism/img/blog/{dharamshalas-ashrams,hotels-near-trimbakeshwar,igatpuri-vs-bhandardara}-card.webp` (new) | 960×640 centre crops of each guide's own hero (113 to 149 KB; no metadata) | Card convention; the 1600×900 heroes would be served unresized in cards |
| `docs/IMAGE-REGISTER.md` | Cards registered; the two unregistered Kumbh heroes recorded with their on-page "Illustration" captions and commit `ff7c281` | Register completeness |
| `tools/apply-seo.py` | Operator-precedence fix on the `og:image:alt` line | Kept Igatpuri's descriptive alt once it is in `posts.json` |
| `tools/seo-check.py` | Rule: every indexable `/blog/` guide is listed on `/blog/` | Keeps decision 1 true for future guides |
| `data/updates.json` | **Draft** Trimbakeshwar closure update (not live) | Decision 4; needs a named approver |
| `tools/tests/test_news.py` | Update-page tests select published/updated/archived only | Pre-existing bug: a draft broke CI |
| `tools/qa/interactions.js` | Data-derived counts; submenu test matches the shipped behaviour | Decision 5 (separate commit) |
| `docs/growth/step-01/*` | This report, the inventory (regenerated) and the checklist updated | Release gate |

Generated output, whole release: **122 files changed** in `nashiktourism/` (+724 / −297) plus 3 new card images. The final review added only:
`/blog/` (3 cards, count text, ItemList), `search-index.json` and `/search/` (the 3 guides now indexed from `posts.json`), the editorial-team page
(titles instead of raw paths), and `og:image:alt` on the dharamshalas and hotels guides (now the page title, as for every listed guide).

### 3.2 Tests and checks (real results)

| Command | Before | After |
|---|---|---|
| `python3 -m unittest discover -s tools/tests` | 304 OK (5 skipped) | **310 OK** (5 skipped) |
| `python3 tools/build-all.py` | exit 0; output identical to the commit | exit 0 (run 4 times); repeatable |
| `python3 tools/validate-data.py` | 0 errors, 2 warnings | 0 errors, 2 warnings |
| `python3 tools/check-redirects.py` | 303 rules OK | 303 rules OK |
| `python3 tools/seo-check.py` | 0 errors, 28 warnings | **0 errors**, same 28 warnings, with the new rules active |
| `python3 tools/schema-audit.py` / `check-event-jsonld.py` / `check-sitemap-links.py` | rules hold / 0 problems / 0 problems | same |
| `python3 tools/content-health.py` | 0 broken links, 0 missing metadata, 20 stale facts, 109 pages needing review | unchanged (no fact touched) |
| `python3 tools/url-inventory.py --baseline HEAD` | n/a | 145 retained, 0 removed |
| `python3 tools/verify-live.py` (production) | **0 failures** | not run: the change is not deployed |
| `seo_public_audit.py`, production | 144 URLs, flags: 3 intentional noindex, 1 JSON feed | after deploy only (OWNER-CHECKLIST B) |
| `seo_public_audit.py`, local HEAD vs local after | identical flags | identical. The only field change on any page: `/search/` gained 24 browse links. (On localhost every page flags `canonical_differs_review` because canonicals name the production origin; that is expected.) |
| `node tools/qa/search-test.js` | 13/14 | 13/14 (same result; one top-3 tail entry differs in a passing case) |
| `node tools/qa/no-javascript.js` | core text, headings and links are in the initial HTML. "Hidden without JS" = the post-Kumbh phase block (intentional), the live band and empty states | same pages, headings and links. The only difference was a 15-word count change on `/discover-nashik/trimbakeshwar/`, and the unchanged HEAD build re-measured gives the same 3,145 words, so it is run-to-run variation, not this change |
| `node tools/qa/viewports.js` (320/390/768/1280) | No overflow or load failures | No overflow or load failures. Same 96 warnings (pre-existing small tap targets such as the Kumbh-bar link and close button). One extra HTTP 429 console message from an external rate-limited request during the run |
| `node tools/qa/interactions.js` | 25 PASS, 2 FAIL + timeout (pre-existing) | Step 01 code: identical to before. After the final-review test fix: **62 PASS, 0 FAIL, 0 page errors** |

**Mutation test of the new `seo-check` rules** (each regression injected into a copy of the build output, then restored): 16 of 16 caught. The cases:
future lastmod, http `<loc>`, robots blocking `/blog/`, robots blocking CSS, robots without a Sitemap line, preview header removed, 404 page made
indexable, wildcard redirect, missing no-slash rule, og:url ≠ canonical, http og:image, author name conflict, page left out of search,
lastmod ≠ dateModified, a second robots meta with noindex, and a googlebot-only noindex.

**Lab performance** (Playwright Chromium on this container against the local server, no throttling, images served from Cloudinary over the network;
3 runs per page, median). These are lab numbers only: they are not field Core Web Vitals (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at p75) and
are not comparable with PageSpeed or CrUX.

Mobile = Pixel 7 emulation; desktop = 1366×900. Runs: before 05:56 UTC, after 05:58 UTC, 14 Dec 2026. Raw data: `reports/step-01/lcp-{before,after}-local.json`.

| Page | Device | LCP element before | LCP before | LCP after | CLS before -> after |
|---|---|---|---|---|---|
| `/blog/kumbh-mela-2027-all-snan-dates/` | mobile | band image, **lazy** | 232 ms | **160 ms** (element no longer lazy) | 0 -> 0 |
| `/blog/how-to-reach-nashik-for-kumbh-mela/` | mobile | band image, **lazy** | 220 ms | **156 ms** (element no longer lazy) | 0 -> 0 |
| `/kumbh-mela-2027/` | mobile / desktop | lede text / H1 | 172 / 212 ms | 188 / 220 ms | 0 / 0.0099 unchanged |
| `/` | mobile / desktop | H1 / hero section | 136 / 244 ms | 172 / 256 ms | 0 unchanged |
| `/blog/trimbakeshwar-to-nashik-distance-route/` | mobile / desktop | H1 | 144 / 176 ms | 132 / 188 ms | 0 unchanged |
| `/discover-nashik/trimbakeshwar/` | mobile / desktop | hero image (eager) | 140 / 176 ms | 168 / 172 ms | 0 unchanged |
| 5 other templates (updates, route page, wine guide, enquiry form, advertise) | both | text | 104 to 152 ms | 116 to 176 ms | ≤ 0.0011 unchanged |

On pages whose markup did not change in any way that affects rendering, the medians moved between −12 and +56 ms. That is the noise band of this setup.
The two pages where the lazy band image was the LCP element improved by more than that band. Absolute values are tiny because nothing is throttled.
On a real mobile connection a lazy LCP image waits for layout before it starts downloading, so the effect should matter more there, but that is **not measured here**.
Field data (CrUX / Search Console Core Web Vitals) is the authority. No metric got materially worse, and CLS stayed ≤ 0.01 everywhere.

### 3.3 New regression rules (CI already runs `seo-check.py` after the build)

Sitemap parses; every `<loc>` is absolute https on the production origin with a trailing slash and no query; `lastmod` is a real past date and equals
the page's Article `dateModified`. robots.txt names the sitemap and lets Googlebot, Bingbot and OAI-SearchBot fetch every sitemap URL and `style.css`,
`site.js` and `search.js`. `/preview/` stays disallowed, noindex in the page and noindex by header. The 404 page stays noindex. `_redirects` has only
`from to 301` rules, no wildcards, and a no-slash rule for every page. `og:url` = canonical. Share images are absolute https and local ones exist.
One name per JSON-LD `@id`. No `</script` or `<!--` inside JSON-LD. Every indexable Article has an image. Every indexable non-sponsored page is in the
search index. All robots meta tags are evaluated together. Intentional exceptions are explicit in code: the sponsored post (excluded from search) and
`/404.html` (no canonical).

Raw evidence (git-ignored, `reports/step-01/`): `before-prod/` (`audit.json`, `url-inventory.csv`, `robots.txt`), `before-local/`, `after-local/`,
`verify-live-before.txt`, `qa-before/`, `after/` (all check outputs), `lcp-before-local.json`, `lcp-after-local.json`, `prod-drift/`,
`content-health-before.*`, `routes-added-history.txt`, `make_inventory.py` (regenerates the CSV).

## 4. Remaining blockers, owner decisions and next steps

| # | Item | Severity | Owner action | Next step |
|---|---|---|---|---|
| 0 | **URGENT: Trimbakeshwar temple closed to all devotees 5 Dec 2026 to 31 Jan 2027** (official Trust notice, Collector's order of 2 Dec 2026). Not on the site yet | **P0 visitor safety/accuracy** | A named editor reads the notice and publishes the prepared draft (command in OWNER-CHECKLIST E). This can ship before, or independently of, the rest | Consider a line on the other Trimbakeshwar guides (Step 03) |
| 1 | **Not deployed.** None of this is live | — | Review, approve the commits, merge; the host deploys | OWNER-CHECKLIST A, B |
| 2 | Search Console and Bing data not available to Claude (the GSC data addendum and exports were not supplied), so index status, rankings and traffic are unknown | Blocker for any performance claim | Export as listed in OWNER-CHECKLIST C, including **query-to-page** data and the example URLs for the 14 / 9 / 5 categories. The property exists; no DNS change needed | CTR work per the GSC addendum, once the data exists |
| 3 | **Six verified Kumbh dates past their 14-day freshness window** (22 days). The official FAQ still showed the same dates on 14 Dec 2026, but Claude did not re-verify them | P1 editorial | A named editor runs `cms.py fact verify …` | OWNER-CHECKLIST E |
| 4 | 14 more stale facts, 14 never checked, 3 sources without a URL (`nmc`, `nashik-city-police`, `trimbakeshwar-devasthan`; the trust's site is now known: trimbakeshwartrust.com, to be confirmed by an editor) | P2 editorial | Confirm the trust URL in `data/sources.json` | Step 03 |
| 5 | ~~Three guides not on `/blog/`~~ **Done** (owner decision 1): listed, 87 guides | — | — | — |
| 6 | **Owner decision:** possible overlapping intents, flagged and not merged: `/blog/is-nashik-worth-visiting/` (title "15 Best Places to Visit") vs `/discover-nashik/`; the distance hub vs `/transport/nashik-cbs-to-trimbakeshwar/`; Ramkund guide vs Panchavati; the Kumbh stay cluster; couples, shopping and itinerary pairs (column `review_flags`) | P1 to review with GSC | Check in GSC whether two URLs share the same queries | Decide per pair; never merge on keyword similarity alone |
| 7 | GA4 not on 22 legacy pages (`analytics.sitewide: false`). Owner decision 3: a goal for Step 02, not a config flip now. GA also loads on the preview page | Step 02 | — | Review tags, exclusions (previews), consent and duplicate pageviews first |
| 8 | ~~Weekly Browser QA failing~~ **Fixed** (62/62); separate commit. Remaining: Escape does not dismiss a keyboard-opened desktop dropdown (WCAG 1.4.13); `search-test` 13/14 | P2 | Decide whether to add Escape handling for `:focus-within` dropdowns | Small `site.js` change, own PR |
| 9 | "(2026 Guide)" in two titles; Cloudflare `/404` returns 200 (noindex); 28 length advisories | P2 | Wording decision | Editorial |
| 10 | 25 content pages with ≤2 contextual inbound links (10 generated guides with exactly one); utility pages and the sponsored post deliberately excluded | P2 | — | Step 04 (internal linking), not mass-inserted here |
| 11 | Previews are unlisted, not private (public repo, HTTP 200) | P2 (no confidential content found) | If needed, Cloudflare Access on `/preview/*`; keep confidential material out of the repo | — |

*Superseded by the final review:* the first pass reported no urgent time-sensitive claim. The Trimbakeshwar temple closure (item 0) was found when the final review asked for an official-notice check. The Dugarwadi and Harihar closure pages remain sourced, dated and conservatively worded.

## 5. Release checklist, rollback and commit message

**Release:** see OWNER-CHECKLIST A and B. In short: approve, commit, push, PR, CI green, merge, deploy, run Verify live site, spot-check 3 pages,
resubmit the sitemap in GSC, and inspect the priority URLs.

**Rollback (only these changes, no unrelated work touched):** `git revert <step-01 commit>` on `main` and redeploy. Each change is also independently reversible:

| Change | Revert by | Side effects of reverting |
|---|---|---|
| Author entity | restore `author_id()` / `article_ld()` in `nt/aeo.py`, `build-about-pages.py`, `test_news.py` | The `@id` name conflict returns |
| Destination Article images | drop the `og_img(dest)` argument in `build-destinations.py` | none |
| Kumbh band loading | restore `loading="lazy"` on all three in `apply-kumbh.py` | none |
| Search fallback | remove the `add_unlisted_pages(...)` call | 32 pages leave site search; the new seo-check rule then fails (remove it too) |
| seo-check rules and robots-meta fix | revert `seo-check.py` | regressions go unguarded |

No URL, redirect, robots rule, sitemap entry, `_headers` rule, analytics tag, affiliate or monetisation element was added or removed, so a revert cannot strand a URL.

Final-review additions to the rollback list: **listing the three guides**: remove their three `posts.json` entries (and optionally the three card
images and register rows), and the `/blog/` rule in `seo-check.py` must go too or CI fails. **Closure draft**: delete the draft record from
`data/updates.json` (it is not live; once published, expire it instead with `cms.py update expire <id> --date ...`, never delete a published record).
**QA fix**: revert commit 2 only.

**Proposed commits (nothing committed). Two commits, so test maintenance stays separate:**

Commit 1, Step 01 plus the final-review decisions. Stage exactly:

```
data/seo.json  data/updates.json  docs/IMAGE-REGISTER.md  docs/growth/step-01/
tools/apply-kumbh.py  tools/apply-seo.py  tools/build-about-pages.py  tools/build-destinations.py  tools/build-search.py
tools/dest_extra/igatpuri.py  tools/dest_extra/panchavati.py  tools/dest_extra/sula_vineyards.py  tools/dest_extra/trimbakeshwar.py
tools/nt/aeo.py  tools/seo-check.py  tools/seo_public_audit.py  tools/tests/test_crawl_foundation.py  tools/tests/test_news.py
nashiktourism/  (122 rebuilt files + 3 new card images; regenerate with python3 tools/build-all.py before staging)
```

```
Step 01 SEO/AEO foundation: entity identity, article images, LCP, search and guide-index coverage, crawl checks

- JSON-LD: articles credit the editorial team as its own Organization node
  (#editorial-team, parentOrganization #organization) instead of a second
  name on the site Organization's @id; declared on /about/editorial-team/
- Article image on the four destination guides (their own hero/og:image)
- Kumbh band: first image (in the first mobile viewport, LCP on several
  guides) no longer lazy-loaded
- Site search indexes every indexable page from its own title and
  description (32 were missing); paid posts and noindex pages excluded
- /blog/: list dharamshalas, hotels-near-trimbakeshwar and
  igatpuri-vs-bhandardara (posts.json, card crops from their own heroes)
- apply-seo: an explicit og:image:alt is no longer lost when a guide is in
  posts.json (operator precedence)
- seo-check: evaluate every robots meta (an earlier noindex was ignored),
  plus sitemap, robots, preview, redirect, og:url, share-image, @id-name,
  Article-image, guide-index and search-coverage rules
- data: draft (not live) update on the Trimbakeshwar temple closure,
  5 Dec 2026 to 31 Jan 2027, awaiting a named approver
- tests: test_crawl_foundation.py; test_news expects the editorial-team
  author and no longer requires a page for draft updates
- docs/growth/step-01: report, URL inventory, owner checklist
```

Commit 2, test maintenance only. Stage exactly `tools/qa/interactions.js`:

```
QA: derive guide-filter counts from posts.json; test the desktop dropdown as shipped

The weekly Browser QA failed on stale counts (18 guides, Kumbh 9) and on a
click on the menu chevron, which the design hides at every width where the
desktop bar exists. Counts now come from posts.json plus live sponsored
posts; the dropdown is tested on keyboard focus and hover. 62/62 pass.
```

Both messages end with the session's attribution lines when committed. Nothing is committed, pushed or deployed until the owner approves.

## 6. Handoff for Step 02 (analytics): facts only, nothing implemented

- **Provider:** GA4, measurement ID `G-H04PTE8QL1`, hard-coded in `tools/chrome.py` (`GA`), loaded `async` at the end of the body by `apply-chrome.py`
  and `pagekit.render()` (`ga_enabled()` returns True). On 122 of 144 pages. **Missing on 22 legacy pages** (most older Kumbh guides, the Ramkund guide,
  `/blog/`, `/about/`, `/contact/`, `/disclaimer/`; the embed is excluded on purpose). The switch is `data/site-config.json > analytics.sitewide` (false).
- **Optional cookieless analytics:** Plausible (`NT_PLAUSIBLE_DOMAIN`) and the Cloudflare Web Analytics beacon (`NT_CF_BEACON_TOKEN`), emitted by
  `nt/aeo.analytics_head()` only when set. CI passes them through as repository variables. Whether they are set is not visible from the repo.
- **Consent:** there is no consent banner or consent mode. GA loads on page load. `/privacy/` ("Analytics and cookies") says the site uses Google Analytics
  and a session setting for the dismissed Kumbh bar. The trip-enquiry form has an explicit consent checkbox for sharing with partners. Any consent-mode
  decision is legal/owner territory for Step 02.
- **Event hooks already in `site.js`** (`gtag('event', …)`, no personal data): `accommodation_click` (any `rel=sponsored` link), `destination_click`,
  `itinerary_click`, `event_click`, explicit `data-track` / `data-track-item` links, `search` and `search_result_click` (`NTSearch.track`), and the
  **`ai_referral`** event with an `ai_source` parameter and an `ai_referrer` user property for visits from ChatGPT, Perplexity, Gemini, Claude, Copilot
  and others (also matched via `utm_source`). GSC-HANDOFF describes the GA4 "AI referral" channel-group regex.
- **Exports available to Claude:** none. GA4 acquisition and landing-page exports are not in the repo. Mark them unavailable until the owner supplies them.
- **Gaps for Step 02:** GA4 coverage on the 22 pages; no consent mode; no sponsor/affiliate conversion definitions in GA4 (the events exist, but key events
  and conversions are configured in GA4, not the repo); `monetization.json > audienceStats` is empty by design until real figures exist; whether the
  enquiry form (`NT_ENQUIRY_FORM_ACTION`) and the sign-up provider are configured is not visible from the repo.

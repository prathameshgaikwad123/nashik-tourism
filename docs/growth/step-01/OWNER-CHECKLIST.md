# Step 01: owner checklist (deploy, Search Console, Bing)

For the site owner. Nothing here needs a credential in the repository, a DNS change or a paid service.
Claude has **not** committed, pushed, deployed, submitted a sitemap or requested indexing. Tick each box yourself.
Search Console is the authority for what Google has indexed; nothing in this repo can prove indexation.

## 0. Urgent, can be done today and separately from the release

- [ ] **Trimbakeshwar temple is closed to all devotees from 5 Dec 2026 to 31 Jan 2027.** The official notice is on https://www.trimbakeshwartrust.com/
      (Shri Trimbakeshwar Devasthan Trust, citing the Nashik Collector's order of 2 Dec 2026). The site does not say this yet.
      Claude prepared it as a **draft** update; nothing is live. A named editor reads the notice, then runs:

```bash
python3 tools/cms.py update publish 2026-12-14-trimbakeshwar-temple-closed-to-devotees-until-31 --approved-by "<editor name>" --verified
```

```bash
python3 tools/build-all.py
```

      Then commit, push and deploy as usual. Once live it shows on the Trimbakeshwar guide, the home page, `/updates/`, `/nashik-now/` and the Kumbh hub,
      and it expires on its own after 31 Jan 2027. If the Trust changes the dates, edit the record with `tools/cms.py` before publishing.
      Tested in a dry run (published, built, checked, restored byte-exact). Claude did not publish it: the site's risk policy requires a named human approver.

## A. Review and release (in this order)

- [ ] Read `docs/growth/step-01/REPORT.md` (section 0 first, then 3 and 5) and review the diff on branch `claude/dazzling-ptolemy-u8c34j`.
- [ ] Owner decisions already applied: three guides listed on `/blog/` (decision 1); sitewide GA4 deferred to Step 02 (decision 3); Browser QA fixed (decision 5).
      Still yours: the overlap pairs, once query-to-page GSC data exists (decision 2), and the editorial items in E.
- [ ] Approve the **two commits** in REPORT section 5 (Step 01, then QA test maintenance). Claude commits and pushes only after you say so.
- [ ] Merge the pull request to `main`. The host (Cloudflare Pages) deploys `nashiktourism/`. CI (`.github/workflows/ci.yml`) must be green first:
      unit tests, `validate-data.py`, `build-all.py`, `check-redirects.py`, `seo-check.py`.
- [ ] About 3 minutes after the merge, the IndexNow workflow pings Bing for the changed URLs on its own. Check it ran:
      GitHub > Actions > IndexNow (green).

## B. Confirm the live site after the deploy (5 minutes)

- [ ] GitHub > Actions > **Verify live site** > Run workflow (or locally: `python3 tools/verify-live.py`). Expect `0 failure(s)`.
      It checks every sitemap URL returns 200, every redirect 301 -> 200, www -> apex, deliberate 404s, robots.txt, llms files and the IndexNow key.
- [ ] Spot-check that the release is live (view source):
  - [ ] `https://nashiktourism.com/blog/ramkund-ghat-nashik-guide/` contains `"@id": "https://nashiktourism.com/#editorial-team"`.
  - [ ] `https://nashiktourism.com/search/` lists "Pune to Trimbakeshwar" under Guides.
  - [ ] `https://nashiktourism.com/blog/kumbh-mela-2027-all-snan-dates/`: the first image in the "two Kumbh sites" band has no `loading="lazy"`.
  - [ ] `https://nashiktourism.com/blog/` says "87 guides" (or more) and shows the dharamshalas, hotels-near-Trimbakeshwar and Igatpuri vs Bhandardara cards.
- [ ] GitHub > Actions > **Browser QA** > Run workflow once. Expect `interactions.js` 62/62. `search-test.js` still has one known ranking failure (REPORT section 1).
- [ ] Optional second crawl of production (read-only, rate-limited), to compare with the pre-change crawl in `reports/step-01/before-prod/`:

```bash
python3 tools/seo_public_audit.py --base https://nashiktourism.com --out reports/step-01/after-prod --url-file reports/step-01/all-routes.txt --max-pages 250 --delay 0.5
```

- [ ] Optional: paste the Article JSON-LD of one guide into the Rich Results Test (https://search.google.com/test/rich-results) and confirm
      "Article" is detected with no errors. Breadcrumbs should still be valid.

## C. Google Search Console (property already exists; reuse it)

The historical figures in `GSC-HANDOFF.md` (90 days to 19 Nov 2026: 342 clicks, 89K impressions, 0.4% CTR, average position 7.9) are **historical**.
Do not compare them with anything until you export fresh data.

1. [ ] **Exports, before anything else** (keep them private and outside git; `reports/` is git-ignored if you want them on disk):
   - [ ] Performance > Search results > last **28 days compared with the previous 28 days**: Queries, Pages, Countries, Devices, Dates (CSV).
   - [ ] Performance > Search results > last **3 months**: Queries and Pages (CSV).
   - [ ] **Query-to-page data** for the overlap pairs (REPORT section 4, item 6): Performance > add a **Page** filter for each URL of a pair > Queries tab > export.
         Separate property-level Queries and Pages exports cannot show whether two pages compete for the same query. Keep 14 Dec 2026 as the baseline date.
   - [ ] Indexing > Pages: the chart, plus "Why pages aren't indexed" **with the example URLs for each reason**. You reported 14 "Excluded by noindex",
         9 "Crawled – currently not indexed" and 5 "Not found (404)". Claude has not seen those URLs; export them so each can be checked against the inventory (step 4).
   - [ ] Indexing > Sitemaps: status, last read date, discovered URL count.
   - [ ] Links (top linked pages, internal and external), Core Web Vitals (mobile and desktop), Security & Manual actions (expect "No issues").
   - [ ] If Search Console shows an AI Mode or AI Overviews report for your property, export it too. If it does not, write "not available".
2. [ ] **Sitemap**: Indexing > Sitemaps. `https://nashiktourism.com/sitemap.xml` should already be submitted; resubmit it after the deploy.
       Expect "Success" and **140** discovered URLs (the build's current count; it changes as guides are added). Submission does not guarantee indexing.
3. [ ] **URL Inspection > Test live URL**, then **Request indexing** only where the live test passes. The daily quota is small, so spread these over 2 to 3 days:
   1. `https://nashiktourism.com/blog/trimbakeshwar-to-nashik-distance-route/` (the main ranking page)
   2. `https://nashiktourism.com/kumbh-mela-2027/`
   3. `https://nashiktourism.com/blog/kumbh-mela-2027-all-snan-dates/` (band image change, mobile LCP)
   4. `https://nashiktourism.com/discover-nashik/trimbakeshwar/` (Article image added)
   5. `https://nashiktourism.com/discover-nashik/panchavati/`, `/discover-nashik/igatpuri/`, `/discover-nashik/sula-vineyards/` (Article image added)
   6. `https://nashiktourism.com/about/editorial-team/` (now declares the author entity)
   7. The newest guides that Search Console reports as "Discovered" or "Crawled – currently not indexed", if any (batches 08 to 10 went live on 14 Dec 2026).
   8. `https://nashiktourism.com/blog/` (three guides added) and, after the closure notice is published, `https://nashiktourism.com/discover-nashik/trimbakeshwar/`.
   Do **not** use the Indexing API, paid indexing services or mass requests.
4. [ ] **Indexing > Pages**: for each "not indexed" reason, compare the example URLs with `docs/growth/step-01/URL-INVENTORY.csv`:
   - "Excluded by noindex" should contain only `/search/`, `/kumbh-mela-2027/stay-directory/` and `/embed/kumbh-2027-dates/` (intentional), possibly `/404`,
     and old `/preview/...` addresses. With 14 reported, some are probably variants of these (`?q=` search URLs, `http://` or `www.` forms). Compare the exact
     URLs; do not apply a blanket fix.
   - "Crawled – currently not indexed" (9 reported): check each URL's `review_flags` in the inventory (weak internal linking, overlap). Do not request indexing in bulk.
   - "Page with redirect" should contain only the redirect rows in the inventory, plus `http://` and `www.` variants. These are fine.
   - "Not found (404)" should contain only junk URLs. If a real URL appears there, send it to Claude Code with the URL and date.
   - "Duplicate, Google chose different canonical" is worth reading closely: check it against the overlap flags in the inventory (`review_flags` column).
5. [ ] **Enhancements**: Breadcrumbs (valid), Events (5 valid expected; the Kumbh dates are verified), Articles. Note any new warnings.
6. [ ] **Weekly (10 minutes, allowing for 2 to 3 days of reporting lag)**: Pages report trend, Sitemaps read date, Performance for the distance hub,
       Kumbh hub and e-pass page, plus any new "not indexed" reasons. **Monthly**: the AI citation check in `docs/aeo-tracking.md`.
7. [ ] **After the release, compare like with like**: organic clicks, impressions, CTR and position over **comparable 28-day periods** (the 28 days after
       deploy vs the 28 days before 14 Dec 2026). Expect no instant ranking change, and do not read "submitted" as "indexed".

## D. Bing Webmaster Tools (feeds ChatGPT search and Copilot)

- [ ] If the site is not added yet: add it, get the meta verification code, set the repository variable `NT_MSVALIDATE` (Settings > Secrets and variables > Actions > Variables),
      and let CI or the daily build rebuild. Or import the site from Search Console.
- [ ] Submit `https://nashiktourism.com/sitemap.xml`. In the IndexNow section, confirm the submissions from the GitHub workflow are accepted.

## E. Editorial items surfaced in Step 01 (for the editor, not Search Console)

- [ ] **Re-verify the six Kumbh dates.** In `reports/content-health.md` they are 22 days past their 14-day freshness window. On 14 Dec 2026 the official FAQ
      (https://simhasthamahakumbh.maharashtra.gov.in/faqs) was reachable and still listed the same six dates. Claude did **not** change any status or date.
      A named editor runs, for each date: `python3 tools/cms.py fact verify kumbh.snan.1 --verified-by "<editor name>" --source-url https://simhasthamahakumbh.maharashtra.gov.in/faqs`
- [ ] 14 other facts are past their freshness window (list in `reports/content-health.md`). This is Step 03 work.
- [ ] The titles of `/discover-nashik/` and `/blog/is-nashik-worth-visiting/` say "(2026 Guide)". Decide on the wording before 1 Jan 2027.
- [x] ~~Fix the weekly Browser QA workflow~~: done in the final review (commit 2).
- [ ] Confirm the Trust's URL in `data/sources.json` (`trimbakeshwar-devasthan`, currently `to_be_confirmed`; the site found is https://www.trimbakeshwartrust.com/).
- [ ] **Harihar Fort**: the only official item is the forest order of 19 Aug 2026 (closed until further notice). A Dec 2026 travel blog says "open". Ask the
      Trimbakeshwar forest range office; until there is an official reopening notice, the site wording stays.
- [ ] Decide whether a keyboard-opened desktop dropdown should close on Escape (WCAG 1.4.13; currently only moving focus closes it).
- [ ] Previews are **unlisted, not private**: anyone with the URL can open `/preview/...`, and the GitHub repository is public. If a sponsor preview must be private,
      put Cloudflare Access on `/preview/*`. Never commit contracts, prices or contact details to this repository.

## F. Rollback (only the Step 01 changes)

If something looks wrong after the deploy, revert the Step 01 commit (and/or the QA commit) on `main` (`git revert <commit>`) and let the host redeploy.
Once the closure notice has been published, never delete it: expire it with `python3 tools/cms.py update expire <id> --date <YYYY-MM-DD>`.
No URL, redirect, robots rule or sitemap entry was added or removed, so a revert cannot strand a URL. See REPORT section 5 for the per-change rollback list.

# Organic visibility sprint — 16 December 2026

Goal: top-ten organic positions for valuable queries, sustainable 50,000 monthly visitors and ₹1 crore gross revenue by end 2027. No paid marketing. Eligibility is not a promise of placement.

## Evidence and decisions

- Base main commit: f75d9e89b9d4955b4a5eda41771b83f24b344e02. PRs #90, #93, #95–102 and issue #103 cover existing SEO, QA, advertising and transport work; do not duplicate.
- Discover: robots meta max-image-preview:large and article image metadata exist; update images validated at 1200px minimum. Actual image fetchability, rights and Discover impressions still need checking. Google recommends relevant, high-quality images: https://developers.google.com/search/docs/appearance/google-discover
- News: dedicated update URLs, NewsArticle markup, bylines, sources and published/modified timestamps exist; two entries in committed update feed. Existing flag intentionally disables news sitemap until frequent reporting; keep off for now. News inclusion is automatic consideration, not a Publisher Center application: https://support.google.com/news/publisher-center/answer/15898024 and https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap
- AEO/GEO: existing answer cards, structured facts, canonical HTML, hreflang and llms files. No AI-only duplicate pages or invented special schema. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Crawler policy: committed robots allows OAI-SearchBot, Bingbot, Googlebot, PerplexityBot and other agents. This is not proof of deployed CDN access. Check actual requests and published bot IPs: https://developers.openai.com/api/docs/bots
- Existing Atom and JSON feeds had modified dates before published dates for timed publications with day-only verification. Align both feeds with canonical NewsArticle timestamps; add regression checks. Preserve published dates, source attribution and URLs.
- Google Favorites: use official no-JS deeplink on updates hub only, no new script or performance overhead. Label is a discovery action, not a promise of eligibility. Owner should confirm domain appears in signed-in Google Favorites before merge. https://developers.google.com/search/docs/appearance/favorites and https://developers.google.com/search/blog/2026/12/the-ai-search-conversation
- Public search snapshots of homepage and /updates/ found; direct live robots and current feed HTTP fetch unavailable in this session; container DNS blocked. CI and live checks are required, not inferred. No current private GSC/GA4/Bing data inspected.

## Next owner actions
1. Signed-in Google Favorites: https://www.google.com/preferences/favorites?q=nashiktourism.com — verify the domain can be selected; if not, remove link before merge.
2. Search Console: check AI performance / query groups, Discover and News reports if available; link supported existing Instagram property if eligible, and export 28-day page/query data. Check AI inclusion controls; do not alter blindly.
3. Bing Webmaster Tools: export AI Performance cited URLs/topics and organic page/query data where available. https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/
4. Cloudflare: confirm no WAF or bot challenge for verified search crawlers and that deployed robots matches repository. Do not disable security indiscriminately.
5. Publish original, timely verified local updates and unique transport data (issue #103); share useful material on existing social channels, without spamming. Measure real search impressions, clicks, citations, enquiries and revenue before further UI work. No paid placement or links.

## Validation
Source and committed feed artifacts updated together. Added feed timestamp regression test and Favorites link assertion. Full build, generated-file sync, unit tests and browser QA must pass before merge; no production deployment authorized. 

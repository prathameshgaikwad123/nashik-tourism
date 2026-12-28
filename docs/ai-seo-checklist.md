# AI SEO checklist: the 11 terms, and whether we do them

For every AI assistant (Claude, ChatGPT/Codex) and editor working on NashikTourism.com. AI SEO means getting the site found and named by AI search.

Source of the list: [Instagram reel by technicallyhash](https://www.instagram.com/reel/DhcuEvLu8CJ/), 27 Dec 2026. Taken from the reel's **written caption**; the spoken audio was not transcribed.
The definitions are the reel's. The rules are ours, limited by Google's [AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
and [spam policies](https://developers.google.com/search/docs/essentials/spam-policies). Where the reel and Google differ, follow Google.

Status is from the built site and this repository on 27 Dec 2026 (145 indexable pages). Update a status only with evidence.

| # | Term | What it means | Are we doing it? | Rule to follow |
|---|---|---|---|---|
| 1 | Query fan-outs | AI splits one question into several searches | **Yes.** Question-style H2s on 123 pages; 30 test prompts in `docs/aeo-tracking.md` | Answer the likely follow-ups (distance, time, cost, dates, how to reach) on the page that owns the topic. Never make a page per wording: Google treats that as scaled content abuse when done to manipulate rankings |
| 2 | Schema optimization | Machine-readable labels in the page code | **Yes.** JSON-LD on all 145 pages, checked by `tools/seo-check.py` | Schema must match visible, sourced text. Google needs no special schema for AI answers, so do not add types "for AI" |
| 3 | OBLs (outbound links) | Links from our pages to other sites | **Yes.** 134 pages link out from the main content, most often to government sites. The other 11 are mainly about, policy and index pages | Link each important claim to its source, official first. Sponsored links keep `rel="sponsored nofollow"` |
| 4 | Entity stacking | Same business facts everywhere online | **Partly.** One Organization name in our schema, with Facebook and Instagram in `sameAs`. Profiles on other sites have not been checked | Always "NashikTourism.com", described as independent and not an official body. Add a profile to `data/seo.json` only when the owner confirms it |
| 5 | Non-branded mentions | AI names us when the user did not | **Partly measured.** First check, 28 Dec 2026: cited in 13 of 46 valid checks (10 of the 30 prompts); ChatGPT 0 of 10 | Run the monthly check and fill the log. Never buy or fake mentions |
| 6 | Citation seed sites | Sites AI cites again and again | **Not yet.** The log now shows which sites are cited (official Simhastha portal, TripSaffron, Home Cab Booking and several Kumbh sites); no work to earn a place on them has started | Build the list from our own log, then earn a place with useful, accurate information. No spam posting |
| 7 | Semantic content networks | Linked pages covering a topic in depth | **Yes.** Kumbh, Trimbakeshwar, transport and destination pages interlink; 138 pages link to the Kumbh hub | Link every new page to and from its hub with descriptive text. Check with `python3 tools/internal-links.py` |
| 8 | Passage optimization | A section that answers one question on its own | **Yes.** Quick-answer blocks on 116 pages; FAQ schema on 114 | Put the answer first and name the place or event instead of "it". Do not chop text into tiny pieces: Google says that is not needed |
| 9 | Semantic triples | A fact as subject, verb, object | **Partly.** Used in quick answers and key facts; not measured across the site | State key facts in one plain sentence, e.g. "The first Amrut Snan is on 2 August 2027." Keep the status and source with it |
| 10 | Third-party listicles | "Best of" lists on other sites that feature us | **Not yet.** No outreach or placements recorded in this repository | Owner task. Offer real value such as the date table, distance data or `/press/`. Paid placements must be disclosed and use sponsored or nofollow links |
| 11 | Press syndication | One press release on many news sites | **Not yet.** `/press/` exists but has no contact email (`data/press.json`) | Owner task. Only for real news with verified facts. No keyword-stuffed links: Google lists them as link spam |

## Before finishing any content task

1. Does the page answer the main question and its obvious follow-ups?
2. Does each key section make sense if quoted alone?
3. Does every important fact have a source and an honest status?
4. Does the page link to and from its hub, without duplicating an existing page?
5. Does the schema match what the reader sees?

In the task summary, say which of the 11 the change touched, and "not applicable" where none apply. Do not claim better rankings or citations without data.

## Open owner actions

- [ ] Finish the December check in `docs/aeo-tracking.md`: 20 prompts not run, and 3 Claude answers to repeat with web search (terms 5 and 6).
- [x] In Search Console, confirm the site is included in "Search generative AI features" (seen as "Include" on 28 Dec 2026). Google requires this for its AI features.
- [ ] Check that the name and description match on Facebook, Instagram and any other profile (term 4).
- [ ] Supply a press email for `data/press.json` (term 11), then decide whether to do outreach (term 10).

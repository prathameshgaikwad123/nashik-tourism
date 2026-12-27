#!/usr/bin/env python3
"""
Build /about/editorial-team/ (who writes the guides and how they are researched and checked;
no personal names appear anywhere on the site) and /advertise/.

/advertise/ renders audience statistics only when they are filled in
data/monetization.json; nothing is hard-coded here.

    python3 tools/build-about-pages.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import aeo, pagekit, store  # noqa: E402
from nt.paths import DATA, SITE  # noqa: E402
from nt.render import esc, fmt_date  # noqa: E402

CSS = """    .doc { max-width: 760px; margin: 0 auto; padding: var(--s-10) var(--gutter) var(--s-16); }
    .doc h2 { font-family: var(--font-display); font-size: 1.25rem; font-weight:600; color: var(--ink); margin: var(--s-10) 0 var(--s-3); padding-bottom: var(--s-2); border-bottom: 2px solid var(--border); }
    .doc p, .doc li { color: var(--body-clr); line-height: var(--lh-prose); }
    .doc ul { margin: 0 0 var(--s-4) 1.3rem; }
    .doc a { color: var(--primary); text-decoration: underline; text-underline-offset: 2px; }"""


def editorial_team_page():
    a = aeo.author()
    pages = store.load("pages")["pages"]
    import json
    with open(os.path.join(pagekit.ROOT, "posts.json"), encoding="utf-8") as fh:
        posts = {"/blog/%s/" % p["slug"]: p for p in json.load(fh)}
    labels = {"/transport/nashik-road-station-to-trimbakeshwar/": "Nashik Road station to Trimbakeshwar",
              "/transport/trimbakeshwar-to-panchavati-ramkund/": "Trimbakeshwar to Panchavati and Ramkund",
              "/discover-nashik/bhandardara/": "Bhandardara guide"}
    items = []
    for path, meta in sorted(pages.items(), key=lambda kv: aeo.modified_for(kv[0], kv[1]) or "", reverse=True):
        if meta.get("template") != "article":
            continue
        title = labels.get(path) or (posts.get(path, {}).get("title") or path).split("|")[0].strip()
        items.append('<li><a href="%s">%s</a> <span class="muted">(updated %s)</span></li>' % (esc(path), esc(title), esc(fmt_date(aeo.modified_for(path, meta), short=True))))
    body = pagekit.page_head(a["name"], "How the guides on NashikTourism.com are researched, checked and updated.",
                             crumbs=[("Home", "/"), ("About", "/about/"), ("Editorial team", None)], eyebrow="About this site") + """
<section class="sec"><div class="inner"><div class="doc">
  <h2 id="who-we-are">Who writes the guides</h2>
  <p>The guides on NashikTourism.com are written and maintained by the <strong>NashikTourism.com Editorial Team</strong>. We are an independent travel and information guide to Nashik and Trimbakeshwar. We are not a government body, a temple trust, the Nashik&ndash;Trimbakeshwar Kumbh Mela Authority or an official tourism organisation, and we say so on every page.</p>
  <h2 id="how-we-research">How we research</h2>
  <ul>
    <li><strong>Official sources first.</strong> Government bodies, the Authority, the railways, MSRTC, the police and an attraction&rsquo;s own site rank above news, and news ranks above travel blogs. The full registry, by tier, is on <a href="/sources/">our sources page</a>.</li>
    <li><strong>A report is not a fact.</strong> A news report becomes a fact on this site only when an official source supports it. Until then it is labelled <em>Reported</em>.</li>
    <li><strong>We show disagreements.</strong> When sources give different figures (distances are a common case) we show all of them and label the row <em>Sources differ</em> rather than picking one.</li>
  </ul>
  <h2 id="how-we-verify">How we verify</h2>
  <p>Every claim that matters carries its own status: <strong>Verified</strong> (an editor read the cited source and it supports the claim, with the date), <strong>Reported</strong>, <strong>Sources differ</strong> or <strong>Check before you go</strong>. Anything that could hurt a traveller if it were wrong needs a named human approver before it is published. The rules are on the <a href="/editorial-policy/">editorial policy</a> page and are enforced by the site&rsquo;s build, not just stated.</p>
  <h2 id="how-we-update">How we keep guides current</h2>
  <p>Each guide shows a <em>Last updated</em> date and a <em>Last verified</em> date. Time-sensitive notices expire and move to the <a href="/updates/archive/">archive</a>. Changes are logged on each page&rsquo;s change history.</p>
  <h2 id="sponsored-content">Sponsored content</h2>
  <p>Sponsored content is always labelled, links in it use <code>rel="sponsored nofollow"</code>, sponsors have no control over facts, and a sponsored page is never marked Verified. See the <a href="/editorial-policy/#sponsored">sponsored-content policy</a>.</p>
  <h2 id="guides">Guides maintained by the team</h2>
  <ul>%(items)s</ul>
  <h2 id="contact">Corrections and contact</h2>
  <p>Found a mistake or an out-of-date figure? <a href="/contact/?topic=content">Tell us</a>, with the official source if you have it. Corrections are logged on the <a href="/editorial-policy/#corrections">editorial policy page</a>.</p>
</div></div></section>
""" % {"items": "".join(items)}
    # pagekit already emits this page's AboutPage node (same @id, named after the title); this only adds what it is about, so the
    # one @id does not carry two names. The editorial team (every article's author) is declared here, linked to its parent Organization.
    ld = [{"@type": "AboutPage", "@id": SITE + a["path"] + "#webpage", "about": {"@id": aeo.author_id()}},
          aeo.author_ld(), aeo.organization_ld()]
    html = pagekit.render(a["path"], "Editorial team: how NashikTourism.com researches and verifies",
                          "See how the NashikTourism.com editorial team checks official sources, labels unconfirmed travel details and records corrections.",
                          body, crumbs=[("Home", "/"), ("About", "/about/"), ("Editorial team", a["path"])], css=CSS, jsonld=ld, raw_title=True,
                          page_type="AboutPage")
    pagekit.write(a["path"], html)


def badge_html():
    """Copy-paste snippets: one per listing in data/listings.json, or a template until the first listing exists."""
    def snippet(lid):
        return ('<a href="%s/kumbh-mela-2027/stay-directory/#l-%s"><img src="%s/img/badge/listed-on-nashiktourism.svg" '
                'alt="Listed on NashikTourism.com" width="220" height="56"></a>') % (SITE, lid, SITE)
    with open(os.path.join(DATA, "listings.json"), encoding="utf-8") as fh:
        listings = json.load(fh)["listings"]
    if not listings:
        return ('<p>Your snippet is issued with your listing, with your listing id in the link. The directory is not live yet, so the link will point to a page that is not indexed until it holds at least five listings. Template:</p>'
                '<pre class="embed-code"><code>%s</code></pre>' % esc(snippet("YOUR-LISTING-ID")))
    return "".join('<h3>%s</h3><pre class="embed-code"><code>%s</code></pre>' % (esc(l["name"]), esc(snippet(l["id"]))) for l in listings)


ADVERTISE_CSS = """
    #main > .page-head h1 { max-width: 28ch; }
    #main > .page-head .ph-lede { max-width: 70ch; }
    #main > .page-head .signup-row { margin-top: var(--s-5); }
    #main > .page-head .hero-meta { margin-top: var(--s-4); font-size: 0.90rem; color: var(--on-dark); }
    .advertise-page .sec { padding: var(--s-8) var(--gutter); }
    .advertise-page .sec-title { font-size: clamp(1.35rem, 4vw, 1.8rem); }
    .advertise-page .sec-sub { margin-bottom: var(--s-4); max-width: 76ch; }
    .advertise-page .adv-grid { grid-template-columns: repeat(auto-fit, minmax(min(100%, 15rem), 1fr)); gap: var(--s-3); margin: var(--s-3) 0 0; }
    .advertise-page .adv-card h3 { line-height: 1.35; }
    .advertise-page .adv-card p { color: var(--body-clr); line-height: var(--lh-body); }
    .advertise-page .mini { display: block; margin-bottom: var(--s-1); color: var(--muted); font-size: 0.90rem; font-weight:600; }
    .advertise-page .offer { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr); gap: var(--s-6); align-items: center; background: var(--primary); border-radius: var(--r-lg); padding: var(--s-6); color: var(--white); margin-top: var(--s-4); }
    .advertise-page .offer h3 { font-family: var(--font-display); font-size: 1.35rem; color: var(--white); margin: var(--s-1) 0 var(--s-2); }
    .advertise-page .offer p { color: var(--on-dark); font-size: 0.94rem; line-height: 1.55; }
    .advertise-page .offer .mini { color: var(--accent-warm); }
    .advertise-page .offer .btn { margin-top: var(--s-3); }
    .advertise-page .offer ul { padding-left: 1.2rem; font-size: 0.90rem; line-height: 1.6; }
    .advertise-page .offer li { margin: var(--s-1) 0; }
    .advertise-page .offer :focus-visible, .advertise-page .signup-block :focus-visible { outline-color: var(--focus); }
    .advertise-page .split { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--s-6); }
    .advertise-page .compact-note { font-size: 0.88rem; color: var(--stone-ink); margin-top: var(--s-3); line-height: 1.6; }
    .advertise-page .audience-list { list-style: none; padding: 0; margin: var(--s-3) 0; }
    .advertise-page .audience-list li { padding: var(--s-2) 0; border-bottom: 1px solid var(--border); font-size: 0.93rem; }
    .advertise-page .audience-list strong { display: block; color: var(--ink); }
    .advertise-page .report { min-width: 0; background: var(--white); border: 1px solid var(--border); border-radius: var(--r-lg); padding: var(--s-5); }
    .advertise-page .report h3 { font-family: var(--font-display); font-size: 1.05rem; margin-bottom: var(--s-2); }
    .advertise-page .report p, .advertise-page .report li { font-size: 0.92rem; }
    .advertise-page .report ul { padding-left: 1.2rem; margin: var(--s-2) 0; }
    .advertise-page .report li { margin: var(--s-1) 0; }
    .advertise-page .report a, .advertise-page .faq a { color: var(--primary); text-decoration: underline; text-underline-offset: 2px; }
    .advertise-page .report > a { display: inline-block; padding-block: var(--s-3); }
    .advertise-page .adv-audience-stats { margin-top: var(--s-3); }
    .advertise-page .adv-stats { grid-template-columns: repeat(auto-fit, minmax(min(100%, 10rem), 1fr)); }
    .advertise-page .property { border-top: 1px solid var(--border); padding-top: var(--s-4); margin-top: var(--s-5); display: flex; align-items: center; justify-content: space-between; gap: var(--s-5); }
    .advertise-page .property h3 { font-family: var(--font-display); font-size: 1.05rem; margin-bottom: var(--s-1); }
    .advertise-page .property p { font-size: 0.92rem; max-width: 72ch; }
    .advertise-page .property .btn { flex-shrink: 0; }
    .advertise-page .steps { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--s-3); margin-top: var(--s-4); }
    .advertise-page .stepno { display: block; font-weight:600; font-size: 0.90rem; color: var(--primary); margin-bottom: var(--s-1); }
    .advertise-page .signup-block { margin: var(--s-4) 0 0; }
    .advertise-page .signup-block h2 { font-size: 1.35rem; color: var(--white); }
    .advertise-page .faq { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); align-items: start; gap: 0 var(--s-6); }
    .advertise-page .faq details { border-bottom: 1px solid var(--border); padding: var(--s-3) 0; min-width: 0; }
    .advertise-page .faq summary { cursor: pointer; font-weight:600; font-size: 0.95rem; color: var(--ink); min-height: var(--tap); align-content: center; }
    .advertise-page .faq p { margin-top: var(--s-2); font-size: 0.90rem; max-width: var(--measure); }
    .advertise-page .faq .embed-code { overflow-wrap: anywhere; }
    .advertise-page [id] { scroll-margin-top: calc(var(--nav-top) + var(--s-4)); }
    @media (max-width: 760px) {
      #main > .page-head h1 { max-width: 22ch; }
      .advertise-page .offer, .advertise-page .split, .advertise-page .faq, .advertise-page .steps { grid-template-columns: minmax(0, 1fr); }
      .advertise-page .offer { gap: var(--s-3); }
      .advertise-page .property { align-items: flex-start; flex-direction: column; gap: var(--s-3); }
      .advertise-page .sec { padding-block: var(--s-6); }
    }
"""


def advertise_page():
    cfg = aeo.money()
    stats = cfg["audienceStats"]
    items = [s for s in stats.get("items", []) if s.get("value") not in (None, "")]
    if items:
        cells = "".join('<div class="adv-stat"><b>%s</b><span>%s%s%s</span></div>' % (
            esc(s["value"]), esc(s["label"]), (", " + esc(s["period"])) if s.get("period") else "",
            (" &middot; source: " + esc(s["source"])) if s.get("source") else "") for s in items)
        asof = (" As of %s." % esc(fmt_date(stats["asOf"], short=True))) if stats.get("asOf") else ""
        stats_html = '<div class="adv-stats">%s</div><p class="matrix-note">Figures supplied by the site owner from the named source.%s</p>' % (cells, asof)
    else:
        stats_html = ('<p class="placeholder-note">Tell us which visitors you want to reach and when your campaign will run. Ask for a dated audience report '
                      'with the latest available GA4 and Google Search Console figures alongside your quote.</p>')
    labels = {"kumbh-banner":"Brand awareness","sponsored-guide":"Brand storytelling","featured-listing":"Business discovery","newsletter":"Subject to launch"}
    actions = {"kumbh-banner": "Ask about banners", "sponsored-guide": "Discuss a guide",
               "featured-listing": "Ask about a listing", "newsletter": "Register interest"}
    contact = esc(cfg["advertise"]["contact"])
    fm = "".join('<article class="adv-card"><span class="mini">%s</span><h3>%s</h3><p>%s</p>'
                 '<a class="placement-link" href="%s&amp;placement=%s#contact-form">%s →</a></article>' %
                 (esc(labels.get(f["id"], "Advertising")), esc(f["name"]), esc(f["text"]),
                  contact, esc(f["id"]), esc(actions.get(f["id"], "Request details")))
                 for f in cfg["advertise"]["formats"])
    extra = """<div class="signup-row"><a class="btn btn-white" href="%(contact)s">Request a partnership proposal →</a><a class="btn btn-outline-white" href="#formats">Explore placements</a><a class="btn btn-outline-white" href="#audience">View audience data</a></div>
<p class="hero-meta">Independent travel media &nbsp; · &nbsp; Seasonal and annual campaigns &nbsp; · &nbsp; Clearly labelled advertising</p>""" % {"contact": contact}
    body = pagekit.page_head("Advertise with NashikTourism.com",
                             "<strong>Put your brand on the Nashik travel map.</strong> Reach people deciding where to stay, what to explore and how to travel &mdash; from Kumbh Mela 2027 to year-round tourism.",
                             crumbs=[("Home", "/"), ("Advertise", None)], eyebrow="Advertising & brand partnerships", extra=extra) + """
<div class="advertise-page">
<section class="sec">
<div class="inner">
<h2 class="sec-title" id="formats">Choose how your brand is seen</h2>
<p class="sec-sub">From a single campaign to a long-term presence, discuss placements that suit your audience, budget and business goals.</p>
<div class="offer">
<div><span class="mini">Flagship partnership · proposed</span>
<h3>12-month brand partnership</h3>
<p>Build a consistent presence across Nashik's travel seasons, including the Kumbh 2027 period. Request a tailored proposal for prominent placements and agreed campaign reporting.</p><a class="btn btn-white" href="%(contact)s&amp;placement=annual#contact-form">Discuss annual sponsorship →</a>
</div>
<ul>
<li>Proposed premium homepage visibility</li>
<li>Relevant travel or Kumbh page placements</li>
<li>Defined campaign period and creative requirements</li>
<li>Optional placement exclusivity, subject to agreement</li>
</ul>
</div>
<div class="adv-grid">%(formats)s</div>
<p class="compact-note">All placements are subject to availability and approval. Prices are quoted by placement, duration, season and agreed deliverables.</p>
</div>
</section>
<section class="sec sec-alt">
<div class="inner">
<div class="split">
<div>
<h2 class="sec-title" id="audience">Reach people making travel decisions</h2>
<ul class="audience-list">
<li><strong>Pilgrimage &amp; Kumbh visitors</strong> Darshan, bathing dates, stays and transport.</li>
<li><strong>Weekend &amp; leisure travellers</strong> Vineyards, resorts, heritage and hill escapes.</li>
<li><strong>Local &amp; regional explorers</strong> Events, dining, experiences and travel services.</li>
</ul>
<p class="compact-note"><strong>Relevant industries:</strong> hospitality, travel, mobility, food and beverage, retail, wellness, and suitable regional or national brands.</p>
</div>
<div class="report">
<h3>Make an informed advertising decision</h3>
<p>Ask for the latest available audience data and a campaign proposal before committing.</p>
<div class="adv-audience-stats">%(stats)s</div>
<ul>
<li>Website users and page views, where measured in GA4</li>
<li>Google search clicks and impressions from Search Console</li>
<li>Placement, dates and agreed reporting metrics</li>
</ul>
<p class="compact-note">Search impressions are not website visits. Advertising results, rankings and bookings are not guaranteed. Reporting depends on tracking availability.</p><a href="%(contact)s">Request audience data and a quote →</a>
</div>
</div>
<div class="property" id="list-your-property">
<div>
<h3>Accommodation partner? List your property.</h3>
<p>Hotels, guest houses, dharamshalas and approved tent cities may apply for the Kumbh 2027 stay directory. Each listing shows the property name, area, type and short description, with a link to its own site. Listings carry a visible <span class="sponsored-label">Sponsored</span> badge, use <code>rel="sponsored nofollow"</code> links, and never affect editorial rankings or receive Verified status. The directory stays out of search results until it has at least five sponsored listings.</p>
</div><a class="btn btn-purple" href="/contact/?topic=business_listing#contact-form">Apply for a listing →</a>
</div>
</div>
</section>
<section class="sec">
<div class="inner">
<h2 class="sec-title">From enquiry to launch</h2>
<div class="steps">
<div class="adv-card"><span class="stepno">01 / SHARE</span>
<h3>Tell us your goals</h3>
<p>Business, audience, budget and preferred dates.</p>
</div>
<div class="adv-card"><span class="stepno">02 / AGREE</span>
<h3>Review your proposal</h3>
<p>Placement, pricing, schedule, creative and reporting.</p>
</div>
<div class="adv-card"><span class="stepno">03 / LAUNCH</span>
<h3>Publish and review</h3>
<p>Approved, labelled advertising with agreed performance reporting where available.</p>
</div>
</div>
<div class="signup-block" id="contact">
<h2>Let's plan your 2027 campaign.</h2>
<p>Request available placements, current audience figures and a tailored quote — whether you are a Nashik business or a national brand.</p><a class="btn btn-white" href="%(contact)s">Request a partnership proposal →</a>
</div>
</div>
</section>
<section class="sec sec-alt">
<div class="inner">
<h2 class="sec-title">Advertising FAQs &amp; standards</h2>
<div class="faq">
<details open><summary>What does advertising cost?</summary>
<p>We quote by format, duration, season and deliverables. Request a customised proposal.</p>
</details>
<details><summary>Can I book a year-long or exclusive campaign?</summary>
<p>Annual campaigns and placement-specific exclusivity can be discussed, subject to availability and written terms.</p>
</details>
<details id="independence"><summary>How do you protect editorial independence?</summary>
<p>All sponsored content is visibly labelled with a disclosure. Paid outbound links use <code>rel="sponsored nofollow"</code>. Sponsors cannot buy rankings, change facts, preview or veto editorial coverage, or obtain Verified status. Unsafe or misleading offers, fake passes and bookings are refused.</p>
<p>Verified status is reserved for claims an editor has checked against an official source. Guides, distances and dates follow our <a href="/editorial-policy/">editorial policy</a>. See also our <a href="/editorial-policy/#sponsored">affiliate disclosure</a>.</p>
</details>
<details id="badge"><summary>Can my property display the Nashik Tourism listing badge?</summary>
<p>If your property is featured in our stay directory, you may show this badge on your own site. It is a plain, visible link to your listing; keep it as shown.</p>
<p><img alt="Listed on NashikTourism.com" height="56" loading="lazy" src="/img/badge/listed-on-nashiktourism.svg" width="220"></p>
%(badge)s</details>
</div>
</div>
</section>
</div>
""" % {"stats": stats_html, "formats": fm, "contact": contact, "badge": badge_html()}
    html = pagekit.render("/advertise/", "Advertise with NashikTourism.com",
                          "Sponsored guides, featured listings and Kumbh-season placements on an independent Nashik guide. Clear labelling, editorial independence, no unmeasured traffic claims.",
                          body, crumbs=[("Home", "/"), ("Advertise", "/advertise/")], extra_head='<link rel="stylesheet" href="/godavari/services.css" />', css=ADVERTISE_CSS, raw_title=True)
    pagekit.write("/advertise/", html)


if __name__ == "__main__":
    editorial_team_page()
    advertise_page()
    print("built /about/editorial-team/ and /advertise/")

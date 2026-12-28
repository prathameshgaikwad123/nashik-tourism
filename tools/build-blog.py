#!/usr/bin/env python3
"""
Generate /blog/ as static HTML.

WHY THIS EXISTS
---------------
The guide index used to fetch posts.json in the browser and build its cards
with a template literal. Measured with JavaScript disabled, the served page
contained 23 words, one internal link and a hidden "No articles found" block:
every one of the 22 articles, the whole category taxonomy and all the internal
linking existed only after script execution. Six posts had no inbound link
anywhere in static HTML as a direct result.

This script renders the same data — from the same posts.json — into the page at
build time. /site.js then filters the rendered cards in place rather than
creating them, so the interactive behaviour survives and the content no longer
depends on it.

Also fixed here, because they were properties of the generated markup:
  * every card image now carries width/height and a Cloudinary delivery
    transform (22 images previously had neither, and shipped as originals)
  * the page had the Kumbh guide's <title> and a doubled meta description
  * the category chips used --saffron (3.39:1) and #16a34a (2.5:1) for small
    text; they now use the AA-compliant tokens
  * the filter controls were 29 px tall with no aria-pressed and no live region

Usage:  python3 tools/build-blog.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome  # noqa: E402
import posts as P  # noqa: E402
from nt import lifecycle  # noqa: E402
from nt.pagekit import FONT_PRELOAD, THEME_META  # noqa: E402

SITE = "https://nashiktourism.com"
OUT = os.path.join(P.ROOT, "blog", "index.html")

TITLE = "Nashik Travel Guides &amp; Kumbh Mela 2027 Articles"
META = "Browse Nashik guides to temples, caves, vineyards and Kumbh Mela 2027. Compare routes, places to stay, travel costs and seasons."

# How many cards a section shows before "Show N more". Kumbh shows two desktop rows, so the paid cards in slots 5-7 stay in view.
FIRST = {"Kumbh Mela": 8}
FIRST_DEFAULT = 4

# Reading order of the sections on this page: the trip first (dates, getting there, a bed), then what to see. Every category in posts.py is listed
# (a test checks it). Short sections sit next to each other so they share a row instead of leaving a mostly empty one.
SECTION_ORDER = ["Kumbh Mela", "Travel Tips", "Hotels", "International Travel", "Travel Guide", "Planning", "Nashik Guides",
                 "Nature & Adventure", "Food & Culture", "History & Heritage", "Seasons & Events"]

# The guides most visitors need lead their section; the rest follow newest first. By date alone, the Kumbh section opened on flag ceremonies and hid
# the e-pass guide (second by clicks in GSC-HANDOFF.md) near the end.
LEAD = {
    "Kumbh Mela": ["nashik-kumbh-mela-e-pass-registration-2027", "nashik-kumbh-mela-2027-parking-shuttle-bus",
                   "nashik-kumbh-mela-for-senior-citizens-2027", "sadhugram-nashik-kumbh-mela-2027-visitor-guide"],
    "Travel Tips": ["trimbakeshwar-to-nashik-distance-route", "how-to-reach-nashik-for-kumbh-mela", "mumbai-to-nashik-train-guide", "pune-to-nashik-bus-guide"],
    "Hotels": ["where-to-stay-nashik-kumbh-mela"],
    "Travel Guide": ["is-nashik-worth-visiting", "igatpuri-vs-bhandardara", "heritage-day-trips-near-nashik", "things-to-do-nashik-at-night"],
    "Nature & Adventure": ["harihar-fort-nashik-trek-safety", "anjaneri-hills-trek-guide-nashik", "nandur-madhmeshwar-bird-sanctuary-guide", "gangapur-dam-nashik-boating-sunset"],
    "Food & Culture": ["nashik-misal-pav-food-guide", "maharashtrian-thali-nashik-food-guide", "nashik-vada-pav-sweet-sour-chutney", "nashik-chivda-local-food-souvenir"],
    "History & Heritage": ["pandavleni-caves-history-nashik", "why-nashik-wine-capital-india", "sita-gufa-nashik-ramayana-visitor-guide", "how-nashik-got-its-name-history"],
    "Seasons & Events": ["nashik-grape-harvest-season-2027", "nashik-rang-panchami-rahad-festival", "nashik-ram-rath-yatra-2027-guide", "bhandardara-fireflies-season-2027"],
}

# Real visitor questions, each answered at the top of the guide it opens. No answers here, so no fact is repeated that could go stale.
# (question, slug, Kumbh only). Kumbh-only questions drop out once the Mela has closed and the next ones move up.
QUESTIONS = [
    ("How far is Trimbakeshwar from Nashik?", "trimbakeshwar-to-nashik-distance-route", False),
    ("Do I need an e-pass for the Kumbh Mela?", "nashik-kumbh-mela-e-pass-registration-2027", True),
    ("How do I reach Nashik for the Kumbh?", "how-to-reach-nashik-for-kumbh-mela", True),
    ("Where should I stay during the Kumbh?", "where-to-stay-nashik-kumbh-mela", True),
    ("When is the Goda Aarti at Ramkund?", "ramkund-ghat-nashik-guide", False),
    ("What can I see in Nashik in 2 days?", "nashik-2-day-itinerary", False),
    ("What is the best time to visit Nashik?", "best-time-to-visit-nashik", False),
    ("Which places in Nashik are worth visiting?", "is-nashik-worth-visiting", False),
    ("Igatpuri or Bhandardara: which is better?", "igatpuri-vs-bhandardara", False),
]
QUESTIONS_SHOWN = 6

# "#main#main" outranks the shared hero and card rules in style.css, which are scoped through html:has(...).
CSS = """
    .sr-only { position:absolute; width:1px; height:1px; padding:0; margin:-1px; overflow:hidden; clip:rect(0,0,0,0); white-space:nowrap; border:0; }
    #main#main .blog-hero { padding-bottom:var(--s-8); }

    /* Search + topics. Sticky: it is a sibling of the results, not their wrapper, so it stays while they scroll. */
    .guide-bar { background:var(--cream); border-bottom:1px solid var(--guide-line); position:sticky; top:var(--stick-top); transition:top .35s ease; z-index:var(--z-sticky); }
    .guide-bar-inner { max-width:1160px; width:88%; margin:0 auto; padding:var(--s-3) 0; display:flex; align-items:center; gap:var(--s-5); }
    .guide-search { position:relative; flex:0 0 220px; }
    .guide-search input { width:100%; min-height:var(--tap); padding:0 var(--s-4) 0 2.4rem; border:1.5px solid var(--border-strong); border-radius:var(--r-pill); background:var(--white); font-family:var(--font-display); color:var(--ink); }
    .guide-search input:focus { border-color:var(--primary); }
    .guide-search svg { position:absolute; left:0.9rem; top:50%; transform:translateY(-50%); pointer-events:none; color:var(--muted); }
    .guide-bar .chips { flex:1 1 0; min-width:0; flex-wrap:wrap; gap:6px; overflow:visible; }
    .guide-bar .chip { display:inline-flex; align-items:center; gap:0.3rem; white-space:nowrap; min-height:36px; padding:0 12px; font-size:14px; }
    .guide-bar .chip .n { font-size:13px; opacity:1; font-weight:500; }

    .guides { max-width:1160px; width:88%; margin:0 auto; padding:var(--s-8) 0 var(--s-16); scroll-margin-top:calc(var(--nav-top) + 102px); }
    .guide-status { font-weight:600; color:var(--ink); margin-bottom:var(--s-5); }
    [data-filter-group]:not([data-filter-active="search"]) .guide-status { position:absolute; width:1px; height:1px; margin:-1px; overflow:hidden; clip:rect(0,0,0,0); }

    #main .guides section { padding:0; }
    #main .guides .guide-next { padding-top:var(--s-8); }

    /* Start here: the snan dates beside the questions people arrive with */
    .start { display:grid; grid-template-columns:1fr 1fr; gap:var(--s-6); margin-bottom:var(--s-12); }
    [data-filter-active] .start { grid-template-columns:1fr; margin-bottom:var(--s-8); }
    .start h2 { font-family:var(--font-display); font-size:22px; font-weight:600; letter-spacing:var(--ls-heading); color:var(--title); margin-bottom:var(--s-3); }
    .feature-band { display:flex; flex-direction:column; }
    .feature { display:flex; flex-direction:column; flex:1; background:var(--white); border:1px solid; overflow:hidden; color:inherit; text-decoration:none; }
    .feature-img { flex:1 1 200px; min-height:200px; position:relative; background:var(--light); overflow:hidden; }
    .feature-img img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }
    .feature-body { padding:var(--s-5); }
    .feature-body h3 { font-family:var(--font-display); font-size:21px; font-weight:600; line-height:1.28; letter-spacing:-.02em; color:var(--ink); margin:0 0 var(--s-2); }
    .feature-body p:not(.gmeta) { color:var(--muted-strong); font-size:16px; line-height:1.5; }
    [data-filter-active] .feature { flex-direction:row; }
    [data-filter-active] .feature-img { flex:0 0 250px; min-height:150px; }
    .asks { display:flex; flex-direction:column; }
    .asks ul { flex:1; display:grid; grid-auto-rows:1fr; list-style:none; margin:0; padding:0; border-top:1px solid var(--guide-line); }
    .asks li { display:grid; border-bottom:1px solid var(--guide-line); }
    .asks a { display:flex; align-items:center; justify-content:space-between; gap:var(--s-4); min-height:58px; padding:var(--s-2) 0; color:var(--ink); font-weight:600; font-size:17px; line-height:1.35; text-decoration:none; }
    .asks a:hover { color:var(--primary); text-decoration:underline; text-underline-offset:4px; }
    .asks a span { color:var(--saffron-deep); flex:none; }

    /* Sections. Short ones share a row; subgrid keeps their headings and cards level. */
    .guide-groups { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); column-gap:var(--s-5); }
    .guide-group { grid-column:1 / -1; display:grid; grid-template-columns:minmax(0,1fr); align-content:start; margin-bottom:var(--s-12); scroll-margin-top:calc(var(--nav-top) + 120px); }
    .guide-group[data-n="1"] { grid-column:span 1; }
    .guide-group[data-n="2"] { grid-column:span 2; }
    .guide-group[data-n="3"] { grid-column:span 3; }
    .guide-group:is([data-n="1"],[data-n="2"],[data-n="3"]) { grid-row:span 3; grid-template-rows:subgrid; }
    [data-filter-active] .guide-group { grid-column:1 / -1; grid-row:auto; grid-template-rows:none; margin-bottom:var(--s-8); }
    #main#main .guide-group > h2 { font-family:var(--font-display); font-size:24px; font-weight:600; line-height:1.25; letter-spacing:var(--ls-heading); border:0; margin:0; padding:0; }
    .guide-group > .gg-sub { color:var(--muted-strong); font-size:16px; line-height:1.45; margin:var(--s-1) 0 var(--s-4); }
    .guide-grid { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:var(--s-5); }
    .guide-group[data-n="1"] .guide-grid { grid-template-columns:minmax(0,1fr); }
    .guide-group[data-n="2"] .guide-grid { grid-template-columns:repeat(2,minmax(0,1fr)); }
    .guide-group[data-n="3"] .guide-grid { grid-template-columns:repeat(3,minmax(0,1fr)); }
    [data-filter-active] .guide-group .guide-grid { grid-template-columns:repeat(4,minmax(0,1fr)); }

    .gcard { display:flex; flex-direction:column; background:var(--white); border:1px solid; overflow:hidden; color:inherit; text-decoration:none; transition:transform var(--dur) var(--ease), box-shadow var(--dur) var(--ease); }
    .gcard-img { position:relative; background:var(--light); overflow:hidden; }
    .gcard-img img { display:block; width:100%; height:150px; object-fit:cover; }
    .gcard-body { padding:var(--s-4); display:flex; flex-direction:column; flex:1 1 auto; }
    #main#main .gcard-body h3 { font-family:var(--font-display); font-size:17px; font-weight:600; line-height:1.32; letter-spacing:-.01em; color:var(--ink); margin:0; }
    .gcard-body > p:not(.gmeta) { margin-top:var(--s-2); color:var(--muted-strong); font-size:15px; line-height:1.45; display:-webkit-box; -webkit-line-clamp:3; -webkit-box-orient:vertical; overflow:hidden; }
    .gmeta { order:9; margin-top:auto; padding-top:var(--s-3); font-family:var(--font-display); font-size:14px; font-weight:500; color:var(--muted-strong); }
    .feature .gmeta { padding-top:var(--s-3); }
    .rlink { color:var(--primary); font-weight:600; }
    @media(hover:hover){
      .gcard:hover, .feature:hover { transform:translateY(-3px); box-shadow:var(--sh-3); }
      .gcard:hover h3, .feature:hover h3 { text-decoration:underline; text-decoration-thickness:1px; text-underline-offset:3px; }
    }
    @media(prefers-reduced-motion:reduce){ .gcard:hover, .feature:hover { transform:none; } }
    .gcard-spons { border:2px solid #E8731A !important; background:#FFF6DA; }
    .gcard-spons .gcard-body h3 { color:#3b2a00; }
    .gcard-spons .gcard-img img { object-position:50% 12%; }
    .spons-badge { position:absolute; z-index:1; bottom:8px; left:8px; box-shadow:0 1px 3px rgba(0,0,0,.25); }

    /* Folded cards are always in the HTML. They fold only when scripts run, and never while filtering or when a link lands on the section. */
    .guide-more { display:none; }
    .js [data-filter-group]:not([data-filter-active]) .guide-group:not(.is-open):not(:target) .gcard[data-extra] { display:none; }
    .js [data-filter-group]:not([data-filter-active]) .guide-group:not(.is-open):not(:target) .guide-more {
      display:inline-flex; align-items:center; justify-content:center; justify-self:start; min-height:var(--tap); margin-top:var(--s-4); padding:0 var(--s-5);
      border:1.5px solid var(--border-strong); border-radius:14px; background:var(--white); color:var(--primary); font-family:var(--font-display); font-size:16px; font-weight:600; cursor:pointer; }
    .guide-more:hover { border-color:var(--primary) !important; }

    /* Search results are one list: a heading for every single hit would push the next one off the screen. */
    [data-filter-active="search"] :is(.guide-group, .guide-group .guide-grid) { display:contents; }
    #main#main [data-filter-active="search"] .guide-group > :is(h2,.gg-sub) { display:none; }
    [data-filter-active="search"] .guide-groups { row-gap:var(--s-5); margin-bottom:var(--s-8); }

    .guide-empty { padding:var(--s-10) 0; color:var(--muted-strong); }
    .guide-empty strong { display:block; color:var(--ink); margin-bottom:var(--s-2); }
    .guide-empty a { color:var(--primary); text-decoration:underline; }
    .guide-next { border-top:1px solid var(--guide-line); }
    .guide-next h2 { font-family:var(--font-display); font-size:24px; font-weight:600; color:var(--title); letter-spacing:var(--ls-heading); }
    .guide-next p { margin:var(--s-2) 0 var(--s-5); color:var(--muted-strong); max-width:60ch; }
    .guide-next div { display:flex; flex-wrap:wrap; gap:var(--s-3); }

    @media(max-width:1340px){
      .guide-bar-inner { flex-direction:column; align-items:stretch; gap:var(--s-2); padding:var(--s-3) 0 var(--s-2); }
      .guide-search { flex:none; }
      /* the search row scrolls away, the topic row stays */
      .guide-bar { top:calc(var(--stick-top) - var(--tap) - var(--s-3)); }
      .guide-bar .chips { flex:none; flex-wrap:nowrap; overflow-x:auto; padding-right:32px; -webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 44px),transparent); mask-image:linear-gradient(90deg,#000 calc(100% - 44px),transparent); }
      .guide-bar .chip { flex:none; min-height:var(--tap); font-size:15px; }
      .guides { scroll-margin-top:calc(var(--nav-top) + 60px); }
      .guide-group { scroll-margin-top:calc(var(--nav-top) + 76px); }
    }
    @media(max-width:1000px){
      .guide-group.guide-group { grid-column:1 / -1; grid-row:auto; grid-template-rows:none; }
      #main .guide-group .guide-grid, [data-filter-active="search"] .guide-groups { grid-template-columns:repeat(2,minmax(0,1fr)); }
    }
    @media(max-width:760px){
      .guide-bar-inner, .guides { width:calc(100% - 36px); }
      #main#main .blog-hero { padding-bottom:128px; }
      .guide-jumps a[href="#guide-query"] { display:none !important; }   /* the search field is directly below */
      .guides { padding:var(--s-6) 0 var(--s-10); }
      .start { grid-template-columns:minmax(0,1fr); gap:var(--s-8); margin-bottom:var(--s-10); }
      .guide-group { margin-bottom:var(--s-10); }
    }
    @media(max-width:640px){
      /* Rows, not tiles: the whole title fits beside the picture in the height a clipped tile used */
      #main .guide-group .guide-grid, [data-filter-active="search"] .guide-groups { grid-template-columns:minmax(0,1fr); gap:var(--s-3); }
      .gcard { flex-direction:row; min-height:104px; }
      .gcard-img { flex:0 0 116px; }
      .gcard-img img { position:absolute; inset:0; height:100%; }
      .gcard-body { padding:var(--s-3) var(--s-4) var(--s-3) var(--s-3); justify-content:center; min-width:0; }
      .gcard-body > p:not(.gmeta) { display:none; }
      .gmeta { margin-top:0; padding-top:var(--s-1); }
      .spons-badge { bottom:6px; left:6px; font-size:11.5px; letter-spacing:.04em; padding:.15rem .5rem; }
      .feature-img { flex:none; min-height:0; height:170px; }
      [data-filter-active] .feature-img { flex:0 0 116px; min-height:0; height:auto; }
      [data-filter-active] .feature-body { padding:var(--s-3); }
      [data-filter-active] .feature-body h3 { font-size:17px; }
      [data-filter-active] .feature-body p:not(.gmeta) { display:none; }
    }"""


def _img(url, crop, w):
    """src plus a 2x srcset. A local file has one size, so it gets no srcset."""
    one = P.cloudinary(url, "f_auto,q_auto,c_fill,g_auto,%s,w_%d" % (crop, w))
    two = P.cloudinary(url, "f_auto,q_auto,c_fill,g_auto,%s,w_%d" % (crop, 2 * w))
    return 'src="%s"' % one + (' srcset="%s %dw, %s %dw"' % (one, w, two, 2 * w) if two != one else "")


def _read(slug):
    mins = P.reading_time(slug)
    return "%d min read" % mins if mins else ""


def card(post):
    slug = post["slug"]
    read = _read(slug)
    # alt="" is deliberate: the card's own heading already names the article, so
    # a descriptive alt would simply be announced twice.
    return """        <a class="gcard" href="/blog/%s/" data-tags="%s" data-search="%s">
          <div class="gcard-img">
            <img %s
                 sizes="(max-width: 640px) 116px, (max-width: 1000px) 46vw, 275px"
                 width="600" height="400" alt="" loading="lazy" decoding="async" />
          </div>
          <div class="gcard-body">
            <h3>%s</h3>
            <p>%s</p>%s
          </div>
        </a>""" % (
        slug, P.CATEGORIES.get(post.get("category", ""), ("", "", "", ""))[1],
        P.esc((post["title"] + " " + post["excerpt"] + " " + post.get("category", "")).lower()),
        _img(post["image"], "ar_3:2", 600), P.short_title(post), P.trim(post["excerpt"]),
        '\n            <p class="gmeta">%s</p>' % read if read else "")


def in_order(category, items):
    """The section's lead guides first, then the rest in the order given (newest first). A lead that is no longer published is skipped."""
    lead = [p for slug in LEAD.get(category, []) for p in items if p["slug"] == slug]
    return lead + [p for p in items if p not in lead]


def questions(published, phase):
    after = phase in ("post_kumbh", "evergreen")
    return [(q, slug) for q, slug, kumbh in QUESTIONS if slug in published and not (kumbh and after)][:QUESTIONS_SHOWN]


def _sponsored_card(module_file, cfg_file):
    import importlib.util
    spec = importlib.util.spec_from_file_location("bcx", os.path.join(os.path.dirname(os.path.abspath(__file__)), module_file))
    bc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bc)
    cfg = json.load(open(os.path.join(P.ROOT, "..", "data", cfg_file), encoding="utf-8"))
    if cfg.get("mode") != "live":
        return ""
    return """        <a class="gcard gcard-spons" href="%s" data-tags="kumbh-mela sponsored" data-search="%s">
          <div class="gcard-img"><span class="sponsored-label spons-badge" data-sponsored>Sponsored</span>
            <img src="%s" width="600" height="338" alt="" loading="lazy" decoding="async" />
          </div>
          <div class="gcard-body"><h3>%s</h3></div>
        </a>""" % (cfg["finalPath"], P.esc((bc.TITLE + " " + bc.DESC + " sponsored").lower()), bc.OG, P.esc(bc.TITLE))


def sponsored_cards():
    """The paid BEECODES posts, listed ONLY here, as cards in the Kumbh Mela group, each marked Sponsored (they are not in posts.json, so the homepage,
    search index and every editorial listing leave them out). A card is present only once the editor has confirmed payment (mode 'live')."""
    cards = [_sponsored_card("build-beecodes-preview.py", "beecodes-post1.json"), _sponsored_card("build-beecodes-post2.py", "beecodes-post2.json"),
             _sponsored_card("build-beecodes-post3.py", "beecodes-post3.json")]
    return [c for c in cards if c]


def build():
    all_posts = P.load()
    all_posts.sort(key=lambda p: p.get("date", ""), reverse=True)

    # One featured guide, promoted out of the grid so it appears exactly once.
    featured = next((p for p in all_posts if p.get("featured")), all_posts[0])
    rest = [p for p in all_posts if p is not featured]

    counts = {}
    for p in all_posts:
        counts[p.get("category", "")] = counts.get(p.get("category", ""), 0) + 1

    # Chips are built from categories that actually have posts — an empty filter
    # is never offered.
    chips = ['          <button class="chip" type="button" data-filter="all" aria-pressed="true">All guides <span class="n">%d</span></button>' % len(all_posts)]
    for cat in SECTION_ORDER:
        if counts.get(cat):
            chips.append('          <button class="chip" type="button" id="cat-%s" data-filter="%s" aria-pressed="false">%s</button>'
                         % (P.CATEGORIES[cat][1], P.CATEGORIES[cat][1], P.CATEGORIES[cat][2]))   # the section's own heading

    groups = []
    for cat in SECTION_ORDER:
        items = in_order(cat, [p for p in rest if p.get("category") == cat])
        if not items:
            continue
        _cls, anchor, heading, standfirst = P.CATEGORIES[cat]
        card_list = [card(p) for p in items]
        if cat == "Kumbh Mela":
            for k, sc in enumerate(sponsored_cards()):
                card_list.insert(min(4 + k, len(card_list)), sc)             # 5th card (and 6th): start of the second row
        first = FIRST.get(cat, FIRST_DEFAULT)
        extra = len(card_list) - first
        card_list = card_list[:first] + [c.replace(' href="', ' data-extra href="', 1) for c in card_list[first:]]
        more = """
        <button class="guide-more" type="button" data-show-all>Show %d more<span class="sr-only"> in %s</span></button>""" % (extra, heading) if extra > 0 else ""
        groups.append("""      <section class="guide-group" id="%s" aria-labelledby="h-%s" data-n="%s" data-filter-section>
        <h2 id="h-%s">%s</h2>
        <p class="gg-sub">%s</p>
        <div class="guide-grid">
%s
        </div>%s
      </section>""" % (anchor, anchor, len(card_list) if len(card_list) < 4 else "many", anchor, heading, standfirst, "\n".join(card_list), more))

    asks = "\n".join('            <li><a href="/blog/%s/">%s <span aria-hidden="true">&rarr;</span></a></li>' % (slug, P.esc(q))
                     for q, slug in questions({p["slug"] for p in all_posts}, lifecycle.profile()["id"]))
    f_read = _read(featured["slug"])

    # ItemList makes the index itself machine-readable: the order and the URL of
    # every guide, which the client-rendered version could not express at all.
    items_ld = ",\n".join(
        '        { "@type": "ListItem", "position": %d, "url": "%s/blog/%s/", "name": %s }'
        % (i + 1, SITE, p["slug"], _json_str(P.short_title(p)))
        for i, p in enumerate([featured] + rest))

    body = """
  <section class="blog-hero">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="/">Home</a> <span aria-hidden="true">&rsaquo;</span>
      <span aria-current="page">Guides</span>
    </nav>
    <h1>Nashik travel guides</h1>
    <p class="lede">%d guides to the Simhastha Kumbh Mela 2027, the ghats and temples, vineyards and treks, and how to get to Nashik and find a place to stay.</p>
    <nav class="guide-jumps" aria-label="Find a guide">
      <a href="#guide-query">Search all guides</a>
      <a href="/discover-nashik/">Explore places</a>
      <a href="/plan-your-trip/">Plan a trip</a>
    </nav>
  </section>

  <div data-filter-group="guides">
  <div class="guide-bar">
    <div class="guide-bar-inner">
      <label class="guide-search">
        <span class="sr-only">Search the guides</span>
        <svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="7" cy="7" r="5"/><path d="M11 11l4 4"/></svg>
        <input type="search" id="guide-query" data-filter-search placeholder="Search guides…" autocomplete="off" />
      </label>
      <div class="chips" role="group" aria-label="Filter guides by topic">
%s
      </div>
    </div>
  </div>

  <div class="guides" data-filter-items data-filter-top>
    <p class="guide-status" data-filter-status role="status"></p>
    <div class="start" data-filter-section>
      <section aria-labelledby="featured-h" class="feature-band" data-tags="%s" data-search="%s">
        <h2 id="featured-h">The guide most people need first</h2>
        <a class="feature" href="/blog/%s/">
          <div class="feature-img">
            <img %s sizes="(max-width: 760px) 92vw, 570px"
                 width="760" height="570" alt="" decoding="async" />
          </div>
          <div class="feature-body">
            <h3>%s</h3>
            <p>%s</p>
            <p class="gmeta"><span class="rlink">Read the guide <span aria-hidden="true">&rarr;</span></span>%s</p>
          </div>
        </a>
      </section>
      <section class="asks" aria-labelledby="asks-h" data-filter-idle>
        <h2 id="asks-h">Quick questions</h2>
        <ul>
%s
        </ul>
      </section>
    </div>

    <div class="guide-groups">
%s
    </div>
    <p class="guide-empty" data-filter-empty hidden>
      <strong>No guides match that search</strong>
      Try a different word, or <a href="/blog/">browse all %d guides</a>.
    </p>
    <section class="guide-next" aria-labelledby="next-h" data-filter-idle>
      <h2 id="next-h">Put your trip together</h2>
      <p>Pick a one, two or three-day plan for Nashik, or see everything about the Kumbh Mela in one place.</p>
      <div>
        <a class="btn btn-primary" href="/plan-your-trip/">Plan a trip</a>
        <a class="btn btn-outline" href="/kumbh-mela-2027/">Kumbh Mela 2027</a>
      </div>
    </section>
  </div>
  </div>
""" % (len(all_posts), "\n".join(chips),
       P.CATEGORIES.get(featured.get("category", ""), ("", "", "", ""))[1],
       P.esc((featured["title"] + " " + featured["excerpt"]).lower()),
       featured["slug"], _img(featured["image"], "ar_4:3", 760),
       P.short_title(featured), P.trim(featured["excerpt"], 210), " &middot; " + f_read if f_read else "",
       asks, "\n".join(groups), len(all_posts))

    return HEAD % {
        "title": TITLE, "meta": META, "url": SITE + "/blog/", "site": SITE, "font_preload": FONT_PRELOAD, "theme": THEME_META,
        "ogimg": P.cloudinary(featured["image"], "f_auto,q_auto,c_fill,g_auto,w_1200,h_630"),
        "css": CSS, "nav": chrome.nav_html("/blog/"), "items": items_ld,
    } + body + "\n</main>\n\n" + chrome.footer_html("/blog/") + "\n\n" + chrome.SITE_JS + "\n</body>\n</html>\n"


def _json_str(s):
    return '"%s"' % (s.replace("&amp;", "&").replace("&hellip;", "…")
                      .replace("\\", "\\\\").replace('"', '\\"'))


HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <script>document.documentElement.className += ' js';</script>

  <title>%(title)s</title>
  <meta name="description" content="%(meta)s" />
  <link rel="canonical" href="%(url)s" />
  <meta name="robots" content="index, follow, max-image-preview:large" />

  <meta property="og:title" content="%(title)s" />
  <meta property="og:description" content="%(meta)s" />
  <meta property="og:url" content="%(url)s" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="NashikTourism.com" />
  <meta property="og:locale" content="en_IN" />
  <meta property="og:image" content="%(ogimg)s" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="%(title)s" />
  <meta name="twitter:description" content="%(meta)s" />
  <meta name="twitter:image" content="%(ogimg)s" />

  <link rel="icon" type="image/x-icon" href="/favicon.ico" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
  <link rel="manifest" href="/site.webmanifest" />
  %(theme)s

  <link rel="preconnect" href="https://res.cloudinary.com" />
  %(font_preload)s
  <link rel="stylesheet" href="/style.css" />

  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "Blog",
        "@id": "%(url)s#blog",
        "url": "%(url)s",
        "name": "Nashik Tourism Guides",
        "description": "%(meta)s",
        "isPartOf": { "@id": "%(site)s/#website" },
        "publisher": { "@id": "%(site)s/#organization" },
        "inLanguage": "en-IN"
      },
      {
        "@type": "BreadcrumbList",
        "itemListElement": [
          { "@type": "ListItem", "position": 1, "name": "Home", "item": "%(site)s/" },
          { "@type": "ListItem", "position": 2, "name": "Guides", "item": "%(url)s" }
        ]
      },
      {
        "@type": "ItemList",
        "@id": "%(url)s#guides",
        "name": "All Nashik travel guides",
        "itemListOrder": "https://schema.org/ItemListOrderDescending",
        "itemListElement": [
%(items)s
        ]
      }
    ]
  }
  </script>
  <style>
%(css)s
  </style>
</head>
<body>

<a class="skip-link" href="#main">Skip to content</a>

<header>
%(nav)s
</header>

<main id="main">
"""


def main():
    html = build()
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(html)
    n = html.count('href="/blog/') - html.count('href="/blog/"')
    print("wrote blog/index.html  %d bytes  %d crawlable article links" % (len(html), n))


if __name__ == "__main__":
    main()

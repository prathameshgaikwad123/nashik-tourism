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
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome  # noqa: E402
import posts as P  # noqa: E402
from nt import countdown, lifecycle, render, store  # noqa: E402
from nt.pagekit import FONT_PRELOAD, THEME_META  # noqa: E402

SITE = "https://nashiktourism.com"
OUT = os.path.join(P.ROOT, "blog", "index.html")

TITLE = "Nashik Travel Guides &amp; Kumbh Mela 2027 Articles"
META = "Browse Nashik guides to temples, caves, vineyards and Kumbh Mela 2027. Compare routes, places to stay, travel costs and seasons."

# Each topic has its own look (see CSS): category -> (layout, cards shown before "Show N more"). The counts fill that layout's grid.
#   wall     one large painting and a wall of smaller ones     rows    a large painting beside a list
#   posters  tall pictures on forest green                     thali   round plates on turmeric
#   arches   pictures framed as wada doorways                  small   short sections that share a row
# Kumbh shows nine, so the paid cards in slots 5-7 are never folded.
LOOK = {"Kumbh Mela": ("wall", 9), "Travel Tips": ("rows", 6), "Travel Guide": ("wall is-mirror", 5), "Nature & Adventure": ("posters", 4),
        "Food & Culture": ("thali", 6), "History & Heritage": ("arches", 5), "Seasons & Events": ("wall", 5)}
LOOK_DEFAULT = ("small", 4)

# The arches at the top, and the short names in the topic bar.
SHORT = {"Kumbh Mela": "Kumbh 2027", "Travel Tips": "Getting there", "Hotels": "Where to stay", "International Travel": "From abroad",
         "Travel Guide": "Where to go", "Planning": "Planning", "Nashik Guides": "Places", "Nature & Adventure": "Treks & nature",
         "Food & Culture": "Food", "History & Heritage": "Heritage", "Seasons & Events": "Festivals"}
ARCHES = ["Kumbh Mela", "Travel Tips", "Hotels", "Travel Guide", "Nature & Adventure", "Food & Culture", "History & Heritage", "Seasons & Events"]

# Reading order of the sections on this page: the trip first (dates, getting there, a bed), then what to see. Every category in posts.py is listed
# (a test checks it). Short sections sit next to each other so they share a row instead of leaving a mostly empty one.
SECTION_ORDER = ["Kumbh Mela", "Travel Tips", "Hotels", "International Travel", "Nature & Adventure", "Travel Guide", "Food & Culture",
                 "Planning", "Nashik Guides", "History & Heritage", "Seasons & Events"]

# The guides most visitors need lead their section; the rest follow newest first. By date alone, the Kumbh section opened on flag ceremonies and hid
# the e-pass guide (second by clicks in GSC-HANDOFF.md) near the end.
LEAD = {
    "Kumbh Mela": ["nashik-kumbh-mela-for-senior-citizens-2027", "nashik-kumbh-mela-e-pass-registration-2027",
                   "nashik-kumbh-mela-2027-parking-shuttle-bus", "sadhugram-nashik-kumbh-mela-2027-visitor-guide"],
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

# Guides whose own picture is an older, darker one, shown on this page with a painting of the same subject that the site already has: slug -> (card, large).
ART = {
    "trimbakeshwar-to-nashik-distance-route": ("/img/topics/card-trimbakeshwar.webp", "/img/hero/things-to-do-trimbakeshwar-hero.webp"),
    "nashik-kumbh-mela-for-senior-citizens-2027": ("/img/topics/card-seniors.webp", "/img/kumbh/elderly-children-guide-hero.webp"),
    "ramkund-ghat-nashik-guide": ("/img/topics/card-ramkund.webp", "/img/kumbh/ramkund-or-trimbakeshwar-hero.webp"),
}
TINTS = store.load("blog-tints")["tints"]   # the dark colour behind each title, taken from its picture (tools/blog-tints.py)

# "#main#main" outranks the shared hero and card rules in style.css, which are scoped through html:has(...).
CSS = """
    .sr-only { position:absolute; width:1px; height:1px; padding:0; margin:-1px; overflow:hidden; clip:rect(0,0,0,0); white-space:nowrap; border:0; }
    #main {
      --plum:#341336; --forest:#12382C; --turmeric:#FFC65C; --paper:#FFFCF6; --shade:36,11,38;
      --side:max(6vw, (100% - 1240px) / 2);
      /* the cusped arch of a Nashik wada doorway */
      --arch:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 150' preserveAspectRatio='none'%3E%3Cpath d='M0 150V50C0 43 3 38 9 36 7 26 13 18 23 18 25 9 33 4 41 6 45 5 48 3 50 0 52 3 55 5 59 6 67 4 75 9 77 18 87 18 93 26 91 36 97 38 100 43 100 50V150Z'/%3E%3C/svg%3E") center / 100% 100% no-repeat;
    }

    /* ---- Opening: a colonnade of topics on plum ---- */
    #main#main .blog-hero { background:var(--plum); color:#fff; padding:calc(var(--nav-h) + 30px) var(--side) 0; overflow:hidden; }
    #main#main .blog-hero > * { width:auto; max-width:none; }
    .blog-hero .breadcrumb, .blog-hero .breadcrumb a { color:rgba(255,255,255,.82); }
    .hero-top { display:grid; grid-template-columns:minmax(0,1.25fr) minmax(0,1fr); gap:clamp(32px,6vw,96px); align-items:end; margin:18px 0 44px; }
    #main#main .blog-hero h1 { color:var(--ivory); font-size:clamp(56px,7.4vw,108px); font-weight:600; line-height:.92; letter-spacing:-.055em; margin:0; text-wrap:balance; }
    #main#main .blog-hero .lede { color:rgba(255,255,255,.88); font-size:18px; line-height:1.5; margin:0 0 20px; max-width:46ch; text-wrap:pretty; }
    .guide-search { position:relative; display:block; }
    #main#main .guide-search input { width:100%; height:60px; padding:0 22px 0 56px; border:0; border-radius:var(--r-pill); background:#fff; color:var(--ink); font-family:var(--font-display); font-size:18px; scroll-margin-top:calc(var(--nav-top) + 120px); }
    .guide-search input::placeholder { color:#6B5A66; opacity:1; }
    #main#main .guide-search input:focus-visible { outline:3px solid var(--turmeric); outline-offset:3px; }
    .guide-search svg { position:absolute; left:22px; top:20px; color:var(--primary); pointer-events:none; }
    .arches ul { display:flex; gap:14px; list-style:none; margin:0; padding:0; }
    .arches li { flex:1 1 0; min-width:0; transition:flex-grow .5s cubic-bezier(.2,.8,.2,1); }
    .arches a { position:relative; display:block; color:#fff; text-decoration:none; }
    .arch { display:block; height:clamp(210px,19vw,270px); padding:3px 3px 0; background:var(--turmeric); -webkit-mask:var(--arch); mask:var(--arch); }
    .arch img { display:block; width:100%; height:100%; object-fit:cover; -webkit-mask:var(--arch); mask:var(--arch); }
    .arch-name { position:absolute; inset:auto 3px 0; padding:56px 6px 14px; text-align:center; font-size:16px; font-weight:600; line-height:1.2; background:linear-gradient(transparent,rgba(38,12,40,.93) 62%); }
    .arch-name span { display:block; margin-top:2px; font-size:14px; font-weight:500; color:var(--turmeric); }
    /* a doorway opens as you reach for it */
    @media(hover:hover) and (min-width:1001px){ .arches li:is(:hover,:focus-within) { flex-grow:1.85; } }
    .arches a:focus-visible { outline:3px solid #fff; outline-offset:2px; }
    #main:has([data-filter-active="search"]) .arches { display:none; }
    @media(prefers-reduced-motion:no-preference){
      .arches li { animation:arch-up .7s cubic-bezier(.2,.8,.2,1) backwards; }
      .arches li:nth-child(2){animation-delay:.05s} .arches li:nth-child(3){animation-delay:.1s} .arches li:nth-child(4){animation-delay:.15s}
      .arches li:nth-child(5){animation-delay:.2s} .arches li:nth-child(6){animation-delay:.25s} .arches li:nth-child(7){animation-delay:.3s} .arches li:nth-child(8){animation-delay:.35s}
      @keyframes arch-up { from { transform:translateY(70px); } }
    }

    /* ---- Topic bar ---- */
    .guide-bar { position:sticky; top:var(--stick-top); transition:top .35s ease; z-index:var(--z-sticky); background:var(--paper); border-bottom:1px solid var(--guide-line); }
    .guide-bar-inner { padding:0 var(--side); display:flex; align-items:center; justify-content:space-between; gap:16px; }
    .guide-bar .chips { display:flex; gap:clamp(14px,1.25vw,19px); min-width:0; overflow-x:auto; }
    .guide-bar .chip { flex:none; min-height:58px; padding:0; border:0; border-radius:0; background:none; color:var(--muted-strong); font-size:16px; font-weight:500; white-space:nowrap; box-shadow:inset 0 0 0 transparent; }
    .guide-bar .chip:hover { color:var(--primary); }
    .guide-bar .chip[aria-pressed="true"] { background:none; color:var(--primary); font-weight:600; box-shadow:inset 0 -3px 0 var(--saffron); }
    .guide-bar .chip:focus-visible { outline-offset:-3px; }
    #main#main .guide-jumps { margin:0; flex:none; }
    #main#main .guide-jumps a { min-height:44px; padding:0 16px; gap:8px; font-size:15px; border-radius:var(--r-pill); }

    /* ---- Start: the bathing dates, and what people ask ---- */
    .guides { scroll-margin-top:calc(var(--nav-top) + 58px); }
    #main .guides section { padding:0; }
    .guide-status { padding:36px var(--side) 0; font-size:24px; font-weight:600; letter-spacing:-.02em; color:var(--title); }
    [data-filter-group]:not([data-filter-active="search"]) .guide-status { position:absolute; width:1px; height:1px; margin:-1px; padding:0; overflow:hidden; clip:rect(0,0,0,0); }
    .start { display:grid; grid-template-columns:minmax(0,1.35fr) minmax(0,1fr); gap:clamp(28px,4.5vw,64px); padding:56px var(--side) 72px; }
    .start h2 { font-family:var(--font-display); font-size:clamp(24px,2.2vw,30px); font-weight:600; line-height:1.15; letter-spacing:-.03em; color:var(--title); margin:0 0 16px; }
    .feature-band { display:flex; flex-direction:column; }
    #main#main .feature { position:relative; flex:1; display:flex; align-items:flex-end; min-height:620px; border:0; border-radius:26px; overflow:clip; background:rgb(var(--shade)); color:#fff; text-decoration:none; }
    .feature-img img { position:absolute; inset:0; width:100%; height:58%; object-fit:cover; object-position:50% 92%; transition:transform .8s var(--ease); }
    .feature-body { position:relative; width:100%; padding:110px clamp(20px,2.6vw,36px) clamp(20px,2.4vw,32px); background:linear-gradient(transparent,rgba(var(--shade),.85) 104px,rgb(var(--shade)) 50%); }
    .feature h3 { margin:0; }
    #main#main .feature h3 { font-size:clamp(27px,2.45vw,35px); font-weight:600; line-height:1.1; letter-spacing:-.04em; color:#fff; text-wrap:balance; }
    .feature h3 .t2 { font-size:.52em; letter-spacing:-.02em; color:var(--turmeric); margin-top:.5em; }
    .feature-body p { color:rgba(255,255,255,.9); font-size:17px; line-height:1.5; margin:12px 0 0; max-width:56ch; }
    .feature-body .rlink { color:#fff; font-weight:600; font-size:inherit; margin:0; text-decoration:underline; text-underline-offset:5px; text-decoration-color:var(--turmeric); text-decoration-thickness:2px; }
    .snans { display:grid; grid-template-columns:repeat(4,auto); justify-content:space-between; gap:14px 18px; list-style:none; margin:20px 0 0; padding:0; }
    .snans li { position:relative; padding-top:12px; border-top:3px solid rgba(255,255,255,.34); font-size:15px; line-height:1.3; color:rgba(255,255,255,.88); }
    .snans time { display:block; font-size:19px; font-weight:600; color:#fff; } .snans time span { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0,0,0,0); }
    .snans b { font-size:clamp(38px,3.7vw,54px); font-weight:600; line-height:1; letter-spacing:-.05em; }
    .sn-place { display:block; margin-top:4px; max-width:15ch; }
    .sn-state { position:absolute; top:14px; right:0; font-size:14px; font-weight:600; }
    .snans .is-next { border-color:var(--turmeric); } .snans .is-next :is(b,.sn-state) { color:var(--turmeric); }
    .snans .is-past b { opacity:.62; }
    #main#main .sn-check { margin:18px 0 0; }
    .asks { display:flex; flex-direction:column; }
    .asks ul { flex:1; display:grid; grid-auto-rows:1fr; list-style:none; margin:0; padding:0; }
    .asks li { display:grid; border-top:1px solid var(--guide-line); }
    .asks a { display:flex; align-items:center; justify-content:space-between; gap:16px; min-height:64px; padding:8px 0; color:var(--ink); font-size:clamp(18px,1.55vw,21px); font-weight:500; line-height:1.25; letter-spacing:-.015em; text-decoration:none; transition:padding .25s var(--ease),color .2s; }
    .asks a span { flex:none; display:grid; place-items:center; width:36px; height:36px; border-radius:50%; background:var(--ivory); color:var(--saffron-deep); transition:background .2s,color .2s; }
    @media(hover:hover){ .asks a:hover { padding-left:10px; color:var(--primary); } .asks a:hover span { background:var(--primary); color:#fff; } }

    /* ---- Cards: a picture and words, no box ---- */
    .gcard { position:relative; display:flex; flex-direction:column; min-width:0; color:inherit; text-decoration:none; }
    .gcard-img { position:relative; overflow:clip; border-radius:18px; background:var(--stone); }
    .gcard-img img { display:block; width:100%; height:auto; aspect-ratio:3/2; object-fit:cover; transition:transform .8s var(--ease); }
    .gcard-img img[src*="res.cloudinary.com"], .feature-img img { filter:saturate(1.15) brightness(1.06); }   /* the older photos are duller than the paintings beside them */
    .gcard-body { display:flex; flex-direction:column; padding:14px 2px 0; }
    #main#main .gcard h3 { font-family:var(--font-display); font-size:21px; font-weight:600; line-height:1.14; letter-spacing:-.025em; color:var(--title); margin:0; }
    :is(.gcard,.feature) h3 > span:not(.sr-only,.nb) { display:block; } .nb { white-space:nowrap; }
    .gcard h3 .t2 { font-size:16px; font-weight:500; line-height:1.32; letter-spacing:-.01em; color:var(--muted-strong); margin-top:5px; }
    .gcard h3 .t-over { margin:0 0 5px; }
    .gcard-body > p:not(.gmeta) { display:none; }
    .gmeta { margin:8px 0 0; font-family:var(--font-display); font-size:14.5px; font-weight:500; color:var(--muted-strong); }
    @media(hover:hover) and (prefers-reduced-motion:no-preference){ :is(.gcard,.feature):hover img { transform:scale(1.05); } }
    @media(hover:hover){ .gcard:hover .t1 { text-decoration:underline; text-decoration-thickness:2px; text-underline-offset:4px; } }
    #main#main .gcard-spons { border:2px solid #E8731A; border-radius:18px; background:#FFF6DA; overflow:hidden; }
    .gcard-spons .gcard-img { border-radius:0; }
    .gcard-spons .gcard-img img { object-position:50% 12%; }
    .gcard-spons .gcard-body { padding:12px 14px 16px; }
    #main#main .gcard-spons h3 { color:#3b2a00; font-size:17px; line-height:1.28; letter-spacing:-.01em; }
    .spons-badge { position:absolute; z-index:1; bottom:8px; left:8px; box-shadow:0 1px 3px rgba(0,0,0,.25); }

    /* ---- Sections ---- */
    .guide-groups { display:grid; column-gap:24px; grid-template-columns:minmax(calc(6vw - 24px),1fr) repeat(4,minmax(0,292px)) minmax(calc(6vw - 24px),1fr); }
    #main .guide-groups .guide-group { grid-column:1 / -1; min-width:0; padding:60px var(--side); scroll-margin-top:calc(var(--nav-top) + 56px); }
    .gg-head { display:flex; flex-wrap:wrap; align-items:baseline; justify-content:space-between; gap:6px 40px; margin-bottom:28px; }
    #main#main .gg-head h2 { font-family:var(--font-display); font-size:clamp(34px,4.1vw,58px); font-weight:600; line-height:1; letter-spacing:-.045em; color:var(--title); border:0; margin:0; padding:0; }
    .gg-sub { color:var(--muted-strong); font-size:17px; line-height:1.45; margin:0; max-width:44ch; }
    .guide-grid { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:32px 24px; }

    /* short sections share a row */
    #main .guide-groups .is-small { padding:8px 0 64px; display:grid; grid-row:span 2; grid-template-rows:subgrid; row-gap:0; }
    #main .guide-groups .is-small[data-n="3"] { grid-column:2 / span 3; } #main .guide-groups .is-small[data-n="2"] { grid-column:2 / span 2; }
    #main .guide-groups .is-small[data-n="1"] { grid-column:span 1 / 6; } #main .guide-groups .is-small[data-n="2"] + .is-small[data-n="1"] { grid-column:span 2 / 6; }
    .is-small .gg-head { flex-direction:column; justify-content:flex-start; flex-wrap:nowrap; margin-bottom:20px; }
    #main#main .is-small .gg-head h2 { font-size:clamp(25px,2.2vw,30px); letter-spacing:-.035em; }
    .is-small .gg-sub { font-size:16px; }
    .is-small[data-n="3"] .guide-grid { grid-template-columns:repeat(3,minmax(0,1fr)); } .is-small[data-n="2"] .guide-grid { grid-template-columns:repeat(2,minmax(0,1fr)); } .is-small[data-n="1"] .guide-grid { grid-template-columns:minmax(0,1fr); }
    .is-small[data-n="2"] + .is-small[data-n="1"] .gcard-img img { aspect-ratio:584/190; }
    #main .guide-groups #planning, #main .guide-groups #nashik-guides { padding-top:72px; }

    [data-filter-group]:not([data-filter-active="search"]) {
      /* pictures with the title on them */
      & :is(.is-wall .gcard, .is-posters .gcard, .is-rows .is-lead):not(.gcard-spons) { justify-content:flex-end; border-radius:18px; overflow:clip; background:rgb(var(--shade)); color:#fff;
        & .gcard-img { position:absolute; inset:0 0 18%; border-radius:0; }   /* the picture ends behind the words, so its subject sits above them */
        & .gcard-img img { height:100%; aspect-ratio:auto; }
        & .gcard-body { position:relative; padding:64px 18px 18px; background:linear-gradient(transparent,rgba(var(--shade),.8) 56px,rgb(var(--shade)) 66%); }
        & .gmeta { color:rgba(255,255,255,.86); margin-top:7px; }
        & .t2 { color:rgba(255,255,255,.92); }
      }
      & :is(.is-wall, .is-posters, .is-rows) .gcard:not(.gcard-spons):is(.is-lead, .is-wall *, .is-posters *) h3 { color:#fff !important; }
      & .is-lead.is-lead { border-radius:26px;
        & .gcard-body { padding:clamp(84px,7vw,100px) clamp(20px,2.3vw,32px) clamp(20px,2.2vw,30px) !important; background:linear-gradient(transparent,rgba(var(--shade),.82) 92px,rgb(var(--shade)) 58%); }
        & .gcard-img { inset:0 0 21%; }
        & h3 { font-size:clamp(30px,3.3vw,46px) !important; line-height:1.1 !important; letter-spacing:-.045em !important; }
        & h3 .t2 { font-size:.52em; letter-spacing:-.015em; margin-top:.35em; color:var(--turmeric) !important; }
        & .t-over { margin:0 0 .5em; }
              }

      & .is-wall .guide-grid { gap:20px; grid-auto-rows:minmax(270px,auto); }
      & .is-wall .is-lead { grid-column:span 2; grid-row:span 2; }
      & .is-mirror .is-lead { grid-column:3 / span 2; grid-row:1 / span 2; }
      & .is-wall .gcard-spons .gcard-img { flex:1 1 130px; min-height:130px; }
      & .is-wall .gcard-spons .gcard-img img { position:absolute; inset:0; height:100%; aspect-ratio:auto; }

      & .is-rows .guide-grid { grid-template-columns:repeat(2,minmax(0,1fr)); gap:0 48px; }
      & .is-rows .is-lead { grid-row:span 5; min-height:560px; }
      & .is-rows .gcard:not(.is-lead) { flex-direction:row; align-items:center; gap:20px; padding:12px 0; border-radius:0 !important; border-top:1px solid var(--guide-line);
        & .gcard-img { flex:0 0 124px; border-radius:14px; } & .gcard-img img { aspect-ratio:auto; height:88px; } & .gcard-body { padding:0; } & .gmeta { margin-top:4px; } }

      & .is-posters { background:var(--forest);
        & .gg-head h2 { color:#fff !important; } & .gg-sub { color:rgba(255,255,255,.86); }
        & .gcard { min-height:430px; } & .gcard .gcard-img { inset:0; }
        & h3 { font-size:25px !important; line-height:1.12 !important; } }

      & .is-thali { background:var(--turmeric);
        & .guide-grid { grid-template-columns:repeat(6,minmax(0,1fr)); gap:36px 20px; }
        & .gcard { text-align:center; } & .gcard-body { padding:16px 0 0; }
        & .gcard-img { border-radius:50%; box-shadow:0 0 0 5px var(--turmeric),0 0 0 7px var(--plum),0 18px 30px -8px rgba(80,38,0,.45); margin:7px; } & .gcard-img img { aspect-ratio:1; }
        & .gg-sub, & .gcard h3 .t2, & .gmeta { color:#4F2A3B; } & h3 { font-size:19px !important; } }

      & .is-arches { background:var(--stone);
        & .guide-grid { grid-template-columns:repeat(5,minmax(0,1fr)); }
        & .gcard-img { border-radius:0; padding:4px 4px 0; background:var(--saffron-deep); -webkit-mask:var(--arch); mask:var(--arch); } & .gcard-img img { aspect-ratio:2/2.8; -webkit-mask:var(--arch); mask:var(--arch); }
        & .gcard-body { padding-top:16px; } }
    }
    #main .guide-groups #seasons-events, #main .guide-groups #travel-guide { padding-block:80px; }

    /* Search: one plain list, whatever section a guide comes from */
    [data-filter-active="search"] { & :is(.guide-group,.guide-grid) { display:contents !important; } & :is(.gg-head,.guide-more) { display:none !important; }
      & .guide-groups { padding:24px var(--side) 72px; grid-template-columns:repeat(4,minmax(0,1fr)); gap:32px 24px; } }
    [data-filter-active] { & .start { grid-template-columns:minmax(0,1fr); padding-bottom:0; } & .feature { min-height:300px !important; } & .feature-body > p:not(.gmeta) { display:none; }
      & .is-small.is-small.is-small { grid-column:1 / -1 !important; display:block; padding:56px var(--side) !important; } & .is-small .guide-grid { grid-template-columns:repeat(4,minmax(0,1fr)) !important; } & .is-small .gcard-img img { aspect-ratio:3/2 !important; } }

    /* Folded cards are always in the HTML. They fold only when scripts run, and never while filtering or when a link lands on the section. */
    .guide-more { display:none; }
    .js [data-filter-group]:not([data-filter-active]) .guide-group:not(.is-open):not(:target) { & .gcard[data-extra] { display:none; }
      & .guide-more { display:flex; align-items:center; min-height:52px; margin:36px auto 0; padding:0 28px; border:0; border-radius:var(--r-pill); background:var(--primary); color:#fff; font-family:var(--font-display); font-size:17px; font-weight:600; cursor:pointer; }
      & .guide-more:hover { background:var(--primary-light); }
      &.is-posters .guide-more { background:#fff; color:var(--forest); } &.is-posters .guide-more:hover { background:var(--turmeric); } }

    .guide-empty { padding:0 var(--side) 80px; font-size:18px; color:var(--muted-strong); }
    .guide-empty strong { display:block; color:var(--ink); margin-bottom:6px; } .guide-empty a { color:var(--primary); text-decoration:underline; }
    #main .guides .guide-next { position:relative; overflow:hidden; min-height:clamp(400px,38vw,620px); padding:clamp(48px,6vw,96px) var(--side); background:#FEF0DC; }
    .guide-next img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:right 40%; }
    .guide-next > :not(img) { position:relative; z-index:1; }
    .guide-next h2 { font-family:var(--font-display); font-size:clamp(44px,6vw,88px); font-weight:600; line-height:.95; letter-spacing:-.055em; color:var(--title); margin:0 0 28px; max-width:8ch; }
    .guide-next div { display:flex; flex-wrap:wrap; gap:12px; max-width:540px; } .guide-next p { margin:24px 0 0; font-size:14.5px; color:var(--ink); }

    /* Scrolling brings the pictures to life, where the browser can do it without scripts */
    @media(prefers-reduced-motion:no-preference){ @supports(animation-timeline:view()){
      @media(min-width:1001px){ [data-filter-group]:not([data-filter-active]) .is-thali .gcard-img img { animation:plate linear both; animation-timeline:view(); animation-range:entry 0% cover 42%; } }   /* on phones the plates sit in a swipe rail */
      .is-lead .gcard-img img, .feature-img img { animation:drift linear both; animation-timeline:view(); }
      @keyframes plate { from { rotate:-70deg; } to { rotate:0deg; } }
      @keyframes drift { from { translate:0 -4%; scale:1.1; } to { translate:0 4%; scale:1.1; } }
    } }

    @media(max-width:1400px){
      .guide-bar .chips { scrollbar-width:none; -webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent); mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent); padding-right:36px; }
    }
    @media(max-width:1000px){
      .hero-top { grid-template-columns:minmax(0,1fr); gap:18px; margin:12px 0 28px; }
      #main#main .blog-hero .arches { margin-inline:calc(var(--side-px) * -1); }
      .arches ul { display:flex; gap:10px; overflow-x:auto; scrollbar-width:none; padding-inline:var(--side-px); scroll-padding-inline:var(--side-px); scroll-snap-type:x proximity; }
      .arches li { flex:0 0 122px; scroll-snap-align:start; } .arch { height:186px; } .arch-name { font-size:15px; padding-bottom:12px; }
      #main { --side-px:6vw; }
      .start { grid-template-columns:minmax(0,1fr); padding-block:36px 44px; gap:40px; }
      #main#main .feature { min-height:600px; border-radius:22px; } .feature-img img { height:52%; }
      #main .guide-groups .guide-group, #main .guide-groups #seasons-events, #main .guide-groups #travel-guide { padding-block:48px; }
      .gg-head { margin-bottom:22px; }
      #main .guide-groups .is-small.is-small { grid-column:1 / -1 !important; display:block; padding:44px var(--side) 0 !important; } #main .guide-groups #international-travel, #main .guide-groups #nashik-guides { padding-bottom:48px !important; }
      [data-filter-group] .guide-group .guide-grid.guide-grid { grid-template-columns:repeat(2,minmax(0,1fr)) !important; gap:24px 14px; }
      [data-filter-group] .is-wall.is-wall .guide-grid.guide-grid { gap:12px; grid-auto-rows:minmax(226px,auto); }
      [data-filter-group] .is-wall .is-lead.is-lead { grid-column:span 2; grid-row:auto; min-height:440px; }
      .is-small[data-n="1"] .gcard, .is-small[data-n="3"] .gcard:first-child { grid-column:span 2; } .is-small[data-n="1"] .gcard-img.gcard-img img { aspect-ratio:3/2; }
      [data-filter-group] .is-rows .guide-grid.guide-grid.guide-grid { grid-template-columns:minmax(0,1fr) !important; gap:0; }
      [data-filter-group] .is-rows .is-lead.is-lead { grid-row:auto; min-height:440px; margin-bottom:12px; }
      [data-filter-group] .is-thali .guide-grid.guide-grid { gap:28px 12px; }
      [data-filter-active="search"] .guide-groups { grid-template-columns:repeat(2,minmax(0,1fr)); gap:24px 14px; }
      /* swipe rails: only while folded, so "Show more" opens a plain grid */
      .js [data-filter-group]:not([data-filter-active]) :is(.is-posters,.is-arches,.is-thali):not(.is-open):not(:target) .guide-grid.guide-grid { display:flex; gap:12px; overflow-x:auto; scrollbar-width:none; scroll-snap-type:x proximity; margin-inline:-6vw; padding-inline:6vw; scroll-padding-inline:6vw;
        & .gcard { flex:0 0 min(68vw,300px); scroll-snap-align:start; } }
      .js [data-filter-group]:not([data-filter-active]) .is-arches:not(.is-open):not(:target) .guide-grid.guide-grid .gcard { flex-basis:min(52vw,230px); }
      .js [data-filter-group]:not([data-filter-active]) .is-thali:not(.is-open):not(:target) .guide-grid.guide-grid { padding-block:4px 26px; & .gcard { flex-basis:min(43vw,220px); } }
      .guides { scroll-margin-top:calc(var(--nav-top) + 52px); }
    }
    @media(min-width:641px) and (max-width:1000px){ [data-filter-group] .is-thali .guide-grid.guide-grid { grid-template-columns:repeat(3,minmax(0,1fr)) !important; } }
    @media(max-width:640px){
      #main#main .blog-hero { padding-top:calc(var(--nav-h) + 16px); }
      #main#main .blog-hero h1 { font-size:clamp(46px,14.2vw,64px); }
      #main#main .blog-hero .lede { font-size:16.5px; line-height:1.45; margin-bottom:16px; }
      #main#main .guide-search input { height:54px; font-size:17px; padding-left:50px; } .guide-search svg { left:19px; top:17px; }
      .guide-bar .chip { min-height:52px; }
      .asks a { font-size:17px; min-height:58px; }
      #main#main .guide-jumps a { width:44px; padding:0; justify-content:center; } .guide-jumps a > span { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0,0,0,0); }
      #main#main .gcard h3 { font-size:19px; } .gcard h3 .t2 { font-size:15px; }
      [data-filter-group]:not([data-filter-active="search"]) .is-wall .gcard:not(.is-lead):not(.gcard-spons) .gcard-body { padding:52px 13px 13px; }
      #main#main .gcard-spons h3 { font-size:16px; } .gcard-spons .gcard-body { padding:10px 12px 12px !important; }
      .spons-badge { bottom:6px; left:6px; font-size:12px; letter-spacing:.05em; }
      [data-filter-group] .is-posters .gcard { min-height:380px !important; }
      .snans { grid-template-columns:repeat(2,minmax(0,1fr)); }
      /* short sections: compact rows, so phones reach the next topic sooner */
      #main .guide-groups .is-small.is-small { padding:36px var(--side) 0 !important; } .is-small .gg-head { margin-bottom:12px; }
      [data-filter-group]:not([data-filter-active="search"]) .is-small .guide-grid.guide-grid.guide-grid { grid-template-columns:minmax(0,1fr) !important; gap:0; }
      [data-filter-group]:not([data-filter-active="search"]) .is-small .gcard.gcard { grid-column:auto; flex-direction:row; align-items:center; gap:16px; padding:12px 0; border-top:1px solid var(--guide-line); border-radius:0 !important;
        & .gcard-img { flex:0 0 112px; border-radius:14px; } & .gcard-img img { aspect-ratio:auto !important; height:92px; } & .gcard-body { padding:0; } & .gmeta { margin-top:4px; } }
      #main .guides .guide-next { min-height:640px; padding-top:52px; } .guide-next img { inset:auto 0 0; height:62%; object-position:78% 50%; -webkit-mask-image:linear-gradient(transparent,#000 32%); mask-image:linear-gradient(transparent,#000 32%); }
    }"""


# How wide the picture itself is drawn in each section look, at its widest (closed, opened, filtered or in search results). It is wider than the card
# wherever a tall card crops the sides, so the card's own width would pick a file that looks soft. Used for our own cards.
WALL_SIZES = "(max-width: 640px) 320px, (max-width: 1000px) 44vw, 335px"
LOOK_SIZES = {
    "lead": "(max-width: 640px) 565px, (max-width: 1000px) 89vw, 715px",
    "posters": "(max-width: 640px) 470px, 530px",
    "thali": "(max-width: 640px) 62vw, (max-width: 1000px) 440px, 335px",
    "arches": "(max-width: 640px) 106vw, (max-width: 1000px) 90vw, 465px",
    "small": "(max-width: 640px) 320px, (max-width: 1000px) 90vw, 610px",
}


def _img(url, crop, w):
    """src plus the sizes we have: the smaller copies of our own cards, or a 2x Cloudinary version."""
    own = P.card_srcset(url)
    if own:
        return 'src="%s" srcset="%s"' % (url, own)
    one = P.cloudinary(url, "f_auto,q_auto,c_fill,g_auto,%s,w_%d" % (crop, w))
    two = P.cloudinary(url, "f_auto,q_auto,c_fill,g_auto,%s,w_%d" % (crop, 2 * w))
    return 'src="%s"' % one + (' srcset="%s %dw, %s %dw"' % (one, w, two, 2 * w) if two != one else "")


def _title(post):
    """The card title in two sizes: "Harihar Fort Trek" large, "Closure, Steps and Safety" small. The words are the post's own title, unchanged. Where the
    first half is only "Nashik Kumbh Mela 2027" it is the small part, or every Kumbh card would open with the same words."""
    title = P.short_title(post).replace("E-Pass", '<span class="nb">E-Pass</span>')
    m = re.match(r"(.+?)(: | \u2013 | \u2014 )(.+)$", title)
    if not m:
        return '<span class="t1">%s</span>' % title
    head, sep, tail = m.groups()
    big, small = ("t2 t-over", "t1") if head == "Nashik Kumbh Mela 2027" else ("t1", "t2")
    return '<span class="%s">%s</span><span class="sr-only">%s</span><span class="%s">%s</span>' % (big, head, sep, small, tail)


def art(post):
    return ART[post["slug"]][0] if post["slug"] in ART else post["image"]


def _tint(post):
    return ' style="--shade:%s"' % TINTS[post["slug"]] if post["slug"] in TINTS else ""


def _lead_img(post):
    """The large painting of a section: the 1600px version when the site has one."""
    hero = post["image"].replace("-card.webp", "-hero.webp")
    if post["slug"] in ART:
        return 'src="%s" srcset="%s 960w, %s 1600w"' % (ART[post["slug"]][0], ART[post["slug"]][0], ART[post["slug"]][1])
    if hero != post["image"] and os.path.isfile(os.path.join(P.ROOT, hero.lstrip("/"))):
        return 'src="%s" srcset="%s, %s 1600w"' % (post["image"], P.card_srcset(post["image"]), hero)
    return _img(post["image"], "ar_3:2", 800)


def _read(slug):
    mins = P.reading_time(slug)
    return "%d min read" % mins if mins else ""


def card(post, lead=False, look=""):
    slug = post["slug"]
    if P.card_srcset(art(post)):
        sizes = LOOK_SIZES["lead"] if lead else LOOK_SIZES.get(look, WALL_SIZES)
    else:
        sizes = "(max-width: 1000px) 92vw, 620px" if lead else "(max-width: 1000px) 46vw, 300px"
    read = _read(slug)
    # alt="" is deliberate: the card's own heading already names the article, so
    # a descriptive alt would simply be announced twice.
    return """        <a class="gcard%s" href="/blog/%s/" data-tags="%s" data-search="%s"%s>
          <div class="gcard-img">
            <img %s
                 sizes="%s"
                 width="600" height="400" alt="" loading="lazy" decoding="async" />
          </div>
          <div class="gcard-body">
            <h3>%s</h3>
            <p>%s</p>%s
          </div>
        </a>""" % (
        " is-lead" if lead else "", slug, P.CATEGORIES.get(post.get("category", ""), ("", "", "", ""))[1],
        P.esc((post["title"] + " " + post["excerpt"] + " " + post.get("category", "")).lower()), _tint(post),
        _lead_img(post) if lead else _img(art(post), "ar_3:2", 600),
        sizes, _title(post), P.trim(post["excerpt"]),
        '\n            <p class="gmeta">%s</p>' % read if read else "")


def in_order(category, items):
    """The section's lead guides first, then the rest in the order given (newest first). A lead that is no longer published is skipped."""
    lead = [p for slug in LEAD.get(category, []) for p in items if p["slug"] == slug]
    return lead + [p for p in items if p not in lead]


SNANS = [("kumbh.snan.1", "Nashik and Trimbakeshwar"), ("kumbh.snan.2", "Nashik and Trimbakeshwar"), ("kumbh.snan.3.nashik", "Ramkund, Nashik"),
         ("kumbh.snan.3.trimbak", "Kushavarta, Trimbakeshwar")]


def snan_board(today=None, facts=None):
    """The four Amrut Snan dates on the main card, read from data/facts.json. Dates that have passed say so and the coming one is marked Next, so the card is
    right before, during and after the season. Empty (the card then shows the guide's summary) unless every date is verified."""
    today = today or store.today()
    facts = facts or {f["id"]: f for f in store.load("facts")["facts"]}
    rows = [facts.get(fid) for fid, _ in SNANS]
    if not all(f and f["status"] == "verified" and store.is_date(f.get("value")) for f in rows):
        return ""
    days = [store.parse_dt(f["value"]).date() for f in rows]
    coming = next((d for d in days if d >= today), None)
    out = []
    for d, (_fid, place) in zip(days, SNANS):
        state = "Today" if d == today else "Passed" if d < today else "Next" if d == coming else ""
        cls = "is-past" if d < today else "is-next" if d == coming else ""
        out.append('<li class="%s"><time datetime="%s"><b>%d</b> %s <span>%d</span></time><span class="sn-place">%s</span>%s</li>'
                   % (cls, d.isoformat(), d.day, P.MONTHS[d.month - 1][:3], d.year, place, '<span class="sn-state">%s</span>' % state if state else ""))
    return '<ul class="snans">%s</ul>\n            <p class="sn-check">%s</p>' % (
        "".join(out), render.fact_badge("verified", min(f["verifiedAt"] for f in rows)))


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
    chips = ['          <button class="chip" type="button" data-filter="all" aria-pressed="true">All</button>']
    for cat in SECTION_ORDER:
        if counts.get(cat):
            chips.append('          <button class="chip" type="button" id="cat-%s" data-filter="%s" aria-pressed="false">%s</button>'
                         % (P.CATEGORIES[cat][1], P.CATEGORIES[cat][1], P.esc(SHORT[cat])))

    groups = []
    for cat in SECTION_ORDER:
        items = in_order(cat, [p for p in rest if p.get("category") == cat])
        if not items:
            continue
        _cls, anchor, heading, standfirst = P.CATEGORIES[cat]
        look, first = LOOK.get(cat, LOOK_DEFAULT)
        card_list = [card(p, lead=k == 0 and look.split()[0] in ("wall", "rows"), look=look.split()[0]) for k, p in enumerate(items)]
        if cat == "Kumbh Mela":
            for k, sc in enumerate(sponsored_cards()):
                card_list.insert(min(4 + k, len(card_list)), sc)             # 5th card (and 6th): start of the second row
        extra = len(card_list) - first
        card_list = card_list[:first] + [c.replace(' href="', ' data-extra href="', 1) for c in card_list[first:]]
        more = """
        <button class="guide-more" type="button" data-show-all>Show %d more<span class="sr-only"> in %s</span></button>""" % (extra, heading) if extra > 0 else ""
        groups.append("""      <section class="guide-group is-%s" id="%s" aria-labelledby="h-%s" data-n="%s" data-filter-section>
        <div class="gg-head">
        <h2 id="h-%s">%s</h2>
        <p class="gg-sub">%s</p>
        </div>
        <div class="guide-grid">
%s
        </div>%s
      </section>""" % (look, anchor, anchor, len(card_list) if len(card_list) < 4 else "many", anchor, heading, standfirst, "\n".join(card_list), more))

    asks = "\n".join('            <li><a href="/blog/%s/">%s <span aria-hidden="true">&rarr;</span></a></li>' % (slug, P.esc(q))
                     for q, slug in questions({p["slug"] for p in all_posts}, lifecycle.profile()["id"]))
    f_read = _read(featured["slug"])
    summary = "<p>%s</p>" % P.trim(featured["excerpt"], 210)
    if featured["slug"] == "kumbh-mela-2027-all-snan-dates":
        summary = snan_board() or summary
    arches = "\n".join('        <li><a href="#%s"><span class="arch"><img src="/img/topics/%s.webp" width="320" height="480" alt="" decoding="async" /></span><span class="arch-name">%s <span>%d guides</span></span></a></li>'
                       % (P.CATEGORIES[c][1], P.CATEGORIES[c][1], P.esc(SHORT[c]), counts[c]) for c in ARCHES if counts.get(c))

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
    <div class="hero-top">
      <h1>Nashik travel guides</h1>
      <div>
        <p class="lede">%d guides to the Kumbh Mela 2027, the temples and ghats, treks, food and vineyards, and the practical side of getting here.</p>
        <label class="guide-search">
          <span class="sr-only">Search the guides</span>
          <svg width="20" height="20" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="7" cy="7" r="5"/><path d="M11 11l4 4"/></svg>
          <input type="search" id="guide-query" data-filter-search="guides" placeholder="Try misal, trek or parking" autocomplete="off" />
        </label>
      </div>
    </div>
    <nav class="arches" aria-label="Guides by topic">
      <ul>
%s
      </ul>
    </nav>
  </section>

  <div data-filter-group="guides">
  <div class="guide-bar">
    <div class="guide-bar-inner">
      <div class="chips" role="group" aria-label="Filter guides by topic">
%s
      </div>
      <nav class="guide-jumps" aria-label="Find a guide">
        <a href="#guide-query"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="7" cy="7" r="5"/><path d="M11 11l4 4"/></svg><span>Search<span class="sr-only"> all guides</span></span></a>
      </nav>
    </div>
  </div>

  <div class="guides" data-filter-items data-filter-top>
    <p class="guide-status" data-filter-status role="status"></p>
    <div class="start" data-filter-section>
      <section aria-labelledby="featured-h" class="feature-band" data-tags="%s" data-search="%s">
        <h2 id="featured-h">The guide most people need first</h2>
        <a class="feature" href="/blog/%s/"%s>
          <div class="feature-img">
            <img %s sizes="(max-width: 1000px) 92vw, 720px"
                 width="760" height="570" alt="" decoding="async" />
          </div>
          <div class="feature-body">
            <h3>%s</h3>
            %s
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
      <div>
        <a class="btn btn-primary" href="/plan-your-trip/">Plan a trip</a>
        <a class="btn btn-outline" href="/discover-nashik/">Explore places</a>
        <a class="btn btn-outline" href="/kumbh-mela-2027/">Kumbh Mela 2027</a>
      </div>
      <p>Illustrative images created with AI</p>
      <img src="/godavari/ghats-1200.webp" srcset="/godavari/ghats-1200.webp 1200w, /godavari/ghats.webp 1983w" sizes="(max-width: 760px) 190vw, 100vw" width="1983" height="793" alt="" loading="lazy" decoding="async" />
    </section>
  </div>
  </div>
""" % (len(all_posts), arches, "\n".join(chips),
       P.CATEGORIES.get(featured.get("category", ""), ("", "", "", ""))[1],
       P.esc((featured["title"] + " " + featured["excerpt"]).lower()),
       featured["slug"], _tint(featured), _img(featured["image"], "ar_3:2", 900),
       _title(featured), summary, " &middot; " + f_read if f_read else "",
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

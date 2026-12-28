#!/usr/bin/env python3
"""
Run every generator in the order they depend on each other.

    python3 tools/build-all.py            # validate data, then build everything
    NT_NOW=2027-08-02T09:00:00+05:30 python3 tools/build-all.py   # build "as of" another moment

Order matters:
  1. data is validated first — a record that breaks the verification policy
     (a 'verified' fact with no source, a high-risk update with no approver...)
     stops the build before anything is generated
  2. hubs and destination pages are generated from data
  3. apply-verification adds the status notice and verification block to guides
  4. apply-chrome rewrites the shared header and footer on EVERY page
  5. the search index and the sitemap are built last, from what now exists
  6. version-assets adds ?v=<hash> to every stylesheet and script address
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
import importlib

import visitor_questions

version_assets = importlib.import_module("version-assets")

STEPS = [
    ("validate-data.py", "editorial data against the verification policy"),
    ("build-destinations.py", "destination pages and the Discover / Plan hubs"),
    ("build-guides.py", "distance hub, transport guides and Bhandardara"),
    ("build-about-pages.py", "author page and /advertise/"),
    ("build-blog.py", "the static guide index"),
    ("build-beecodes-preview.py", "BEECODES sponsored post #1 (live after payment; removes the old preview URL)"),
    ("build-beecodes-post2.py", "BEECODES sponsored post #2 (private preview until the editor confirms payment)"),
    ("build-beecodes-post3.py", "BEECODES sponsored post #3 (private preview until the editor confirms payment)"),
    ("build-disclaimer.py", "the disclaimer page"),
    ("build-updates.py", "/updates/, the archive and the feeds"),
    ("build-events.py", "/events/"),
    ("build-sources.py", "/sources/ — the public source registry"),
    ("build-editorial-policy.py", "/editorial-policy/"),
    ("build-transport.py", "/transport/"),
    ("build-accessible.py", "/accessible-nashik/"),
    ("build-kumbh.py", "the Kumbh hub and live updates"),
    ("build-articles.py", "Kumbh articles batch 1: stay, Trimbakeshwar hotels, Ramkund or Trimbakeshwar, Kushavarta, elderly guide, where-to-stay area table"),
    ("build-enquiry.py", "the Kumbh trip enquiry form and /privacy/"),
    ("build-stay-directory.py", "the stay directory (noindex until it has 5 sponsored listings)"),
    ("build-marathi.py", "the five Marathi pages under /mr/"),
    ("build-hindi.py", "the five Hindi pages under /hi/ (noindex until proofread)"),
    ("build-nashik-now.py", "/nashik-now/"),
    ("build-home.py", "the homepage"),
    ("apply-g-sections.py", "PR G: facts-driven sections (Goda Aarti answers and key facts on the Ramkund guide; Pind daan, Kumbh quick answers)"),
    ("build-article-nav.py", "in-article contents and reading progress"),
    ("apply-aeo.py", "quick answer, byline, Article/FAQ/Breadcrumb JSON-LD on hand-written guides"),
    ("apply-verification.py", "status notice + verification block on every guide"),
    ("apply-seo.py", "social tags, image sizes and sponsored-link marking on hand-written pages"),
    ("apply-affiliate.py", "sponsored/nofollow rel and optional affiliate parameters on booking links"),
    ("apply-enquiry-cta.py", "one enquiry call-to-action block on the Kumbh hub, stay and reach guides"),
    ("apply-kumbh-block.py", "the contextual 'Going for Kumbh 2027?' block on the distance hub, transport pages, Trimbakeshwar, Panchavati and Ramkund"),
    ("apply-site-alert.py", "the prominent notice (data/site-alerts.json) at the top of the pages it names, while its update is live"),
    ("apply-sponsor-tracking.py", "analytics attributes on sponsored articles and their /blog/ cards (data/sponsors.json); sponsored content untouched"),
    ("apply-contextual-links.py", "in-body contextual links into the Kumbh hub, where-to-stay and snan-dates pages (data/contextual-links.json)"),
    ("apply-snan-download.py", "downloadable calendar of verified Amrut Snan dates"),
    ("apply-embed-box.py", "the 'Use this on your site' iframe box on the Kumbh hub and the snan-dates guide"),
    ("apply-fact-cards.py", "the Kumbh dates sidebar card, generated from facts.json on every hand-written guide"),
    ("apply-kumbh.py", "Kumbh visual identity: theme class, imagery band and countdown on the Kumbh pages"),
    ("apply-hreflang.py", "reciprocal hreflang on the five English/Marathi page pairs"),
    ("apply-chrome.py", "shared header, footer and /site.js on every page"),
    ("build-home-guides.py", "the homepage's latest-guide cards"),
    ("build-embed.py", "/embed/kumbh-2027-dates/ (noindex iframe card)"),
    ("build-kumbh-map.py", "/kumbh-mela-2027/map/, the painted map (dates, parking, helplines and the temple notice from data/)"),
    ("build-press.py", "/press/ (media page)"),
    ("apply-check-notes.py", "plain-words 'Check before you go' treatment: drops chips that repeat a caveat, adds the closing note"),
    ("build-news-sitemap.py", "news-sitemap.xml (updates published in the last 48 hours)"),
    ("visitor_questions.py", "visitor answers and question directory"),
    ("apply-hub-spelling.py", "one spelling, Amrit Snan, on the English Kumbh hub"),
    ("build-home-lang.py", "Hindi and Marathi for the homepage language buttons"),
    ("inline-home-css.py", "the homepage's own CSS inside the page, so its first paint waits for no stylesheet"),
    ("build-search.py", "search index and /search/"),
    ("build-sitemap.py", "sitemap.xml"),
    ("build-seo-files.py", "robots.txt, _redirects, llms.txt, llms-full.txt, IndexNow key"),
    ("version-assets.py", "a version in every stylesheet and script address (always last)"),
]

version_assets.strip()   # every step below reads and writes plain addresses
failed = 0
for script, what in STEPS:
    print("\n\033[1m== %s\033[0m — %s" % (script, what))
    if script == "build-destinations.py":
        visitor_questions.clean()
    rc = subprocess.call([sys.executable, os.path.join(HERE, script)])
    if rc != 0:
        print("   FAILED (exit %d)" % rc)
        failed += 1
        if script == "validate-data.py":
            print("\nStopping: fix the data errors above first.")
            sys.exit(1)
sys.exit(1 if failed else 0)

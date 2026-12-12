#!/usr/bin/env python3
"""
/press/ (PR E6 item 15): a media page for journalists, bloggers and partners.

Facts come from data/facts.json (verified only, each with its source and date); images are the site-owned files named in data/press.json.
No email is invented: if press.json has no contactEmail the page links to the contact form.

Usage:  python3 tools/build-press.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import pagekit, store  # noqa: E402
from nt.paths import DATA  # noqa: E402
from nt.render import esc, fmt_date  # noqa: E402

PATH = "/press/"
CSS = """    .doc { max-width: 820px; margin: 0 auto; padding: var(--s-10) var(--gutter) var(--s-16); }
    .doc h2 { font-family: var(--font-display); font-size: 1.25rem; font-weight: 800; color: var(--ink); margin: var(--s-10) 0 var(--s-3); }
    .doc p, .doc li { color: var(--body-clr); line-height: var(--lh-prose); }
    .doc a { color: var(--primary); text-decoration: underline; text-underline-offset: 2px; }"""


def load_press():
    with open(os.path.join(DATA, "press.json"), encoding="utf-8") as fh:
        return json.load(fh)


def facts_html():
    rows = []
    for f in store.load("facts")["facts"]:
        if f.get("status") != "verified":
            continue
        src = f.get("source") or {}
        s = ('<a href="%s" rel="noopener">%s</a>' % (esc(src["url"]), esc(src["name"]))) if src.get("url") else esc(src.get("name", ""))
        rows.append("<li><strong>%s:</strong> %s <span class=\"muted\">(%s; verified %s)</span></li>" % (
            esc(f["subject"]), esc(f["fact"]) + " &mdash; " + esc(f["display"]), s, esc(fmt_date(f["verifiedAt"], short=True))))
    return "<ul>%s</ul>" % "".join(rows)


def build():
    cfg = load_press()
    if cfg.get("contactEmail"):
        contact = '<a href="mailto:%s">%s</a>' % (esc(cfg["contactEmail"]), esc(cfg["contactEmail"]))
    else:
        contact = '<a href="/contact/?topic=press">our contact form (choose &ldquo;Press &amp; media&rdquo;)</a>'
    gallery = ""
    for im in cfg["images"]:
        gallery += ('<figure><img src="%s" alt="%s" width="400" height="225" loading="lazy"><figcaption>'
                    '<a href="%s" download>Download 1600&times;900</a> &middot; <a href="%s" download>Download square</a></figcaption></figure>') % (
            esc(im["file"]), esc(im["alt"]), esc(im["file"]), esc(im["square"]))
    body = pagekit.page_head("For journalists, bloggers and partners",
                             "What NashikTourism.com is, the facts we have verified with their sources, how to reach us, and images you can use with credit.",
                             crumbs=[("Home", "/"), ("Press", None)], eyebrow="Press") + """
<section class="sec"><div class="inner"><div class="doc">
  <h2 id="about-the-site">What the site is</h2>
  <p>NashikTourism.com is an independent, source-checked travel guide to Nashik, Trimbakeshwar and the Simhastha Kumbh Mela 2026&ndash;28. It is written by the NashikTourism.com Editorial Team and is not an official body. Every claim that matters shows a status: Verified, Reported, Sources differ or Check before you go. Read how that works in our <a href="/editorial-policy/">editorial policy</a> and on the <a href="/about/editorial-team/">editorial team page</a>.</p>

  <h2 id="verified-facts">Facts we have verified</h2>
  <p>Each line below was checked by an editor against the cited source on the date shown. Anything not listed here is not verified; see the <a href="/kumbh-mela-2027/">Kumbh hub</a> for items still marked Reported.</p>
  %(facts)s

  <h2 id="contact">Contact</h2>
  <p>For interviews, corrections or partnerships, use %(contact)s.</p>

  <h2 id="images">Images</h2>
  <p><strong>Free to use with credit: NashikTourism.com, linked.</strong> These are illustrations made for this site.</p>
  <div class="press-gallery">%(gallery)s</div>

  <h2 id="embed">Embed the Kumbh snan dates</h2>
  <p>A small card with the four Amrut Snan dates and their status labels. Copy the snippet from the <a href="/kumbh-mela-2027/#embed-box-h">Kumbh hub</a>; the card is <a href="/embed/kumbh-2027-dates/" rel="nofollow">here</a>.</p>
</div></div></section>
""" % {"facts": facts_html(), "contact": contact, "gallery": gallery}
    html = pagekit.render(PATH, "Press: for journalists, bloggers and partners",
                          "Press page for NashikTourism.com: what the site is, facts verified against official sources with dates, a contact route and images free to use with credit.",
                          body, crumbs=[("Home", "/"), ("Press", PATH)], css=CSS, raw_title=True)
    pagekit.write(PATH, html)
    print("built " + PATH)


if __name__ == "__main__":
    build()

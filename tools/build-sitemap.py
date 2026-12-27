#!/usr/bin/env python3
"""
Regenerate sitemap.xml by walking the site directory, so a new page can never
be left out again (nine live URLs were missing before Phase 1).

lastmod policy — only dates we can actually stand behind, newest wins:
  * pages rewritten in Phase 1  -> PHASE1_DATE
  * blog posts                  -> their published date from posts.json
  * data/changelog.json, data/pages.json verification dates, and the timestamps
    on updates, events and facts (see data_lastmods)
  * anything else               -> the date carried in the previous sitemap,
                                   or no lastmod at all rather than a guess.
Pages carrying <meta name="robots" content="noindex"> are skipped.

Usage:  python3 tools/build-sitemap.py
"""
import json
import os
import re
import sys
from html import escape, unescape

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                     "..", "nashiktourism"))
SITE = "https://nashiktourism.com"
PHASE1_DATE = "2026-09-08"

PHASE1_PAGES = {
    "/", "/discover-nashik/", "/plan-your-trip/",
    "/discover-nashik/trimbakeshwar/", "/discover-nashik/panchavati/",
    "/discover-nashik/sula-vineyards/", "/discover-nashik/pandavleni-caves/",
    "/discover-nashik/igatpuri/",
}

# Carried forward from the previous sitemap — not invented here.
PRIOR = {"/contact/": "2026-04-17"}

# Rough ordering hint for humans reading the file; crawlers ignore priority.
ORDER = ["/", "/kumbh-mela-2027/", "/updates/", "/nashik-now/", "/events/", "/transport/", "/discover-nashik/",
         "/plan-your-trip/", "/accessible-nashik/", "/blog/", "/about/", "/editorial-policy/", "/sources/", "/contact/"]


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import i18n, pagekit  # noqa: E402


def url_for(path):
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    if rel == "index.html":
        return "/"
    return "/" + rel[:-len("index.html")]


def page_images(html, limit=8):
    """Absolute https images that are part of the page's content (inside <main>), plus its own
    og:image when that is not the site-wide default. Order kept, duplicates dropped."""
    i, j = html.find("<main"), html.rfind("</main>")
    body = html[i:j] if 0 <= i < j else ""
    found = []
    og = re.search(r'<meta property="og:image" content="([^"]+)"', html)
    for u in ([og.group(1)] if og else []) + re.findall(r'<img[^>]+\bsrc="(https://[^"]+)"', body):
        u = unescape(u)
        if u not in found and u != pagekit.SHARE_IMAGE and "rishu-bhosale-LO0KOsgTEA0" not in u:   # site-wide default images
            found.append(u)
    return found[:limit]


def newest(*dates):
    ds = [str(d)[:10] for d in dates if d]
    return max(ds) if ds else None


def data_lastmods():
    """lastmod from real records: the changelog, verification dates, and the
    timestamps on updates, events and facts. A page with none of these gets no
    lastmod at all rather than a guess."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from nt import content, store
    out = {}

    def bump(path, *dates):
        out[path] = newest(out.get(path), *dates)

    for e in store.load("changelog")["entries"]:
        bump(e["path"].split("#")[0], e["date"])
    from nt import aeo
    for path, meta in store.load("pages")["pages"].items():
        bump(path, meta.get("lastVerified"), meta.get("lastReviewed"), aeo.modified_for(path, meta))
    live = content.live_updates()
    bump("/updates/", *[x for u in live for x in (u["publishedAt"], u.get("verifiedAt"), u.get("lastCheckedAt"))])
    bump("/updates/archive/", *[u["publishedAt"] for u in content.archived_updates()])
    up, past = content.events()
    bump("/events/", *[x for e in up + past for x in (e.get("lastVerified"), e.get("lastCheckedAt"))])
    kumbh_live = content.kumbh_notices()
    bump("/kumbh-mela-2027/live-updates/",
         content.latest_stamp(kumbh_live, "publishedAt", "verifiedAt", "lastCheckedAt"),
         content.latest_stamp(content.upcoming_kumbh_dates(), "lastVerified", "lastCheckedAt"))
    facts = {f["id"]: f for f in store.load("facts")["facts"]}
    kumbh_facts = [f for fid, f in facts.items() if fid.startswith("kumbh.") or fid.startswith("safety.")]
    bump("/kumbh-mela-2027/", *[x for f in kumbh_facts for x in (f.get("lastCheckedAt"), f.get("verifiedAt"))])
    for sec in store.load("transport")["sections"]:
        bump("/transport/", *[x for fid in sec.get("facts", []) for x in (facts[fid].get("lastCheckedAt"), facts[fid].get("verifiedAt"))])
    return out


def _sponsored_pages():
    """Paid partner pages that are not in posts.json: their own dateModified is the lastmod."""
    out = set()
    for n in ("beecodes-post1.json", "beecodes-post2.json", "beecodes-post3.json"):
        try:
            cfg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", n), encoding="utf-8"))
        except OSError:
            continue
        if cfg.get("mode") == "live":
            out.add(cfg["finalPath"])
    return out


SPONSORED_PAGES = _sponsored_pages()


def main():
    posts = {p["slug"]: p.get("date") for p in
             json.load(open(os.path.join(ROOT, "posts.json"), encoding="utf-8"))}
    derived = data_lastmods()

    entries = []
    for dirpath, _dirnames, filenames in os.walk(ROOT):
        if "index.html" not in filenames:
            continue
        full = os.path.join(dirpath, "index.html")
        html = open(full, encoding="utf-8").read()
        if re.search(r'<meta name="robots" content="[^"]*noindex', html):
            continue
        loc = url_for(full)

        base = None
        if loc in PHASE1_PAGES:
            base = PHASE1_DATE
        elif loc.startswith("/blog/") and loc != "/blog/":
            base = posts.get(loc.strip("/").split("/")[-1])
        else:
            base = PRIOR.get(loc)
        if loc in SPONSORED_PAGES or loc in i18n.MR_PATHS or loc in i18n.HI_PATHS or (loc.startswith("/updates/") and loc not in ("/updates/", "/updates/archive/")):   # these pages carry their own dateModified
            m = re.search(r'"dateModified": "(\d{4}-\d{2}-\d{2})(?:T[^"]*)?"', html)   # cms.py writes a full IST timestamp for new updates; lastmod is its date
            base = m.group(1) if m else None
        entries.append((loc, newest(base, derived.get(loc)), page_images(html)))

    def sort_key(entry):
        loc = entry[0]
        return (ORDER.index(loc) if loc in ORDER else len(ORDER), loc)

    entries.sort(key=sort_key)

    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<?xml-stylesheet type="text/css" href="/sitemap.css"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for loc, lastmod, images in entries:
        out.append("  <url>")
        out.append("    <loc>%s%s</loc>" % (SITE, loc))
        for lang, url in i18n.alternates(loc):   # all ten pages of the five pairs, reciprocal and identical
            out.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (lang, url))
        if lastmod:
            out.append("    <lastmod>%s</lastmod>" % lastmod)
        for img in images:
            out.append("    <image:image><image:loc>%s</image:loc></image:image>" % escape(img))
        out.append("  </url>")
    out.append("</urlset>")
    out.append("")

    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))

    with_date = sum(1 for _, d, _i in entries if d)
    print("sitemap.xml: %d URLs (%d with lastmod, %d without)"
          % (len(entries), with_date, len(entries) - with_date))
    for loc, d, _i in entries:
        print("  %-62s %s" % (loc, d or "-"))


if __name__ == "__main__":
    main()

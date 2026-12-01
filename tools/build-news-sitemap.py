#!/usr/bin/env python3
"""
/news-sitemap.xml — a Google News sitemap: published updates from the LAST 48 HOURS only (Google ignores older items and
asks for no more than 1,000). Each item is the update's own page, /updates/<id>/, which carries the NewsArticle JSON-LD.
An empty window writes a valid, empty <urlset>. The daily rebuild keeps the window current. Referenced from robots.txt.

Being listed here does not enrol the site in Google News: that is done in Google Publisher Center (a person, not this script).
"""
import datetime as dt
import os
import sys
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import enums, render, store  # noqa: E402
from nt.paths import ROOT, SITE  # noqa: E402

WINDOW = dt.timedelta(hours=48)


def items(now=None):
    now = now or store.now()
    out = []
    for u in store.load("updates")["updates"]:
        if u.get("contentStatus") not in enums.LIVE_CONTENT_STATUS:
            continue
        pub = store.parse_dt(u["publishedAt"])
        if pub is None or pub > now or now - pub > WINDOW:
            continue
        out.append((pub, u))
    out.sort(key=lambda x: x[0], reverse=True)
    return [u for _p, u in out][:1000]


def xml(now=None):
    cfg = store.load("site-config")["news"]
    rows = []
    for u in items(now):
        pub = store.parse_dt(u["publishedAt"]).astimezone(store.IST)
        rows.append("  <url>\n    <loc>%s%s</loc>\n    <news:news>\n      <news:publication><news:name>%s</news:name><news:language>%s</news:language></news:publication>\n"
                    "      <news:publication_date>%s</news:publication_date>\n      <news:title>%s</news:title>\n    </news:news>\n  </url>"
                    % (SITE, render.update_url(u), escape(cfg["publicationName"]), escape(cfg["language"]),
                       pub.isoformat() if len(str(u["publishedAt"])) > 10 else str(u["publishedAt"]), escape(u["title"])))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<?xml-stylesheet type="text/css" href="/sitemap.css"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n%s\n</urlset>\n'
            % "\n".join(rows)).replace("\n\n</urlset>", "\n</urlset>")


def main():
    body = xml()
    with open(os.path.join(ROOT, "news-sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(body)
    print("news-sitemap.xml: %d item(s) from the last 48 hours" % body.count("<url>"))


if __name__ == "__main__":
    main()

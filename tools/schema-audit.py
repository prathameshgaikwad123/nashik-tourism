#!/usr/bin/env python3
"""
Which page types output which JSON-LD types, and whether the rules hold.

    python3 tools/schema-audit.py          # table + rule check (exit 1 on a violation)

Rules (PR D1): Organization + WebSite (no SearchAction, removed in PR E1) on the home page; Article with dateModified on guides;
BreadcrumbList on every page except the home page; Event only where its date is Verified (tools/check-event-jsonld.py
holds the field-level check). No other schema types may appear.
"""
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import store  # noqa: E402
from nt.paths import ROOT  # noqa: E402

ALLOWED = {"Organization", "WebSite", "WebPage", "CollectionPage", "Article", "BreadcrumbList", "FAQPage", "Event", "TouristDestination",
           "TouristAttraction", "NewsArticle", "ItemList", "ListItem", "Question", "Answer", "ImageObject", "Place", "PostalAddress",
           "Blog", "AboutPage", "ContactPage"}   # Blog/AboutPage already on the hubs; none is added by PR D1
TOP = {"Organization", "WebSite", "WebPage", "CollectionPage", "Article", "BreadcrumbList", "FAQPage", "Event", "TouristDestination", "NewsArticle", "AboutPage", "ContactPage"}
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def kind(path):
    if path == "/":
        return "home"
    if path.startswith("/mr/") or path.startswith("/hi/"):
        return "translated guide"
    if path.startswith("/updates/") and path not in ("/updates/", "/updates/archive/"):
        return "update (news)"
    if path.startswith("/blog/") and path != "/blog/":
        return "blog guide"
    if path.startswith("/transport/") and path != "/transport/":
        return "route guide"
    if path.startswith("/discover-nashik/") and path != "/discover-nashik/":
        return "destination"
    if path.startswith("/kumbh-mela-2027/"):
        return "kumbh hub"
    if path in ("/updates/", "/updates/archive/", "/events/", "/nashik-now/"):
        return "live data page"
    return "hub / other"


def pages():
    for dp, _d, files in os.walk(ROOT):
        if "index.html" in files:
            rel = os.path.relpath(os.path.join(dp, "index.html"), ROOT).replace(os.sep, "/")
            yield ("/" if rel == "index.html" else "/" + rel[:-len("index.html")]), os.path.join(dp, "index.html")


def nodes_of(html):
    out = []
    for blob in LD.findall(html):
        d = json.loads(blob)
        out += d.get("@graph", [d]) if isinstance(d, dict) else d
    return out


def main():
    verified = {f["id"] for f in store.load("facts")["facts"] if f["status"] == "verified"}
    by_kind = collections.defaultdict(lambda: collections.Counter())
    count = collections.Counter()
    problems = []
    for path, full in pages():
        html = open(full, encoding="utf-8").read()
        noindex = bool(re.search(r'<meta name="robots" content="[^"]*noindex', html))
        nodes = nodes_of(html)
        types = [n.get("@type") for n in nodes]
        k = kind(path)
        count[k] += 1
        for t in set(types):
            by_kind[k][t] += 1
        for t in set(types):
            if t not in ALLOWED and t not in TOP:
                problems.append("%s: schema type %s is not in the allowed list" % (path, t))
        if path == "/":
            site = next((n for n in nodes if n.get("@type") == "WebSite"), None)
            if "Organization" not in types or not site:
                problems.append("/: needs Organization + WebSite")
            if site and site.get("potentialAction"):
                problems.append("/: WebSite must not carry a SearchAction (retired; Googlebot crawls the template URL)")
        if k in ("blog guide", "route guide", "translated guide") or (k == "destination" and "Article" in types):
            art = next((n for n in nodes if n.get("@type") == "Article"), None)
            if not art or not art.get("dateModified"):
                problems.append("%s: guide without Article.dateModified" % path)
        if k == "update (news)":
            art = next((n for n in nodes if n.get("@type") == "NewsArticle"), None)
            if not art or not art.get("dateModified") or not art.get("datePublished"):
                problems.append("%s: update page without NewsArticle datePublished/dateModified" % path)
            elif (art.get("author") or {}).get("@type") != "Organization" or not art.get("image") or art["image"][0].get("width", 0) < 1200:
                problems.append("%s: NewsArticle needs the Organization author and an image at least 1200px wide" % path)
        if path not in ("/", "/404.html") and not noindex and "BreadcrumbList" not in types:
            problems.append("%s: no BreadcrumbList" % path)
        if "Event" in types and path != "/events/":
            problems.append("%s: Event markup outside /events/" % path)
    print("%-18s %5s  %s" % ("page type", "pages", "JSON-LD types (pages carrying each)"))
    for k in sorted(count):
        print("%-18s %5d  %s" % (k, count[k], ", ".join("%s %d" % (t, n) for t, n in sorted(by_kind[k].items()))))
    if problems:
        print("\nVIOLATIONS")
        for p in problems:
            print("  " + p)
    else:
        print("\nrules hold")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()

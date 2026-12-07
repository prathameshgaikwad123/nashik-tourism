#!/usr/bin/env python3
"""
Pre-merge link check (PR E safety rule): every URL in sitemap.xml resolves to a built page, every redirect target resolves, and no
redirect source is still a built page (so nothing in either list can return a 404). Local, standard library only.

Usage:  python3 tools/check-sitemap-links.py        # exit 1 on any problem
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt.paths import DATA, ROOT, SITE  # noqa: E402


def exists(path):
    p = os.path.join(ROOT, path.strip("/"))
    return os.path.isfile(os.path.join(p, "index.html")) or (os.path.isfile(p) and not path.endswith("/"))


def main():
    problems = []
    urls = re.findall(r"<loc>([^<]+)</loc>", open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read())
    for u in urls:
        path = u.replace(SITE, "")
        if not exists(path):
            problems.append("sitemap URL has no page: %s" % u)
    rows = json.load(open(os.path.join(DATA, "redirects.json"), encoding="utf-8"))["redirects"]
    for r in rows:
        if not exists(r["to"]):
            problems.append("redirect target missing: %s -> %s" % (r["from"], r["to"]))
        if r["from"].endswith("/") and exists(r["from"]):      # a slashless source is the canonical form of its own target (add-trailing-slash rule)
            problems.append("redirect source is still a page: %s" % r["from"])
        if SITE + r["from"] in urls:
            problems.append("redirect source is still in the sitemap: %s" % r["from"])
    for p in problems:
        print("  ERROR", p)
    print("%d sitemap URLs and %d redirects checked: %d problem(s)" % (len(urls), len(rows), len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

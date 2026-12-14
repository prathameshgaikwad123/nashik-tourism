#!/usr/bin/env python3
"""
Marks sponsored placements for analytics (data/sponsors.json, tools/nt/sponsors.py): adds data-sponsor, data-sponsor-content and
data-sponsor-placement to the OPENING TAG of the sponsored article and of its card on /blog/. Nothing inside the sponsored content is
touched. site.js reads these attributes to report sponsor_article_view, sponsor_impression, sponsor_click and partner_click.
Idempotent (attributes are replaced, not repeated). Run after the page builders and apply-site-alert, before apply-chrome.

Usage:  python3 tools/apply-sponsor-tracking.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import sponsors  # noqa: E402
from nt.paths import ROOT  # noqa: E402
from nt.render import esc  # noqa: E402

ATTR = re.compile(r'\s+data-sponsor(?:-content|-placement)?="[^"]*"')


def mark(tag, sponsor, content, placement):
    tag = ATTR.sub("", tag)
    return tag[:-1] + ' data-sponsor="%s" data-sponsor-content="%s" data-sponsor-placement="%s">' % (esc(sponsor), esc(content), placement)


def read(rel):
    with open(os.path.join(ROOT, rel.strip("/"), "index.html"), encoding="utf-8") as fh:
        return fh.read()


def write(rel, html):
    with open(os.path.join(ROOT, rel.strip("/"), "index.html"), "w", encoding="utf-8") as fh:
        fh.write(html)


def sub_once(pattern, html, fn, what):
    found = list(re.finditer(pattern, html))
    if len(found) != 1:
        raise SystemExit("ERROR: %s: expected exactly one match, found %d" % (what, len(found)))
    m = found[0]
    return html[:m.start()] + fn(m.group(0)) + html[m.end():]


def main():
    bad = sponsors.problems()
    if bad:
        raise SystemExit("data/sponsors.json:\n  " + "\n  ".join(bad))
    marked = {}
    for s, p in sponsors.placements():
        html = read(p["path"])
        html = sub_once(r'<article class="article-body"[^>]*>', html, lambda t: mark(t, s["id"], p["contentId"], "article"), p["path"])
        write(p["path"], html)
        marked.setdefault("/blog/", []).append((s["id"], p))
    if marked:
        html = read("/blog/")
        for sid, p in marked["/blog/"]:
            if p.get("blogCard"):
                html = sub_once(r'<a class="gcard gcard-spons"[^>]*href="%s"[^>]*>' % re.escape(p["path"]), html,
                                lambda t, sid=sid, p=p: mark(t, sid, p["contentId"], "blog_card"), "/blog/ card for " + p["path"])
        write("/blog/", html)
    print("sponsor tracking: %d sponsored article(s) marked" % len(sponsors.placements()))


if __name__ == "__main__":
    main()

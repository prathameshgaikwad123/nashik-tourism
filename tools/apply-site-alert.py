#!/usr/bin/env python3
"""
Places the prominent notice (tools/nt/sitealert.py, one component) on the pages listed in data/site-alerts.json, while the update it shows
is live: the full notice as the first element of the article body, and a one-line chip directly under the page title. Marker based and idempotent: every run first removes any alert it placed
earlier (on any page), so an expired or unpublished notice disappears on the next build. Run after the page builders and before
apply-chrome.

Usage:  python3 tools/apply-site-alert.py [--check]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import sitealert  # noqa: E402
from nt.paths import ROOT  # noqa: E402

BLOCK = re.compile(r"[ \t]*" + re.escape(sitealert.B) + r".*?" + re.escape(sitealert.E) + r"\n?", re.S)
CHIP = re.compile(r"[ \t]*" + re.escape(sitealert.CB) + r".*?" + re.escape(sitealert.CE) + r"\n?", re.S)
BODY = re.compile(r'<(?:article class="(?:article-body|dest-body)"|section aria-labelledby="q-h"|div class="places-wrap")[^>]*>\n?')     # guides use article-body, destination pages dest-body, the places hub places-wrap


TOC_ITEM = re.compile(r'[ \t]*<li><a href="#(sa-h-[^"]+)">[^<]*</a></li>\n?')   # "On this page" entry the article nav made from the notice's heading


def drop_dead_toc_links(html):
    """An expired notice takes its heading with it; its "On this page" entry must go too, or the link points at nothing
    (seo-check reports a broken anchor and the next release fails)."""
    return TOC_ITEM.sub(lambda m: m.group(0) if 'id="%s"' % m.group(1) in html else "", html)


def apply(html, path, updates):
    html = CHIP.sub("", BLOCK.sub("", html))
    if not updates:
        return drop_dead_toc_links(html)
    m = BODY.search(html)
    h = re.search(r"</h1>\n?", html[html.find("<main"):]) if "<main" in html else None
    if m is None or h is None:
        raise SystemExit("ERROR: %s: no article body or page title to place the notice around" % path)
    body = html[:m.end()] + "".join(sitealert.html(u) for u in updates) + html[m.end():]
    cut = body.find("<main") + h.end()                                   # the chip sits directly under the page title
    return body[:cut] + "".join(sitealert.chip_html(u) for u in updates) + body[cut:]


def main():
    check = "--check" in sys.argv
    named = set(sitealert.pages())
    changed = placed = 0
    for dirpath, _d, files in os.walk(ROOT):
        if "index.html" not in files:
            continue
        full = os.path.join(dirpath, "index.html")
        rel = os.path.relpath(dirpath, ROOT).replace(os.sep, "/")
        path = "/" if rel == "." else "/" + rel + "/"
        with open(full, encoding="utf-8") as fh:
            before = fh.read()
        if path not in named and sitealert.B not in before and sitealert.CB not in before:
            continue
        updates = sitealert.live_for(path) if path in named else []
        placed += len(updates)
        after = apply(before, path, updates)
        if after != before:
            changed += 1
            if not check:
                with open(full, "w", encoding="utf-8") as fh:
                    fh.write(after)
    missing = [p for p in named if not os.path.isfile(os.path.join(ROOT, p.strip("/"), "index.html"))]
    if missing:
        raise SystemExit("ERROR: data/site-alerts.json names pages that do not exist: %s" % ", ".join(missing))
    print("%s %d page(s); %d notice(s) in place" % ("would update" if check else "updated", changed, placed))


if __name__ == "__main__":
    main()

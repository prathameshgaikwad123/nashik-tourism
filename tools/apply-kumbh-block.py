#!/usr/bin/env python3
"""
Places the contextual "Going for Kumbh 2027?" block (tools/nt/kumbhblock.py, one component) after the first answer section of the
distance hub, the five /transport/ pages, the Trimbakeshwar and Panchavati destination pages and the Ramkund guide.
Marker based and idempotent; run after apply-verification and before apply-chrome.

Usage:  python3 tools/apply-kumbh-block.py [--check]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import kumbhblock  # noqa: E402
from nt.paths import ROOT  # noqa: E402

BLOCK = re.compile(r"[ \t]*" + re.escape(kumbhblock.B) + r".*?" + re.escape(kumbhblock.E) + r"\n?", re.S)
ARTICLE_ANCHOR = re.compile(r"<!-- END:NT-STATUS -->\n?|<!-- END:NT-QA -->\n?")      # after the quick answer and its status notice
DEST_ANCHOR = re.compile(r'<p class="qf-verified">.*?</p>\s*</div>\n?', re.S)         # after the quick-facts panel
PAGES = {
    "/blog/trimbakeshwar-to-nashik-distance-route/": ARTICLE_ANCHOR,
    "/transport/nashik-road-station-to-trimbakeshwar/": ARTICLE_ANCHOR,
    "/transport/trimbakeshwar-to-panchavati-ramkund/": ARTICLE_ANCHOR,
    "/transport/shirdi-to-trimbakeshwar/": ARTICLE_ANCHOR,
    "/transport/mumbai-to-trimbakeshwar/": ARTICLE_ANCHOR,
    "/transport/pune-to-trimbakeshwar/": ARTICLE_ANCHOR,
    "/transport/nashik-cbs-to-trimbakeshwar/": ARTICLE_ANCHOR,
    "/transport/igatpuri-to-trimbakeshwar/": ARTICLE_ANCHOR,
    "/transport/nashik-airport-to-trimbakeshwar/": ARTICLE_ANCHOR,
    "/transport/trimbakeshwar-to-sula-vineyards/": ARTICLE_ANCHOR,
    "/blog/ramkund-ghat-nashik-guide/": ARTICLE_ANCHOR,
    "/discover-nashik/trimbakeshwar/": DEST_ANCHOR,
    "/discover-nashik/panchavati/": DEST_ANCHOR,
    "/discover-nashik/sula-vineyards/": DEST_ANCHOR,
}


def apply(html, path):
    html = BLOCK.sub("", html)
    anchor = PAGES[path]
    last = None
    for m in anchor.finditer(html):
        last = m
        if anchor is ARTICLE_ANCHOR and m.group(0).startswith("<!-- END:NT-QA") and "<!-- END:NT-STATUS -->" in html[m.end():m.end() + 2500]:
            continue                       # the status notice follows the quick answer: insert after it instead
        break
    if last is None:
        raise SystemExit("ERROR: %s: no anchor for the Kumbh block" % path)
    return html[:last.end()] + "\n" + kumbhblock.html() + html[last.end():]


def main():
    check = "--check" in sys.argv
    changed = 0
    for path in PAGES:
        full = os.path.join(ROOT, path.strip("/"), "index.html")
        before = open(full, encoding="utf-8").read()
        after = apply(before, path)
        if after != before:
            changed += 1
            if not check:
                open(full, "w", encoding="utf-8").write(after)
    print("%s %d page(s)" % ("would update" if check else "updated", changed))


if __name__ == "__main__":
    main()

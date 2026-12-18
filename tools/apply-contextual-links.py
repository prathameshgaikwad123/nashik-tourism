#!/usr/bin/env python3
"""
In-body contextual links from data/contextual-links.json: into /kumbh-mela-2027/, /blog/where-to-stay-nashik-kumbh-mela/ and
/blog/kumbh-mela-2027-all-snan-dates/ (PR E3 item 7), and, from the Step 01 follow-up, the accommodation sub-guides, the Ramkund guide
and the Trimbakeshwar pages where a page already discusses them. Marker based and idempotent; run after the page builders and before apply-chrome.

Usage:  python3 tools/apply-contextual-links.py [--check]
"""
import importlib.util
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt.paths import DATA, ROOT  # noqa: E402

B, E = "<!-- BEGIN:NT-CTX-LINK -->", "<!-- END:NT-CTX-LINK -->"
BLOCK = re.compile(r"[ \t]*" + re.escape(B) + r".*?" + re.escape(E) + r"\n?", re.S)


def apply(html, rows):
    html = BLOCK.sub("", html)
    for r in rows:
        m = re.search(r["after"], html)
        if not m:
            raise SystemExit("ERROR: %s: anchor %r not found" % (r["page"], r["after"]))
        j = html.find("</p>", m.end())
        if j == -1:
            raise SystemExit("ERROR: %s: no paragraph after %r" % (r["page"], r["after"]))
        j += len("</p>")
        html = html[:j] + "\n" + B + '<p class="ctx-link">' + r["html"] + "</p>" + E + html[j:]
    return html


def stay_directory_indexable():
    """True once data/listings.json holds enough listings for the directory to be indexable (same rule as build-stay-directory.py)."""
    spec = importlib.util.spec_from_file_location("stay_directory", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build-stay-directory.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return len(mod.load()) >= mod.MIN_INDEXABLE


def main():
    check = "--check" in sys.argv
    data = json.load(open(os.path.join(DATA, "contextual-links.json"), encoding="utf-8"))
    rows = list(data["links"])
    if stay_directory_indexable():   # a link to a noindex page is a dead end; add them only when the directory is live
        rows += data["stayDirectoryLinks"]
    by = {}
    for r in rows:
        by.setdefault(r["page"], []).append(r)
    changed = 0
    for path, rs in by.items():
        full = os.path.join(ROOT, path.strip("/"), "index.html")
        before = open(full, encoding="utf-8").read()
        after = apply(before, rs)
        if after != before:
            changed += 1
            if not check:
                open(full, "w", encoding="utf-8").write(after)
    print("%s %d page(s), %d link sentence(s)" % ("would update" if check else "updated", changed, len(rows)))


if __name__ == "__main__":
    main()

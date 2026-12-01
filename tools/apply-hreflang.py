#!/usr/bin/env python3
"""
Write the reciprocal hreflang block into the <head> of all ten pages that belong to an English/Marathi pair
(registry: tools/nt/i18n.py). Idempotent and marker-based, like apply-aeo.py.

Each page of a pair gets exactly the same three alternates:

    hreflang="en"        -> the English URL
    hreflang="mr"        -> the Marathi URL
    hreflang="x-default" -> the English URL

plus its own self-referencing canonical, which every page already carries. Reciprocity must be exact or
Google discards the cluster; tools/tests/test_marathi.py asserts it for every pair on the built HTML.

Usage:  python3 tools/apply-hreflang.py [--check]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import i18n  # noqa: E402
from nt.paths import ROOT  # noqa: E402

BEGIN, END = "<!-- BEGIN:NT-HREFLANG -->", "<!-- END:NT-HREFLANG -->"
BLOCK_RE = re.compile(r"[ \t]*" + re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n?", re.S)
CANON_RE = re.compile(r'(<link rel="canonical" href="[^"]+"\s*/>\n)')


def block(path):
    if not i18n.alternates(path):
        return ""      # a noindex Hindi page carries no hreflang
    lines = ['  <link rel="alternate" hreflang="%s" href="%s" />' % (lang, url) for lang, url in i18n.alternates(path)]
    return "  %s\n%s\n  %s\n" % (BEGIN, "\n".join(lines), END)


def file_for(path):
    return os.path.join(ROOT, path.strip("/"), "index.html")


def apply(html, path):
    html = BLOCK_RE.sub("", html)
    html, n = CANON_RE.subn(lambda m: m.group(1) + block(path), html, count=1)
    if n != 1:
        raise SystemExit("ERROR: %s has no canonical link to anchor hreflang on" % path)
    return html


def main():
    check = "--check" in sys.argv
    changed = 0
    for cl in i18n.CLUSTERS:
        for path in (cl["en"], cl["mr"], cl["hi"]):
            full = file_for(path)
            if not os.path.isfile(full):
                raise SystemExit("ERROR: %s does not exist; build it before apply-hreflang" % path)
            before = open(full, encoding="utf-8").read()
            after = apply(before, path)
            if after != before:
                changed += 1
                if not check:
                    open(full, "w", encoding="utf-8").write(after)
    print("%s %d page(s) (%d clusters)" % ("would update" if check else "updated", changed, len(i18n.CLUSTERS)))


if __name__ == "__main__":
    main()

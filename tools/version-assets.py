#!/usr/bin/env python3
"""
Give every stylesheet and script a version in its address, so browsers can keep them for a year without ever using an old one.

    /style.css  ->  /style.css?v=3f2a9c01de      (the first 10 characters of the file's SHA-256)

build-all.py calls strip() before the first step, so every other generator works with plain addresses, and runs this file last. Pages
themselves are always re-checked, so a changed file reaches visitors with the next page they open. _headers (build-seo-files.py) gives the
long cache life only to the files in versioned(). /search.js is not one of them: site.js loads it by its plain address.
"""
import hashlib
import os
import re

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nashiktourism"))
UNVERSIONED = ("/search.js", "/sitemap.css")   # loaded by address from site.js and from the XML sitemaps
REF = re.compile(r'(<(?:link|script|style)\b[^>]*?\s(?:href|src|data-from)=")([^"?:]+\.(?:css|js))(?:\?v=[0-9a-f]{10})?(")')


def pages():
    for folder, _dirs, files in os.walk(ROOT):
        for name in sorted(files):
            if name.endswith(".html"):
                yield os.path.join(folder, name)


def asset_path(page, ref):
    """The site address of a reference; two guides link ../../style.css."""
    full = os.path.join(ROOT, ref.lstrip("/")) if ref.startswith("/") else os.path.join(os.path.dirname(page), ref)
    return "/" + os.path.relpath(os.path.normpath(full), ROOT).replace(os.sep, "/")


def rewrite(version):
    for page in pages():
        with open(page, encoding="utf-8", newline="") as fh:
            html = fh.read()
        new = REF.sub(lambda m: m.group(1) + m.group(2) + version(asset_path(page, m.group(2))) + m.group(3), html)
        if new != html:
            with open(page, "w", encoding="utf-8", newline="") as fh:
                fh.write(new)


def versioned():
    """Site addresses of every stylesheet and script that pages load with a version."""
    out = set()
    for page in pages():
        with open(page, encoding="utf-8") as fh:
            out |= {asset_path(page, m.group(2)) for m in REF.finditer(fh.read())}
    return sorted(out - set(UNVERSIONED))


def strip():
    rewrite(lambda path: "")


def main():
    seen = {}

    def version(path):
        if path in UNVERSIONED:
            return ""
        if path not in seen:
            with open(os.path.join(ROOT, path.lstrip("/")), "rb") as fh:
                seen[path] = "?v=" + hashlib.sha256(fh.read()).hexdigest()[:10]
        return seen[path]

    rewrite(version)
    print("%d stylesheets and scripts carry a version" % len(seen))


if __name__ == "__main__":
    main()

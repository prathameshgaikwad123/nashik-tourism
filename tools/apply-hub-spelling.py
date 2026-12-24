#!/usr/bin/env python3
"""
"Amrit Snan" on the English Kumbh hub, the spelling most people search for.

Shared parts (countdown, calendar download, embed box, facts, visitor answers) say "Amrut Snan", the Authority's spelling, on
every other page. This pass covers the hub's <head> (search text and JSON-LD) and <main> only, so the site-wide countdown bar is
untouched. It keeps "Amrut Snan" in the official calendar's name, in the spelling note and in change-log records of the
official term. URLs and file names use hyphens and are never touched. Idempotent; runs after everything that writes to the hub.

Usage:  python3 tools/apply-hub-spelling.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt.paths import ROOT  # noqa: E402

HUB = "/kumbh-mela-2027/"
SPELLING = re.compile(r"(?<!official )(?<!writes )(?<!written )(?<!term )Amrut Snan")
PARTS = re.compile(r"<head>.*?</head>|<main\b.*?</main>", re.S)


def apply(html):
    return PARTS.sub(lambda m: SPELLING.sub("Amrit Snan", m.group(0)), html)


def main():
    path = os.path.join(ROOT, HUB.strip("/"), "index.html")
    with open(path, encoding="utf-8") as fh:
        before = fh.read()
    after = apply(before)
    if after != before:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(after)
    print("hub spelling: %s" % ("updated" if after != before else "already up to date"))


if __name__ == "__main__":
    main()

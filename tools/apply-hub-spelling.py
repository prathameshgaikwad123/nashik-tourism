#!/usr/bin/env python3
"""
"Amrit Snan" on the English Kumbh hub, the spelling most people search for.

Shared parts (countdown, calendar download, embed box, facts, visitor answers) say "Amrut Snan", the Authority's spelling, on
every other page. This pass gives the hub one spelling whatever part a phrase came from. It keeps the two places that name the
other spelling ("written Amrut Snan") and the change log's record of the official "term Amrut Snan". URLs and file names
use hyphens and are never touched. Idempotent; runs after everything that writes to the hub.

Usage:  python3 tools/apply-hub-spelling.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt.paths import ROOT  # noqa: E402

HUB = "/kumbh-mela-2027/"
SPELLING = re.compile(r"(?<!written )(?<!term )Amrut Snan")


def apply(html):
    return SPELLING.sub("Amrit Snan", html)


def main():
    path = os.path.join(ROOT, HUB.strip("/"), "index.html")
    with open(path, encoding="utf-8") as fh:
        before = fh.read()
    after = apply(before)
    if after != before:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(after)
    print("hub spelling: %d phrase(s) updated" % len(SPELLING.findall(before)))


if __name__ == "__main__":
    main()

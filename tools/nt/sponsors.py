"""The sponsor registry for analytics (data/sponsors.json): which pages and cards are sponsored placements.

Used by tools/apply-sponsor-tracking.py (adds data-sponsor attributes), build-stay-directory.py (listings) and the tests.
"""
import os
import re

from . import store
from .paths import ROOT

ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,58}[a-z0-9]$")


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")[:60] or "sponsor"


def registry():
    return store.load("sponsors")["sponsors"]


def placements():
    """[(sponsor, placement)] for every registered piece of sponsored content."""
    return [(s, p) for s in registry() for p in s["placements"]]


def problems():
    out, seen_ids, seen_paths = [], set(), set()
    for s in registry():
        if not ID_RE.match(s.get("id", "")):
            out.append("sponsor id %r must be lowercase letters, digits and hyphens" % s.get("id"))
        for p in s.get("placements", []):
            cid = p.get("contentId", "")
            if not ID_RE.match(cid):
                out.append("contentId %r must be lowercase letters, digits and hyphens" % cid)
            if cid in seen_ids:
                out.append("duplicate contentId %s" % cid)
            seen_ids.add(cid)
            path = p.get("path", "")
            if path in seen_paths:
                out.append("duplicate path %s" % path)
            seen_paths.add(path)
            if not os.path.isfile(os.path.join(ROOT, path.strip("/"), "index.html")):
                out.append("%s is not a built page" % path)
            if not p.get("partnerDomains"):
                out.append("%s: partnerDomains is empty" % cid)
    return out

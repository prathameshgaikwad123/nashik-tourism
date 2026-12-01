"""Every outbound link to a booking / OTA domain: rel sponsored nofollow, a visible 'Affiliate link' marker, and a disclosure
line at the top of the page linking to /editorial-policy/#affiliate."""
import importlib.util
import os
import re
import sys
import unittest
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, ".."))
ROOT = os.path.join(os.path.normpath(os.path.join(TOOLS, "..")), "nashiktourism")
sys.path.insert(0, TOOLS)

spec = importlib.util.spec_from_file_location("apply_affiliate", os.path.join(TOOLS, "apply-affiliate.py"))
aff = importlib.util.module_from_spec(spec)
spec.loader.exec_module(aff)

LINK = re.compile(r"<a\s[^>]*>.*?</a>(?: <span class=\"aff-mark\">Affiliate link</span>)?", re.S)


def pages():
    for dp, _d, files in os.walk(ROOT):
        for n in files:
            if n.endswith(".html") and n != "nav-template.html":
                yield os.path.join(dp, n)


def booking_links(html):
    for m in LINK.finditer(html):
        tag = re.match(r"<a\s[^>]*>", m.group(0)).group(0)
        href = (re.search(r'data-aff-base="([^"]*)"', tag) or re.search(r'href="([^"]*)"', tag))
        if href and (aff.partner_for(href.group(1)) or aff.OTHER.search(urlparse(href.group(1)).hostname or "")):
            yield m.group(0), tag


class AffiliateDisclosure(unittest.TestCase):
    def test_every_booking_link_is_sponsored_nofollow_and_marked(self):
        total = 0
        for f in pages():
            h = open(f, encoding="utf-8").read()
            for full, tag in booking_links(h):
                total += 1
                rel = re.search(r'\brel="([^"]*)"', tag)
                rels = set(rel.group(1).split()) if rel else set()
                self.assertTrue({"sponsored", "nofollow"} <= rels, "%s: booking link without rel=sponsored nofollow: %s" % (f, tag[:120]))
                self.assertTrue(full.endswith('<span class="aff-mark">Affiliate link</span>'), "%s: booking link without the visible marker: %s" % (f, tag[:120]))
        self.assertGreater(total, 30, "expected the existing hotel links to be found")

    def test_pages_with_booking_links_open_with_the_disclosure(self):
        for f in pages():
            h = open(f, encoding="utf-8").read()
            has = any(True for _ in booking_links(h))
            disc = '<a href="/editorial-policy/#affiliate">How this works</a>' in h
            self.assertEqual(has, disc, f)
            if has:
                self.assertEqual(h.count("BEGIN:NT-AFF-DISCLOSURE"), 1, f)
                # before the first booking link
                self.assertLess(h.index("BEGIN:NT-AFF-DISCLOSURE"), h.index('class="aff-mark"'), f)

    def test_editorial_policy_has_the_affiliate_section(self):
        h = open(os.path.join(ROOT, "editorial-policy", "index.html"), encoding="utf-8").read()
        self.assertIn('id="affiliate"', h)
        for phrase in ("may earn a commission", "Listings are not paid for", "Commission never changes ranking or verification status"):
            self.assertIn(phrase, h)

    def test_cited_distance_sources_are_not_treated_as_booking_links(self):
        # savaari / ixigo / uber are cited as sources of a figure, not booking partners; they keep their plain source rel
        h = open(os.path.join(ROOT, "transport", "shirdi-to-trimbakeshwar", "index.html"), encoding="utf-8").read()
        self.assertIn("savaari.com", h)
        self.assertNotIn("Affiliate link", h)


if __name__ == "__main__":
    unittest.main()

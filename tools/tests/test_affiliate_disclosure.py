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
        if href and not aff.is_editorial_source(tag) and (aff.partner_for(href.group(1)) or aff.OTHER.search(urlparse(href.group(1)).hostname or "")):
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

    def test_explicit_editorial_sources_are_only_unpaid_stay_evidence(self):
        from html import unescape
        from nt import store
        from articles.p2_hotels_trimbak import HOTEL_ROUTES
        evidence_by_page = {
            "blog/where-to-stay-nashik-kumbh-mela/index.html": set(store.load("stay-finder")["sources"].values()),
            "blog/hotels-near-trimbakeshwar/index.html": {row[4] for row in HOTEL_ROUTES},
        }
        total = 0
        for f in pages():
            h = open(f, encoding="utf-8").read()
            for m in LINK.finditer(h):
                tag = re.match(r"<a\s[^>]*>", m.group(0)).group(0)
                if not re.search(r"\sdata-editorial-source(?=\s|>)", tag):
                    continue
                total += 1
                page = os.path.relpath(f, ROOT)
                self.assertIn(page, evidence_by_page)
                href = unescape(re.search(r'href="([^"]+)"', tag).group(1))
                self.assertIn(href, evidence_by_page[page], "an exemption must be backed by that page’s stay evidence")
                self.assertIsNone(aff.partner_for(href), "no affiliate partner can be exempted")
                self.assertTrue(aff.is_editorial_source(tag))
                self.assertNotRegex(tag, r'data-track=|data-aff-base=|rel="[^"]*sponsored')
                self.assertNotIn('class="aff-mark"', m.group(0))
        self.assertGreaterEqual(total, 36 + len(HOTEL_ROUTES))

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

    def test_booking_cj_placements_and_tracking(self):
        from html import unescape
        from urllib.parse import parse_qs
        expected = {
            "discover-nashik/bhandardara/index.html": {"bhandardara-guide": "Bhandardara"},
            "blog/trimbakeshwar-to-nashik-distance-route/index.html": {"distance-trimbak": "Trimbakeshwar"},
            "kumbh-mela-2027/index.html": {"kumbh-hub-nashik": "Nashik", "kumbh-hub-trimbak": "Trimbakeshwar"},
            "blog/where-to-stay-nashik-kumbh-mela/index.html": {"kumbh-stay": "Nashik", "kumbh-stay-sidebar": "Nashik"},
            "blog/hotels-near-trimbakeshwar/index.html": {"trimbak-stay": "Trimbakeshwar"},
        }
        for f in pages():
            h = open(f, encoding="utf-8").read()
            found = {}
            for _, tag in booking_links(h):
                href = unescape(re.search(r'href="([^"]+)"', tag).group(1))
                if not aff.aeo.is_booking_cj(href):
                    continue
                q = parse_qs(urlparse(href).query)
                sid = q["sid"][0]
                self.assertNotIn(sid, found, f)
                found[sid] = parse_qs(urlparse(q["url"][0]).query)["ss"][0]
                self.assertIn('data-track="accommodation_click"', tag)
                self.assertIn('data-track-domain="booking.com"', tag)
                self.assertIn('data-track-item="%s"' % sid, tag)
                self.assertEqual(set(q), {"sid", "url"})
            self.assertEqual(found, expected.get(os.path.relpath(f, ROOT), {}), f)

    def test_visual_booking_cards_are_early_and_disclosed(self):
        from PIL import Image
        asset = os.path.join(ROOT, "img/kumbh/stay-search-room.webp")
        with Image.open(asset) as image:
            self.assertEqual(image.size, (1600, 900))
        self.assertLess(os.path.getsize(asset), 140_000, "booking image should stay lightweight")
        pages_and_sections = {
            "kumbh-mela-2027/index.html": 'id="h-glance"',
            "blog/where-to-stay-nashik-kumbh-mela/index.html": 'id="areas"',
            "blog/hotels-near-trimbakeshwar/index.html": 'id="town-or-city"',
        }
        for page, next_heading in pages_and_sections.items():
            with open(os.path.join(ROOT, page), encoding="utf-8") as fh:
                h = fh.read()
            self.assertEqual(h.count('id="find-a-stay"'), 1, page)
            self.assertEqual(h.count('src="/img/kumbh/stay-search-room.webp"'), 1, page)
            self.assertIn("AI-generated illustration", h)
            self.assertLess(h.index("BEGIN:NT-AFF-DISCLOSURE"), h.index('id="find-a-stay"'), page)
            self.assertLess(h.index('id="find-a-stay"'), h.index(next_heading), page)
            self.assertTrue(all('class="booking-stay-button"' in tag
                                for _, tag in booking_links(h) if aff.aeo.is_booking_cj(
                                    re.search(r'href="([^"]+)"', tag).group(1))), page)
        with open(os.path.join(ROOT, "kumbh-mela-2027/index.html"), encoding="utf-8") as fh:
            hub = fh.read()
        self.assertIn('class="booking-stay-jump"><a class="btn btn-gold" href="#find-a-stay"', hub)
        self.assertLess(hub.index('data-track-item="kumbh-hub-trimbak"'), hub.index('id="stay"'))

    def test_cj_links_do_not_receive_direct_booking_parameters(self):
        from unittest.mock import patch
        link = aff.aeo.booking_cj_link("Nashik", "test", "Hotels")
        tag = re.match(r"<a[^>]+>", link).group(0)
        with patch.dict(os.environ, {"NT_AFFILIATE_BOOKING": "aid=123"}):
            self.assertNotIn("aid=123", aff.fix_tag(tag))
            self.assertEqual(aff.fix_tag(aff.fix_tag(tag)), aff.fix_tag(tag))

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

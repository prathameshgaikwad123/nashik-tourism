"""Regression checks for the existing travel-planning pages (no new URLs)."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "nashiktourism"

def page(path):
    return (ROOT / path.strip("/") / "index.html").read_text(encoding="utf-8")

class GeoCitationProtection(unittest.TestCase):
    def test_winning_article_keeps_canonical_title_and_fifteen_places(self):
        h = page("/blog/is-nashik-worth-visiting/")
        self.assertIn('<link rel="canonical" href="https://nashiktourism.com/blog/is-nashik-worth-visiting/"', h)
        self.assertIn('<title>15 Best Places to Visit in Nashik (2026 Guide + Hidden Gems)</title>', h)
        self.assertEqual([int(x) for x in re.findall(r'<h2 id="(\d+)-[^"]+"', h)], list(range(1, 16)))
        self.assertIn('href="/discover-nashik/panchavati/"', h)
        self.assertIn('href="/blog/where-to-stay-nashik-kumbh-mela/"', h)

    def test_itinerary_links_to_existing_panchavati_guide(self):
        self.assertIn('href="/discover-nashik/panchavati/"', page("/blog/nashik-2-day-itinerary/"))

    def test_tapovan_answer_matches_structured_data(self):
        h = page("/discover-nashik/panchavati/")
        nodes = [n for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
                 for n in json.loads(m)["@graph"]]
        faq = next(n for n in nodes if n["@type"] == "FAQPage")
        phrase = "Tapovan has an All-religion Temple near the Kapila and Godavari confluence"
        self.assertTrue(any(phrase in q["acceptedAnswer"]["text"] for q in faq["mainEntity"]))
        self.assertGreaterEqual(h.count(phrase), 2)
        self.assertIn("Opening hours, fees and walking distances have not been confirmed", h)

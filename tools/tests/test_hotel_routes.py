"""Keep the independent comparison grounded and usable."""
from html import unescape
from pathlib import Path
import re
import sys
import unittest
from urllib.parse import parse_qs, urlparse

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from articles.p2_hotels_trimbak import HOTEL_ROUTES, hotel_route_table

ROOT = TOOLS.parent / "nashiktourism"


class HotelRoutes(unittest.TestCase):
    def test_provider_distances_and_conflicts(self):
        self.assertEqual(len(HOTEL_ROUTES), 11)
        self.assertEqual(len({r[0] for r in HOTEL_ROUTES}), len(HOTEL_ROUTES))
        reports = {r[0]: r[3] for r in HOTEL_ROUTES if r[3]}
        self.assertEqual(reports, {
            "Hotel Shiva's Inn": "500 m",
            "Hotel Dhruv Palace": "200 m and 500 m (provider page differs)",
            "Express Inn Nashik": "29.4 km",
        })
        html = hotel_route_table()
        self.assertEqual(html.count("Not confirmed"), 8)
        self.assertEqual(html.count("data-editorial-source"), 11)
        self.assertIn("provider-reported", html)

    def test_maps_origins_and_destination(self):
        hrefs = re.findall(r'href="([^"]+)"', hotel_route_table())
        self.assertEqual(len(hrefs), len(HOTEL_ROUTES) * 2)
        for row, source_href, route_href in zip(HOTEL_ROUTES, hrefs[::2], hrefs[1::2]):
            name, locality, mode, _, source = row
            self.assertEqual(unescape(source_href), source)
            parsed = urlparse(unescape(route_href))
            self.assertEqual(parsed.netloc, "www.google.com")
            self.assertEqual(parsed.path, "/maps/dir/")
            q = parse_qs(parsed.query)
            self.assertEqual(q["origin"], [f"{name}, {locality}, Maharashtra, India"])
            self.assertEqual(q["destination"], ["Trimbakeshwar Jyotirling Mandir, Trimbak, Maharashtra, India"])
            self.assertEqual(q["travelmode"], [mode])

    def test_generated_links_and_disclosure(self):
        def page(path):
            return (ROOT / path / "index.html").read_text(encoding="utf-8")
        hotel = page("blog/hotels-near-trimbakeshwar")
        self.assertIn('id="hotel-to-temple-distances"', hotel)
        self.assertIn("not independently measured", hotel)
        self.assertIn("not a sponsored ranking", hotel)
        self.assertIn('href="#find-a-stay"', hotel)
        self.assertIn('href="/blog/hotels-near-trimbakeshwar/#hotel-to-temple-distances"', page("blog/where-to-stay-nashik-kumbh-mela"))
        self.assertIn('href="/transport/nashik-road-station-to-trimbakeshwar/"', page("blog/mumbai-to-nashik-train-guide"))

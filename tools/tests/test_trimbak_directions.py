"""The station and city centre are distinct destinations in both directions."""
import html
import json
import re
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[2]


def endpoints(url):
    q = parse_qs(urlsplit(html.unescape(url)).query)
    return q["origin"][0], q["destination"][0], q["travelmode"][0]


class TrimbakDirections(unittest.TestCase):
    def test_route_pairs(self):
        rows = json.loads((ROOT / "data/distances.json").read_text(encoding="utf-8"))["rows"]
        for page, starts in [
            ("blog/trimbakeshwar-to-nashik-distance-route", {"station", "cbs", "ramkund"}),
            ("transport/nashik-road-station-to-trimbakeshwar", {"station"}),
        ]:
            with self.subTest(page=page):
                markup = (ROOT / "nashiktourism" / page / "index.html").read_text(encoding="utf-8")
                links = {endpoints(u) for u in re.findall(r'href="(https://www.google.com/maps/dir/[^"]+)"', markup)}
                for row in rows:
                    if row["id"] in starts:
                        a, b, _ = endpoints(next(s["url"] for s in row["sources"] if "google.com/maps/dir/" in s["url"]))
                        self.assertIn((a, b, "driving"), links)
                        self.assertIn((b, a, "driving"), links)
                self.assertIn("#how-do-you-get-from-the-station-to-the-cbs", markup)

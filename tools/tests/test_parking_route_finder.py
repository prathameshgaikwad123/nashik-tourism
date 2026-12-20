"""The route finder is public HTML, with progressive enhancement and sourced caveats."""
from html.parser import HTMLParser
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "nashiktourism"
PATH = "/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/"


class RouteRows(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "tr" and "data-tags" in attrs:
            self.current = [attrs["data-tags"], [], attrs]

    def handle_data(self, data):
        if self.current is not None:
            self.current[1].append(data)

    def handle_endtag(self, tag):
        if tag == "tr" and self.current:
            town, text, attrs = self.current
            self.rows.append((town, " ".join(text), attrs))
            self.current = None


class ParkingFinder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (SITE / PATH.strip("/") / "index.html").read_text()
        parser = RouteRows()
        parser.feed(cls.html)
        cls.rows = parser.rows

    def test_all_routes_are_static_and_crawlable(self):
        self.assertEqual(len(self.rows), 12)
        self.assertEqual(sum(t == "nashik" for t, _, _ in self.rows), 8)
        self.assertEqual(sum(t == "trimbakeshwar" for t, _, _ in self.rows), 4)
        self.assertTrue(all("hidden" not in attrs for _, _, attrs in self.rows))
        self.assertIn('data-filter-group="kumbh-parking"', self.html)
        self.assertIn('data-filter-search', self.html)
        self.assertIn('data-filter-status role="status"', self.html)

    def test_exception_and_unannounced_ghats(self):
        direct = [text for town, text, _ in self.rows
                  if town == "nashik" and "Idgah Maidan" in text]
        self.assertEqual(len(direct), 1)
        self.assertIn("None listed", direct[0])
        self.assertIn("Talkuteshwar Ghat", direct[0])
        for town, text, _ in self.rows:
            if town == "trimbakeshwar":
                self.assertIn("Not announced", text)
        self.assertIn("not final traffic directions", self.html)
        self.assertIn("facilities-directory", self.html)
        self.assertIn("directions-to-ghats-and-parking", self.html)

    def test_shared_fact_remains_reported_and_tool_linked(self):
        facts = json.loads((ROOT / "data/facts.json").read_text())["facts"]
        fact = next(f for f in facts if f["id"] == "kumbh.parking.official")
        self.assertEqual(fact["status"], "reported")
        self.assertIsNone(fact["verifiedBy"])
        self.assertIn("Idgah Maidan", fact["notes"])
        anchor = PATH + "#parking-route-finder"
        for other in ("kumbh-mela-2027/index.html", "kumbh-mela-2027/plan-my-trip/index.html"):
            self.assertIn(anchor, (SITE / other).read_text())


if __name__ == "__main__":
    unittest.main()

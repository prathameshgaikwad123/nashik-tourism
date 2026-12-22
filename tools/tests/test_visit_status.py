import datetime as dt
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from nt import visit_status as visit


class VisitChecks(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "data/visit-checks.json").read_text(encoding="utf-8"))
        self.order = dict(id=visit.NOTICE, sourceId="trimbakeshwar-devasthan", status="confirmed",
                          title="Trimbakeshwar temple closed to devotees until 31 January 2027",
                          approvedAt="2026-12-14", approvedBy="editor", verifiedAt="2026-12-14",
                          publishedAt="2026-12-14T14:45:00+05:30", expiresAt="2027-02-01")

    def test_expiry_is_not_reopening(self):
        end = dt.datetime.fromisoformat("2027-02-01T00:00:00+05:30")
        before = end - dt.timedelta(seconds=1)
        self.assertEqual(visit.section(self.data, [self.order], before).count("data-visit-until"), 1)
        for records, when in [([self.order], end), ([], before),
                              ([dict(self.order, approvedBy=None)], before),
                              ([dict(self.order, status="cancelled")], before),
                              ([dict(self.order, title="Revised")], before)]:
            section = visit.section(self.data, records, when)
            self.assertNotIn("data-visit-until", section)
            self.assertNotIn("● Open", section)
            self.assertIn("Check before travel", section)

    def test_cards_are_complete(self):
        cards = self.data["cards"]
        self.assertGreaterEqual(len(cards), 10)
        self.assertEqual(len(cards), len({c["name"] for c in cards}))
        for c in cards:
            self.assertTrue(all(c[k].strip() for k in ("en", "mr", "hi", "label")))
            self.assertTrue(c["url"].startswith("https://"))
            for key in ("guide", "other"):
                self.assertTrue((ROOT / "nashiktourism" / c[key].strip("/") / "index.html").is_file(), c[key])

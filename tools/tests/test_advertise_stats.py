"""Audience figures on /advertise/ are claims made to paying advertisers: every one must be dated and sourced, and the page
must show exactly what data/monetization.json holds (no figure typed into a page or a generator)."""
import json
import os
import re
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def stats():
    with open(os.path.join(REPO, "data", "monetization.json"), encoding="utf-8") as f:
        return json.load(f)["audienceStats"]


class AudienceStats(unittest.TestCase):
    def test_every_figure_is_dated_and_sourced(self):
        s = stats()
        items = [i for i in s.get("items", []) if i.get("value") not in (None, "")]
        if not items:
            self.skipTest("no audience figures published")
        self.assertRegex(s.get("asOf") or "", r"^\d{4}-\d{2}-\d{2}$", "asOf must be an ISO date when figures are shown")
        for i in items:
            for k in ("label", "value", "period", "source"):
                self.assertTrue((i.get(k) or "").strip(), "%s missing on %r" % (k, i.get("label")))
            self.assertIn(i["source"], ("Google Search Console", "Google Analytics 4", "Cloudflare Web Analytics"))

    def test_the_page_shows_exactly_the_data(self):
        with open(os.path.join(REPO, "nashiktourism", "advertise", "index.html"), encoding="utf-8") as f:
            html = f.read()
        items = [i for i in stats().get("items", []) if i.get("value") not in (None, "")]
        shown = re.findall(r'<div class="adv-stat"><b>([^<]*)</b>', html)
        self.assertEqual(len(shown), len(items))
        for i in items:
            self.assertIn("<b>%s</b>" % i["value"], html)
        if items:
            self.assertIn("Search impressions are not website visits", html)


if __name__ == "__main__":
    unittest.main()

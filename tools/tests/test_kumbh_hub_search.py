"""The Kumbh hub: search wording, the dates table right after the quick answer, and one box for unconfirmed items."""
import html as htmllib
import importlib.util
import os
import re
import sys
import unittest

TOOLS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
ROOT = os.path.join(TOOLS, "..", "nashiktourism")
sys.path.insert(0, TOOLS)
from nt import render  # noqa: E402


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(TOOLS, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


kumbh, spelling = load("build-kumbh"), load("apply-hub-spelling")
with open(os.path.join(ROOT, "kumbh-mela-2027", "index.html"), encoding="utf-8") as fh:
    HUB = fh.read()
MAIN = HUB[HUB.index("<main"):HUB.index("</main>")]


class HubSearch(unittest.TestCase):
    def test_title_heading_and_description(self):
        self.assertIn("<title>Nashik Kumbh Mela 2027: Amrit Snan Dates &amp; Guide</title>", HUB)
        h1 = re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", HUB, re.S).group(1)).strip()
        self.assertEqual(h1, "Nashik Kumbh Mela 2027: Amrit Snan Dates and Travel Guide")
        desc = htmllib.unescape(re.search(r'name="description" content="([^"]*)"', HUB).group(1))
        self.assertEqual(desc, kumbh.hub_description(render.facts_index()))
        self.assertLessEqual(len(desc), 155)

    def test_first_mention_gives_all_names_then_one_spelling(self):
        body = MAIN[MAIN.index("</h1>"):]
        first = body.index("Amrit Snan")
        self.assertTrue(body[first:].startswith("Amrit Snan (also written Amrut Snan, earlier called Shahi Snan)"))
        self.assertEqual(spelling.SPELLING.findall(HUB), [])
        self.assertEqual(spelling.apply(HUB), HUB)
        self.assertIn("/kumbh-mela-2027/amrut-snan-dates.ics", HUB)   # addresses keep their spelling

    def test_dates_table_follows_the_quick_answer(self):
        qa, dates, table = MAIN.index("data-quick-answer"), MAIN.index('id="dates"'), MAIN.index('<table class="key-facts">')
        self.assertLess(qa, dates)
        self.assertLess(dates, table)
        self.assertLess(table, MAIN.index('id="at-a-glance"'))
        self.assertEqual(MAIN[qa:dates].count("<section"), 1)          # only the dates section itself opens in between

    def test_every_unverified_item_is_in_the_box_or_labelled(self):
        facts = render.facts_index()
        self.assertEqual(MAIN.count("data-status-box"), 1)
        i = MAIN.index("data-status-box")
        box = MAIN[i:MAIN.index("</div>", i)]
        for fid, name in kumbh.GROUPED_FACTS:
            status = facts[fid]["status"]
            row = next((r for r in re.findall(r"<li>.*?</li>", box) if htmllib.escape(name) in r), None)
            if status == "verified":
                self.assertIsNone(row, fid)
            else:
                self.assertIn(render.FACT_BADGES[status][1], row or "", fid)
        for fid in kumbh.SAFETY_FACTS:
            self.assertTrue(kumbh.chip(facts[fid]), fid)
            self.assertIn(kumbh.chip(facts[fid]), MAIN, fid)

    def test_an_unlisted_unverified_fact_stops_the_build(self):
        with self.assertRaises(SystemExit):
            kumbh.chip({"id": "kumbh.new", "status": "reported"})


if __name__ == "__main__":
    unittest.main()

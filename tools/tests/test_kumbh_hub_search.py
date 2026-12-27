"""The Kumbh hub: search wording, the dates table right after the quick answer, and a badge on every fact."""
import html as htmllib
import importlib.util
import json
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
    def test_bathing_dates_and_stay_choices(self):
        days = HUB.split('<ol class="bath-days">', 1)[1].split('</ol>', 1)[0]
        self.assertEqual(re.findall(r'<time datetime="([^"]+)"', days),
                         ["2027-08-02", "2027-08-31", "2027-09-11", "2027-09-12"])
        self.assertIn("Ramkund, Nashik", days)
        self.assertIn("Kushavarta, Trimbakeshwar", days)
        self.assertEqual(HUB.count('id="find-a-stay"'), 1)
        stays = HUB.split('id="find-a-stay"', 1)[1].split('</section>', 1)[0]
        for link in ("#trip-enquiry", "#trip-budget", "#stay-finder"):
            self.assertIn(link, stays)

    def test_title_heading_and_description(self):
        self.assertIn("<title>Nashik Kumbh Mela 2027: Amrit Snan Dates &amp; Guide</title>", HUB)
        h1 = re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", HUB, re.S).group(1)).strip()
        self.assertEqual(h1, "Nashik Kumbh Mela 2027: Amrit Snan Dates and Travel Guide")
        desc = htmllib.unescape(re.search(r'name="description" content="([^"]*)"', HUB).group(1))
        self.assertEqual(desc, kumbh.hub_description(render.facts_index()))
        self.assertLessEqual(len(desc), 155)

    def test_amrit_everywhere_except_the_official_name_and_the_note(self):
        self.assertIn("Amrit Snan is a common spelling.", MAIN)
        self.assertIn("mainly writes Amrut Snan, and these bathing days were traditionally called Shahi Snan", MAIN)
        self.assertIn(">official Amrut Snan calendar</a>", MAIN)
        self.assertEqual(spelling.SPELLING.findall(MAIN), [])
        self.assertEqual(spelling.apply(HUB), HUB)
        self.assertIn("/kumbh-mela-2027/amrut-snan-dates.ics", MAIN)   # addresses keep their spelling

    def test_the_sitewide_bar_is_not_changed(self):
        bar = '<div class="kumbh-strip">to the first Amrut Snan</div>'
        self.assertEqual(spelling.apply("<head></head>" + bar + "<main>x</main>"), "<head></head>" + bar + "<main>x</main>")

    def test_faq_schema_equals_the_visible_faq(self):
        nodes = [n for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', HUB, re.S) for n in json.loads(b).get("@graph", [])]
        faq = next(n for n in nodes if n["@type"] == "FAQPage")
        shown = re.findall(r'<summary>(.*?)</summary><div class="faq-answer"><p>(.*?)</p></div>', MAIN[MAIN.index('id="faqs"'):], re.S)
        self.assertEqual([(q["name"], q["acceptedAnswer"]["text"]) for q in faq["mainEntity"]],
                         [(render.plain(q), render.plain(a)) for q, a in shown])

    def test_dates_table_follows_the_quick_answer(self):
        qa, dates, table = MAIN.index("data-quick-answer"), MAIN.index('id="dates"'), MAIN.index('<table class="key-facts">')
        self.assertLess(qa, dates)
        self.assertLess(dates, table)
        self.assertLess(table, MAIN.index('id="at-a-glance"'))
        self.assertEqual(MAIN[qa:dates].count("<section"), 1)          # only the dates section itself opens in between

    def test_every_fact_keeps_its_own_badge(self):
        facts = render.facts_index()
        for fid in ("kumbh.pass.general", "kumbh.portal.status", "kumbh.entry.charge", "kumbh.parking.official", "kumbh.parking.plan",
                    "kumbh.health.plan", "kumbh.devplan.amount", "kumbh.attendance.estimate", "kumbh.rail.invest"):
            self.assertIn(render.fact_card(facts[fid]).replace("Amrut Snan", "Amrit Snan"), MAIN, fid)


if __name__ == "__main__":
    unittest.main()

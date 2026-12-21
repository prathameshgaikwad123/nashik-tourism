"""PR G2: Ramkund guide strengthened (title, Goda Aarti timings near the top, Kumbh dates read from facts)."""
import html as htmllib
import json
import os
import re
import unittest
from urllib.parse import parse_qs, urlparse

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PATH = os.path.join(REPO, "nashiktourism", "blog", "ramkund-ghat-nashik-guide", "index.html")


def page():
    return open(PATH, encoding="utf-8").read()


class Ramkund(unittest.TestCase):
    def test_title_h1_meta(self):
        h = page()
        t = htmllib.unescape(re.search(r"<title>(.*?)</title>", h).group(1))
        self.assertEqual(t, "Ramkund Nashik: Goda Aarti Time, History & Visitor Guide")
        self.assertLessEqual(len(t), 60)
        self.assertLessEqual(len(htmllib.unescape(re.search(r'name="description" content="([^"]*)"', h).group(1))), 155)
        self.assertIn("Goda Aarti Time", re.search(r"<h1>(.*?)</h1>", h, re.S).group(1))

    def test_goda_aarti_section_is_near_the_top_and_honest(self):
        h = page()
        self.assertLess(h.index('id="goda-aarti-timings"'), h.index('id="history-and-significance-of-ramkund"'))
        sec = h[h.index('id="goda-aarti-timings"'):h.index('id="history-and-significance-of-ramkund"')]
        self.assertIn("Reported", sec)
        self.assertNotIn("st-verified", sec.split("Ramkund to Trimbakeshwar")[0])   # the aarti and ghat-hours rows are never Verified
        self.assertIn("trawell.in", sec)

    def test_old_ids_kept_and_new_sections_added(self):
        ids = re.findall(r'<h2 id="([^"]+)"', page())
        for i in ("history-and-significance-of-ramkund", "ramkund-ghat-timings", "godavari-aarti-time-at-ramkund", "how-to-reach-ramkund-ghat",
                  "rules-at-ramkund-ghat", "what-to-see-near-ramkund", "ramkund-during-kumbh-mela-2027", "frequently-asked-questions",
                  "goda-aarti-timings", "ramkund-nashik-location", "hotels-near-ramkund-nashik"):
            self.assertIn(i, ids)
        self.assertIn('href="#goda-aarti-timings"', page())          # the contents card lists the new section

    def test_kumbh_dates_come_from_facts(self):
        h = page()
        sec = h[h.index("<!-- BEGIN:NT-G2-KUMBH -->"):h.index("<!-- END:NT-G2-KUMBH -->")]
        facts = {f["id"]: f for f in json.load(open(os.path.join(REPO, "data", "facts.json")))["facts"]}
        for fid in ("kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik"):
            self.assertIn(re.sub(r"\s*\(.*\)", "", facts[fid]["display"]).split(" ", 1)[1], htmllib.unescape(sec))

    def test_station_distance_is_consistent_and_source_linked(self):
        facts = {f["id"]: f for f in json.load(open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8"))["facts"]}
        station = facts["transport.nashik-road.distance"]
        source = "https://nashik.gov.in/en/tourist-place/ramkund-nashik/"
        self.assertEqual(station["status"], "reported")
        self.assertEqual(station["display"], "About 10 km from Ramkund")
        self.assertEqual(station["source"]["url"], source)
        h = page()
        sec = h[h.index('id="how-far-is-ramkund-from-the-station-the-bus-stand-and-trimbakeshwar"'):h.index('id="rules-at-ramkund-ghat"')]
        self.assertIn("About 10 km (district administration)", sec)
        self.assertIn("About 2–3 km", sec)
        self.assertIn(source, sec)
        self.assertNotIn("14 km", sec)
        routes = [parse_qs(urlparse(htmllib.unescape(u)).query) for u in re.findall(r'href="(https://www.google.com/maps/dir/[^"]+)"', sec)]
        self.assertEqual(len(routes), 2)
        self.assertEqual(routes[0]["origin"], routes[1]["destination"])
        self.assertEqual(routes[0]["destination"], routes[1]["origin"])
        for relative in ("transport/index.html", "blog/where-to-stay-nashik-kumbh-mela/index.html"):
            with open(os.path.join(REPO, "nashiktourism", relative), encoding="utf-8") as fh:
                rendered = fh.read()
            self.assertIn("About 10 km from Ramkund", rendered)
            self.assertNotIn("About 8–14 km from Ramkund", rendered)

    def test_faq_count_and_schema(self):
        h = page()
        nodes = [n for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S) for n in json.loads(m).get("@graph", [])]
        faq = next(n for n in nodes if n["@type"] == "FAQPage")
        self.assertTrue(5 <= len(faq["mainEntity"]) <= 10)
        self.assertEqual(next(n for n in nodes if n["@type"] == "Article")["dateModified"], "2026-12-21")


if __name__ == "__main__":
    unittest.main()

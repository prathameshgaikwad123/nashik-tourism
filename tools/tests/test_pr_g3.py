"""PR G3: /discover-nashik/panchavati/ rebuilt (places list, own map, no invented timings or walking distances)."""
import html as htmllib
import json
import os
import re
import unittest

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PATH = os.path.join(REPO, "nashiktourism", "discover-nashik", "panchavati", "index.html")


def page():
    with open(PATH, encoding="utf-8") as fh:
        return fh.read()


def body():
    h = page()
    return htmllib.unescape(re.sub(r"<[^>]+>", " ", h[h.index('<article class="dest-body">'):h.index("</article>")]))


class Panchavati(unittest.TestCase):
    def test_title_description(self):
        h = page()
        t = htmllib.unescape(re.search(r"<title>(.*?)</title>", h).group(1))
        self.assertLessEqual(len(t), 60)
        self.assertTrue(t.startswith("Panchavati Nashik"))
        self.assertLessEqual(len(htmllib.unescape(re.search(r'name="description" content="([^"]*)"', h).group(1))), 155)

    def test_places_in_order_and_map(self):
        h = page()
        sec = h[h.index('id="places-to-see-in-panchavati"'):h.index('id="panchavati-walking-map"')]
        pos = [sec.index(n) for n in ("Ramkund", "Kalaram Mandir", "Sita Gufa", "Kapaleshwar", "Naroshankar", "Tapovan")]
        self.assertEqual(pos, sorted(pos))
        self.assertIn("<svg", h[h.index('id="panchavati-walking-map"'):])
        self.assertIn("not to scale", h.lower())

    def test_no_invented_walking_distances_or_clock_times(self):
        sec = body()
        sec = sec[sec.index("Places to see in Panchavati"):sec.index("Panchavati to Trimbakeshwar distance")]
        self.assertNotRegex(sec, r"\b\d+\s*(minutes?|mins?)\s*(walk|on foot)")
        self.assertNotRegex(sec, r"\b\d{1,2}[:.]\d{2}\s?(am|pm|AM|PM)\b")
        self.assertIn("check locally", sec.lower())

    def test_tapovan_is_source_linked_and_does_not_invent_access_details(self):
        h = page()
        sec = h[h.index("<h3>6. Tapovan</h3>"):h.index('id="panchavati-walking-map"')]
        self.assertIn("https://nashik.gov.in/en/tourist-place/all-religion-temple-tapovan/", sec)
        self.assertIn("All-religion Temple", sec)
        self.assertIn("Opening hours, fees and walking distances have not been confirmed", sec)
        self.assertIn("Tapovan has an All-religion Temple", h)

    def test_old_ids_kept(self):
        ids = re.findall(r'<section id="([^"]+)"', page())
        for i in ("why-visit", "see-do", "significance", "how-to-reach", "best-time", "tips", "nearby", "related", "faqs", "places-to-see-in-panchavati", "panchavati-timings", "panchavati-to-trimbakeshwar-distance"):
            self.assertIn(i, ids)
        self.assertIn('id="what-to-eat-near-ramkund"', page())

    def test_distance_comes_from_distances_json(self):
        with open(os.path.join(REPO, "data", "distances.json"), encoding="utf-8") as fh:
            row = next(r for r in json.load(fh)["rows"] if r["id"] == "ramkund")
        self.assertIn(row["km"], body())

    def test_faq_schema(self):
        nodes = [n for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page(), re.S) for n in json.loads(m)["@graph"]]
        faq = next(n for n in nodes if n["@type"] == "FAQPage")
        self.assertTrue(5 <= len(faq["mainEntity"]) <= 8)
        for q in faq["mainEntity"]:
            self.assertTrue(40 <= len(q["acceptedAnswer"]["text"].split()) <= 62, q["name"])


if __name__ == "__main__":
    unittest.main()

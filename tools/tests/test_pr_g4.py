"""PR G4: /discover-nashik/things-to-do-in-trimbakeshwar/ (new page) and the links into it."""
import html as htmllib
import json
import os
import re
import unittest

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
URL = "/discover-nashik/things-to-do-in-trimbakeshwar/"


def read(rel):
    with open(os.path.join(REPO, "nashiktourism", rel.strip("/"), "index.html"), encoding="utf-8") as fh:
        return fh.read()


class ThingsToDo(unittest.TestCase):
    def test_page_title_and_sections(self):
        h = read(URL)
        t = htmllib.unescape(re.search(r"<title>(.*?)</title>", h).group(1))
        self.assertLessEqual(len(t), 60)
        self.assertTrue(t.startswith("Things to Do in Trimbakeshwar"))
        self.assertLessEqual(len(htmllib.unescape(re.search(r'name="description" content="([^"]*)"', h).group(1))), 155)
        for i in ("trimbakeshwar-temple", "kushavarta-kund", "brahmagiri-and-gangadwar", "anjaneri-hill", "neel-parvat", "local-food-in-trimbakeshwar",
                  "trimbakeshwar-half-day-plan", "trimbakeshwar-full-day-plan", "how-to-reach-trimbakeshwar"):
            self.assertIn('id="%s"' % i, h)

    def test_no_invented_hours_prices_or_step_counts(self):
        h = read(URL)
        t = htmllib.unescape(re.sub(r"<[^>]+>", " ", h[h.index('<article'):h.index("</article>")]))
        self.assertNotIn("₹", t)
        self.assertNotRegex(t, r"\b\d{1,2}[:.]\d{2}\s?(am|pm|AM|PM)\b")
        self.assertNotRegex(t, r"\b\d+\s+steps\b")
        self.assertIn("Check before you go", t)

    def test_temple_and_kushavarta_are_linked_not_repeated(self):
        h = read(URL)
        self.assertIn('href="/discover-nashik/trimbakeshwar/"', h)
        self.assertIn('href="/discover-nashik/kushavarta-kund/"', h)

    def test_schema_and_faq(self):
        h = read(URL)
        nodes = [n for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S) for n in json.loads(m)["@graph"]]
        types = [n["@type"] for n in nodes]
        for t in ("Article", "FAQPage", "BreadcrumbList", "TouristAttraction"):
            self.assertIn(t, types)
        faq = next(n for n in nodes if n["@type"] == "FAQPage")
        self.assertTrue(5 <= len(faq["mainEntity"]) <= 8)
        for q in faq["mainEntity"]:
            self.assertTrue(40 <= len(q["acceptedAnswer"]["text"].split()) <= 62, q["name"])

    def test_inbound_links(self):
        for page in ("/discover-nashik/trimbakeshwar/", "/blog/trimbakeshwar-to-nashik-distance-route/", "/transport/nashik-road-station-to-trimbakeshwar/",
                     "/transport/trimbakeshwar-to-panchavati-ramkund/", "/transport/nashik-airport-to-trimbakeshwar/", "/transport/shirdi-to-trimbakeshwar/",
                     "/transport/trimbakeshwar-to-sula-vineyards/"):
            self.assertIn('href="%s"' % URL, read(page), page)

    def test_distance_hub_heading_unchanged(self):
        self.assertIn('<h2 id="what-you-pass-on-the-way">What do you pass between Nashik and Trimbakeshwar?</h2>', read("/blog/trimbakeshwar-to-nashik-distance-route/"))

    def test_in_sitemap(self):
        with open(os.path.join(REPO, "nashiktourism", "sitemap.xml"), encoding="utf-8") as fh:
            self.assertIn("https://nashiktourism.com" + URL, fh.read())


if __name__ == "__main__":
    unittest.main()

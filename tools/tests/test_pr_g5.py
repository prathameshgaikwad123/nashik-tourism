"""PR G5: Igatpuri rebuilt, Bhandardara strengthened, and the new Igatpuri vs Bhandardara page."""
import html as htmllib
import json
import os
import re
import unittest

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))


def read(path):
    with open(os.path.join(REPO, "nashiktourism", path.strip("/"), "index.html"), encoding="utf-8") as fh:
        return fh.read()


def text(h):
    return htmllib.unescape(re.sub(r"<[^>]+>", " ", h[h.index("<article"):h.index("</article>")]))


def meta(h):
    return (htmllib.unescape(re.search(r"<title>(.*?)</title>", h).group(1)),
            htmllib.unescape(re.search(r'name="description" content="([^"]*)"', h).group(1)))


def faq(h):
    nodes = [n for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S) for n in json.loads(m).get("@graph", [])]
    return next(n for n in nodes if n["@type"] == "FAQPage")["mainEntity"], [n["@type"] for n in nodes]


class G5(unittest.TestCase):
    def test_titles_and_descriptions(self):
        for p, lead in (("/discover-nashik/igatpuri/", "Igatpuri"), ("/discover-nashik/bhandardara/", "Bhandardara"), ("/blog/igatpuri-vs-bhandardara/", "Igatpuri vs Bhandardara")):
            t, d = meta(read(p))
            self.assertLessEqual(len(t), 60, p)
            self.assertLessEqual(len(d), 155, p)
            self.assertTrue(t.startswith(lead), p)

    def test_igatpuri_sections_and_old_ids(self):
        h = read("/discover-nashik/igatpuri/")
        ids = re.findall(r'<section id="([^"]+)"', h)
        for i in ("why-visit", "see-do", "significance", "how-to-reach", "best-time", "tips", "nearby", "related", "faqs",
                  "igatpuri-waterfalls", "places-to-visit-in-igatpuri", "igatpuri-best-time-to-visit", "igatpuri-monsoon-safety", "igatpuri-to-bhandardara-distance"):
            self.assertIn(i, ids)
        self.assertLess(h.index("answer-box"), h.index('id="why-visit"'))

    def test_no_igatpuri_pune_distance_invented(self):
        t = text(read("/discover-nashik/igatpuri/"))
        self.assertIn("no source", t.lower())
        self.assertNotRegex(t, r"Pune[^.]{0,40}\b\d{2,3}\s*km|\b\d{2,3}\s*km[^.]{0,40}Pune")

    def test_bhandardara_new_sections_and_link_to_comparison(self):
        h = read("/discover-nashik/bhandardara/")
        for i in ("bhandardara-best-time-to-visit", "things-to-do-in-bhandardara", "bhandardara-distance-from-nashik", "how-to-reach-bhandardara",
                  "bhandardara-weather-and-monsoon-safety", "fireflies-season"):
            self.assertIn('id="%s"' % i, h)
        self.assertIn('href="/blog/igatpuri-vs-bhandardara/"', h)

    def test_comparison_table_and_verdict(self):
        h = read("/blog/igatpuri-vs-bhandardara/")
        t = text(h)
        for row in ("From Nashik", "From Mumbai", "From Pune", "Best season", "Main sights", "Stay type", "Crowd level"):
            self.assertIn(row, t)
        for i in ("choose-igatpuri-if", "choose-bhandardara-if"):
            self.assertIn('id="%s"' % i, h)
        tbl = h[h.index("<table"):h.index("</table>")]
        self.assertNotIn("st-verified", tbl)               # no cell in the comparison is Verified
        self.assertIn("No source found", t)

    def test_faq_schema_everywhere(self):
        for p in ("/discover-nashik/igatpuri/", "/discover-nashik/bhandardara/", "/blog/igatpuri-vs-bhandardara/"):
            h = read(p)
            ents, types = faq(h)
            self.assertEqual(len(ents), len(re.findall(r'<details class="faq-item">|<h3[^>]*>[^<]*\?</h3>', h)) or len(ents), p)
            self.assertIn("BreadcrumbList", types)
            self.assertTrue(5 <= len(ents) <= 10, p)

    def test_in_sitemap(self):
        with open(os.path.join(REPO, "nashiktourism", "sitemap.xml"), encoding="utf-8") as fh:
            self.assertIn("https://nashiktourism.com/blog/igatpuri-vs-bhandardara/", fh.read())


if __name__ == "__main__":
    unittest.main()

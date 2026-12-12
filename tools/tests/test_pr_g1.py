"""PR G1: /discover-nashik/sula-vineyards/ rebuilt (answer box, facts table, sourced fees, honest 'not yet verified' on kids)."""
import html as htmllib
import json
import os
import re
import unittest

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PATH = os.path.join(REPO, "nashiktourism", "discover-nashik", "sula-vineyards", "index.html")
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def page():
    return open(PATH, encoding="utf-8").read()


class SulaPage(unittest.TestCase):
    def test_title_description_h1(self):
        h = page()
        t = htmllib.unescape(re.search(r"<title>(.*?)</title>", h).group(1))
        self.assertLessEqual(len(t), 60)
        self.assertTrue(t.startswith("Sula Vineyards Nashik"))
        self.assertLessEqual(len(htmllib.unescape(re.search(r'name="description" content="([^"]*)"', h).group(1))), 155)
        self.assertIn("Timings", re.search(r"<h1>(.*?)</h1>", h, re.S).group(1))

    def test_answer_box_before_facts_and_sections(self):
        h = page()
        self.assertLess(h.index("answer-box"), h.index('id="quick-facts"'))
        self.assertLess(h.index("answer-box"), h.index('id="why-visit"'))
        self.assertGreaterEqual(len(re.findall(r"<li>", h[h.index("answer-list"):h.index("</ul>", h.index("answer-list"))])), 3)

    def test_sections_and_old_ids_kept(self):
        ids = re.findall(r'<section id="([^"]+)"', page())
        for i in ("why-visit", "see-do", "significance", "how-to-reach", "best-time", "tips", "nearby", "related", "faqs", "verification",
                  "sula-vineyards-timings", "sula-vineyards-entry-fee", "sula-wine-tour-and-tasting-prices", "kids-and-age-rules",
                  "best-time-to-visit-sula-vineyards", "other-nashik-wineries", "stay-at-sula-vineyards"):
            self.assertIn(i, ids)

    def test_prices_are_reported_never_verified(self):
        h = page()
        self.assertIn("600", h)
        self.assertNotRegex(h, r"(?i)verified \d{1,2} \w+ 20\d\d against")
        self.assertIn("sulavineyards.com/faq.php", h)
        self.assertNotIn("tastings from", h)           # the old unsourced "from Rs 300" claim is gone

    def test_kids_answer_is_not_invented(self):
        h = page()
        sec = h[h.index('id="kids-and-age-rules"'):h.index('id="best-time-to-visit-sula-vineyards"')]
        self.assertRegex(sec, r"cannot confirm|Check before you go")      # the sentence itself says it; the chip would only repeat it
        self.assertNotRegex(sec, r"(?i)children (are|under) .{0,30}(free|allowed|not allowed|welcome)|\b\d+ years")

    def test_schema_and_faq(self):
        nodes = [n for m in LD.findall(page()) for n in json.loads(m)["@graph"]]
        types = [n["@type"] for n in nodes]
        for t in ("Article", "FAQPage", "BreadcrumbList", "TouristAttraction"):
            self.assertIn(t, types)
        faq = next(n for n in nodes if n["@type"] == "FAQPage")
        n = len(re.findall(r'<details class="faq-item">', page()))
        self.assertEqual(len(faq["mainEntity"]), n)
        self.assertTrue(5 <= n <= 8)
        for q in faq["mainEntity"]:
            w = len(q["acceptedAnswer"]["text"].split())
            self.assertTrue(40 <= w <= 62, (q["name"], w))
        for bad in ('"aggregateRating"', '"@type": "Review"'):
            self.assertNotIn(bad, page())

    def test_internal_links(self):
        h = page()
        body = h[h.index('<article class="dest-body">'):h.index("</article>")]
        for href in ("/transport/trimbakeshwar-to-sula-vineyards/", "/blog/where-to-stay-nashik-kumbh-mela/", "/kumbh-mela-2027/", "/blog/best-time-to-visit-nashik/"):
            self.assertIn('href="%s' % href, body)


if __name__ == "__main__":
    unittest.main()

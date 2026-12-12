"""PR G7: pind daan page. Places, an honest cost answer, 2027 Pitru Paksha dates shown as sourced and disputed."""
import html as htmllib
import json
import os
import re
import unittest

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PATH = os.path.join(REPO, "nashiktourism", "blog", "pind-daan-nashik-kumbh-mela-2027", "index.html")


def page():
    return open(PATH, encoding="utf-8").read()


def text(h):
    return htmllib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)))


class PindDaan(unittest.TestCase):
    def test_title_h1_meta(self):
        h = page()
        t = htmllib.unescape(re.search(r"<title>(.*?)</title>", h).group(1))
        self.assertLessEqual(len(t), 60)
        self.assertTrue(t.startswith("Pind Daan in Nashik"))
        self.assertEqual(htmllib.unescape(re.search(r"<h1>(.*?)</h1>", h).group(1)), t)
        self.assertLessEqual(len(htmllib.unescape(re.search(r'name="description" content="([^"]*)"', h).group(1))), 155)

    def test_places_cost_and_dates_sections(self):
        h = page()
        for i in ("pind-daan-quick-answers", "pitru-paksha-2027-dates", "where-to-perform-pind-daan-in-nashik", "cost-of-pind-daan-at-nashik-kumbh-mela-2027"):
            self.assertIn('id="%s"' % i, h)
        art = h[h.index("<article"):h.index("</article>")]
        self.assertNotIn("₹", art)
        self.assertNotRegex(text(art), r"\bRs\.?\s?\d")
        self.assertIn("29 September", text(art))
        self.assertIn("30 September", text(art))

    def test_dates_marked_sources_differ_not_verified(self):
        h = page()
        i = h.index("BEGIN:NT-G7-DATES")
        blk = h[i:h.index("END:NT-G7-DATES")]
        self.assertIn("Sources differ", blk)
        self.assertIn("drikpanchang.com", blk)
        self.assertNotRegex(re.sub("Check before you go", "", text(blk)), r"\bVerified\b")

    def test_faqs_in_schema_40_to_60_words(self):
        h = page()
        seen = 0
        for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            j = json.loads(blk)
            for n in (j.get("@graph", [j]) if isinstance(j, dict) else j):
                if n.get("@type") == "FAQPage":
                    for q in n["mainEntity"]:
                        if any(k in q["name"] for k in ("Where is pind daan", "How much does pind daan", "When is Pitru Paksha")):
                            seen += 1
                            self.assertTrue(40 <= len(text(q["acceptedAnswer"]["text"]).split()) <= 60, q["name"])
        self.assertEqual(seen, 3)


if __name__ == "__main__":
    unittest.main()

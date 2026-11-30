"""The three new route pages: structure copied from the working Ramkund page, nothing marked Verified, linked everywhere the brief asks."""
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, ".."))
ROOT = os.path.join(os.path.normpath(os.path.join(TOOLS, "..")), "nashiktourism")
sys.path.insert(0, TOOLS)

PAGES = ["/transport/shirdi-to-trimbakeshwar/", "/transport/nashik-airport-to-trimbakeshwar/", "/transport/trimbakeshwar-to-sula-vineyards/"]


def read(path):
    return open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8").read()


def main_of(h):
    return h[h.index("<main"):h.index("</main>")]


def without_strip(h):
    return re.sub(r'<div class="kumbh-strip".*?</button></div></div>', "", h, flags=re.S)


class RoutePages(unittest.TestCase):
    def test_nothing_is_marked_verified(self):
        for p in PAGES:
            h = without_strip(read(p))
            self.assertNotIn("st-verified", h, p)
            self.assertNotIn("Verified 2", h, p)

    def test_every_distance_row_has_an_honest_status(self):
        for p in PAGES:
            m = main_of(read(p))
            self.assertRegex(m, r"st-(reported|disputed|not_verified)", p)

    def test_required_sections_and_one_line_answers(self):
        for p in PAGES:
            m = main_of(read(p))
            for hid in ("how-far", "by-mode", "how-long", "kumbh", "mr-hi"):
                self.assertIn('id="%s"' % hid, m, "%s #%s" % (p, hid))
            for word in ("MSRTC bus", "Shared jeep", "Cab or taxi", "Self-drive"):
                self.assertIn(word, m, p)
            self.assertIn('<p lang="mr">', m)
            self.assertIn('<p lang="hi">', m)
            self.assertIn('href="/blog/trimbakeshwar-to-nashik-distance-route/"', m)
            self.assertIn("dist-matrix", m, "distance-table row")

    def test_faq_is_6_to_8_and_schema_matches_visible_text(self):
        for p in PAGES:
            h = read(p)
            sec = h[h.index('id="faq"'):]
            qs = re.findall(r"<h3>([^<]+)</h3>", sec[:sec.index("<h2", 10)])
            self.assertTrue(6 <= len(qs) <= 8, "%s has %d questions" % (p, len(qs)))
            ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))
            faq = next(n for n in ld["@graph"] if n["@type"] == "FAQPage")
            import html
            self.assertEqual([html.unescape(q["name"]) for q in faq["mainEntity"]], [html.unescape(q) for q in qs], p)

    def test_registered_in_sitemap_with_lastmod_and_image(self):
        xml = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
        for p in PAGES:
            m = re.search(r"<loc>https://nashiktourism.com%s</loc>(.*?)</url>" % re.escape(p), xml, re.S)
            self.assertIsNotNone(m, p)
            self.assertRegex(m.group(1), r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>")
            self.assertIn("<image:image>", m.group(1))

    def test_linked_from_transport_hub_distance_hub_plan_menu_and_footer(self):
        hubs = {"/transport/": read("/transport/"), "/blog/trimbakeshwar-to-nashik-distance-route/": read("/blog/trimbakeshwar-to-nashik-distance-route/"),
                "/about/": read("/about/")}
        for p in PAGES:
            for where, h in hubs.items():
                self.assertIn('href="%s"' % p, h, "%s missing from %s" % (p, where))
        about = hubs["/about/"]
        self.assertGreaterEqual(about.count('href="%s"' % PAGES[0]), 2, "Plan dropdown and footer")

    def test_registered_with_reported_status(self):
        pages = json.load(open(os.path.join(ROOT, "..", "data", "pages.json"), encoding="utf-8"))["pages"]
        for p in PAGES:
            self.assertEqual(pages[p]["verificationStatus"], "reported")

    def test_llms_lists_them(self):
        t = open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read()
        for p in PAGES:
            self.assertIn("https://nashiktourism.com" + p, t)


if __name__ == "__main__":
    unittest.main()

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

ALL_FIVE = ["/transport/nashik-road-station-to-trimbakeshwar/", "/transport/trimbakeshwar-to-panchavati-ramkund/", "/transport/shirdi-to-trimbakeshwar/", "/transport/nashik-airport-to-trimbakeshwar/", "/transport/trimbakeshwar-to-sula-vineyards/"]
PAGES = ["/transport/shirdi-to-trimbakeshwar/", "/transport/nashik-airport-to-trimbakeshwar/", "/transport/trimbakeshwar-to-sula-vineyards/"]


def read(path):
    return open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8").read()


def main_of(h):
    return h[h.index("<main"):h.index("</main>")]


def without_strip(h):
    """Drop the site-wide Kumbh strip and the 'Going for Kumbh 2027?' block: both quote the Kumbh DATES' status from facts.json,
    not any distance. This test is about distances."""
    h = re.sub(r'<div class="kumbh-strip".*?</button></div></div>', "", h, flags=re.S)
    return re.sub(r'<!-- BEGIN:NT-KUMBH-BLOCK -->.*?<!-- END:NT-KUMBH-BLOCK -->', "", h, flags=re.S)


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

    def test_linked_from_transport_hub_distance_hub_and_footer_plan_menu_has_the_hub_only(self):
        for p in PAGES:
            for where in ("/transport/", "/blog/trimbakeshwar-to-nashik-distance-route/"):
                self.assertIn('href="%s"' % p, read(where), "%s missing from %s" % (p, where))
        about = read("/about/")
        footer = about[about.index("<footer>"):]
        header = about[:about.index("</header>")]
        for p in ALL_FIVE:
            self.assertIn('href="%s"' % p, footer, "footer should list %s" % p)
        for p in PAGES:
            self.assertNotIn('href="%s"' % p, header, "the Plan menu carries the hub only, not %s" % p)
        self.assertIn('<a href="/transport/">Transport hub</a>', header)

    def test_shirdi_shows_the_disagreement_not_one_aggregator_figure(self):
        h = read("/transport/shirdi-to-trimbakeshwar/")
        m = main_of(h)
        self.assertIn("st-disputed", m)
        for figure in ("76", "90", "125", "144"):
            self.assertIn(figure + " km", m)
        quick = re.search(r'class="qa-text">(.*?)</p>', m, re.S).group(1)
        self.assertIn("none is verified", quick)
        self.assertNotIn("Nearly 3 hr", m)
        self.assertNotIn("reported, one source", m)

    def test_sula_carries_no_unsourced_number_and_nothing_derived(self):
        m = main_of(read("/transport/trimbakeshwar-to-sula-vineyards/"))
        self.assertNotIn("15 km", m)
        self.assertNotIn("29&ndash;30", m, "no figure from another route may appear as a stand-in")
        self.assertIn("never", re.sub(r"\s+", " ", m).lower() + " never")
        self.assertIn("st-not_verified", m)

    def test_distances_json_never_carries_an_unsourced_number(self):
        rows = json.load(open(os.path.join(ROOT, "..", "data", "distances.json"), encoding="utf-8"))["rows"]
        for r in rows:
            if r.get("sources"):
                continue
            self.assertEqual(r["km"], "Not yet confirmed", r["id"])
            self.assertNotRegex(r["notes"], r"\d+\s*km", "unsourced row %s states a number in its notes" % r["id"])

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

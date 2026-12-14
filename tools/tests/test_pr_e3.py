"""PR E3: Kumbh block, contextual links, the approved 301, distance-hub safety rules."""
import json
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
ROOT = os.path.join(REPO, "nashiktourism")

BLOCK_PAGES = ["/blog/trimbakeshwar-to-nashik-distance-route/", "/transport/nashik-road-station-to-trimbakeshwar/",
               "/transport/trimbakeshwar-to-panchavati-ramkund/", "/transport/shirdi-to-trimbakeshwar/",
               "/transport/nashik-airport-to-trimbakeshwar/", "/transport/trimbakeshwar-to-sula-vineyards/",
               "/discover-nashik/trimbakeshwar/", "/discover-nashik/panchavati/", "/blog/ramkund-ghat-nashik-guide/"]
HUB = "/blog/trimbakeshwar-to-nashik-distance-route/"
GONE = "/blog/nashik-kumbh-mela-2027-complete-guide/"


def read(path):
    return open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8").read()


class KumbhBlock(unittest.TestCase):
    def test_one_block_with_four_descriptive_links_on_each_page(self):
        for p in BLOCK_PAGES:
            h = read(p)
            self.assertEqual(h.count("data-kumbh-block"), 1, p)
            blk = re.search(r"<!-- BEGIN:NT-KUMBH-BLOCK -->(.*?)<!-- END:NT-KUMBH-BLOCK -->", h, re.S).group(1)
            hrefs = re.findall(r'<a href="([^"]+)"', blk)
            self.assertEqual(hrefs, ["/kumbh-mela-2027/", "/blog/kumbh-mela-2027-all-snan-dates/",
                                     "/blog/where-to-stay-nashik-kumbh-mela/", "/kumbh-mela-2027/plan-my-trip/"], p)
            for t in re.findall(r"<a [^>]*>(.*?)</a>", blk):
                self.assertGreater(len(t.split()), 3, "anchor too thin on %s: %s" % (p, t))

    def test_block_sits_after_the_first_answer_not_in_the_footer(self):
        for p in BLOCK_PAGES:
            h = read(p)
            main = h[h.index("<main"):h.index("</main>")]
            i = main.index("data-kumbh-block")
            self.assertLess(i, len(main) * 0.4, p)
            if "<!-- END:NT-QA -->" in main:
                self.assertGreater(i, main.index("<!-- END:NT-QA -->"), p)

    def test_status_sentence_comes_from_facts(self):
        from importlib import import_module
        import sys
        sys.path.insert(0, os.path.join(REPO, "tools"))
        kb = import_module("nt.kumbhblock")
        facts = {f["id"]: f for f in json.load(open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8"))["facts"]}
        dates_verified = all(facts[i]["status"] == "verified" for i in ("kumbh.mela.opening", "kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak", "kumbh.mela.closing"))
        self.assertEqual("marked Verified (checked" in kb.status_sentence(), dates_verified)


class Cannibalisation(unittest.TestCase):
    def test_blog_guide_is_301_to_hub_and_gone_everywhere(self):
        rows = {r["from"]: r["to"] for r in json.load(open(os.path.join(REPO, "data", "redirects.json"), encoding="utf-8"))["redirects"]}
        self.assertEqual(rows[GONE], "/kumbh-mela-2027/")
        self.assertFalse(os.path.exists(os.path.join(ROOT, GONE.strip("/"))))
        self.assertNotIn("nashik-kumbh-mela-2027-complete-guide", open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read())
        self.assertIn("%s /kumbh-mela-2027/ 301" % GONE, open(os.path.join(ROOT, "_redirects"), encoding="utf-8").read())
        for dp, _d, files in os.walk(ROOT):
            for f in files:
                if f.endswith((".html", ".xml", ".txt", ".json")) and f != "_redirects":
                    txt = open(os.path.join(dp, f), encoding="utf-8", errors="ignore").read()
                    self.assertNotIn("nashik-kumbh-mela-2027-complete-guide", txt, os.path.join(dp, f))


class DistanceHubSafety(unittest.TestCase):
    """The hub carries 76% of the site's impressions: only title, description and the Kumbh block change; every heading id stays."""

    def test_heading_ids_google_links_to_still_exist(self):
        h = read(HUB)
        for i in ("how-far-is-trimbakeshwar-from-nashik", "how-to-travel-between-nashik-and-trimbakeshwar", "during-kumbh-mela-2027-what-changes",
                  "is-there-a-train-to-trimbakeshwar", "quick-answers-in-hindi-and-marathi", "the-route-what-you-pass-on-the-way",
                  "what-you-pass-on-the-way", "is-the-distance-the-same-in-both-directions", "by-shared-jeep", "by-msrtc-bus", "by-cab-or-taxi",
                  "by-road-self-drive", "which-should-you-visit-first-nashik-or-trimbakeshwar", "places-on-and-near-this-route", "faq"):
            self.assertIn('id="%s"' % i, h, i)

    def test_title_keeps_km_and_description_does_not_give_the_answer(self):
        h = read(HUB)
        title = re.search(r"<title>(.*?)</title>", h).group(1)
        desc = re.search(r'name="description" content="([^"]*)"', h).group(1)
        km = json.load(open(os.path.join(REPO, "data", "distances.json"), encoding="utf-8"))["headline"]["cbsKm"]
        self.assertLessEqual(len(title), 60)
        self.assertLessEqual(len(desc), 155)
        self.assertIn(km + " km", title)
        self.assertNotRegex(desc, r"\d+\s*(km|min)")
        for word in ("jeep", "cab", "snan"):
            self.assertIn(word, desc)


class ContextualLinks(unittest.TestCase):
    def test_every_row_is_in_the_built_page_and_targets_are_kumbh_pages(self):
        rows = json.load(open(os.path.join(REPO, "data", "contextual-links.json"), encoding="utf-8"))["links"]
        targets = ("/kumbh-mela-2027/", "/blog/where-to-stay-nashik-kumbh-mela/", "/blog/kumbh-mela-2027-all-snan-dates/",
                   # Step 01 Search Console follow-up: pages that already discuss these topics link to the guide that covers them
                   "/blog/ramkund-ghat-nashik-guide/", "/blog/dharamshalas-ashrams-nashik-kumbh-2027/", "/blog/hotels-near-trimbakeshwar/")
        self.assertGreaterEqual(len(rows), 10)
        for r in rows:
            h = read(r["page"])
            self.assertEqual(h.count(r["html"]), 1, r["page"])
            self.assertTrue(any(('href="%s' % t) in r["html"] for t in targets), r["page"])
            self.assertLessEqual(len(re.findall(r"<a ", r["html"])), 4)


if __name__ == "__main__":
    unittest.main()

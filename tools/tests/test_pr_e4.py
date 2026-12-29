"""PR E4: /discover-nashik/trimbakeshwar/ as the site's main temple guide (same URL, existing section ids kept)."""
import html as htmllib
import json
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
PATH = os.path.join(REPO, "nashiktourism", "discover-nashik", "trimbakeshwar", "index.html")
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def page():
    return open(PATH, encoding="utf-8").read()


def article_text(h):
    # Update cards are <article> elements too, so with a live notice on the page the first "</article>" would be the card's, not the guide's.
    # Cards carry each notice's real publication time ("2:45 pm IST") and are generated from data/updates.json; this test guards the guide's own copy.
    h = re.sub(r'<article class="update-card".*?</article>', "", h, flags=re.S)
    m = h[h.index('<article class="dest-body">'):h.index("</article>")]
    m = re.sub(r"<script.*?</script>|<style.*?</style>", "", m, flags=re.S)
    return htmllib.unescape(re.sub(r"<[^>]+>", " ", m))


class TrimbakeshwarGuide(unittest.TestCase):
    def test_existing_section_ids_are_kept_and_new_ones_added(self):
        ids = re.findall(r'<section id="([^"]+)"', page())
        for kept in ("why-visit", "see-do", "significance", "how-to-reach", "during-kumbh", "accessibility", "best-time", "tips", "nearby", "related", "faqs", "latest-updates", "verification", "plan-next"):
            self.assertIn(kept, ids)
        for new in ("darshan-timings", "dress-and-entry-rules", "pujas-at-trimbakeshwar", "kushavarta-and-nearby-temples", "where-to-stay-near-trimbakeshwar", "kumbh-2027-changes-at-trimbakeshwar"):
            self.assertIn(new, ids)
        self.assertIn('id="quick-facts"', page())
        self.assertIn('id="from-nashik"', page())

    def test_at_least_2000_words(self):
        self.assertGreaterEqual(len(article_text(page()).split()), 2000)

    def test_schema_article_faq_breadcrumb(self):
        nodes = [n for m in LD.findall(page()) for n in json.loads(m)["@graph"]]
        types = [n["@type"] for n in nodes]
        for t in ("Article", "FAQPage", "BreadcrumbList"):
            self.assertIn(t, types)
        art = next(n for n in nodes if n["@type"] == "Article")
        self.assertEqual(art["author"]["@type"], "Organization")
        self.assertEqual(art["dateModified"], "2026-12-29")
        faq = next(n for n in nodes if n["@type"] == "FAQPage")
        visible = len(re.findall(r'<details class="faq-item">', page()))
        self.assertEqual(len(faq["mainEntity"]), visible)
        self.assertGreaterEqual(visible, 12)

    def test_title_and_description_budget(self):
        h = page()
        self.assertLessEqual(len(re.search(r"<title>(.*?)</title>", h).group(1)), 60)
        self.assertLessEqual(len(htmllib.unescape(re.search(r'name="description" content="([^"]*)"', h).group(1))), 155)
        self.assertIn("Trimbakeshwar", re.search(r"<title>(.*?)</title>", h).group(1)[:20])

    def test_nothing_unsourced_is_stated_as_fact(self):
        t = article_text(page())
        # A price or clock time may appear only if data/temple-status.json records it with the Trust page it was read from,
        # and that page is linked here. Anything else is still refused.
        official = json.load(open(os.path.join(REPO, "data", "temple-status.json"), encoding="utf-8"))["officialFacts"]
        allowed = {f["value"] for f in official.values()}
        found = re.findall(r"₹\s?[\d,]*", t) + re.findall(r"(?i)\b\d{1,2}[:.]\d{2}\s?(?:am|pm)\b", t)
        self.assertEqual([x for x in found if x.strip() not in allowed], [], "a price or time with no recorded source")
        self.assertNotRegex(t, r"(?i)\bRs\.? ?\d|\bINR\b")
        for f in official.values():
            self.assertRegex(f["source"], r"^https://trimbakeshwartrust\.com/")
            self.assertIn('href="%s"' % f["source"], page())
        sec = re.search(r'<section id="darshan-timings">.*?</section>', page(), re.S).group(0)
        self.assertIn("Check before you go", sec)
        self.assertNotIn("st-verified", sec)
        pujas = re.search(r'<section id="pujas-at-trimbakeshwar">.*?</section>', page(), re.S).group(0)
        for p in ("Kaal Sarp", "Narayan Nagbali", "Tripindi"):
            self.assertIn(p, pujas)
        self.assertIn("publish no prices", pujas)

    def test_distances_are_not_duplicated_and_transport_pages_are_linked(self):
        reach = re.search(r'<section id="how-to-reach">.*?</section>', page(), re.S).group(0)
        for p in ("nashik-road-station-to-trimbakeshwar", "nashik-airport-to-trimbakeshwar", "shirdi-to-trimbakeshwar", "trimbakeshwar-to-sula-vineyards", "trimbakeshwar-to-panchavati-ramkund"):
            self.assertIn("/transport/%s/" % p, reach)
        extra = reach[reach.index('id="nearest-station-and-airport"'):]
        self.assertNotRegex(extra, r"\d+\s*(–|&ndash;|-)\s*\d+\s*km")

    def test_kumbh_statements_come_from_facts(self):
        sec = re.search(r'<section id="kumbh-2027-changes-at-trimbakeshwar">.*?</section>', page(), re.S).group(0)
        facts = {f["id"]: f for f in json.load(open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8"))["facts"]}
        for fid in ("kumbh.snan.3.trimbak", "kumbh.parking.official", "kumbh.accessibility.arrangements"):
            self.assertIn(htmllib.escape(facts[fid]["display"], quote=True).replace("&#x27;", "&#x27;"), sec.replace("&#39;", "&#x27;"))

    def test_has_kumbh_block_and_byline(self):
        h = page()
        self.assertEqual(h.count("data-kumbh-block"), 1)
        self.assertIn("data-byline", h)


if __name__ == "__main__":
    unittest.main()

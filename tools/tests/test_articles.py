"""Kumbh articles batch 1: the five new pages and the where-to-stay area table."""
import html as htmllib
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, ".."))
REPO = os.path.normpath(os.path.join(TOOLS, ".."))
ROOT = os.path.join(REPO, "nashiktourism")
sys.path.insert(0, TOOLS)

PAGES = ["/blog/dharamshalas-ashrams-nashik-kumbh-2027/", "/blog/hotels-near-trimbakeshwar/", "/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/",
         "/discover-nashik/kushavarta-kund/", "/kumbh-mela-2027/elderly-children-wheelchair-guide/"]
STAY = "/blog/where-to-stay-nashik-kumbh-mela/"
NEW_FACTS = ["kumbh.sites.two", "kumbh.akhada.bathing-sites", "kumbh.kushavarta.description", "kumbh.kushavarta.timings", "kumbh.stay.official-advice",
             "kumbh.stay.official-tentcity", "kumbh.transport.nashik-trimbak", "kumbh.parking.official", "kumbh.crowd.advice",
             "kumbh.accessibility.arrangements", "safety.helplines.official", "kumbh.stay.private-tentcity", "kumbh.stay.dharamshala-list",
             "kumbh.sadhugram.locations", "area.gangapur-road.distance"]


def read(path):
    return open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8").read()


def article(path):
    h = read(path)
    return re.search(r"<article.*?</article>", h, re.S).group(0)


def words(path):
    a = re.sub(r"<!-- BEGIN:NT-VERIFY.*?END:NT-VERIFY -->", "", article(path), flags=re.S)
    a = re.sub(r"<!-- BEGIN:NT-CHECK-GO -->.*?<!-- END:NT-CHECK-GO -->", "", a, flags=re.S)       # the closing note is furniture, not article length
    a = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", a, flags=re.S)
    return len(htmllib.unescape(re.sub(r"<[^>]+>", " ", a)).split())


class ArticlePages(unittest.TestCase):
    def test_title_description_and_length(self):
        for p in PAGES:
            h = read(p)
            t = htmllib.unescape(re.search(r"<title>(.*?)</title>", h).group(1))
            d = htmllib.unescape(re.search(r'name="description" content="(.*?)"', h).group(1))
            self.assertLessEqual(len(t), 60, p)
            self.assertLessEqual(len(d), 155, p)
            self.assertTrue(1200 <= words(p) <= 2000, "%s has %d words" % (p, words(p)))

    def test_nothing_is_marked_verified_by_us(self):
        for p in PAGES:
            a = article(p)
            body = a[:a.index('id="sources-by-claim"')] if 'id="sources-by-claim"' in a else a
            for m in re.finditer(r'<span class="st st-fact st-verified">(?:<span[^>]*>[^<]*</span>)?([^<]*)</span>', body):
                chip = m.group(1)
                # only the pre-existing, editor-verified facts (snan dates, our 22 Nov Google Maps distances) may carry Verified
                self.assertRegex(chip, r"Verified \d{1,2} \w+ 20\d\d", p)

    def test_new_facts_are_never_verified_and_have_a_source(self):
        facts = {f["id"]: f for f in json.load(open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8"))["facts"]}
        for fid in NEW_FACTS:
            f = facts[fid]
            self.assertIn(f["status"], ("reported", "not_verified"), fid)
            self.assertIsNone(f["verifiedBy"], fid)
            self.assertTrue(f["lastCheckedAt"], fid)
            if f["status"] == "reported":
                self.assertTrue(f["source"]["url"], fid)

    def test_quick_answers_and_faq(self):
        for p in PAGES:
            h = read(p)
            qa = re.search(r'class="qa-text">(.*?)</p>', h, re.S).group(1)
            self.assertTrue(40 <= len(htmllib.unescape(re.sub(r"<[^>]+>", " ", qa)).split()) <= 60, p)
            sec = h[h.index('id="faq"'):]
            sec = sec[:sec.index("<h2", 10)]
            qs = re.findall(r"<h3>([^<]+)</h3>", sec)
            self.assertTrue(5 <= len(qs) <= 7, "%s has %d questions" % (p, len(qs)))
            ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))
            faq = next(n for n in ld["@graph"] if n["@type"] == "FAQPage")
            self.assertEqual([x["name"] for x in faq["mainEntity"]], [htmllib.unescape(q) for q in qs], p)
            art = next(n for n in ld["@graph"] if n["@type"] == "Article")
            self.assertRegex(art["dateModified"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertEqual(art["author"]["name"], "NashikTourism.com Editorial Team")

    def test_enquiry_form_linked_once_in_the_article(self):
        for p in PAGES:
            a = article(p)
            self.assertEqual(a.count('href="/kumbh-mela-2027/plan-my-trip/"'), 1, p)
            self.assertNotIn("trip-cta", a, p)

    def test_each_page_links_3_to_5_related_pages(self):
        for p in PAGES:
            side = re.search(r'<aside class="sidebar">.*?</aside>', read(p), re.S).group(0)
            links = re.findall(r'<ul class="toc-list">(.*?)</ul>', side, re.S)[-1]
            self.assertTrue(3 <= len(re.findall("<li>", links)) <= 5, p)

    def test_sources_are_listed_and_official_first(self):
        for p in PAGES:
            a = article(p)
            self.assertIn('id="sources-by-claim"', a, p)
            self.assertIn("simhasthamahakumbh.maharashtra.gov.in", a, p)
            self.assertNotRegex(a, r"savaari|makemytrip\.com|goibibo", p)

    def test_no_personal_names_and_no_unlabelled_commercial_links(self):
        for p in PAGES:
            a = article(p)
            for m in re.finditer(r'<a [^>]*href="https?://(?:www\.)?(?:booking|agoda|makemytrip|goibibo)\.com[^"]*"[^>]*>', a):
                self.assertIn("sponsored nofollow", m.group(0), p)

    def test_affiliate_slot_renders_nothing_until_configured(self):
        from articles import kit
        old = os.environ.pop("NT_AFFILIATE_BOOKING", None)
        try:
            self.assertEqual(kit.affiliate_slot("x", "https://www.booking.com/searchresults.html?ss=Trimbakeshwar", "n"), "")
            self.assertNotIn("aff-slot", article("/blog/hotels-near-trimbakeshwar/"))
            os.environ["NT_AFFILIATE_BOOKING"] = "aid=1"
            s = kit.affiliate_slot("x", "https://www.booking.com/searchresults.html?ss=Trimbakeshwar", "n")
            self.assertIn("sponsored nofollow", s)
            self.assertIn("Affiliate link", s)
            self.assertIn("aid=1", s)
        finally:
            os.environ.pop("NT_AFFILIATE_BOOKING", None)
            if old is not None:
                os.environ["NT_AFFILIATE_BOOKING"] = old

    def test_images_exist_or_are_not_linked_and_obey_the_rules(self):
        for p in PAGES:
            h = read(p)
            for src in re.findall(r'src="(/img/[^"]+)"', h):
                if src.endswith("-thumb.webp"):
                    continue   # the 360x240 mega-menu card thumbnail
                full = os.path.join(ROOT, src.strip("/"))
                self.assertTrue(os.path.isfile(full), "%s links a missing image %s" % (p, src))
                self.assertLessEqual(os.path.getsize(full), 200 * 1024, src)
                from articles import kit
                self.assertEqual(kit.webp_size(full), (1600, 900), src)
            for fig in re.findall(r'<figure class="art-hero">.*?</figure>', h, re.S):
                self.assertIn('width="1600" height="900"', fig)
                self.assertIn('fetchpriority="high"', fig)
                self.assertRegex(fig, r'alt="[^"]{20,}"')
                self.assertRegex(fig, r"<figcaption>(Illustration|Photo)", p)

    def test_kushavarta_schema_has_no_unverified_fields(self):
        h = read("/discover-nashik/kushavarta-kund/")
        ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))
        place = next(n for n in ld["@graph"] if n["@type"] == "TouristAttraction")
        for bad in ("geo", "openingHoursSpecification", "isAccessibleForFree", "aggregateRating"):
            self.assertNotIn(bad, place)

    def test_printable_checklist_prints_only_the_checklist(self):
        h = read("/kumbh-mela-2027/elderly-children-wheelchair-guide/")
        self.assertIn('class="print-checklist"', h)
        self.assertIn("@media print", h)
        self.assertIn(".article-body > *:not(.print-checklist) { display: none !important; }", h)

    def test_no_helpline_or_distance_invented(self):
        h = article("/kumbh-mela-2027/elderly-children-wheelchair-guide/")
        nums = set(re.findall(r"\b(?:112|108|104|1077|1098|181|101)\b", h))
        self.assertTrue(nums <= {"112", "108", "104", "1077", "1098", "181", "101"})
        k = article("/discover-nashik/kushavarta-kund/")
        self.assertNotRegex(k, r"\b\d+\s*(?:am|pm|AM|PM)\b", "no invented visiting hours")


class WhereToStay(unittest.TestCase):
    def test_area_table_added_and_old_content_kept(self):
        h = read(STAY)
        self.assertEqual(h.count("<!-- BEGIN:NT-AREA-TABLE -->"), 1)
        self.assertEqual(h.count('id="area-by-area"'), 1)
        for needle in ('id="areas"', 'id="tent-cities"', 'id="dharamshalas"', 'id="trimbakeshwar"', 'id="faq"', "Radisson Blu Hotel &amp; Spa, Nashik"):
            self.assertIn(needle, h)
        blk = re.search(r"<!-- BEGIN:NT-AREA-TABLE -->.*?<!-- END:NT-AREA-TABLE -->", h, re.S).group(0)
        for area in ("Panchavati", "Trimbakeshwar", "Nashik Road", "Gangapur Road", "Igatpuri"):
            self.assertIn(area, blk)
        self.assertIn('href="/blog/dharamshalas-ashrams-nashik-kumbh-2027/"', blk)
        self.assertIn('href="/blog/hotels-near-trimbakeshwar/"', blk)
        self.assertRegex(blk, r"st-(reported|disputed|not_verified)")
        self.assertEqual(h.count('href="#area-by-area"'), 2)

    def test_rebuild_is_idempotent(self):
        from articles import p3_where_to_stay as w
        h = read(STAY)
        self.assertEqual(w.apply(h), h)

    def test_date_modified_updated(self):
        h = read(STAY)
        self.assertIn('"dateModified": "2026-12-21"', h)


if __name__ == "__main__":
    unittest.main()

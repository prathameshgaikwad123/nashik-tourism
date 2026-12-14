"""Batches 01 and 02 (11 Dec 2026): thirteen new /blog/ guides, and the Nashik-vs-Trimbakeshwar merge into the Ramkund page."""
import json
import os
import re
import sys
import unittest

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))
from articles.kit import webp_size  # noqa: E402

SLUGS = ["heritage-day-trips-near-nashik", "nashik-misal-pav-food-guide", "pandavleni-caves-history-nashik",
         "anjaneri-hills-trek-guide-nashik", "nashik-airport-to-city-transport", "nashik-grape-harvest-season-2027",
         # batch 02
         "kalpavas-nashik-kumbh-mela", "gargoti-museum-sinnar-family-guide", "nashik-chivda-local-food-souvenir",
         "kalaram-temple-satyagraha-nashik-1930", "nandur-madhmeshwar-bird-sanctuary-guide", "nashik-citilinc-city-bus-guide",
         "nashik-ram-rath-yatra-2027-guide",
         # batch 03
         "nashik-kumbh-nagar-pradakshina-2027", "yeola-paithani-weaving-nashik-guide", "lasalgaon-onion-market-nashik",
         "deolali-doolally-history-nashik", "salher-fort-unesco-nashik-guide", "mumbai-to-nashik-train-guide",
         "marathi-theatre-nashik-kalidas-kalamandir",
         # batch 04
         "trimbakeshwar-genealogy-family-records", "saptashrungi-funicular-trolley-guide", "khandeshi-food-nashik-kala-masala",
         "dadasaheb-phalke-nashik-cinema-history", "ramshej-fort-nashik-trek-history", "pune-to-nashik-bus-guide",
         "marathi-bhasha-gaurav-din-nashik-kusumagraj",
         "mangi-tungi-jain-pilgrimage-guide", "dhamma-giri-igatpuri-vipassana-guide", "old-nashik-sweets-jalebi-khurchan-wadi",
         "naroshankar-bell-nashik-portuguese-history", "mamdapur-conservation-reserve-blackbuck-nashik", "kasara-to-nashik-bus-shared-taxi-guide",
         "bohada-mask-festival-surgana-nashik",
         "nashik-kumbh-dhwajarohan-dhwajavatarana", "coin-museum-anjaneri-money-history", "nashik-upvas-food-sabudana-bhagar",
         "chandwad-rang-mahal-ahilyabai-holkar", "someshwar-dudhsagar-waterfall-nashik", "nashik-to-shirdi-bus-travel-guide",
         "nashik-dev-deepawali-tripurari-purnima",
         "kapaleshwar-temple-nashik-nandi-tradition", "muktidham-nashik-marble-temple-jyotirlingas", "nashik-vada-pav-sweet-sour-chutney", "gondeshwar-temple-sinnar-panchayatana-architecture",
         "dhodap-fort-nashik-trek-hatti", "nashik-to-saputara-bus-guide", "nashik-rang-panchami-rahad-festival",
         "harihar-fort-nashik-trek-safety", "sita-gufa-nashik-ramayana-visitor-guide", "gangapur-dam-nashik-boating-sunset", "how-nashik-got-its-name-history",
         "mumbai-to-nashik-by-car-road-trip", "nashik-cafes-for-couples-weekend", "nashik-shopping-markets-local-guide",
         "dugarwadi-waterfall-nashik-access-safety", "maharashtrian-thali-nashik-food-guide", "nashik-photography-locations-guide", "romantic-things-to-do-nashik-couples",
         "surat-to-nashik-bus-train-road-guide", "tringalwadi-fort-igatpuri-trek-history",
         "why-nashik-wine-capital-india", "nashik-saraf-bazaar-silver-jewellery", "nashik-tambat-ali-copper-craft", "bhandardara-fireflies-season-2027", "things-to-do-nashik-at-night"]
# The Nagar Pradakshina page re-uses the site's existing dated "Verified" Kumbh facts (the Pradakshina and Amrut Snan dates, verified 22 Nov 2026) through
# the fact chips; nothing new on any page may be marked verified.
VERIFIED_FACT_PAGES = {"nashik-kumbh-nagar-pradakshina-2027"}
SITE = os.path.join(REPO, "nashiktourism")


def page(path):
    return open(os.path.join(SITE, path.strip("/"), "index.html"), encoding="utf-8").read()


class Batch01(unittest.TestCase):
    def test_pages_images_and_meta(self):
        for s in SLUGS:
            h = page("blog/" + s)
            title = re.search(r"<title>(.*?)</title>", h).group(1)
            desc = re.search(r'<meta name="description" content="([^"]*)"', h).group(1)
            self.assertLessEqual(len(title), 70, s)
            self.assertLessEqual(len(desc), 160, s)
            self.assertIn("/img/blog/%s-og.webp" % s, h)
            img = os.path.join(SITE, "img", "blog")
            self.assertEqual(webp_size(os.path.join(img, s + "-hero.webp")), (1600, 900))
            self.assertLess(os.path.getsize(os.path.join(img, s + "-hero.webp")), 200 * 1024)
            self.assertEqual(webp_size(os.path.join(img, s + "-og.webp")), (1200, 630))
            self.assertIn('"@type": "Article"', h.replace('"@type":"Article"', '"@type": "Article"'), s)
            self.assertIn('"FAQPage"', h, s)

    def test_nothing_marked_verified(self):
        # Nothing new here has been checked by a named human editor.
        for s in SLUGS:
            h = page("blog/" + s)
            main = h[h.index("<main"):h.index("</main>")]
            # the standard status notice repeats the Authority's dated Kumbh dates, verified on 22 Nov 2026; that is not new content
            main = re.sub(r"<!-- BEGIN:NT-STATUS.*?<!-- END:NT-STATUS -->", "", main, flags=re.S)
            if s in VERIFIED_FACT_PAGES:
                self.assertEqual(main.count("st-verified"), 5, s)  # only the dated chips of the existing Kumbh date facts
            else:
                self.assertNotIn("st-verified", main, s)

    def test_no_personal_names_or_models(self):
        for s in SLUGS:
            h = page("blog/" + s).lower()
            self.assertNotIn("claude", h, s)
            self.assertNotIn("gaik" + "wad", h, s)

    def test_quick_answers_are_40_to_60_words(self):
        for s in SLUGS:
            q = re.search(r'class="qa-text">(.*?)</p>', page("blog/" + s), re.S).group(1)
            self.assertTrue(40 <= len(re.sub(r"<[^>]+>", "", q).split()) <= 60, s)

    def test_listed_in_posts_sitemap_llms(self):
        posts = {p["slug"] for p in json.load(open(os.path.join(SITE, "posts.json"), encoding="utf-8"))}
        sm = open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
        llms = open(os.path.join(SITE, "llms.txt"), encoding="utf-8").read()
        for s in SLUGS:
            self.assertIn(s, posts)
            self.assertIn("https://nashiktourism.com/blog/%s/" % s, sm)
            self.assertIn("/blog/%s/" % s, llms)

    def test_ramkund_page_merged_not_duplicated(self):
        h = page("kumbh-mela-2027/ramkund-or-trimbakeshwar-snan")
        for q in ("Are Nashik and Trimbakeshwar two separate Kumbh Melas?", "Which location is better for Jyotirlinga darshan?",
                  "Which location has fewer crowds?"):
            self.assertIn(q, h)
        self.assertIn("15 June 2027", h)
        self.assertFalse(os.path.exists(os.path.join(SITE, "blog", "nashik-vs-trimbakeshwar-kumbh-2027")))

    def test_airport_distance_is_disputed_not_single_number(self):
        facts = json.load(open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8"))
        rows = facts["facts"] if isinstance(facts, dict) and "facts" in facts else facts
        f = rows["transport.ozar.distance"] if isinstance(rows, dict) else next(r for r in rows if r.get("id") == "transport.ozar.distance")
        self.assertEqual(f["status"], "disputed")


if __name__ == "__main__":
    unittest.main()

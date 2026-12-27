"""Keep the route CTR pilot narrow, accurate, crawlable and connected to trip planning."""
import html
import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ROOT = REPO / "nashiktourism"
HEADLINE = json.loads((REPO / "data/distances.json").read_text(encoding="utf-8"))["headline"]
PAGES = {
    "blog/trimbakeshwar-to-nashik-distance-route": "Nashik to Trimbakeshwar Distance (and Back): %s km" % HEADLINE["cbsKm"],
    "transport/nashik-road-station-to-trimbakeshwar": "Nashik Road Station to Trimbakeshwar Distance: %s km" % HEADLINE["stationKm"],
    "transport/trimbakeshwar-to-panchavati-ramkund": "Trimbakeshwar to Panchavati & Ramkund: %s km" % HEADLINE["ramkundKm"],
    "transport/shirdi-to-trimbakeshwar": "Shirdi to Trimbakeshwar: %s km, %s by Road" % (HEADLINE["shirdiKm"], HEADLINE["shirdiTime"].replace("hours", "Hours")),
}
PARKING = "/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/#parking-route-finder"
STAY = "/blog/where-to-stay-nashik-kumbh-mela/#stay-finder"


def read(path):
    return (ROOT / path / "index.html").read_text(encoding="utf-8")


def meta(page, pattern):
    return html.unescape(re.search(pattern, page, re.S).group(1))


class CTRRoutePilot(unittest.TestCase):
    def test_route_answers_and_actions_precede_article(self):
        routes = [p.parent.relative_to(ROOT) for p in ROOT.glob("transport/*/index.html")
                  if "trimbakeshwar" in p.parent.name]
        self.assertGreaterEqual(len(routes), 9)
        for path in ["blog/trimbakeshwar-to-nashik-distance-route", *routes]:
            with self.subTest(path=path):
                page = read(path)
                header = page.split("<article", 1)[0]
                self.assertEqual(page.count("data-quick-answer"), 1)
                self.assertLess(header.index("data-quick-answer"), header.index('class="route-actions"'))
                actions = meta(header, r'<nav class="route-actions"[^>]*>(.*?)</nav>')
                section = meta(actions, r'href="#([^"]+)"')
                self.assertIn(f'id="{section}"', page)
                self.assertIn(f'href="{STAY}"', actions)
                self.assertIn('href="/kumbh-mela-2027/plan-my-trip/#trip-enquiry"', actions)

    def test_distance_hub_hotel_disclosed_and_train_answer_unique(self):
        page = read("blog/trimbakeshwar-to-nashik-distance-route")
        hotel = 'data-track-item="distance-trimbak"'
        self.assertEqual(page.count(hotel), 1)
        self.assertLess(page.index('class="aff-disclosure"'), page.index(hotel))
        self.assertLess(page.index(hotel), page.index("<article"))
        self.assertEqual(page.split("<article", 1)[1].split("</article>", 1)[0].count("Is there a train to Trimbakeshwar?"), 1)

    def test_metadata_is_consistent_and_preserves_canonical_pages(self):
        for path, expected in PAGES.items():
            with self.subTest(path=path):
                page = read(path)
                title = meta(page, r"<title>(.*?)</title>")
                desc = meta(page, r'name="description" content="([^"]*)"')
                self.assertEqual(title, expected)
                self.assertLessEqual(len(title), 60)
                self.assertLessEqual(len(desc), 155)
                self.assertEqual(meta(page, r'property="og:title" content="([^"]*)"'), title)
                self.assertEqual(meta(page, r'property="og:description" content="([^"]*)"'), desc)
                self.assertEqual(meta(page, r'name="twitter:title" content="([^"]*)"'), title)
                self.assertEqual(meta(page, r'name="twitter:description" content="([^"]*)"'), desc)
                self.assertIn('rel="canonical" href="https://nashiktourism.com/%s/"' % path, page)
                self.assertNotRegex(page.split("</head>", 1)[0], r'name="robots"[^>]*noindex')
                graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.S).group(1))["@graph"]
                article = next(n for n in graph if n["@type"] == "Article")
                self.assertEqual(article["description"], desc)

    def test_main_guide_description_and_blog_card_agree(self):
        page = read("blog/trimbakeshwar-to-nashik-distance-route")
        desc = meta(page, r'name="description" content="([^"]*)"')
        for term in ("Nashik CBS", "Nashik Road station", "Ramkund", "bus", "cab", "jeep", "snan-day parking"):
            self.assertIn(term, desc)
        self.assertNotRegex(desc, r"\d+\s*(km|min)")
        posts = json.loads((ROOT / "posts.json").read_text(encoding="utf-8"))
        post = next(p for p in posts if p["slug"] == "trimbakeshwar-to-nashik-distance-route")
        self.assertEqual(post["excerpt"], desc)

    def test_source_status_and_real_planning_links_are_preserved(self):
        for path in PAGES:
            page = read(path)
            main = page[page.index("<main"):page.index("</main>")]
            for url in (PARKING, STAY):
                self.assertIn('href="%s"' % url, main)
                target, _, anchor = url.partition("#")
                self.assertIn('id="%s"' % anchor, read(target.strip("/")))
        shirdi = read("transport/shirdi-to-trimbakeshwar")
        self.assertIn("(reported)", meta(shirdi, r'name="description" content="([^"]*)"'))
        self.assertIn('href="/kumbh-mela-2027/plan-my-trip/#trip-budget"', shirdi)
        self.assertIn("not found a verified direct bus", shirdi)
        self.assertIn("no documented shared-jeep service", shirdi)


if __name__ == "__main__":
    unittest.main()

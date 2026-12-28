"""The homepage is one page, not a new design stacked on the old one (what went live on 26 Dec 2026: two heroes, two "Explore"
sections, three Kumbh panels, two update lists and two advertising banners).

Each subject has exactly one section, in a fixed order, and the phone gets its own light hero picture.
"""
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "nashiktourism"))


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


class OneFlow(unittest.TestCase):
    def setUp(self):
        self.h = read("index.html")
        self.main = re.search(r'<main id="main">.*</main>', self.h, re.S).group(0)

    def test_one_h1_and_every_section_once_in_order(self):
        self.assertEqual(len(re.findall(r"<h1\b", self.main)), 1)
        ids = ["hero", "dock", "explore", "place-links", "home-kumbh-heading", "now-h",
               "guides-h", "intent-h", "trust-h", "partnership-h"]
        at = []
        for i in ids:
            self.assertEqual(self.main.count('id="%s"' % i), 1, i)
            at.append(self.main.index('id="%s"' % i))
        self.assertEqual(at, sorted(at), "the sections are out of order")

    def test_no_section_heading_is_repeated(self):
        heads = [re.sub(r"<[^>]+>", "", x).strip().lower() for x in re.findall(r"<h2\b[^>]*>(.*?)</h2>", self.main, re.S)]
        heads = [x for x in heads if x]
        self.assertEqual(len(heads), len(set(heads)), heads)

    def test_one_of_each_module(self):
        for needle in ("data-countdown-module", "data-weather=", 'class="home-partnership-panel"', 'role="search"', 'id="picks"',
                       'class="blog-grid"', 'class="update-list"' if 'class="update-list"' in self.main else 'class="empty-state"'):
            self.assertEqual(self.main.count(needle), 1, needle)
        places = re.findall(r'href="(/discover-nashik/[a-z-]+/)"', self.main.split('id="explore"',1)[1].split('</section>',1)[0])
        self.assertCountEqual(places, ["/discover-nashik/%s/" % p for p in
                                       ("sula-vineyards", "igatpuri", "trimbakeshwar", "panchavati", "pandavleni-caves")])
        self.assertNotIn('class="explore-grid"', self.main)
        self.assertNotIn('class="dur-picks"', self.main)
        self.assertEqual(self.main.count('id="plan"'), 1)

    def test_illustrated_places_stay_labelled(self):
        for path in ("sula-vineyards", "igatpuri"):
            self.assertIn('/img/hero/%s-grid-640.webp' % path, self.main)
        self.assertIn('Illustrative images created with AI', self.main)

    def test_the_old_layout_is_gone_from_page_and_styles(self):
        for dead in ("home-kumbh-quick", "home-highlight", "home-more-link", "home-desktop-partnership", "kumbh-card\"", "hh-social"):
            self.assertNotIn(dead, self.main.replace("home-kumbh-card", ""), dead)

    def test_phone_hero_picture_is_light_and_preloaded_only_for_phones(self):
        self.assertIn('media="(max-width: 740px)" srcset="/godavari/ghats-phone-440.webp 440w, '
                      '/godavari/ghats-phone-620.webp 620w, /godavari/ghats-phone.webp 828w"', self.h)
        self.assertRegex(self.h, r'rel="preload" as="image" href="/godavari/ghats-phone\.webp" media="\(max-width: 740px\)"')
        self.assertLess(os.path.getsize(os.path.join(ROOT, "godavari", "ghats-phone.webp")), 110 * 1024)
        self.assertLess(os.path.getsize(os.path.join(ROOT, "godavari", "ghats-1200.webp")), 110 * 1024)


class OneHeader(unittest.TestCase):
    """Same bar, same tools on every page."""

    def test_every_english_page_with_the_site_header_has_the_plan_link_and_search(self):
        n = 0
        for d, _s, files in os.walk(ROOT):
            for name in files:
                if not name.endswith(".html") or name == "nav-template.html":
                    continue
                h = open(os.path.join(d, name), encoding="utf-8").read()
                if 'id="mainNav"' not in h or '<html lang="en' not in h:
                    continue
                n += 1
                head = re.search(r"<header>.*?</header>", h, re.S).group(0)
                self.assertEqual(head.count('class="nav-cta"'), 1, name)
                self.assertEqual(head.count('id="searchOpen"'), 1, name)
                self.assertNotIn("nav-glass", head)
        self.assertGreater(n, 100)


if __name__ == "__main__":
    unittest.main()

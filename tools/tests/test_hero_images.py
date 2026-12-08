"""The three 8 Dec 2026 hero illustrations: sizes, wiring, register, and the Sula Unsplash photo gone from the Sula page."""
import os
import re
import sys
import unittest

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))
from articles.kit import webp_size  # noqa: E402

HEROES = {"sula-vineyards": "discover-nashik/sula-vineyards", "things-to-do-trimbakeshwar": "discover-nashik/things-to-do-in-trimbakeshwar",
          "igatpuri-vs-bhandardara": "blog/igatpuri-vs-bhandardara"}
IMG = os.path.join(REPO, "nashiktourism", "img", "hero")


class Heroes(unittest.TestCase):
    def test_files(self):
        for n in HEROES:
            hero, og = os.path.join(IMG, n + "-hero.webp"), os.path.join(IMG, n + "-og.webp")
            self.assertEqual(webp_size(hero), (1600, 900))
            self.assertLess(os.path.getsize(hero), 250 * 1024)
            self.assertEqual(webp_size(og), (1200, 630))

    def test_pages_use_them_with_alt_and_og(self):
        for n, p in HEROES.items():
            h = open(os.path.join(REPO, "nashiktourism", p, "index.html"), encoding="utf-8").read()
            self.assertIn("/img/hero/%s-hero" % n, h)
            self.assertIn('og:image" content="https://nashiktourism.com/img/hero/%s-og.webp"' % n, h)
            m = re.search(r'<img[^>]+src="/img/hero/%s-hero[^>]*alt="([^"]+)"' % n, h) or re.search(r'<img[^>]+alt="([^"]+)"[^>]*/img/hero/%s-hero' % n, h)
            self.assertTrue(m and len(m.group(1)) > 40, n)

    def test_sula_page_has_no_unsplash_photo(self):
        h = open(os.path.join(REPO, "nashiktourism", HEROES["sula-vineyards"], "index.html"), encoding="utf-8").read()
        self.assertNotIn("images.unsplash.com/photo-1506377247377", h)

    def test_register(self):
        t = open(os.path.join(REPO, "docs", "IMAGE-REGISTER.md"), encoding="utf-8").read()
        for n in HEROES:
            self.assertIn("/img/hero/%s-hero.webp" % n, t)
        self.assertEqual(t.count("AI-generated illustration, owned by NashikTourism.com"), 4)


if __name__ == "__main__":
    unittest.main()

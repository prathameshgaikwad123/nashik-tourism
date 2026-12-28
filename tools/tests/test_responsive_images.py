"""Every homepage picture and logo offers a small file to small screens, and every width it declares is the file's real width.

What this guards against: one fixed file per picture (254 KB wasted on a phone, 28 Dec 2026), and the "latest guides" cards that
declared one 960px file as both 800w and 1600w.
"""
import os
import re
import unittest

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "nashiktourism"))


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def candidates(srcset):
    return [tuple(c.split()) for c in srcset.split(", ")]


class ResponsiveImages(unittest.TestCase):
    def setUp(self):
        self.h = read("index.html")

    def local_sets(self):
        for s in re.findall(r'(?:imagesrcset|srcset)="([^"]+)"', self.h):
            if s.startswith("/") and " " in s:  # a lone file chosen by its media query declares no width
                yield candidates(s)

    def test_declared_widths_are_the_real_widths(self):
        n = 0
        for cs in self.local_sets():
            for url, d in cs:
                with Image.open(os.path.join(ROOT, url.lstrip("/"))) as im:
                    if d.endswith("w"):
                        self.assertEqual(im.width, int(d[:-1]), url)
                    else:
                        self.assertEqual(im.width, 112 * int(d[:-1]), url)
                n += 1
        self.assertGreater(n, 20)

    def test_a_smaller_file_is_really_lighter(self):
        for cs in self.local_sets():
            size = [os.path.getsize(os.path.join(ROOT, u.lstrip("/"))) for u, _ in cs]
            self.assertEqual(size, sorted(size), cs)

    def test_explore_and_latest_guide_cards_offer_small_copies(self):
        picks = self.h.split('id="picks"', 1)[1].split('id="place-links"', 1)[0]
        guides = self.h.split("BEGIN:LATEST-GUIDES", 1)[1].split("END:LATEST-GUIDES", 1)[0]
        for block in (picks, guides):
            imgs = re.findall(r"<img[^>]*>", block)
            self.assertEqual(len(imgs), 3)
            for img in imgs:
                if 'src="/' in img:
                    self.assertIn("-400.webp 400w", img, "run python3 tools/make-image-sizes.py and commit the files")
                self.assertIn(' sizes="', img)

    def test_the_script_draws_the_same_cards_and_every_copy_exists(self):
        js = read("godavari/home.js")
        picks = self.h.split('id="picks"', 1)[1].split('id="place-links"', 1)[0]
        for sizes in re.findall(r'sizes="([^"]+)"', picks):
            self.assertIn('"%s"' % sizes, js)
        slugs = re.findall(r'"([a-z0-9-]+)"', re.search(r"const cards = \[(.*?)\];", js, re.S).group(1))
        self.assertEqual(len(slugs), 9)
        for s in slugs:
            for w in (400, 540, 700):
                with Image.open(os.path.join(ROOT, "img", "blog", "%s-card-%d.webp" % (s, w))) as im:
                    self.assertEqual(im.width, w)

    def test_phone_hero_preload_matches_the_picture(self):
        """A different list or size would download the hero twice."""
        pre = re.search(r'imagesrcset="([^"]+)" imagesizes="([^"]+)"', self.h).groups()
        src = re.search(r'<source media="\(max-width: 740px\)" srcset="([^"]+)" sizes="([^"]+)"', self.h).groups()
        self.assertEqual(pre, src)


class BlogCards(unittest.TestCase):
    def setUp(self):
        self.imgs = [i for i in re.findall(r"<img[^>]*>", read("blog/index.html"), re.S) if re.search(r'\bsrc="/img/blog/[^"]+-card\.webp"', i)]

    def test_every_own_card_offers_real_smaller_copies(self):
        self.assertGreater(len(self.imgs), 50)
        for img in self.imgs:
            cs = candidates(re.search(r'srcset="([^"]+)"', img).group(1))
            self.assertEqual([d for _, d in cs][:4], ["400w", "540w", "700w", "960w"], "run python3 tools/make-image-sizes.py and commit the files: " + img)
            for url, d in cs:
                with Image.open(os.path.join(ROOT, url.lstrip("/"))) as im:
                    self.assertEqual(im.width, int(d[:-1]), url)

    def test_sizes_are_the_drawn_width_not_the_card_width(self):
        """A 292px poster card draws its picture 530px wide; the old 300px would pick a soft file."""
        for img in self.imgs:
            self.assertNotIn("46vw, 300px", img)


if __name__ == "__main__":
    unittest.main()

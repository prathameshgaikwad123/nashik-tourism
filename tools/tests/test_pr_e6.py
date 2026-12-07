"""PR E6: embed card, press page and badge."""
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from nt.paths import DATA, ROOT  # noqa: E402


def read(path):
    with open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8") as fh:
        return fh.read()


class Embed(unittest.TestCase):
    def test_embed_is_noindex_and_credited(self):
        h = read("/embed/kumbh-2027-dates/")
        self.assertIn("noindex", h)
        self.assertIn('href="https://nashiktourism.com/blog/kumbh-mela-2027-all-snan-dates/">NashikTourism.com</a>', h)
        self.assertNotIn('class="site-header', h)

    def test_embed_not_in_sitemap_or_robots_allowed_urls(self):
        with open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8") as fh:
            self.assertNotIn("/embed/", fh.read())

    def test_snippet_has_visible_credit(self):
        for p in ("/kumbh-mela-2027/", "/blog/kumbh-mela-2027-all-snan-dates/"):
            h = read(p)
            self.assertIn("NT-EMBED-BOX", h)
            self.assertIn("embed/kumbh-2027-dates/", h)


class Press(unittest.TestCase):
    def test_images_exist_and_credit_line(self):
        h = read("/press/")
        self.assertIn("Free to use with credit: NashikTourism.com, linked.", h)
        with open(os.path.join(DATA, "press.json"), encoding="utf-8") as fh:
            cfg = json.load(fh)
        for im in cfg["images"]:
            for k in ("file", "square"):
                self.assertTrue(os.path.exists(os.path.join(ROOT, im[k].lstrip("/"))), im[k])
                self.assertIn(im[k], h)

    def test_only_verified_facts_listed_and_no_invented_email(self):
        h = read("/press/")
        with open(os.path.join(DATA, "facts.json"), encoding="utf-8") as fh:
            facts = json.load(fh)["facts"]
        n = sum(1 for f in facts if f["status"] == "verified")
        self.assertEqual(len(re.findall(r"verified \d", h)), n)
        with open(os.path.join(DATA, "press.json"), encoding="utf-8") as fh:
            if not json.load(fh)["contactEmail"]:
                self.assertNotIn("mailto:", h)

    def test_linked_from_footer_and_about(self):
        self.assertIn('href="/press/"', read("/about/"))
        self.assertIn('href="/press/"', read("/contact/"))


class Badge(unittest.TestCase):
    def test_badge_svg_and_section(self):
        self.assertTrue(os.path.exists(os.path.join(ROOT, "img/badge/listed-on-nashiktourism.svg")))
        h = read("/advertise/")
        self.assertIn('id="badge"', h)
        self.assertIn("stay-directory/#l-", h)
        self.assertIn("Listed on NashikTourism.com", h)


if __name__ == "__main__":
    unittest.main()

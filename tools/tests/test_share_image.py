"""The site-wide link preview: one 1200x630 JPEG, small enough for chat apps, and never the picture structured data names."""
import glob
import json
import os
import re
import sys
import unittest

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))
from nt import pagekit  # noqa: E402
from nt.paths import ROOT, SITE  # noqa: E402

FILE = os.path.join(ROOT, pagekit.SHARE_IMAGE[len(SITE) + 1:])


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


class ShareImage(unittest.TestCase):
    def test_file(self):
        from PIL import Image
        with Image.open(FILE) as im:
            self.assertEqual((im.format, im.size), ("JPEG", (1200, 630)))
        self.assertLess(os.path.getsize(FILE), 300 * 1024)

    def test_home_page(self):
        h = read(os.path.join(ROOT, "index.html"))
        self.assertIn('<meta property="og:image" content="%s" />' % pagekit.SHARE_IMAGE, h)
        self.assertIn('<meta name="twitter:image" content="%s" />' % pagekit.SHARE_IMAGE, h)
        self.assertIn('<meta property="og:image:alt" content="%s" />' % pagekit.SHARE_ALT["en"], h)

    def test_alt_follows_the_page_language(self):
        for lang in ("hi", "mr"):
            pages = [h for h in map(read, glob.glob(os.path.join(ROOT, lang, "**", "index.html"), recursive=True))
                     if '<meta property="og:image" content="%s" />' % pagekit.SHARE_IMAGE in h]
            self.assertTrue(pages, "no /%s/ page uses the shared link preview" % lang)
            for h in pages:
                self.assertIn('<meta property="og:image:alt" content="%s" />' % pagekit.SHARE_ALT[lang], h)

    def test_never_in_structured_data(self):
        for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
            for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', read(f), re.S):
                self.assertNotIn(pagekit.SHARE_IMAGE, json.dumps(json.loads(block)), f)

    def test_register(self):
        self.assertIn(pagekit.SHARE_IMAGE[len(SITE):], read(os.path.join(REPO, "docs", "IMAGE-REGISTER.md")))


if __name__ == "__main__":
    unittest.main()

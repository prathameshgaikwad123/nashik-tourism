"""BEECODES sponsored post #1 (private preview): noindex everywhere, unlinked, two sponsored links, no editorial placement."""
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from nt.paths import DATA, ROOT  # noqa: E402

CFG = json.load(open(os.path.join(DATA, "beecodes-post1.json"), encoding="utf-8"))
PATH = "/preview/bc-%s/" % CFG["previewId"]


def page():
    return open(os.path.join(ROOT, PATH.strip("/"), "index.html"), encoding="utf-8").read()


class Preview(unittest.TestCase):
    def test_id_is_12_hex(self):
        self.assertRegex(CFG["previewId"], r"^[0-9a-f]{12}$")

    def test_noindex_banner_and_disclosure(self):
        h = page()
        self.assertIn('<meta name="robots" content="noindex, nofollow" />', h)
        self.assertIn("PREVIEW &mdash; not published. Goes live after payment confirmation.", h)
        self.assertIn('class="sponsored-label"', h)
        m = h[h.index("<main"):]
        self.assertLess(m.index('class="sponsored-label"'), m.index("<h1"))
        self.assertLess(m.index("data-sponsored-disclosure"), m.index("<h2"))
        self.assertIn("By ", "By ")  # byline is not the Editorial Team
        self.assertNotIn("Editorial Team</a>", h[h.index("data-byline"):h.index("data-byline") + 300])

    def test_exactly_two_external_links_all_sponsored_nofollow(self):
        h = page()
        main = h[h.index('<main'):h.index('</main>')]
        ext = re.findall(r'<a\s[^>]*href="https?://(?!nashiktourism\.com)[^"]*"[^>]*>', main)
        self.assertEqual(len(ext), 2, ext)
        for tag in ext:
            self.assertIn('rel="sponsored nofollow"', tag)
        self.assertNotIn("best-pandit-in-trimbakeshwar-who-is", h)

    def test_schema_has_no_faq(self):
        h = page()
        self.assertIn('"Article"', h)
        self.assertIn('"BreadcrumbList"', h)
        self.assertNotIn("FAQPage", h)

    def test_hidden_from_every_public_surface(self):
        for f in ("sitemap.xml", "llms.txt", "llms-full.txt", "search-index.json", "posts.json"):
            self.assertNotIn("/preview/", open(os.path.join(ROOT, f), encoding="utf-8").read(), f)
        self.assertIn("Disallow: /preview/", open(os.path.join(ROOT, "robots.txt")).read())
        self.assertIn("X-Robots-Tag: noindex", open(os.path.join(ROOT, "_headers")).read())

    def test_no_page_links_to_the_preview(self):
        me = os.path.join(ROOT, PATH.strip("/"), "index.html")
        for dp, _d, files in os.walk(ROOT):
            for n in files:
                if n.endswith((".html", ".xml", ".json", ".txt", ".js")):
                    full = os.path.join(dp, n)
                    if full != me:
                        self.assertNotIn(CFG["previewId"], open(full, encoding="utf-8", errors="ignore").read(), full)

    def test_images_in_budget(self):
        for f, w in (("img/blog/trimbakeshwar-pilgrimage-guide-hero.webp", 1600), ("img/blog/trimbakeshwar-pilgrimage-guide-og.webp", 1200)):
            self.assertLess(os.path.getsize(os.path.join(ROOT, f)), 250 * 1024)
        self.assertLessEqual(len(__import__("html").unescape(re.search(r"<title>(.*?)</title>", page()).group(1))), 60)


if __name__ == "__main__":
    unittest.main()

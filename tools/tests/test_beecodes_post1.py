"""BEECODES sponsored post #1 (live after payment): Sponsored badge and disclosure, two sponsored links, indexable, in the sitemap and blog
index only, and the old preview URL is gone."""
import html as htmllib
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from nt.paths import DATA, ROOT  # noqa: E402

CFG = json.load(open(os.path.join(DATA, "beecodes-post1.json"), encoding="utf-8"))
PATH = CFG["finalPath"]


ALERT_RE = re.compile(r"<!-- BEGIN:NT-SITE-ALERT(?:-CHIP)? -->.*?<!-- END:NT-SITE-ALERT(?:-CHIP)? -->", re.S)


def sponsor_content(html):
    """The page without the site's own closure notice (tools/apply-site-alert.py, added to this page by ENG-001). The notice is the
    site's editorial notice, not the sponsor's text: it has its own heading and its own official-source link, and is tested in
    test_site_alert.py. Every check below is about the sponsored content and is unchanged."""
    return ALERT_RE.sub("", html)


def page():
    return open(os.path.join(ROOT, PATH.strip("/"), "index.html"), encoding="utf-8").read()


def read(name):
    return open(os.path.join(ROOT, name), encoding="utf-8").read()


class LivePost(unittest.TestCase):
    def test_is_live_and_preview_id_is_12_hex(self):
        self.assertEqual(CFG["mode"], "live")
        self.assertRegex(CFG["previewId"], r"^[0-9a-f]{12}$")

    def test_indexable_without_banner(self):
        h = page()
        self.assertNotIn("noindex", h)
        self.assertNotIn("pv-banner", h)
        self.assertNotIn("PREVIEW", h)
        self.assertIn('<link rel="canonical" href="https://nashiktourism.com%s" />' % PATH, h)

    def test_badge_above_h1_and_disclosure_before_first_h2(self):
        m = sponsor_content(page())
        m = m[m.index("<main"):]
        self.assertLess(m.index('class="sponsored-label"'), m.index("<h1"))
        self.assertLess(m.index("data-sponsored-disclosure"), m.index("<h2"))
        self.assertIn("This is a sponsored post written by a partner.", m)
        self.assertIn("Sponsored post &middot; Published", m)
        self.assertNotIn("Editorial Team</a>", m[m.index("data-byline"):m.index("data-byline") + 300])

    def test_exactly_two_external_links_all_sponsored_nofollow_and_bold(self):
        h = sponsor_content(page())
        main = h[h.index("<main"):h.index("</main>")]
        ext = re.findall(r'<a\s[^>]*href="https?://(?!nashiktourism\.com)[^"]*"[^>]*>', main)
        self.assertEqual(len(ext), 2, ext)
        for tag in ext:
            self.assertIn('rel="sponsored nofollow"', tag)
        self.assertEqual(len(re.findall(r'<strong><a href="https://trimbakeshwarpandit\.org/[^"]*" rel="sponsored nofollow">', main)), 2)
        self.assertNotIn("best-pandit-in-trimbakeshwar-who-is", h)

    def test_schema_article_and_breadcrumbs_no_faq(self):
        h = page()
        self.assertIn('"Article"', h)
        self.assertIn('"BreadcrumbList"', h)
        self.assertNotIn("FAQPage", h)

    def test_in_sitemap_and_blog_index_marked_sponsored_nowhere_else(self):
        url = "https://nashiktourism.com" + PATH
        self.assertIn("<loc>%s</loc>" % url, read("sitemap.xml"))
        idx = read("blog/index.html")
        self.assertIn('href="%s"' % PATH, idx)
        self.assertIn("data-sponsored>Sponsored</span>", idx)
        for f in ("llms.txt", "llms-full.txt", "search-index.json", "posts.json", "index.html"):
            self.assertNotIn(PATH, read(f), f)
        for f in ("facts.json",):
            self.assertNotIn("pilgrimage-guide-kaal", open(os.path.join(DATA, f), encoding="utf-8").read())

    def test_blog_index_card_is_one_labelled_card_in_the_kumbh_group(self):
        idx = read("blog/index.html")
        self.assertEqual(idx.count('href="%s"' % PATH), 1)
        group = idx[idx.index('id="kumbh-mela" aria-labelledby'):idx.index('id="nashik-guides" aria-labelledby')]
        card = group[group.index('class="gcard gcard-spons"'):]
        card = card[:card.index("</a>")]
        self.assertIn('data-tags="kumbh-mela sponsored"', card)
        self.assertIn('data-sponsored>Sponsored</span>', card)
        order = [m.start() for m in re.finditer(r'<a class="gcard', group)]
        self.assertEqual(group.index('class="gcard gcard-spons"'), order[4] + len('<a '), "sponsored card is the 5th card")

    def test_no_editorial_page_links_to_it(self):
        me = os.path.join(ROOT, PATH.strip("/"), "index.html")
        allowed = os.path.join(ROOT, "blog", "index.html")
        for dp, _d, files in os.walk(ROOT):
            for n in files:
                if n.endswith(".html"):
                    full = os.path.join(dp, n)
                    if full not in (me, allowed):
                        self.assertNotIn(PATH, open(full, encoding="utf-8").read(), full)

    def test_preview_url_is_gone(self):
        self.assertFalse(os.path.exists(os.path.join(ROOT, "preview", "bc-" + CFG["previewId"])))
        for dp, _d, files in os.walk(ROOT):
            for n in files:
                if n.endswith((".html", ".xml", ".txt")):
                    self.assertNotIn(CFG["previewId"], open(os.path.join(dp, n), encoding="utf-8", errors="ignore").read(), n)

    def test_images_and_title(self):
        for f in ("img/blog/trimbakeshwar-pilgrimage-guide-hero.webp", "img/blog/trimbakeshwar-pilgrimage-guide-og.webp"):
            self.assertLess(os.path.getsize(os.path.join(ROOT, f)), 250 * 1024)
        self.assertLessEqual(len(htmllib.unescape(re.search(r"<title>(.*?)</title>", page()).group(1))), 60)


if __name__ == "__main__":
    unittest.main()

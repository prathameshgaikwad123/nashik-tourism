"""BEECODES sponsored post #3 (A Pilgrim's Guide to Kaal Sarp Dosh Puja). In preview mode: private, noindex, banner, two sponsored links, kept out of the sitemap, indexes and
feeds. In live mode (after the editor confirms payment): badge and disclosure, exactly two outbound links both rel="sponsored nofollow", indexable, in the
sitemap and the blog index only, and the preview URL is gone."""
import html as htmllib
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from nt.paths import DATA, ROOT  # noqa: E402

CFG = json.load(open(os.path.join(DATA, "beecodes-post3.json"), encoding="utf-8"))
LIVE = CFG["mode"] == "live"
PREVIEW = "/preview/bc-%s/" % CFG["previewId"]
FINAL = CFG["finalPath"]
SLUG = FINAL.strip("/").split("/")[-1]


def read(name):
    return open(os.path.join(ROOT, name), encoding="utf-8").read()


ALERT_RE = re.compile(r"<!-- BEGIN:NT-SITE-ALERT(?:-CHIP)? -->.*?<!-- END:NT-SITE-ALERT(?:-CHIP)? -->", re.S)


def sponsor_content(html):
    """The page without the site's own closure notice (tools/apply-site-alert.py, added to this page by ENG-001). The notice is the
    site's editorial notice, not the sponsor's text: it has its own heading and its own official-source link, and is tested in
    test_site_alert.py. Every check below is about the sponsored content and is unchanged."""
    return ALERT_RE.sub("", html)


def page():
    return read(((FINAL if LIVE else PREVIEW).strip("/")) + "/index.html")


class Post3(unittest.TestCase):
    def test_config(self):
        self.assertIn(CFG["mode"], ("preview", "live"))
        self.assertRegex(CFG["previewId"], r"^[0-9a-f]{12}$")

    def test_robots_and_banner_match_mode(self):
        h = page()
        if LIVE:
            self.assertNotIn("noindex", h)
            self.assertNotIn("pv-banner", h)
            self.assertIn('<link rel="canonical" href="https://nashiktourism.com%s" />' % FINAL, h)
        else:
            self.assertIn('content="noindex, nofollow"', h)
            self.assertIn("PREVIEW", h)

    def test_badge_above_h1_and_disclosure_before_first_h2(self):
        m = sponsor_content(page())
        m = m[m.index("<main"):]
        self.assertLess(m.index('class="sponsored-label"'), m.index("<h1"))
        self.assertLess(m.index("data-sponsored-disclosure"), m.index("<h2"))
        self.assertIn("This is a sponsored post written by a partner.", m)
        self.assertIn('<a href="/discover-nashik/trimbakeshwar/">', m)
        self.assertIn("Sponsored post &middot; Published", m)
        self.assertIn("Illustration supplied by the sponsor.", m)

    def test_hero_image_is_the_page_head_backdrop_and_in_body_with_caption(self):
        h = page()
        head = h[h.index('<section class="page-head">'):h.index("</section>")]
        self.assertIn('class="ph-bg" src="/img/blog/kaal-sarp-dosh-puja-trimbakeshwar-pilgrim-guide-hero.webp"', head)
        self.assertIn('<figcaption>Illustration supplied by the sponsor.</figcaption>', h)

    def test_exactly_two_external_links_all_sponsored_nofollow(self):
        h = sponsor_content(page())
        main = h[h.index("<main"):h.index("</main>")]
        ext = re.findall(r'<a\s[^>]*href="https?://(?!nashiktourism\.com)[^"]*"[^>]*>', main)
        self.assertEqual(len(ext), 2, ext)
        for tag in ext:
            self.assertIn('rel="sponsored nofollow"', tag)
        self.assertEqual(re.findall(r'<strong><a href="(https://[^"]*)" rel="sponsored nofollow">([^<]*)</a></strong>', main), [
            ("https://trimbakeshwarpujapandit.com/kalsarpa-shanti-pooja-at-trimbakeshwar-with-cost/", "Kaal Sarp Dosh Puja Trimbakeshwar"),
            ("https://trimbakeshwarpujapandit.com/kaal-sarp-puja-in-trimbakeshwar-mandir/", "Kaal Sarp Puja Trimbakeshwar")])
        self.assertNotIn("trimbakpurohit.com", h)                       # post #2's sponsor domain
        self.assertNotIn("kaal-sarp-dosh-types-remedies-puja-trimbakeshwar", h)   # not cross-linked with post #2

    def test_structure_and_copy_edits(self):
        h = page()
        art = h[h.index('<article class="article-body"'):h.index("</article>")]
        ul = re.findall(r"<ul>(.*?)</ul>", art, re.S)
        self.assertEqual([len(re.findall("<li>", u)) for u in ul], [4, 5, 5])
        for lead in ("Date and Muhurat", "Puja Samagri", "Duration", "Charges", "Book Transport Early", "Arrange Accommodation", "Carry Essentials",
                     "Wear Comfortable Clothing", "Check Seasons and Festivals"):
            self.assertIn("<li><strong>%s:</strong>" % lead, h)
        for gone in ("ceremony/ritual", "train/ bus", "Trimbakeswar ", "  it is important", "best Pandit", "best pandit", "above-mentioned", "below-mentioned",
                     "take into account the following travel guidelines", "<p></p>", "other parts of the globe", "day-to-day notifications", "trust/administration"):
            self.assertNotIn(gone, h, gone)
        for kept in ("An astrologer studies the positions of Rahu and Ketu to interpret the kundli (horoscope).",
                     "Astrologers also consider the positions of the other planets across the houses of the kundli.",
                     "Before booking, devotees should confirm:", "should settle these details before travelling to Trimbakeshwar.",
                     "Devotees should check that the pandit knows the appropriate Vedic mantras",
                     "When choosing a pandit in Trimbakeshwar, devotees should consider", "A few practical points:",
                     "Visitors from further away can combine air, rail and road connections.", "Book train or bus tickets after fixing the puja date.",
                     "by consulting an experienced pandit so the ritual follows Vedic tradition.",
                     "check the latest notices from Shri Trimbakeshwar Devasthan Trust",
                     "It does not guarantee solving financial, health, career or relationship challenges or issues."):
            self.assertIn(kept, h, kept)
        self.assertIn('<a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar guide</a>', h)
        self.assertNotIn("FAQPage", h)

    def test_distances_are_the_sites_own_figures(self):
        """The docx said about 28 km (Nashik city) and about 39 km (Nashik Road); the site's measured figures are 29-30 km and 37-39 km."""
        h = page()
        self.assertIn("about 29\u201330 km from Nashik city", h)
        self.assertIn("about 37\u201339 km", h)
        self.assertNotIn("28 km", h)
        self.assertNotIn("39 kilometers", h)
        self.assertIn("Nashik (Ozar) Airport", h)

    def test_schema_article_and_breadcrumbs_no_faq(self):
        h = page()
        self.assertIn('"Article"', h)
        self.assertIn('"BreadcrumbList"', h)
        self.assertNotIn("FAQPage", h)

    def test_sitemap_and_indexes_match_mode(self):
        sm = read("sitemap.xml")
        if LIVE:
            self.assertIn("<loc>https://nashiktourism.com%s</loc>" % FINAL, sm)
            idx = read("blog/index.html")
            self.assertEqual(idx.count('href="%s"' % FINAL), 1)
            self.assertIn("data-sponsored>Sponsored</span>", idx)
        else:
            self.assertNotIn(CFG["previewId"], sm)
            self.assertNotIn(SLUG, sm)
            self.assertNotIn(SLUG, read("blog/index.html"))
        for f in ("llms.txt", "llms-full.txt", "search-index.json", "posts.json", "index.html"):
            self.assertNotIn(SLUG, read(f), f)
            self.assertNotIn(CFG["previewId"], read(f), f)
        self.assertNotIn(SLUG, open(os.path.join(DATA, "facts.json"), encoding="utf-8").read())

    def test_no_editorial_page_links_to_it(self):
        target = FINAL if LIVE else PREVIEW
        me = os.path.join(ROOT, target.strip("/"), "index.html")
        allowed = os.path.join(ROOT, "blog", "index.html") if LIVE else None
        for dp, _d, files in os.walk(ROOT):
            for n in files:
                if n.endswith(".html"):
                    full = os.path.join(dp, n)
                    if full not in (me, allowed):
                        self.assertNotIn(target, open(full, encoding="utf-8").read(), full)

    def test_preview_url_exists_only_in_preview_mode(self):
        self.assertEqual(os.path.exists(os.path.join(ROOT, PREVIEW.strip("/"))), not LIVE)
        self.assertEqual(os.path.exists(os.path.join(ROOT, FINAL.strip("/"))), LIVE)

    def test_robots_txt_and_headers_cover_previews(self):
        self.assertIn("Disallow: /preview/", read("robots.txt"))
        self.assertIn("X-Robots-Tag: noindex, nofollow", read("_headers"))

    def test_images_and_title(self):
        for f in ("img/blog/kaal-sarp-dosh-puja-trimbakeshwar-pilgrim-guide-hero.webp", "img/blog/kaal-sarp-dosh-puja-trimbakeshwar-pilgrim-guide-og.webp"):
            self.assertLess(os.path.getsize(os.path.join(ROOT, f)), 250 * 1024)
        from PIL import Image
        self.assertEqual(Image.open(os.path.join(ROOT, "img/blog/kaal-sarp-dosh-puja-trimbakeshwar-pilgrim-guide-hero.webp")).width, 1600)
        self.assertGreaterEqual(Image.open(os.path.join(ROOT, "img/blog/kaal-sarp-dosh-puja-trimbakeshwar-pilgrim-guide-og.webp")).width, 1200)
        self.assertLessEqual(len(htmllib.unescape(re.search(r"<title>(.*?)</title>", page()).group(1))), 60)
        self.assertLessEqual(len(htmllib.unescape(re.search(r'<meta name="description" content="(.*?)"', page()).group(1))), 155)


if __name__ == "__main__":
    unittest.main()

"""The prominent page notice (data/site-alerts.json, tools/nt/sitealert.py, tools/apply-site-alert.py).

It must say exactly what the approved update record says, link the source, carry the expiry, appear once per named page (a chip under
the title and the full notice at the top of the article body), never imply a reopening, disappear when the update is no longer live,
and stay off pages it was not asked for.
"""
import html as htmllib
import importlib.util
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
ROOT = os.path.join(REPO, "nashiktourism")
sys.path.insert(0, os.path.join(REPO, "tools"))

from nt import render, sitealert, store  # noqa: E402


def load_apply():
    spec = importlib.util.spec_from_file_location("apply_site_alert", os.path.join(REPO, "tools", "apply-site-alert.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def page(path):
    with open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8") as fh:
        return fh.read()


def updates():
    with open(os.path.join(REPO, "data", "updates.json"), encoding="utf-8") as fh:
        return {u["id"]: u for u in json.load(fh)["updates"]}


def text(fragment):
    return htmllib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", fragment))).strip()


class Config(unittest.TestCase):
    def test_every_alert_names_a_real_approved_update_and_real_pages(self):
        ups = updates()
        self.assertTrue(sitealert.config())
        for a in sitealert.config():
            with self.subTest(update=a["updateId"]):
                self.assertIn(a["updateId"], ups)
                u = ups[a["updateId"]]
                self.assertTrue(u.get("sourceUrl", "").startswith("https://"), "an alert needs a linked source")
                self.assertTrue(u.get("approvedBy") and u.get("approvedAt"), "a notice that restricts entry needs a recorded approver")
                self.assertEqual(len(a["pages"]), len(set(a["pages"])), "duplicate page")
                for p in a["pages"]:
                    self.assertTrue(os.path.isfile(os.path.join(ROOT, p.strip("/"), "index.html")), p)


class BuiltPages(unittest.TestCase):
    def live_pairs(self):
        for a in sitealert.config():
            for p in a["pages"]:
                for u in sitealert.live_for(p):
                    yield p, u

    def test_each_named_page_has_one_chip_under_the_title_and_one_full_notice_first_in_the_article(self):
        n = 0
        for p, u in self.live_pairs():
            n += 1
            with self.subTest(page=p):
                h = page(p)
                self.assertEqual(h.count("<!-- BEGIN:NT-SITE-ALERT -->"), 1)
                self.assertEqual(h.count("<!-- BEGIN:NT-SITE-ALERT-CHIP -->"), 1)
                body = re.search(r'<(?:article class="(?:article-body|dest-body)"|div class="places-wrap")[^>]*>\n?(.*)', h, re.S).group(1)   # the places hub has places-wrap, not an article
                self.assertTrue(body.lstrip().startswith("<!-- BEGIN:NT-SITE-ALERT -->"), "the full notice is the first element of the article body")
                # the chip is directly under the page title, and links to this page's full notice
                after_title = h[h.index("</h1>") + len("</h1>"):].lstrip()
                self.assertTrue(after_title.startswith("<!-- BEGIN:NT-SITE-ALERT-CHIP -->"), "chip sits directly under the <h1>")
                self.assertIn('href="#site-alert-%s"' % u["id"], h)
                self.assertEqual(h.count('id="site-alert-%s"' % u["id"]), 1)
        self.assertGreater(n, 0)

    def test_the_notice_repeats_the_record_and_links_its_source(self):
        for p, u in self.live_pairs():
            with self.subTest(page=p):
                h = page(p)
                block = re.search(r'<section class="site-alert".*?</section>', h, re.S).group(0)
                t = text(block)
                self.assertIn(text(u["title"]), t)
                self.assertIn(text(u["summary"]), t)
                self.assertIn('href="%s"' % u["sourceUrl"], block)
                self.assertIn(text(render.fmt_date(u["lastCheckedAt"], short=True)), t)
                want = store.parse_dt(u["expiresAt"], end_of_day=True).isoformat()
                self.assertIn('data-expires="%s"' % want, block)
                self.assertIn('role="region"', block)
                self.assertRegex(block, r'(?s)aria-labelledby="(sa-h-[^"]+)".*?<h2 class="sa-title" id="\1"')

    def test_the_notice_never_implies_a_reopening(self):
        for p, u in self.live_pairs():
            with self.subTest(page=p):
                h = page(p)
                shown = text(re.search(r'<section class="site-alert".*?</section>', h, re.S).group(0)) + " " + text(re.search(r'<p class="sa-chip".*?</p>', h, re.S).group(0))
                self.assertNotRegex(shown, r"(?i)\b(re-?open(s|ed|ing)?|will open|resum(e|es|ed)|back to normal|reopening)\b")
                self.assertIn("no information about what happens after", shown)

    def test_pages_it_was_not_asked_for_do_not_carry_it(self):
        named = set(sitealert.pages())
        for p in ("/discover-nashik/kushavarta-kund/", "/mr/trimbakeshwar-te-nashik-antar/", "/hi/trimbakeshwar-se-nashik-doori/",
                  "/", "/transport/trimbakeshwar-to-sula-vineyards/"):
            with self.subTest(page=p):
                self.assertNotIn(p, named)
                self.assertNotIn("NT-SITE-ALERT", page(p))


SPONSORED = ("/blog/trimbakeshwar-pilgrimage-guide-kaal-sarp-pitra-dosh-puja/", "/blog/kaal-sarp-dosh-types-remedies-puja-trimbakeshwar/")


class SponsoredPosts(unittest.TestCase):
    """The notice is added to the sponsored guides deliberately (ENG-001): it is the site's own notice, above the sponsor's text, and
    the sponsored content itself must not change."""

    def test_both_sponsored_guides_carry_the_notice_once(self):
        for p in SPONSORED:
            with self.subTest(page=p):
                self.assertIn(p, sitealert.pages())
                h = page(p)
                self.assertEqual(h.count("<!-- BEGIN:NT-SITE-ALERT -->"), 1)
                self.assertEqual(h.count("<!-- BEGIN:NT-SITE-ALERT-CHIP -->"), 1)

    def test_the_notice_sits_outside_the_sponsored_disclosure_and_is_not_sponsored_or_verified_content(self):
        for p in SPONSORED:
            with self.subTest(page=p):
                h = page(p)
                notice = re.search(r"<!-- BEGIN:NT-SITE-ALERT -->.*?<!-- END:NT-SITE-ALERT -->", h, re.S).group(0)
                self.assertNotIn("data-sponsored", notice)
                self.assertNotIn("sponsored", re.sub(r"\s+", " ", " ".join(re.findall(r'rel="([^"]*)"', notice))))
                # the page still opens with its Sponsored badge above the title and its "Sponsored post" byline;
                # the notice comes after them and before the sponsor's own text
                body = h[h.index("<main"):]
                self.assertLess(body.index('class="sponsored-label"'), body.index("<h1"))
                self.assertLess(body.index("<h1"), body.index("<!-- BEGIN:NT-SITE-ALERT-CHIP -->"))
                self.assertLess(body.index("<!-- BEGIN:NT-SITE-ALERT -->"), body.index("data-sponsored-disclosure"))
                self.assertIn("Sponsored post &middot; Published", body[:body.index("<!-- BEGIN:NT-SITE-ALERT -->")])

    def test_sponsored_content_is_unchanged_by_the_notice(self):
        """Take the notice out and what is left is exactly what the sponsored builders wrote: still two sponsored/nofollow links."""
        for p in SPONSORED:
            with self.subTest(page=p):
                h = page(p)
                bare = re.sub(r"<!-- BEGIN:NT-SITE-ALERT(?:-CHIP)? -->.*?<!-- END:NT-SITE-ALERT(?:-CHIP)? -->\n?", "", h, flags=re.S)
                self.assertNotIn("NT-SITE-ALERT", bare)
                self.assertEqual(len(re.findall(r'<a [^>]*rel="sponsored nofollow"', bare)), 2)
                self.assertEqual(len(re.findall(r"data-sponsored-disclosure", bare)), 1)


class Lifecycle(unittest.TestCase):
    def setUp(self):
        self.apply = load_apply()
        self.path = sitealert.pages()[0]
        self.u = sitealert.live_for(self.path)[0]

    def test_not_live_after_the_expiry_or_when_unpublished(self):
        after = store.parse_dt("2027-02-02")
        self.assertEqual(sitealert.live_for(self.path, when=after), [], "an expired update must not produce a notice")

    def test_apply_is_idempotent_and_removes_both_parts_when_nothing_is_live(self):
        base = ('<html><main id="main"><section class="page-head"><h1>Title</h1></section>\n'
                '<article class="article-body" data-reading-body>\n<p>Body</p></article></main></html>')
        once = self.apply.apply(base, self.path, [self.u])
        twice = self.apply.apply(once, self.path, [self.u])
        self.assertEqual(once, twice)
        self.assertEqual(once.count("NT-SITE-ALERT -->"), 2)            # one BEGIN and one END of the full notice
        self.assertEqual(once.count("NT-SITE-ALERT-CHIP -->"), 2)
        cleared = self.apply.apply(once, self.path, [])
        self.assertEqual(cleared, base)                                   # byte-identical to the page without a notice

    def test_a_page_with_no_place_for_it_fails_loudly(self):
        with self.assertRaises(SystemExit):
            self.apply.apply("<html><main><p>no title, no article</p></main></html>", self.path, [self.u])

    def test_the_browser_hides_the_notice_at_its_expiry(self):
        with open(os.path.join(ROOT, "site.js"), encoding="utf-8") as fh:
            js = fh.read()
        self.assertIn("hasAttribute('data-site-alert')", js)
        self.assertIn("card.hidden = true", js)


if __name__ == "__main__":
    unittest.main()

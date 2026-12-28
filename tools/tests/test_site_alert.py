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


IN_WINDOW = "2026-12-20"     # a day inside the closure notice's live window, for tests of the notice's own logic (never the real clock)


def require_live_or_skip(case):
    """The built-page tests below describe a notice that exists only while its update is live (the closure update expires on 1 Feb 2027).
    Once it has expired they cannot, and must not, demand it: check the one thing that still holds (a notice a stale build still carries
    hides itself in the browser at its expiry) and skip loudly. Without this, CI turns red for everyone on the first day after expiry."""
    if sitealert.live_for(sitealert.pages()[0]):
        return
    for p in sitealert.pages():
        h = page(p)
        if "NT-SITE-ALERT -->" in h:
            case.assertIn("data-expires=", h, "a notice left in a not-yet-rebuilt page must carry its expiry: " + p)
    case.skipTest("the notice's update is no longer live; it is absent or self-expiring on every named page")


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
    def setUp(self):
        require_live_or_skip(self)

    def test_temple_plans_offer_a_fallback_during_closure(self):
        for path in ("/plan-your-trip/", "/blog/nashik-2-day-itinerary/"):
            with self.subTest(path=path):
                html = page(path)
                self.assertIn("While the temple is closed", html)
                self.assertIn("Godavari", html)
                self.assertNotIn("shortest queues", html)
                self.assertNotIn("6:00 AM — Trimbakeshwar Temple", html)
                self.assertTrue(any("trimbakeshwar-temple-closed" in u["id"]
                                    for u in sitealert.live_for(path)))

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
                due = len(sitealert.live_for(p))                          # a page can carry one notice per live update that names it
                self.assertEqual(h.count("<!-- BEGIN:NT-SITE-ALERT -->"), due)
                self.assertEqual(h.count("<!-- BEGIN:NT-SITE-ALERT-CHIP -->"), due)
                body = re.search(r'<(?:article class="(?:article-body|dest-body)"|section aria-labelledby="q-h"|div class="places-wrap")[^>]*>\n?(.*)', h, re.S).group(1)   # the places hub has places-wrap, not an article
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
                block = re.search(r'<section class="site-alert" id="site-alert-%s".*?</section>' % re.escape(u["id"]), h, re.S).group(0)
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
                shown = (text(re.search(r'<section class="site-alert" id="site-alert-%s".*?</section>' % re.escape(u["id"]), h, re.S).group(0)) + " "
                         + text(re.search(r'<p class="sa-chip" data-site-alert="%s".*?</p>' % re.escape(u["id"]), h, re.S).group(0)))
                self.assertNotRegex(shown, r"(?i)\b(re-?open(s|ed|ing)?|will open|resum(e|es|ed)|back to normal|reopening)\b")
                self.assertIn("no information about what happens after", shown)

    def test_pages_it_was_not_asked_for_do_not_carry_it(self):
        named = set(sitealert.pages())
        for p in ("/discover-nashik/panchavati/", "/mr/trimbakeshwar-te-nashik-antar/", "/hi/trimbakeshwar-se-nashik-doori/",
                  "/"):
            with self.subTest(page=p):
                self.assertNotIn(p, named)
                self.assertNotIn("NT-SITE-ALERT", page(p))

    def test_kushavarta_notice_is_attributed_and_only_where_asked(self):
        """The Trust's notice names only the temple, so the Kushavarta closure must stay a report with its source and its limits."""
        uid = "2026-12-28-kushavarta-kund-reported-closed-until-31-january"
        where = ("/discover-nashik/kushavarta-kund/", "/discover-nashik/trimbakeshwar/", "/discover-nashik/things-to-do-in-trimbakeshwar/")
        for p in sitealert.pages():
            with self.subTest(page=p):
                h = page(p)
                self.assertEqual('id="site-alert-%s"' % uid in h, p in where)
        t = text(page(where[0]))
        self.assertIn("Kushavarta Kund reported closed until 31 January 2027", t)
        self.assertIn("We have not read the order itself", t)


class AccessTable(unittest.TestCase):
    """The open-or-closed table (tools/articles/access.py) is written once and must read the same on every guide it names."""

    def test_every_guide_in_the_table_shows_the_same_dated_statuses(self):
        from articles import access
        for _key, path, _name, _status, _todo in access.ROWS:
            with self.subTest(page=path):
                t = text(page(path))
                self.assertIn("checked " + access.CHECKED_TEXT, t)
                for _k, _p, name, status, todo in access.ROWS:
                    self.assertIn(text("%s %s %s" % (name, status, todo)), t)


SPONSORED = ("/blog/trimbakeshwar-pilgrimage-guide-kaal-sarp-pitra-dosh-puja/", "/blog/kaal-sarp-dosh-types-remedies-puja-trimbakeshwar/")


class SponsoredPosts(unittest.TestCase):
    """The notice is added to the sponsored guides deliberately (ENG-001): it is the site's own notice, above the sponsor's text, and
    the sponsored content itself must not change."""

    def test_both_sponsored_guides_carry_the_notice_once(self):
        require_live_or_skip(self)
        for p in SPONSORED:
            with self.subTest(page=p):
                self.assertIn(p, sitealert.pages())
                h = page(p)
                self.assertEqual(h.count("<!-- BEGIN:NT-SITE-ALERT -->"), 1)
                self.assertEqual(h.count("<!-- BEGIN:NT-SITE-ALERT-CHIP -->"), 1)

    def test_the_notice_sits_outside_the_sponsored_disclosure_and_is_not_sponsored_or_verified_content(self):
        require_live_or_skip(self)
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
        self.u = sitealert.live_for(self.path, when=store.parse_dt(IN_WINDOW))[0]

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

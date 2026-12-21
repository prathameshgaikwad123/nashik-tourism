"""Event tracking (ENG-001): the dictionary matches the code, sponsored placements are marked without touching sponsored content,
one click is one event, nothing dead is declared."""
import glob
import importlib.util
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
ROOT = os.path.join(REPO, "nashiktourism")
sys.path.insert(0, os.path.join(REPO, "tools"))

from nt import sponsors  # noqa: E402


def read(*parts):
    with open(os.path.join(*parts), encoding="utf-8") as fh:
        return fh.read()


def page(path):
    return read(ROOT, path.strip("/"), "index.html")


def dictionary():
    text = read(REPO, "docs", "analytics", "EVENT-DICTIONARY.md")
    live, retired = text.split("## Retired or never sent")
    names = set(re.findall(r"^\| `([a-z_0-9]+)` \|", live, re.M))
    return names, set(re.findall(r"^\| `([a-z_0-9]+)` \|", retired, re.M))


class Dictionary(unittest.TestCase):
    def code_events(self):
        names = set()
        for f in ("site.js", "search.js", "analytics.js", "trip-budget.js", "stay-finder.js"):
            src = read(ROOT, f)
            names |= set(re.findall(r"(?:send|track)\('([a-z_0-9]+)'", src))
            names |= set(re.findall(r"gtag\('event', '([a-z_0-9]+)'", src))
        for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
            for tag in re.findall(r"<a\b[^>]*\bdata-track=\"([a-z_0-9]+)\"", read(f)):
                names.add(tag)
        # The calendar link is generated only when at least one verified fact
        # exists. Count its explicit generator declaration; test_snan_download
        # independently checks the rendered link against the approved facts.
        names |= set(re.findall(r'data-track="([a-z_0-9]+)"', read(REPO, "tools", "apply-snan-download.py")))
        return names - {"x", "t1", "t2", "t3", "held_event"}

    def test_every_event_in_the_code_is_documented_and_every_documented_event_exists(self):
        live, retired = dictionary()
        code = self.code_events()
        self.assertEqual(sorted(code - live), [], "events sent by the site but missing from EVENT-DICTIONARY.md")
        self.assertEqual(sorted(live - code), [], "events documented but not sent by any code")
        self.assertFalse(live & retired)

    def test_retired_names_really_are_gone(self):
        _, retired = dictionary()
        code = self.code_events()
        for n in ("enquiry_submit", "signup_whatsapp", "listing_click"):
            self.assertIn(n, retired)
            self.assertNotIn(n, code)

    def test_no_form_declares_an_event_it_cannot_send(self):
        """The click listener only reads links; data-track on a <form> never fires (enquiry_submit was that bug)."""
        bad = []
        for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
            for m in re.finditer(r"<form\b[^>]*\bdata-track=\"([a-z_]+)\"", read(f)):
                bad.append((os.path.relpath(f, ROOT), m.group(1)))
        self.assertEqual({b[1] for b in bad} - {"signup_submit"}, set(), bad)   # signup_submit: dormant newsletter form, documented
        self.assertEqual(page("/kumbh-mela-2027/plan-my-trip/").count("enquiry_submit"), 0)


class SponsoredMarking(unittest.TestCase):
    def test_registry_is_valid(self):
        self.assertEqual(sponsors.problems(), [])

    def test_every_published_sponsored_blog_card_is_registered(self):
        cards = re.findall(r'<a class="gcard gcard-spons"[^>]*href="([^"]+)"', page("/blog/"))
        registered = {p["path"] for _, p in sponsors.placements() if p.get("blogCard")}
        self.assertCountEqual(cards, registered)

    def test_each_registered_article_and_card_is_marked_once_and_only_by_attribute(self):
        for s, p in sponsors.placements():
            with self.subTest(content=p["contentId"]):
                h = page(p["path"])
                tags = re.findall(r'<article class="article-body"[^>]*data-sponsor="%s"[^>]*>' % s["id"], h)
                self.assertEqual(len(tags), 1)
                self.assertIn('data-sponsor-content="%s"' % p["contentId"], tags[0])
                self.assertIn('data-sponsor-placement="article"', tags[0])
                self.assertEqual(h.count("data-sponsor="), 1)
                # the sponsored content is unchanged: still the disclosure and exactly two sponsored/nofollow links
                self.assertEqual(h.count("data-sponsored-disclosure"), 1)
                self.assertEqual(len(re.findall(r'<a [^>]*rel="sponsored nofollow"', h)), 2)
                for d in p["partnerDomains"]:
                    self.assertIn('href="https://%s/' % d, h)
                if p.get("blogCard"):
                    blog = page("/blog/")
                    card = re.findall(r'<a class="gcard gcard-spons"[^>]*href="%s"[^>]*>' % re.escape(p["path"]), blog)
                    self.assertEqual(len(card), 1)
                    self.assertIn('data-sponsor-placement="blog_card"', card[0])
                    self.assertIn('data-sponsor-content="%s"' % p["contentId"], card[0])

    def test_nothing_else_on_the_site_is_marked_sponsored_for_analytics(self):
        registered = {p["path"] for _, p in sponsors.placements()} | {"/blog/", "/kumbh-mela-2027/stay-directory/"}
        for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True):
            path = "/" + os.path.relpath(os.path.dirname(f), ROOT).replace(os.sep, "/") + "/"
            if "data-sponsor=" in read(f):
                self.assertIn(path, registered)

    def test_the_notice_links_on_a_sponsored_page_are_not_sponsored_links(self):
        h = page("/blog/kaal-sarp-dosh-types-remedies-puja-trimbakeshwar/")
        notice = re.search(r"<!-- BEGIN:NT-SITE-ALERT -->.*?<!-- END:NT-SITE-ALERT -->", h, re.S)
        if notice:   # present while the closure update is live
            self.assertNotIn("sponsored", notice.group(0))

    def test_stay_listing_markup_carries_the_attributes_and_no_listing_click(self):
        spec = importlib.util.spec_from_file_location("stay", os.path.join(REPO, "tools", "build-stay-directory.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        area, typ = next(iter(mod.AREAS)), next(iter(mod.TYPES))
        html = mod.card({"id": "demo-stay", "name": "Demo Stay", "area": area, "type": typ, "blurb": "A place.", "url": "https://example.com/", "sponsor": "Demo Sponsor Ltd"})
        self.assertIn('data-sponsor="demo-sponsor-ltd"', html)
        self.assertIn('data-sponsor-content="demo-stay"', html)
        self.assertIn('data-sponsor-placement="stay_listing"', html)
        self.assertIn('rel="sponsored nofollow noopener"', html)
        self.assertNotIn("listing_click", html)


class Handlers(unittest.TestCase):
    def test_leads_are_sent_only_after_the_server_accepts(self):
        js = read(ROOT, "site.js")
        for marker in ("leadEvent('contact'", "leadEvent('trip_enquiry'"):
            i = js.index(marker)
            self.assertIn("if (!res.ok)", js[i - 400:i], "a lead must follow the res.ok check")
        self.assertEqual(js.count("'generate_lead'"), 1)
        self.assertIn("_gotcha", js)
        self.assertIn("topic === 'privacy'", js)

    def test_a_lead_before_the_consent_answer_is_held_not_dropped(self):
        # A visitor who submits before answering the notice and then accepts must still count once (live test, 17 Dec 2026).
        js = read(ROOT, "site.js")
        call = re.search(r"NTA\.track\('generate_lead',[^;]*\);", js).group(0)
        self.assertIn("defer: true", call)
        self.assertIn("once: 'page'", call)

    def test_no_event_reads_a_form_field_other_than_the_fixed_topic(self):
        js = read(ROOT, "site.js")
        body = js[js.index("function leadEvent"):js.index("(function contactForm()")]
        self.assertNotRegex(body, r"FormData|\.value\b(?!.*topic)")


if __name__ == "__main__":
    unittest.main()

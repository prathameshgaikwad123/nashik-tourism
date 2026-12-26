"""Kumbh visual identity: the countdown reads its date from the fact file and never invents one, the sitewide strip is
on every page, the theme and imagery band are on the Kumbh pages only, and the homepage hero leads with the Simhastha."""
import copy
import datetime as dt
import json
import os
import re
import sys
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, ".."))
REPO = os.path.normpath(os.path.join(TOOLS, ".."))
ROOT = os.path.join(REPO, "nashiktourism")
sys.path.insert(0, TOOLS)

from nt import countdown, store  # noqa: E402
from nt.paths import STANDALONE  # noqa: E402


def facts_with(**overrides):
    """The real facts.json with some fact fields changed: {'kumbh.snan.1': {'status': 'reported'}}."""
    data = copy.deepcopy(json.load(open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8")))
    for f in data["facts"]:
        f.update(overrides.get(f["id"], {}))
    return data


def target_with(now="2026-11-30", **overrides):
    data = facts_with(**overrides)
    real = store.load
    with mock.patch.object(store, "load", lambda name: data if name == "facts" else real(name)):
        return countdown.target(store.parse_dt(now))


def real_fact(fid):
    return next(f for f in json.load(open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8"))["facts"] if f["id"] == fid)


def countdown_date():
    """The date the countdown shows as of the clock the suite runs on: the next Amrut Snan not yet past (tools/nt/countdown.py), or None
    once the last one has gone. Never a hard-coded snan, or every build after 2 Aug 2027 fails these tests."""
    from nt import countdown
    t = countdown.target()
    return t["date"].isoformat() if t else None


def read(path):
    return open(os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html"), encoding="utf-8").read()


def all_pages():
    out = []
    for dp, _d, files in os.walk(ROOT):
        if "index.html" in files:
            rel = os.path.relpath(os.path.join(dp, "index.html"), ROOT).replace(os.sep, "/")
            path = "/" if rel == "index.html" else "/" + rel[:-len("index.html")]
            if not path.startswith("/embed/") and path not in STANDALONE:     # iframe cards and whole-screen pages: no site chrome, theme or strip
                out.append(path)
    return sorted(out)


class CountdownTarget(unittest.TestCase):
    def test_counts_down_to_the_first_snan_fact(self):
        t = target_with()
        self.assertEqual(t["id"], "kumbh.snan.1")
        self.assertEqual(t["date"].isoformat(), real_fact("kumbh.snan.1")["value"])
        self.assertEqual(t["days"], (dt.date.fromisoformat(real_fact("kumbh.snan.1")["value"]) - dt.date(2026, 11, 30)).days)

    def test_reported_date_keeps_the_reported_label_and_a_source_link(self):
        t = target_with(**{"kumbh.snan.1": {"status": "reported"}})
        self.assertEqual(t["status"], "reported")
        chip = countdown.status_chip(t)
        self.assertIn("st-reported", chip)
        self.assertNotIn("Verified", chip)
        self.assertIn('href="%s"' % t["source"]["url"], chip)

    def test_unconfirmed_date_does_not_qualify_and_later_dates_are_not_substituted(self):
        for status in ("not_verified", "disputed"):
            self.assertIsNone(target_with(**{"kumbh.snan.1": {"status": status}}), status)

    def test_missing_or_unparseable_date_means_not_confirmed(self):
        self.assertIsNone(target_with(**{"kumbh.snan.1": {"value": None}}))
        self.assertIsNone(target_with(**{"kumbh.snan.1": {"value": "soon"}}))

    def test_after_the_first_snan_the_next_one_is_counted_and_labelled(self):
        t = target_with(now="2027-08-03")
        self.assertEqual((t["id"], t["label_en"]), ("kumbh.snan.2", "Second Amrut Snan"))

    def test_no_future_date_left_renders_none(self):
        self.assertIsNone(target_with(now="2027-12-01"))

    def test_not_yet_confirmed_state_renders_without_a_number(self):
        with mock.patch.object(countdown, "target", lambda now=None: None):
            self.assertIn("not yet confirmed", countdown.module_html("en"))
            self.assertIn("अद्याप निश्चित नाही", countdown.module_html("mr"))
            self.assertNotIn("data-countdown=", countdown.strip_html("en"))

    def test_no_date_is_hard_coded_in_the_countdown_or_homepage_code(self):
        for f in ("nt/countdown.py", "build-home.py", "apply-kumbh.py"):
            src = open(os.path.join(TOOLS, f), encoding="utf-8").read()
            self.assertEqual(re.findall(r"\b20[2-9]\d-\d\d-\d\d\b", src), [], f)


class StripOnEveryPage(unittest.TestCase):
    def test_every_page_has_exactly_one_strip_carrying_the_data_date(self):
        want = countdown_date()
        for path in all_pages():
            h = read(path)
            self.assertEqual(h.count('id="kumbhStrip"'), 1, path)
            if want:
                self.assertIn('data-countdown="%s"' % want, h, path)
            else:
                self.assertNotIn('data-countdown="', re.search(r'<div class="kumbh-strip".*?</button></div></div>', h, re.S).group(0), path)
            self.assertLess(h.index('id="kumbhStrip"'), h.index('id="mainNav"'), "strip must sit above the header nav: " + path)

    def test_dismissed_state_is_applied_before_the_strip_paints(self):
        h = read("/about/")
        self.assertLess(h.index("nt-strip-off"), h.index('id="kumbhStrip"'))

    def test_height_is_reserved_and_motion_respects_reduced_motion(self):
        css = open(os.path.join(ROOT, "style.css"), encoding="utf-8").read()
        self.assertIn("--strip-h:", css)
        self.assertIn("body { padding-top: var(--strip-h); }", css)
        self.assertRegex(css, r"@media \(prefers-reduced-motion: reduce\) \{ \.ks-dot \{ animation: none; \} \}")
        js = open(os.path.join(ROOT, "site.js"), encoding="utf-8").read()
        self.assertIn("sessionStorage.setItem('nt-strip-off'", js)

    def test_marathi_strip_has_no_english(self):
        h = read("/mr/kumbhmela-e-pass/")
        strip = re.search(r'<div class="kumbh-strip".*?</button></div></div>', h, re.S).group(0)
        import html as htmllib
        text = htmllib.unescape(re.sub(r"<[^>]+>", " ", strip))
        self.assertEqual(re.findall(r"[A-Za-z]{2,}", text), [], text)
        self.assertIn('href="/mr/kumbhmela-2027/"', strip)


class ThemeAndBand(unittest.TestCase):
    ALLOWED = ("v1775450543/rishu-bhosale-LO0KOsgTEA0-unsplash_hqa4n3.jpg",   # homepage hero (already live)
               "v1775367941/steptodown.com803697_wj0xe2.jpg",                 # Ramkund (data/destinations.json)
               "v1775379429/steptodown.com223977_zhfdrg.jpg")                 # Trimbakeshwar (data/destinations.json)

    def kumbh_paths(self):
        return [p for p in all_pages() if "kumbh" in p]

    def test_theme_class_only_on_kumbh_pages(self):
        for path in all_pages():
            has = 'class="kumbh-theme"' in read(path)
            self.assertEqual(has, "kumbh" in path, path)

    def test_band_on_hub_guides_and_marathi_pages_but_not_elsewhere(self):
        for path in all_pages():
            has = "NT-KUMBH-BAND" in read(path)
            want = "kumbh" in path and path not in ("/kumbh-mela-2027/live-updates/", "/kumbh-mela-2027/plan-my-trip/", "/kumbh-mela-2027/stay-directory/")
            self.assertEqual(has, want, path)

    def test_band_images_are_only_ones_the_repo_already_owns_and_all_have_alt(self):
        for path in self.kumbh_paths():
            h = read(path)
            m = re.search(r"<!-- BEGIN:NT-KUMBH-BAND -->(.*?)<!-- END:NT-KUMBH-BAND -->", h, re.S)
            if not m:
                continue
            imgs = re.findall(r"<img [^>]*>", m.group(1))
            self.assertEqual(len(imgs), 3, path)
            for tag in imgs:
                self.assertTrue(any(a in tag for a in self.ALLOWED), "%s uses an image the repo does not already own: %s" % (path, tag[:120]))
                self.assertRegex(tag, r'alt="[^"]{12,}"', path)
                self.assertRegex(tag, r'width="\d+" height="\d+"', "dimensions reserve space, no layout shift: " + path)

    def test_marathi_band_alt_and_captions_are_marathi(self):
        for path in ("/mr/kumbhmela-2027/", "/mr/kumbhmela-e-pass/", "/mr/kumbhmela-2027-snan-tarkha/", "/mr/kumbhmela-nivas-vyavastha/"):
            band = re.search(r"<!-- BEGIN:NT-KUMBH-BAND -->(.*?)<!-- END:NT-KUMBH-BAND -->", read(path), re.S).group(1)
            visible = re.findall(r'alt="([^"]*)"', band) + re.findall(r"<figcaption>(.*?)</figcaption>", band, re.S) + re.findall(r'aria-label="([^"]*)"', band)
            text = re.sub(r"<[^>]+>", " ", " ".join(visible))
            self.assertEqual(re.findall(r"[A-Za-z]{2,}", text), [], path)

    def test_countdown_module_only_on_the_two_hubs(self):
        for path in all_pages():
            self.assertEqual("NT-KUMBH-COUNTDOWN" in read(path), path in ("/kumbh-mela-2027/", "/mr/kumbhmela-2027/", "/hi/kumbh-mela-2027/"), path)


class HomepageHero(unittest.TestCase):
    def setUp(self):
        self.h = read("/")
        self.hero = self.h[self.h.index('<section class="home-sec home-hero"'):self.h.index("</section>", self.h.index('<section class="home-sec home-hero"'))]

    def test_headline_names_the_simhastha(self):
        self.assertEqual(re.findall(r"<h1[^>]*>(.*?)</h1>", self.h, re.S), ["Nashik"])
        self.assertRegex(re.search(r"<h2[^>]*>(.*?)</h2>", self.hero, re.S).group(1), r"Nashik&ndash;Trimbakeshwar Simhastha Kumbh Mela")

    def test_subhead_keeps_the_source_and_date_promise(self):
        self.assertIn("Every fact with its source and the date we last checked it", self.hero)

    def test_ctas(self):
        self.assertRegex(self.hero, r'class="btn btn-primary" href="/kumbh-mela-2027/"')
        self.assertRegex(self.hero, r'class="btn btn-secondary" href="/blog/trimbakeshwar-to-nashik-distance-route/"')

    def test_search_box_and_chips(self):
        """The search box moved out of the Kumbh section into 'What are you looking for?', beside the questions it belongs with."""
        start = self.h.index('<section class="home-sec home-ask"')
        ask = self.h[start:self.h.index("</section>", start)]
        self.assertIn('role="search" action="/search/"', ask)
        self.assertIn('name="q"', ask)
        self.assertIn("/search/?q=Kumbh+accommodation", ask)
        self.assertNotIn("Nashik airport", ask)
        self.assertEqual(ask.count('<li><a href="/search/?q='), 4, "still four quick-chips")
        self.assertEqual(ask.count('class="intent-tile"'), 8)

    def test_hero_countdown_uses_the_data_date(self):
        want = countdown_date()
        if want:
            self.assertIn('data-countdown="%s"' % want, self.hero)
        else:
            self.assertNotIn('data-countdown="', self.hero)


if __name__ == "__main__":
    unittest.main()

"""Analytics foundation (ENG-001): one loader block, consent denied by default, no hard-coded GA anywhere, the right pages."""
import glob
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
ROOT = os.path.join(REPO, "nashiktourism")
sys.path.insert(0, os.path.join(REPO, "tools"))

from nt import analytics  # noqa: E402

BEGIN, END = analytics.BEGIN, analytics.END


def pages():
    for f in sorted(glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)):
        rel = os.path.relpath(f, ROOT).replace(os.sep, "/")
        if rel == "nav-template.html":
            continue
        with open(f, encoding="utf-8") as fh:
            yield "/" + rel, fh.read()


def js(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
        return fh.read()


class Config(unittest.TestCase):
    def test_one_property_production_hosts_only_and_a_known_mode(self):
        c = analytics.config()
        self.assertRegex(c["id"], r"^G-[A-Z0-9]+$")
        self.assertEqual(sorted(c["hosts"]), ["nashiktourism.com", "www.nashiktourism.com"])
        self.assertIn(c["mode"], ("basic", "advanced"))
        self.assertTrue(all("pages.dev" not in h and "localhost" not in h and "127." not in h for h in c["hosts"]))

    def test_ships_in_the_stricter_basic_mode(self):
        self.assertEqual(analytics.config()["mode"], "basic", "advanced mode is the owner's decision, not a default")

    def test_snippet_denies_every_storage_permission_before_anything_loads(self):
        s = analytics.snippet()
        self.assertIn("gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied'})", s)
        self.assertNotIn("granted", s)
        self.assertNotIn("googletagmanager.com", s, "Google's library is loaded by /analytics.js, after the consent decision")
        self.assertNotIn("gtag('config'", s)
        self.assertEqual(s.count('<script src="/analytics.js" defer></script>'), 1)

    def test_runtime_config_carries_nothing_but_what_the_browser_needs(self):
        self.assertEqual(sorted(analytics.runtime_config()), ["hosts", "id", "mode", "v"])

    def test_strip_removes_both_the_new_and_the_legacy_block(self):
        legacy = ('<!-- Deferred third-party: analytics loads last and never blocks rendering -->\n'
                  '<script async src="https://www.googletagmanager.com/gtag/js?id=G-X"></script>\n<script>\n gtag(\'config\', \'G-X\');\n</script>\n')
        self.assertEqual(analytics.strip("<body>" + legacy + "</body>"), "<body></body>")
        self.assertEqual(analytics.strip("<body>" + analytics.snippet() + "\n</body>"), "<body></body>")


class BuiltSite(unittest.TestCase):
    def test_every_normal_page_has_exactly_one_block_and_no_hard_coded_ga(self):
        n = 0
        for path, h in pages():
            with self.subTest(page=path):
                if analytics.excluded(path):
                    self.assertNotIn(BEGIN, h)
                    self.assertNotIn("G-H04PTE8QL1", h)
                    continue
                n += 1
                self.assertEqual(h.count(BEGIN), 1)
                self.assertEqual(h.count(END), 1)
                self.assertEqual(h.count("/analytics.js"), 1)
                self.assertNotIn("gtag/js", h, "Google's library must only be loaded by /analytics.js")
                self.assertNotIn("gtag('config'", h)
                self.assertEqual(h.count("G-H04PTE8QL1"), 1, "the property appears once per page, in the config")
                self.assertLess(h.index(BEGIN), h.rindex("</body>"))
        self.assertGreater(n, 140)

    def test_the_embed_widget_carries_no_analytics(self):
        h = dict(pages())["/embed/kumbh-2027-dates/index.html"]
        self.assertNotIn("analytics.js", h)
        self.assertNotIn("gtag", h)

    def test_the_block_runs_before_site_js_and_the_loader_is_deferred(self):
        for path, h in pages():
            if BEGIN not in h:
                continue
            with self.subTest(page=path):
                self.assertRegex(h, r'<script src="/site\.js" defer></script>')
                self.assertLess(h.index("window.NTA="), h.index("window.NT_ANALYTICS="))

    def test_english_footers_offer_privacy_choices_and_it_points_at_the_privacy_page_for_no_javascript(self):
        for path, h in pages():
            if path.startswith(("/mr/", "/hi/")) or "<footer>" not in h:
                continue
            with self.subTest(page=path):
                self.assertIn('<a href="/privacy/#analytics-choices" data-privacy-choices>Privacy choices</a>', h)

    def test_privacy_page_describes_the_choice_and_matches_the_mode(self):
        h = dict(pages())["/privacy/index.html"]
        self.assertIn('id="analytics-choices"', h)
        self.assertIn("data-privacy-choices", h)
        self.assertIn("Global Privacy Control", h)
        if analytics.config()["mode"] == "basic":
            self.assertIn("analytics stays off and no Google analytics script is loaded", h)
            self.assertNotIn("may still receive anonymous counts", h)


class Loader(unittest.TestCase):
    """Static checks on /analytics.js; its behaviour is exercised in a browser by tools/qa/analytics.js."""

    def test_guards_exist(self):
        s = js("analytics.js")
        for needle in ("C.hosts.indexOf(location.hostname)", "navigator.webdriver", "nt_internal", "globalPrivacyControl", "send_page_view: false",
                       "allow_google_signals: false", "allow_ad_personalization_signals: false", "page_location: loc"):
            self.assertIn(needle, s)

    def test_it_never_grants_advertising_storage(self):
        s = js("analytics.js")
        self.assertNotRegex(s, r"ad_(storage|user_data|personalization)\s*:\s*'granted'")
        self.assertEqual(len(re.findall(r"analytics_storage: 'granted'", s)), 1)

    def test_nothing_else_calls_gtag_directly(self):
        for name in ("site.js", "search.js"):
            self.assertNotIn("gtag(", js(name), "%s must send through NTA.track so events are scrubbed and consent-gated" % name)
        self.assertEqual(len(re.findall(r"window\.gtag\('event'", js("analytics.js"))), 2, "page_view and the one gate")

    def test_ai_referral_is_once_per_session_and_held_for_consent(self):
        s = js("site.js")
        self.assertIn("once: 'session'", s)
        self.assertIn("defer: true", s)

    def test_the_owner_can_rollback_without_code(self):
        with open(os.path.join(REPO, "data", "site-config.json"), encoding="utf-8") as fh:
            cfg = json.load(fh)["analytics"]
        self.assertIn("enabled", cfg)


if __name__ == "__main__":
    unittest.main()

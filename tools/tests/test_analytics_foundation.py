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
from nt.paths import STANDALONE  # noqa: E402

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
                if path not in [p + "index.html" for p in STANDALONE]:       # whole-screen pages have no site chrome to drive
                    self.assertRegex(h, r'<script src="/site\.js\?v=[0-9a-f]{10}" defer></script>')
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


class PrivatePaths(unittest.TestCase):
    """A private preview (/preview/bc-<id>/) is served from the production hostname, so a host allowlist alone would let it send to GA4
    (the GA4 report did show views on /preview/bc-8bfb0632bf72/). It is excluded at build time and again in the browser.
    This is an analytics exclusion, not access control."""

    def test_preview_and_embed_paths_are_excluded_in_the_config(self):
        self.assertEqual(sorted(analytics.config()["excludePaths"]), ["/embed/", "/preview/"])
        self.assertTrue(analytics.excluded("/preview/bc-0123456789ab/"))
        self.assertFalse(analytics.excluded("/blog/previews-of-nashik/"))

    def test_the_loader_refuses_the_same_paths_the_build_excludes(self):
        m = re.search(r"var NO_ANALYTICS_PATHS = \[([^\]]*)\];", js("analytics.js"))
        self.assertIsNotNone(m, "analytics.js lost its NO_ANALYTICS_PATHS list")
        self.assertEqual(sorted(re.findall(r"'([^']+)'", m.group(1))), sorted(analytics.config()["excludePaths"]))
        self.assertIn("state.blocked = 'path'", js("analytics.js"))
        self.assertLess(js("analytics.js").index("state.blocked = 'host'"), js("analytics.js").index("state.blocked = 'path'"))

    def test_the_page_renderer_adds_no_analytics_to_a_preview_path(self):
        from nt import pagekit
        preview = pagekit.render("/preview/bc-0123456789ab/", "Preview", "A private preview", "<p>x</p>", robots="noindex, nofollow")
        normal = pagekit.render("/blog/some-guide/", "Guide", "A guide", "<p>x</p>")
        self.assertNotIn(BEGIN, preview)
        self.assertNotIn("/analytics.js", preview)
        self.assertNotIn("G-H04PTE8QL1", preview)
        self.assertIn(BEGIN, normal, "the control: an ordinary path still gets the block")

    def test_apply_chrome_strips_analytics_from_a_preview_page(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("apply_chrome", os.path.join(REPO, "tools", "apply-chrome.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        from nt import pagekit
        html = pagekit.render("/blog/some-guide/", "Guide", "A guide", "<p>x</p>")
        self.assertIn(BEGIN, html)
        after, notes = mod.apply(html, "/preview/bc-0123456789ab/")
        self.assertNotIn(BEGIN, after)
        self.assertNotIn("G-H04PTE8QL1", after)
        self.assertIn("analytics excluded", notes)

    def test_no_built_preview_page_carries_analytics(self):
        for path, h in pages():
            if path.startswith("/preview/"):
                with self.subTest(page=path):
                    self.assertNotIn(BEGIN, h)
                    self.assertNotIn("analytics.js", h)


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

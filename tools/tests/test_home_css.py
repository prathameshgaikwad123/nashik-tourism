"""The homepage carries its own CSS, so nothing blocks its first paint, and leaving a rule out can never change how it looks."""
import importlib.util
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "nashiktourism"))
spec = importlib.util.spec_from_file_location("inline_home_css", os.path.join(HERE, "..", "inline-home-css.py"))
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


class HomePage(unittest.TestCase):
    def setUp(self):
        self.h = read("index.html")

    def test_no_stylesheet_or_script_blocks_the_first_paint(self):
        self.assertNotIn('rel="stylesheet"', self.h)
        for tag in re.findall(r"<script[^>]*\bsrc=[^>]*>", self.h):
            self.assertRegex(tag, r"\b(defer|async)\b")

    def test_both_sources_are_inside_in_order_with_absolute_urls(self):
        a, b = self.h.index('<style data-from="/style.css?v='), self.h.index('<style data-from="/godavari/home.css?v=')
        self.assertLess(a, b)
        self.assertLess(self.h.index('rel="preload" as="image"'), a)
        css = "".join(re.findall(r"<style[^>]*>(.*?)</style>", self.h, re.S))
        for url in re.findall(r"url\(([^)]*)\)", css):
            self.assertRegex(url.strip("'\""), r"^(/|data:|%23|#)", url)
            if url.startswith("/"):
                self.assertTrue(os.path.isfile(os.path.join(ROOT, url.lstrip("/"))), url)

    def test_the_language_buttons_do_not_need_the_whole_devanagari_font(self):
        self.assertIn('font-family: "Google Sans Language Names"', self.h)
        self.assertLess(os.path.getsize(os.path.join(ROOT, "godavari", "google-sans-language-names.woff2")), 8 * 1024)
        names = "".join(re.findall(r'<button lang="(?:hi|mr)"[^>]*>([^<]+)</button>', self.h))
        self.assertEqual(names, "हिन्दीमराठी", "the font holds only these letters; remake it (see home.css)")


class Filter(unittest.TestCase):
    def setUp(self):
        self.p = T.Page('<html class="js"><main id="main" class="a b">', 'el.classList.add("open"); x = "cat-" + y')

    def kept(self, css):
        return self.p.keep(T.squeeze(css))

    def test_what_is_dropped(self):
        self.assertEqual(self.kept(".zz { color: red } #nope .a { color: red } @media print { .zz { color: red } } main:has(.zz) { top: 0 }"), "")

    def test_what_is_kept(self):
        for css in (".a{top:0}", ".zz,.b{top:0}", ".open{top:0}", ".cat-food{top:0}", ":root{--x:1}", "main:not(.zz){top:0}", ":is(.zz,.a) main{top:0}",
                    "[data-zz]{top:0}", "@font-face{font-family:Q}", '.a::before{content:"} .zz {"}', ".a{& .zz{top:0}}", "@media (x){.a{top:0}}"):
            self.assertEqual(self.kept(css), css)

    def test_comments_go_and_strings_stay(self):
        self.assertEqual(T.squeeze('.a { /* x */ content: "/*  keep  */" }'), '.a { content: "/*  keep  */" }')


if __name__ == "__main__":
    unittest.main()

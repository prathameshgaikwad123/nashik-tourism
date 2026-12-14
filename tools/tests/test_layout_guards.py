"""Static guards for two layout bugs that stretched pages on phones (found 14 Dec 2026). No browser needed; the browser scan is
tools/qa/overflow-scan.js.

1. A sentence-length note inside a white-space: nowrap element (.qa-checked) made the Pind Daan guide about 1300px wide on a phone.
   .qa-checked is for a short inline stamp; a long note must use the wrapping modifier .qa-checked-note.
2. The Marathi and Hindi pages print the official site's address (an unbreakable 37-character word) in running text. On phones narrower
   than about 350px it was wider than the screen and stretched the page, and the fixed bars at the top grew with it. Article text must be
   allowed to break such a word.
"""
import html
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "nashiktourism"))


def pages():
    for d, _s, files in os.walk(ROOT):
        if "index.html" in files:
            rel = os.path.relpath(d, ROOT).replace(os.sep, "/")
            with open(os.path.join(d, "index.html"), encoding="utf-8") as fh:
                yield ("/" if rel == "." else "/" + rel + "/"), fh.read()


class NoWrapNotes(unittest.TestCase):
    def test_a_long_note_never_uses_the_nowrap_stamp_class(self):
        pat = re.compile(r'<(p|span|div)\b[^>]*\bclass="([^"]*)"[^>]*>(.*?)</\1>', re.S)
        for path, h in pages():
            for m in pat.finditer(h):
                classes = m.group(2).split()
                if "qa-checked" in classes and "qa-checked-note" not in classes:
                    t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(3)))).strip()
                    self.assertLessEqual(len(t), 80, "%s: a %d-character note uses the no-wrap .qa-checked; add qa-checked-note" % (path, len(t)))

    def test_the_wrapping_modifier_exists_and_beats_nowrap(self):
        with open(os.path.join(ROOT, "style.css"), encoding="utf-8") as fh:
            css = fh.read()
        self.assertRegex(css, r"\.qa-checked\.qa-checked-note\s*\{[^}]*white-space:\s*normal")


class LongWordsWrap(unittest.TestCase):
    def test_article_text_may_break_a_word_that_cannot_fit(self):
        with open(os.path.join(ROOT, "style.css"), encoding="utf-8") as fh:
            css = fh.read()
        self.assertRegex(css, r"\.article-body p, \.article-body li \{[^}]*overflow-wrap:\s*break-word")

    def test_the_translated_pages_do_print_a_long_unbreakable_address_so_the_rule_is_needed(self):
        long_word = re.compile(r"[A-Za-z0-9.\-]{30,}")
        found = []
        for path, h in pages():
            if path.startswith(("/mr/", "/hi/")):
                main = re.search(r"<main.*?</main>", h, re.S)
                text = html.unescape(re.sub(r"<[^>]+>", " ", main.group(0))) if main else ""
                if long_word.search(text):
                    found.append(path)
        self.assertTrue(found, "no translated page has a 30+ character unbreakable word any more: this guard can be revisited")


if __name__ == "__main__":
    unittest.main()

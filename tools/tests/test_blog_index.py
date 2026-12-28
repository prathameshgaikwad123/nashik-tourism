"""/blog/: the hand-picked parts of the guide index (section order, lead guides, quick questions) stay tied to the published guides."""
import datetime
import importlib.util
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
sys.path.insert(0, TOOLS)
import posts as P  # noqa: E402
from nt import lifecycle  # noqa: E402

spec = importlib.util.spec_from_file_location("build_blog", os.path.join(TOOLS, "build-blog.py"))
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)


class TestBlogIndex(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.posts = {p["slug"]: p for p in P.load()}
        with open(os.path.join(P.ROOT, "blog", "index.html"), encoding="utf-8") as fh:
            cls.html = fh.read()

    def test_every_category_has_a_place_in_the_order(self):
        self.assertEqual(sorted(B.SECTION_ORDER), sorted(P.CATEGORIES))

    def test_every_guide_has_exactly_one_card(self):
        cards = re.findall(r'<a class="(?:gcard(?: is-lead)?|feature)"[^>]*href="/blog/([^"/]+)/"', self.html)
        self.assertEqual(sorted(cards), sorted(self.posts))

    def test_lead_guides_exist_in_their_category(self):
        for cat, slugs in B.LEAD.items():
            for slug in slugs:
                self.assertEqual(self.posts[slug]["category"], cat, slug)

    def test_card_titles_keep_every_word_of_the_guide_title(self):
        for post in self.posts.values():
            self.assertEqual(re.sub(r"<[^>]+>", "", B._title(post)), P.short_title(post))

    def test_every_arch_opens_a_section_and_has_its_picture(self):
        nav = self.html[self.html.index('<nav class="arches"'):]
        nav = nav[:nav.index("</nav>")]
        ids = re.findall(r'href="#([^"]+)"', nav)
        self.assertEqual(len(ids), len(B.ARCHES))
        for i in ids:
            self.assertIn('id="%s" aria-labelledby' % i, self.html)
            self.assertTrue(os.path.isfile(os.path.join(P.ROOT, "img", "topics", i + ".webp")), i)

    def test_questions_open_published_guides(self):
        for q, slug, _ in B.QUESTIONS:
            self.assertIn(slug, self.posts, q)

    def test_sponsored_cards_are_never_folded(self):
        cards = re.findall(r'<a class="gcard gcard-spons"[^>]*>', self.html)
        self.assertEqual(len(cards), len(B.sponsored_cards()))
        self.assertFalse([c for c in cards if "data-extra" in c])

    def test_kumbh_questions_before_during_and_after_the_mela(self):
        kumbh = {q for q, _, only in B.QUESTIONS if only}
        for day, shown in (((2026, 10, 1), True), ((2027, 8, 2), True), ((2028, 7, 24), True), ((2028, 7, 25), False), ((2030, 1, 1), False)):
            phase = lifecycle.phase_for(datetime.datetime(*day))["id"]
            asked = [q for q, _ in B.questions(set(self.posts), phase)]
            self.assertEqual(len(asked), B.QUESTIONS_SHOWN, (day, phase))
            self.assertEqual(bool(kumbh & set(asked)), shown, (day, phase))


if __name__ == "__main__":
    unittest.main()

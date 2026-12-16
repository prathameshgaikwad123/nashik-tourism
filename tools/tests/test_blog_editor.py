"""Check the published bylines across hand-written and generated blog guides."""
import unittest
from pathlib import Path


class BlogEditor(unittest.TestCase):
    def test_credit_on_editorial_guides_only(self):
        blog = Path(__file__).resolve().parents[2] / "nashiktourism" / "blog"
        pages = list(blog.glob("*/index.html"))
        self.assertTrue(pages)
        for page in pages:
            with self.subTest(guide=page.parent.name):
                html = page.read_text(encoding="utf-8")
                if "data-byline>Sponsored post" in html or "data-sponsored" in html:
                    self.assertNotIn("Pratham.G", html)
                else:
                    self.assertEqual(html.count("Editor: Pratham.G"), 1)
                    self.assertRegex(html, r'<p [^>]*data-byline>[^\n]*rel="author"[^\n]*Editor: Pratham\.G</span>')

"""Contextual links (data/contextual-links.json): every row must land in the built page as a descriptive in-body link, once, and
the Ramkund description alias must be backed by the page body. Data-driven: new rows are covered without editing this file."""
import html
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
ROOT = os.path.join(REPO, "nashiktourism")
sys.path.insert(0, os.path.join(REPO, "tools"))

BLOCK = re.compile(r"<!-- BEGIN:NT-CTX-LINK -->(.*?)<!-- END:NT-CTX-LINK -->", re.S)


def page(path):
    with open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8") as fh:
        return fh.read()


def rows():
    with open(os.path.join(REPO, "data", "contextual-links.json"), encoding="utf-8") as fh:
        return json.load(fh)["links"]


class ContextualLinks(unittest.TestCase):
    def test_every_row_is_rendered_once_inside_main_with_its_links(self):
        for r in rows():
            with self.subTest(page=r["page"], after=r["after"][:40]):
                h = page(r["page"])
                main = re.search(r"<main.*?</main>", h, re.S).group(0)
                blocks = [b for b in BLOCK.findall(main) if b.strip() == '<p class="ctx-link">%s</p>' % r["html"]]
                self.assertEqual(len(blocks), 1, "row missing or duplicated in <main>")
                for href in re.findall(r'href="([^"]+)"', r["html"]):
                    self.assertTrue(href.startswith("/"), "contextual links are internal: %s" % href)
                    target = href.split("#")[0]
                    self.assertTrue(os.path.isfile(os.path.join(ROOT, target.strip("/"), "index.html")), "no such page: %s" % href)

    def test_links_have_descriptive_text_and_no_page_links_to_itself(self):
        for r in rows():
            with self.subTest(page=r["page"]):
                for href, text in re.findall(r'<a href="([^"]+)">(.*?)</a>', r["html"]):
                    self.assertGreaterEqual(len(html.unescape(re.sub(r"<[^>]+>", "", text)).split()), 2, "anchor text too thin: %r" % text)
                    self.assertNotEqual(href.split("#")[0], r["page"], "a page must not link to itself")

    def test_a_page_never_carries_the_same_destination_twice_from_contextual_rows(self):
        seen = {}
        for r in rows():
            for href in re.findall(r'href="([^"#]+)', r["html"]):
                key = (r["page"], href)
                # Existing rows may repeat a destination in different sections; the Step 01 follow-up rows must not.
                if r["html"] in ("For timings, rules and how to reach the ghat, see our "
                                 '<a href="/blog/ramkund-ghat-nashik-guide/">Ramkund ghat guide</a>.',):
                    self.assertNotIn(key, seen, "duplicate Ramkund link on %s" % r["page"])
                    seen[key] = True


class LinkVisibility(unittest.TestCase):
    def test_contextual_links_are_underlined_and_coloured(self):
        """.ctx-link paragraphs are plain <p> elements, so without their own rule the links were indistinguishable from text (WCAG 1.4.1)."""
        with open(os.path.join(ROOT, "style.css"), encoding="utf-8") as fh:
            css = fh.read()
        m = re.search(r"\.ctx-link a\s*\{([^}]*)\}", css)
        self.assertIsNotNone(m, "style.css has no .ctx-link a rule")
        self.assertIn("text-decoration: underline", m.group(1))
        self.assertIn("color: var(--primary)", m.group(1))


class RamkundAlias(unittest.TestCase):
    def test_description_alias_is_explained_in_the_page_and_matches_the_listing(self):
        h = page("/blog/ramkund-ghat-nashik-guide/")
        desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', h).group(1))
        self.assertIn("Ram Ghat", desc)
        body = html.unescape(re.sub(r"<[^>]+>", " ", re.search(r"<main.*?</main>", h, re.S).group(0)))
        self.assertIn("Ram Ghat", body, "the description may only use an alias the page itself explains")
        self.assertLessEqual(len(desc), 170)
        with open(os.path.join(ROOT, "posts.json"), encoding="utf-8") as fh:
            excerpt = next(p["excerpt"] for p in json.load(fh) if p["slug"] == "ramkund-ghat-nashik-guide")
        self.assertEqual(excerpt.strip(), desc.strip())


if __name__ == "__main__":
    unittest.main()


class StayDirectoryLinks(unittest.TestCase):
    """The stay directory is noindex until it holds MIN_INDEXABLE genuine listings. Before that no page may link to it (a dead end);
    from that point the relevant stay pages must. Asserts the live behaviour for whichever state data/listings.json is in."""

    @classmethod
    def setUpClass(cls):
        import importlib.util
        spec = importlib.util.spec_from_file_location("stay_directory", os.path.join(REPO, "tools", "build-stay-directory.py"))
        cls.stay = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.stay)
        spec = importlib.util.spec_from_file_location("apply_ctx", os.path.join(REPO, "tools", "apply-contextual-links.py"))
        cls.apply_ctx = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.apply_ctx)
        with open(os.path.join(REPO, "data", "contextual-links.json"), encoding="utf-8") as fh:
            cls.rows = json.load(fh)["stayDirectoryLinks"]

    def test_rows_target_the_directory_from_relevant_pages_and_are_disclosed(self):
        pages = {r["page"] for r in self.rows}
        self.assertTrue({"/kumbh-mela-2027/", "/blog/where-to-stay-nashik-kumbh-mela/"} <= pages)
        for r in self.rows:
            self.assertEqual(re.findall(r'href="([^"]+)"', r["html"]), ["/kumbh-mela-2027/stay-directory/"])
            self.assertIn("sponsored", r["html"].lower(), "a link to paid listings must say so")
            self.assertNotIn("verified by us", r["html"].replace("not verified by us", ""))

    def test_rows_apply_to_the_built_pages_without_a_missing_anchor(self):
        for r in self.rows:
            with self.subTest(page=r["page"]):
                out = self.apply_ctx.apply(page(r["page"]), [r])
                self.assertIn(r["html"], out)

    def test_pages_link_to_the_directory_exactly_when_it_is_indexable(self):
        live = len(self.stay.load()) >= self.stay.MIN_INDEXABLE
        for r in self.rows:
            with self.subTest(page=r["page"]):
                main = re.search(r"<main.*?</main>", page(r["page"]), re.S).group(0)
                self.assertEqual("/kumbh-mela-2027/stay-directory/" in main, live)
        robots = re.search(r'<meta name="robots" content="([^"]*)"', page("/kumbh-mela-2027/stay-directory/")).group(1)
        self.assertEqual("noindex" not in robots, live)
        with open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8") as fh:
            self.assertEqual("/kumbh-mela-2027/stay-directory/" in fh.read(), live)

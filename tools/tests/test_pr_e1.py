"""PR E1: Search Console clean-up — no SearchAction, Article schema on the Kumbh hub."""
import json
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "nashiktourism"))
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def graph(path):
    html = open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8").read()
    return html, [n for m in LD.findall(html) for n in json.loads(m).get("@graph", [])]


class HomeSchema(unittest.TestCase):
    def test_website_and_organization_but_no_searchaction(self):
        html, nodes = graph("/")
        types = {n.get("@type") for n in nodes}
        self.assertTrue({"WebSite", "Organization"} <= types)
        self.assertNotIn("SearchAction", html)
        self.assertNotIn("search_term_string", html)
        site = next(n for n in nodes if n.get("@type") == "WebSite")
        self.assertNotIn("potentialAction", site)


class KumbhHubSchema(unittest.TestCase):
    def test_article_with_datemodified_beside_faq_and_breadcrumbs(self):
        _html, nodes = graph("/kumbh-mela-2027/")
        types = [n.get("@type") for n in nodes]
        for t in ("WebPage", "BreadcrumbList", "FAQPage", "Article"):
            self.assertIn(t, types)
        art = next(n for n in nodes if n.get("@type") == "Article")
        self.assertTrue(re.match(r"\d{4}-\d{2}-\d{2}", art["dateModified"]))
        self.assertTrue(art["datePublished"] <= art["dateModified"][:10])
        self.assertEqual(art["author"]["@type"], "Organization")
        self.assertEqual(art["mainEntityOfPage"]["@id"], "https://nashiktourism.com/kumbh-mela-2027/")


if __name__ == "__main__":
    unittest.main()

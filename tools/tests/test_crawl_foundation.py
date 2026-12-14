"""Step 01 (technical SEO / AEO foundation): regression tests for what the build must keep true.

Nothing here hard-codes a page count: the set of articles is read from tools/build-articles.py, so a newly published
guide is covered the moment it is added. The built-site rules (sitemap, robots, canonical, redirects, search coverage,
JSON-LD identity) are enforced by tools/seo-check.py, which CI runs after the build.
"""
import http.client
import importlib
import importlib.util
import json
import os
import re
import shutil
import sys
import tempfile
import threading
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, ".."))
ROOT = os.path.normpath(os.path.join(TOOLS, "..", "nashiktourism"))
SITE = "https://nashiktourism.com"
sys.path.insert(0, TOOLS)

from nt import aeo  # noqa: E402


def load_script(name, path=None):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_").replace("/", "_"), path or os.path.join(TOOLS, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read(path):
    return open(os.path.join(ROOT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.lstrip("/")), encoding="utf-8").read()


def jsonld_nodes(html):
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        data = json.loads(raw)
        yield from (data.get("@graph") or [data])


def sitemap_lastmods():
    sm = read("/sitemap.xml")
    return {re.search(r"<loc>(.*?)</loc>", b).group(1)[len(SITE):]: (re.search(r"<lastmod>(.*?)</lastmod>", b) or [None, None])[1]
            for b in re.findall(r"<url>(.*?)</url>", sm, re.S)}


def article_paths():
    """Every page tools/build-articles.py publishes, read from its PAGES list (no hard-coded count)."""
    src = open(os.path.join(TOOLS, "build-articles.py"), encoding="utf-8").read()
    names = re.findall(r"\b(p\d+_\w+)\b", src.split("PAGES = [", 1)[1].split("]", 1)[0])
    return [importlib.import_module("articles." + n).SPEC["path"] for n in names]


class PublishedArticles(unittest.TestCase):
    """A freshly published guide must be crawlable, in the sitemap with an honest lastmod, and findable in site search."""

    def test_every_generated_article_is_built_indexed_and_discoverable(self):
        paths = article_paths()
        self.assertTrue(paths)
        lastmods = sitemap_lastmods()
        in_search = {d["u"] for d in json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))["docs"]}
        for path in paths:
            with self.subTest(path=path):
                html = read(path)
                self.assertNotRegex(html[:html.find("</head>")], r'<meta name="(robots|googlebot)" content="[^"]*noindex')
                self.assertIn('<link rel="canonical" href="%s%s" />' % (SITE, path), html)
                self.assertIn(path, lastmods, "not in sitemap.xml")
                self.assertIn(path, in_search, "not in search-index.json")
                art = next(n for n in jsonld_nodes(html) if n.get("@type") in ("Article", "NewsArticle"))
                self.assertTrue(art.get("image"), "Article without image")
                self.assertEqual(lastmods[path], art["dateModified"][:10], "sitemap lastmod differs from dateModified")


class AuthorIdentity(unittest.TestCase):
    """One name per @id: the editorial team (author) and the site Organization (publisher) are separate, linked nodes."""

    def test_author_node_is_the_editorial_team_inside_the_organization(self):
        a, org = aeo.author_ld(), aeo.organization_ld()
        self.assertEqual(a["@type"], "Organization")             # no personal author, ever
        self.assertNotEqual(a["@id"], org["@id"])
        self.assertEqual(a["parentOrganization"], {"@id": org["@id"]})
        self.assertEqual(a["name"], aeo.author()["name"])
        self.assertEqual(a["url"], SITE + aeo.author()["path"])  # the byline's rel="author" target

    def test_article_ld_uses_it_and_the_editorial_page_declares_it(self):
        art = aeo.article_ld("/blog/x/", "Headline", "Description", "2026-01-01", "2026-01-02")
        self.assertEqual(art["author"]["@id"], aeo.author_id())
        self.assertEqual(art["publisher"], {"@id": aeo.ORG_ID})
        ids = {n.get("@id") for n in jsonld_nodes(read(aeo.author()["path"]))}
        self.assertIn(aeo.author_id(), ids)
        self.assertIn(aeo.ORG_ID, ids)


class KumbhBandLoading(unittest.TestCase):
    """The band's first image is in the first mobile viewport (the LCP element on several guides): never lazy-loaded."""

    def test_first_band_image_is_eager_and_the_rest_lazy(self):
        band = load_script("apply-kumbh").band_html("en")
        imgs = re.findall(r"<img\b[^>]*>", band)
        self.assertGreaterEqual(len(imgs), 2)
        self.assertNotIn('loading="lazy"', imgs[0])
        for img in imgs[1:]:
            self.assertIn('loading="lazy"', img)
            self.assertIn('width="', img)


class SearchCoverage(unittest.TestCase):
    """build-search indexes any indexable page it has no other record for, and never a noindex page or a paid post."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        page = ('<!DOCTYPE html><html lang="en"><head><title>%s</title><meta name="description" content="%s" />%s</head>'
                '<body><main>%s</main></body></html>')
        fixtures = {
            "transport/new-route/": page % ("New route guide", "How to get there.", "", ""),
            "drafts/hidden/": page % ("Draft", "Not public.", '<meta name="robots" content="noindex, follow" />', ""),
            "blog/paid-post/": page % ("Paid post", "Sponsored.", "", "<aside data-sponsored-disclosure>Sponsored</aside>"),
            "search/": page % ("Search", "Search page.", "", ""),
            "blog/already-listed/": page % ("Listed", "Listed elsewhere.", "", ""),
        }
        for rel, html in fixtures.items():
            os.makedirs(os.path.join(self.tmp, rel))
            with open(os.path.join(self.tmp, rel, "index.html"), "w", encoding="utf-8") as fh:
                fh.write(html)
        self.mod = load_script("build-search")
        self.mod.ROOT = self.tmp

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_fallback_adds_only_unlisted_indexable_pages(self):
        docs = [{"t": "Listed", "u": "/blog/already-listed/", "k": "guide", "s": "", "x": "", "m": "", "w": 1.0}]

        def add(t, u, k, s="", x="", m="", w=1.0):
            docs.append({"t": t, "u": u, "k": k, "s": s, "x": x, "m": m, "w": w})

        self.mod.add_unlisted_pages(docs, add)
        by_url = {d["u"]: d for d in docs}
        self.assertEqual(set(by_url), {"/blog/already-listed/", "/transport/new-route/"})
        new = by_url["/transport/new-route/"]
        self.assertEqual((new["t"], new["s"], new["k"], new["m"]), ("New route guide", "How to get there.", "guide", "Route guide"))
        self.assertLess(new["w"], 1.0)        # curated records keep ranking first


class ProductionLikeServer(unittest.TestCase):
    """tools/qa/serve.py stands in for the host in local audits: real 404s, slash redirects, no soft-404 to the homepage."""

    @classmethod
    def setUpClass(cls):
        argv, sys.argv = sys.argv, ["serve.py"]          # serve.py reads its port from argv at import
        try:
            serve = load_script("qa-serve", os.path.join(TOOLS, "qa", "serve.py"))
        finally:
            sys.argv = argv
        cls.srv = serve.Server(("127.0.0.1", 0), serve.Handler)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()

    def get(self, path):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        c.request("GET", path)
        r = c.getresponse()
        body = r.read().decode("utf-8", "replace")
        c.close()
        return r.status, r.getheader("Location"), body

    def test_status_codes(self):
        status, _loc, body = self.get("/kumbh-mela-2027/")
        self.assertEqual(status, 200)
        self.assertIn('<link rel="canonical" href="%s/kumbh-mela-2027/" />' % SITE, body)
        status, _loc, body = self.get("/this-route-does-not-exist/")
        self.assertEqual(status, 404)
        self.assertIn("noindex", body)
        status, loc, _body = self.get("/kumbh-mela-2027")
        self.assertEqual(status, 301)
        self.assertTrue(loc.endswith("/kumbh-mela-2027/"))


if __name__ == "__main__":
    unittest.main()

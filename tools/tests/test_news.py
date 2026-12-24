"""PR D3: Google News / Discover readiness."""
import datetime as dt
import importlib.util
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

from nt import store, validate  # noqa: E402


def script(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(TOOLS, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def read(path):
    return open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8").read()


def pages():
    for dp, _d, files in os.walk(ROOT):
        for n in files:
            if n.endswith(".html") and n != "nav-template.html":
                yield os.path.join(dp, n)


def updates():
    return json.load(open(os.path.join(REPO, "data", "updates.json"), encoding="utf-8"))["updates"]


def paged_updates():
    """The updates that get their own /updates/<id>/ page (build-updates.update_pages): published, updated or archived.
    A draft or an item under review has no page until an editor publishes it."""
    return [u for u in updates() if u["contentStatus"] in ("published", "updated", "archived")]


class RobotsMeta(unittest.TestCase):
    def test_every_page_states_index_follow_max_image_preview_or_a_page_level_noindex(self):
        for f in pages():
            h = open(f, encoding="utf-8").read()
            m = re.search(r'<meta name="robots" content="([^"]*)"', h)
            self.assertIsNotNone(m, f)
            self.assertTrue(m.group(1) == "index, follow, max-image-preview:large" or m.group(1).startswith("noindex"), "%s: %s" % (f, m.group(1)))


class UpdateImages(unittest.TestCase):
    def test_published_updates_in_the_data_have_a_wide_image(self):
        for u in updates():
            if u["contentStatus"] in ("published", "archived"):
                self.assertGreaterEqual(u["image"]["width"], 1200, u["id"])
                self.assertTrue(u["image"]["alt"])

    def test_validation_fails_without_an_image_or_under_1200px(self):
        from nt import validate as v
        data = json.loads(json.dumps(store.load("updates")))
        sources = {s["id"]: s for s in store.load("sources")["sources"]}
        for mutate, label in ((lambda u: u.pop("image"), "no image"), (lambda u: u["image"].update(width=1199), "1199px wide"),
                              (lambda u: u["image"].update(alt=""), "no alt"), (lambda u: u["image"].update(url="http://x/y.jpg"), "not https")):
            d = json.loads(json.dumps(data))
            mutate(d["updates"][0])
            r = v.Report()
            v.check_updates(r, d, sources)
            self.assertTrue(any("image" in e for e in r.errors), label)


class NewsPages(unittest.TestCase):
    def test_every_published_update_has_its_own_page_with_newsarticle_schema(self):
        for u in paged_updates():
            h = read("/updates/%s/" % u["id"])
            ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))
            art = next(n for n in ld["@graph"] if n["@type"] == "NewsArticle")
            self.assertEqual(art["datePublished"], u["publishedAt"])
            self.assertTrue(art["dateModified"])
            self.assertEqual(art["author"]["@type"], "Organization")
            # The author is the editorial team (own @id, no personal name), part of the site Organization, which publishes.
            self.assertEqual(art["author"]["@id"], "https://nashiktourism.com/#editorial-team")
            self.assertEqual(art["author"]["parentOrganization"]["@id"], "https://nashiktourism.com/#organization")
            self.assertEqual(art["publisher"]["@id"], "https://nashiktourism.com/#organization")
            self.assertGreaterEqual(art["image"][0]["width"], 1200)
            self.assertIn("Published", h)
            self.assertIn("Updated", h)
            self.assertIn('<link rel="canonical" href="https://nashiktourism.com/updates/%s/"' % u["id"], h)

    def test_cards_link_to_the_page_and_show_updated(self):
        h = read("/updates/")
        self.assertIn('href="/updates/', h)
        self.assertRegex(h, r"<dt>Updated</dt>")

    def test_date_time_values_render_in_ist(self):
        from nt import render
        self.assertEqual(render.fmt_dt("2026-12-01T09:30:00+05:30"), "1 Dec 2026, 9:30 am IST")
        self.assertEqual(render.fmt_dt("2026-12-01T04:00:00+00:00"), "1 Dec 2026, 9:30 am IST")

    def test_sitemap_has_update_pages_with_lastmod(self):
        xml = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
        for u in paged_updates():
            m = re.search(r"<loc>https://nashiktourism.com/updates/%s/</loc>(.*?)</url>" % re.escape(u["id"]), xml, re.S)
            self.assertIsNotNone(m)
            self.assertRegex(m.group(1), r"<lastmod>")


class DistributionFeeds(unittest.TestCase):
    def test_feed_modification_dates_match_canonical_update_dates(self):
        import tempfile
        import xml.etree.ElementTree as ET
        from nt import render

        mod = script("build-updates")
        base = updates()[0]
        # Date-only verification must not precede a timed publication in the feed.
        first = dict(base, id="feed-test-a", publishedAt="2026-12-14T14:45:00+05:30",
                     verifiedAt="2026-12-14", lastCheckedAt="2026-12-14")
        # A later source check should update the feed consistently with NewsArticle.
        second = dict(base, id="feed-test-b", publishedAt="2026-12-12",
                      verifiedAt="2026-12-12", lastCheckedAt="2026-12-15T10:00:00+05:30")
        records = [first, second]
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "updates"))
            with mock.patch.object(mod, "ROOT", root), mock.patch.object(mod.content, "live_updates", return_value=records):
                mod.feeds()
            with open(os.path.join(root, "updates", "feed.json"), encoding="utf-8") as fh:
                jf = json.load(fh)
            atom = ET.parse(os.path.join(root, "updates", "feed.xml")).getroot()
            ns = {"a": "http://www.w3.org/2005/Atom"}
            entries = atom.findall("a:entry", ns)
            self.assertEqual(len(entries), 2)
            for record, item, entry in zip(records, jf["items"], entries):
                expected = mod._iso(render.update_modified(record))
                self.assertEqual(item["date_modified"], expected)
                self.assertEqual(entry.findtext("a:updated", namespaces=ns), expected)
                self.assertGreaterEqual(store.parse_dt(expected), store.parse_dt(item["date_published"]))
            self.assertEqual(atom.findtext("a:updated", namespaces=ns), "2026-12-15T10:00:00+05:30")

    def test_updates_page_offers_google_favorites_deeplink(self):
        self.assertIn('href="https://www.google.com/preferences/favorites?q=nashiktourism.com"', read("/updates/"))


class NewsSitemap(unittest.TestCase):
    def fake(self, *pairs):
        base = updates()[0]
        out = []
        for uid, pub in pairs:
            u = json.loads(json.dumps(base))
            u.update(id=uid, publishedAt=pub, contentStatus="published")
            out.append(u)
        return out

    def run_items(self, now, *pairs):
        mod = script("build-news-sitemap")
        data = {"updates": self.fake(*pairs)}
        real = store.load
        with mock.patch.object(store, "load", lambda n: data if n == "updates" else real(n)):
            return mod.items(store.parse_dt(now)), mod.xml(store.parse_dt(now))

    def test_only_the_last_48_hours(self):
        items, xml = self.run_items("2026-12-03T12:00:00+05:30", ("a", "2026-12-03T08:00:00+05:30"), ("b", "2026-12-01T13:00:00+05:30"),
                                    ("c", "2026-12-01T11:00:00+05:30"), ("d", "2026-11-20T10:00:00+05:30"))
        self.assertEqual([u["id"] for u in items], ["a", "b"])
        self.assertIn("/updates/a/", xml)
        self.assertNotIn("/updates/c/", xml)

    def test_future_and_draft_items_are_excluded(self):
        mod = script("build-news-sitemap")
        data = {"updates": self.fake(("f", "2026-12-05T10:00:00+05:30"))}
        data["updates"].append(dict(self.fake(("g", "2026-12-03T10:00:00+05:30"))[0], contentStatus="draft"))
        real = store.load
        with mock.patch.object(store, "load", lambda n: data if n == "updates" else real(n)):
            self.assertEqual(mod.items(store.parse_dt("2026-12-03T12:00:00+05:30")), [])

    def test_valid_xml_namespace_and_empty_window(self):
        _items, doc = self.run_items("2027-06-01T00:00:00+05:30", ("a", "2026-12-03T08:00:00+05:30"))
        import xml.dom.minidom
        xml.dom.minidom.parseString(doc.encode("utf-8"))
        self.assertIn('xmlns:news="http://www.google.com/schemas/sitemap-news/0.9"', doc)
        self.assertNotIn("<url>", doc)

    def test_flag_is_off_by_default_and_site_has_no_news_sitemap(self):
        from nt import newsflag
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("NEWS_SITEMAP_ENABLED", None)
            self.assertFalse(newsflag.enabled())
        self.assertIs(store.load("site-config")["news"]["NEWS_SITEMAP_ENABLED"], False)
        self.assertFalse(os.path.exists(os.path.join(ROOT, "news-sitemap.xml")))
        self.assertNotIn("news-sitemap", open(os.path.join(ROOT, "robots.txt"), encoding="utf-8").read())

    def test_env_var_overrides_the_config_flag(self):
        from nt import newsflag
        with mock.patch.dict(os.environ, {"NEWS_SITEMAP_ENABLED": "true"}):
            self.assertTrue(newsflag.enabled())
        with mock.patch.dict(os.environ, {"NEWS_SITEMAP_ENABLED": "false"}):
            self.assertFalse(newsflag.enabled())

    def test_enabled_but_empty_window_writes_no_file(self):
        mod = script("build-news-sitemap")
        data = {"updates": self.fake(("a", "2026-12-03T08:00:00+05:30"))}
        real = store.load
        out = os.path.join(ROOT, "news-sitemap.xml")
        with mock.patch.dict(os.environ, {"NEWS_SITEMAP_ENABLED": "true"}), \
                mock.patch.object(store, "load", lambda n: data if n == "updates" else real(n)), \
                mock.patch.object(store, "now", lambda: store.parse_dt("2027-06-01T00:00:00+05:30")):
            mod.main()
        self.assertFalse(os.path.exists(out))


class SimhasthaTitles(unittest.TestCase):
    PAGES = ["/kumbh-mela-2027/", "/blog/kumbh-mela-2027-all-snan-dates/", "/kumbh-mela-2027/live-updates/"]

    def test_title_and_h1_name_simhastha_kumbh_mela_and_titles_fit(self):
        for p in self.PAGES:
            h = read(p)
            title = re.search(r"<title>(.*?)</title>", h, re.S).group(1)
            h1 = re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S).group(1))
            self.assertLessEqual(len(title), 60, title)
            self.assertIn("Kumbh Mela", re.sub(r"\s+", " ", h1), p)
            if p == "/kumbh-mela-2027/":      # owner's wording (24 Dec 2026): "Amrit Snan" in the title and heading; Simhastha stays in the intro
                self.assertIn("Kumbh Mela 2027: Amrit Snan Dates", title)
                self.assertIn("Kumbh Mela 2027: Amrit Snan Dates", re.sub(r"\s+", " ", h1))
                self.assertIn("Simhastha Kumbh Mela", h[h.index("</h1>"):h.index("</section>", h.index("</h1>"))])
                continue
            self.assertIn("Simhastha Kumbh Mela", title, p)
            self.assertIn("Simhastha", h1, p)

    def test_devanagari_appears_once_in_each_intro(self):
        for p in self.PAGES:
            h = read(p)
            intro = h[h.index("<main"):h.index("</section>", h.index("<main"))] if 'class="page-head"' in h else h[h.index("page-hero"):h.index("page-meta")]
            self.assertEqual(intro.count("सिंहस्थ कुंभमेळा"), 1, p)
            self.assertEqual(intro.count("सिंहस्थ कुंभ मेला"), 1, p)
            self.assertIn('lang="mr"', intro)
            self.assertIn('lang="hi"', intro)


if __name__ == "__main__":
    unittest.main()

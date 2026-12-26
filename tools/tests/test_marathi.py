"""The Marathi layer: hreflang reciprocity for all five pairs, lang attributes, the language toggle (only where a
twin exists), no English left in the Marathi pages, no link bleed into the English graph, sitemap and llms.txt.

These tests read the BUILT pages (run `python3 tools/build-all.py` first, as CI does)."""
import html as htmllib
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, ".."))
REPO = os.path.normpath(os.path.join(TOOLS, ".."))
ROOT = os.path.join(REPO, "nashiktourism")
sys.path.insert(0, TOOLS)
sys.path.insert(0, HERE)

import themefonts  # noqa: E402
from nt import i18n  # noqa: E402

SITE = "https://nashiktourism.com"


def page_file(path):
    return os.path.join(ROOT, path.strip("/"), "index.html")


def read(path):
    with open(page_file(path), encoding="utf-8") as fh:
        return fh.read()


def head_of(html):
    return html[:html.index("</head>")]


def alternates(html):
    return re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"\s*/>', head_of(html))


def canonicals(html):
    return re.findall(r'<link rel="canonical" href="([^"]+)"', head_of(html))


def all_pages():
    out = []
    for dp, _d, files in os.walk(ROOT):
        if "index.html" in files:
            rel = os.path.relpath(os.path.join(dp, "index.html"), ROOT).replace(os.sep, "/")
            out.append("/" if rel == "index.html" else "/" + rel[:-len("index.html")])
    return sorted(out)


class Hreflang(unittest.TestCase):
    def test_five_pairs_exist_and_return_200_equivalents(self):
        self.assertEqual(len(i18n.PAIRS), 5)
        for en, mr in i18n.PAIRS:
            self.assertTrue(os.path.isfile(page_file(en)), en)
            self.assertTrue(os.path.isfile(page_file(mr)), mr)

    def test_reciprocal_and_exact_for_every_pair(self):
        for en, mr in i18n.PAIRS:
            want = i18n.alternates(en)   # en, mr (+ hi once the Hindi layer is live), x-default
            a_en, a_mr = alternates(read(en)), alternates(read(mr))
            self.assertEqual(sorted(a_en), sorted(want), "English side of %s" % en)
            self.assertEqual(sorted(a_mr), sorted(want), "Marathi side of %s" % mr)
            self.assertEqual(sorted(a_en), sorted(a_mr), "the two pages must list the identical set")
            self.assertEqual(len(a_en), len(want), "no duplicate or extra alternates on %s" % en)

    def test_self_referencing_canonical(self):
        for en, mr in i18n.PAIRS:
            self.assertEqual(canonicals(read(en)), [SITE + en])
            self.assertEqual(canonicals(read(mr)), [SITE + mr])

    def test_x_default_is_the_english_url(self):
        for en, mr in i18n.PAIRS:
            self.assertEqual(dict(alternates(read(mr)))["x-default"], SITE + en)

    def test_no_other_page_carries_hreflang(self):
        pairs = {p for pair in i18n.PAIRS for p in pair} | (set(i18n.HI_PATHS) if i18n.hindi_live() else set())
        for path in all_pages():
            if path in pairs:
                continue
            self.assertEqual(alternates(read(path)), [], path)


class LangAttribute(unittest.TestCase):
    def test_marathi_html_lang(self):
        for mr in i18n.MR_PATHS:
            h = read(mr)
            self.assertIn('<html lang="mr">', h)
            self.assertIn('content="mr_IN"', h)
            themefonts.assert_devanagari_ready(self, h, mr)

    def test_english_pages_stay_english(self):
        for en, _mr in i18n.PAIRS:
            self.assertIn('<html lang="en">', read(en))


class Toggle(unittest.TestCase):
    def test_toggle_only_on_pages_with_a_twin(self):
        pairs = {p for pair in i18n.PAIRS for p in pair} | set(i18n.HI_PATHS)   # the Hindi pages carry the switcher too
        for path in all_pages():
            has = 'class="lang-toggle' in read(path)
            self.assertEqual(has, path in pairs, "toggle presence wrong on %s" % path)

    def test_toggle_links_to_the_twin_in_header_and_mobile_menu(self):
        for en, mr in i18n.PAIRS:
            h = read(en)
            self.assertEqual(h.count('href="%s" hreflang="mr"' % mr), 2, "header + mobile menu on %s" % en)
            h = read(mr)
            self.assertEqual(h.count('href="%s" hreflang="en"' % en), 2, "header + mobile menu on %s" % mr)

    def test_never_links_to_a_generic_mr_landing_page(self):
        for path in all_pages():
            self.assertNotIn('href="/mr/"', read(path), path)
        self.assertFalse(os.path.exists(os.path.join(ROOT, "mr", "index.html")))


class MarathiContent(unittest.TestCase):
    ALLOWED = {"EN", "NashikTourism.com"}   # the toggle label and the brand name

    def chrome_and_body(self, h):
        h = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
        h = h[h.index("<header>"):h.rindex("</footer>")]
        return htmllib.unescape(re.sub(r"<[^>]+>", " ", h))

    def test_no_english_string_in_body_nav_or_footer(self):
        for mr in i18n.MR_PATHS:
            toks = set(re.findall(r"[A-Za-z][A-Za-z0-9.\-]*", self.chrome_and_body(read(mr)))) - self.ALLOWED
            toks = {t for t in toks if not re.fullmatch(r"[a-z.]+\.gov\.in\.?", t)}   # an official web address is not an English string
            self.assertEqual(toks, set(), "%s still has Latin text: %s" % (mr, sorted(toks)))

    def test_aria_labels_are_marathi_too(self):
        for mr in i18n.MR_PATHS:
            h = read(mr)
            for label in re.findall(r'aria-label="([^"]*)"', h):
                self.assertFalse(re.search(r"[A-Za-z]{3,}", label.replace("EN", "")), "%s aria-label %r" % (mr, label))

    def test_schema_language_and_organization(self):
        for mr in i18n.MR_PATHS:
            h = read(mr)
            self.assertIn('"inLanguage": "mr"', h)
            self.assertNotIn('"inLanguage": "en-IN"', h)
            self.assertIn('"@type": "Organization"', h)
            self.assertNotIn('"@type": "Person"', h)

    def test_no_event_markup_on_marathi_pages(self):
        # Event items come only from verified dates, and /events/ already emits them; the Marathi pages add none.
        for mr in i18n.MR_PATHS:
            self.assertNotIn('"@type": "Event"', read(mr), mr)

    def test_every_marathi_page_links_to_the_other_four(self):
        for mr in i18n.MR_PATHS:
            h = read(mr)
            for other in i18n.MR_PATHS:
                if other != mr:
                    self.assertIn('href="%s"' % other, h, "%s -> %s" % (mr, other))

    def test_no_link_bleed_into_the_english_graph(self):
        asset = re.compile(r"\.(webp|png|ico|js|css|json|xml|txt|webmanifest|woff2)$")
        for en, mr in i18n.PAIRS:
            h = read(mr)
            # Only this accommodation guide may direct readers to the existing
            # English budget/enquiry tools, with an explicit language label.
            # Strip those exact labelled anchors before checking the language graph.
            if mr == "/mr/kumbhmela-nivas-vyavastha/":
                for anchor in ("trip-budget", "trip-enquiry"):
                    pattern = r'<a href="/kumbh-mela-2027/plan-my-trip/#' + anchor + r'">[^<]+ \(इंग्रजी\)</a>'
                    h, count = re.subn(pattern, "", h)
                    self.assertEqual(count, 1, anchor)
            for href in set(re.findall(r'href="(/[^"#?]*)', h)):
                if asset.search(href):
                    continue
                self.assertTrue(href.startswith("/mr/") or href == en or href == "/" or (i18n.hindi_live() and href == i18n.EN_TO_HI[en]),
                                "%s links into the English graph: %s" % (mr, href))
            # the English twin is reachable (toggle); nothing else English is
            hi_twin = i18n.EN_TO_HI[en] if i18n.hindi_live() else None   # the switcher offers Hindi once it is live
            english = [x for x in set(re.findall(r'href="(/[^"#?]*)', h)) if not x.startswith("/mr/") and not asset.search(x)]
            self.assertEqual(sorted(set(english) - {en, hi_twin}), [], mr)

    def test_logo_does_not_link_to_the_english_home(self):
        for mr in i18n.MR_PATHS:
            self.assertNotIn('<a href="/" class="nav-logo">', read(mr))

    def test_labels_are_never_upgraded(self):
        # The English e-pass and stay pages are "Not yet verified". Their Marathi twins may show a green
        # 'verified' chip only inside the official-dates box (dates the Authority's FAQ gives), nowhere else.
        for mr in ("/mr/kumbhmela-e-pass/", "/mr/kumbhmela-nivas-vyavastha/"):
            h = read(mr)
            box = re.search(r'<div class="official-dates">.*?</div>', h, re.S).group(0)
            strip = re.search(r'<div class="kumbh-strip".*?</button></div></div>', h, re.S).group(0)   # sitewide bar: its own, data-driven chip
            rest = h.replace(box, "").replace(strip, "")
            self.assertNotIn("st-verified", rest, mr)

    def test_every_status_chip_uses_the_marathi_vocabulary(self):
        vocab = set(i18n.STATUS_MR.values()) | {"संपादकाचा अंदाज — गूगल मॅप्सवरील मोजमाप नाही"}     # + the Sula estimate label (PR E5)
        for mr in i18n.MR_PATHS:
            for txt in re.findall(r'<span class="st st-fact st-\w+"><span class="st-i"[^>]*>[^<]*</span>([^<]*)</span>', read(mr)):
                head = txt.split(" ")[0] if txt.startswith("पडताळले ") else txt
                self.assertIn(head, vocab, "%s: unknown chip text %r" % (mr, txt))


class SitemapAndLlms(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8") as fh:
            self.xml = fh.read()

    def entry(self, path):
        m = re.search(r"<url>\s*<loc>%s%s</loc>(.*?)</url>" % (re.escape(SITE), re.escape(path)), self.xml, re.S)
        self.assertIsNotNone(m, "%s missing from sitemap.xml" % path)
        return m.group(1)

    def test_xhtml_namespace_declared(self):
        self.assertIn('xmlns:xhtml="http://www.w3.org/1999/xhtml"', self.xml)

    def test_all_ten_urls_present_with_reciprocal_alternates_and_lastmod(self):
        for en, mr in i18n.PAIRS:
            want = ['<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, u) for l, u in i18n.alternates(en)]
            for path in (en, mr):
                body = self.entry(path)
                for w in want:
                    self.assertIn(w, body, path)
                self.assertRegex(body, r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", path)

    def test_sitemap_is_well_formed(self):
        import xml.dom.minidom
        xml.dom.minidom.parseString(self.xml.encode("utf-8"))

    def test_llms_files_list_the_marathi_pages(self):
        for name in ("llms.txt", "llms-full.txt"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                t = fh.read()
            for mr in i18n.MR_PATHS:
                self.assertIn(SITE + mr, t, "%s missing %s" % (name, mr))


if __name__ == "__main__":
    unittest.main()

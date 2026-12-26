"""PR D4: the Hindi layer (/hi/). Built to mirror /mr/; noindex, hreflang-free and unlinked from the switcher until
data/site-config.json > i18n.hindiIndexable is set after a native-speaker proofread."""
import html as htmllib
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
sys.path.insert(0, HERE)

import themefonts  # noqa: E402
from nt import i18n  # noqa: E402

SITE = "https://nashiktourism.com"


def read(path):
    return open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8").read()


def head(h):
    return h[:h.index("</head>")]


def alternates(h):
    return re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"\s*/>', head(h))


@unittest.skipIf(i18n.hindi_live(), "the Hindi layer is published (i18n.hindiIndexable is true); see class Published")
class AwaitingProofread(unittest.TestCase):
    def test_flag_is_off_in_the_repo(self):
        self.assertFalse(i18n.hindi_live(), "flip i18n.hindiIndexable only after a native speaker has proofread /hi/")

    def test_five_pages_exist_noindex_with_lang_hi_and_self_canonical(self):
        self.assertEqual(len(i18n.HI_PATHS), 5)
        for p in i18n.HI_PATHS:
            h = read(p)
            self.assertIn('<html lang="hi">', h)
            self.assertIn('content="hi_IN"', h)
            self.assertIn('<meta name="robots" content="noindex, follow"', h)
            self.assertEqual(re.findall(r'<link rel="canonical" href="([^"]+)"', head(h)), [SITE + p])
            self.assertEqual(alternates(h), [], "a noindex Hindi page carries no hreflang: " + p)
            themefonts.assert_devanagari_ready(self, h, p)
            self.assertIn('"inLanguage": "hi"', h)

    def test_not_in_sitemap_llms_or_the_other_languages_hreflang(self):
        xml = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
        llms = open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read() + open(os.path.join(ROOT, "llms-full.txt"), encoding="utf-8").read()
        for p in i18n.HI_PATHS:
            self.assertNotIn(SITE + p, xml)
            self.assertNotIn(SITE + p, llms)
        self.assertNotIn('hreflang="hi"', xml)
        for cl in i18n.CLUSTERS:
            for p in (cl["en"], cl["mr"]):
                self.assertNotIn('hreflang="hi"', read(p), p)
                self.assertNotIn("/hi/", re.sub(r'<script.*?</script>', "", read(p), flags=re.S).split("<main")[0] + "".join(re.findall(r'class="lang-toggle.*?</div>', read(p), re.S)), p)

    def test_english_and_marathi_switchers_do_not_offer_hindi_yet(self):
        for cl in i18n.CLUSTERS:
            for p in (cl["en"], cl["mr"]):
                sw = re.search(r'class="lang-toggle".*?</div>', read(p), re.S).group(0)
                self.assertNotIn("हिन्दी", sw, p)

    def test_hindi_pages_show_all_three_languages(self):
        for cl in i18n.CLUSTERS:
            sw = re.search(r'class="lang-toggle".*?</div>', read(cl["hi"]), re.S).group(0)
            for href in (cl["en"], cl["mr"]):
                self.assertIn('href="%s"' % href, sw)
            self.assertIn('aria-current="true" lang="hi"', sw)



class IndexNow(unittest.TestCase):
    def test_indexnow_never_submits_a_noindex_page(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("indexnow", os.path.join(TOOLS, "indexnow.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        paths = ["nashiktourism/kumbh-mela-2027/stay-directory/index.html"]   # noindex until it has 5 listings
        fake = mock.Mock(stdout="\n".join(paths))
        with mock.patch("subprocess.run", return_value=fake):
            self.assertEqual(m.changed_urls("HEAD~1"), [])


class WhenPublished(unittest.TestCase):
    def test_flipping_the_flag_gives_four_reciprocal_alternates_and_the_switcher(self):
        with mock.patch.object(i18n, "hindi_live", lambda: True):
            for cl in i18n.CLUSTERS:
                want = [("en", SITE + cl["en"]), ("mr", SITE + cl["mr"]), ("hi", SITE + cl["hi"]), ("x-default", SITE + cl["en"])]
                for p in (cl["en"], cl["mr"], cl["hi"]):
                    self.assertEqual(i18n.alternates(p), want)
                self.assertEqual([l for l, _ in i18n.lang_links(cl["en"])], ["en", "mr", "hi"])
                self.assertEqual(i18n.lang_links("/about/"), [])


@unittest.skipUnless(i18n.hindi_live(), "the Hindi layer is not published yet")
class Published(unittest.TestCase):
    """With i18n.hindiIndexable true: indexable, four reciprocal alternates, in the sitemap and llms.txt, offered in the switcher."""

    def test_pages_are_indexable_with_identical_reciprocal_alternates(self):
        for cl in i18n.CLUSTERS:
            want = [("en", SITE + cl["en"]), ("mr", SITE + cl["mr"]), ("hi", SITE + cl["hi"]), ("x-default", SITE + cl["en"])]
            for p in (cl["en"], cl["mr"], cl["hi"]):
                self.assertEqual(sorted(alternates(read(p))), sorted(want), p)
        for p in i18n.HI_PATHS:
            h = read(p)
            self.assertIn('<meta name="robots" content="index, follow, max-image-preview:large"', h)
            self.assertEqual(re.findall(r'<link rel="canonical" href="([^"]+)"', head(h)), [SITE + p])

    def test_sitemap_and_llms_list_them_with_alternates(self):
        xml = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
        llms = open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read()
        for cl in i18n.CLUSTERS:
            m = re.search(r"<loc>%s%s</loc>(.*?)</url>" % (re.escape(SITE), re.escape(cl["hi"])), xml, re.S)
            self.assertIsNotNone(m, cl["hi"])
            self.assertIn('hreflang="hi" href="%s%s"' % (SITE, cl["hi"]), m.group(1))
            self.assertRegex(m.group(1), r"<lastmod>")
            self.assertIn(SITE + cl["hi"], llms)

    def test_switcher_offers_all_three_languages_everywhere(self):
        for cl in i18n.CLUSTERS:
            for p in (cl["en"], cl["mr"], cl["hi"]):
                sw = re.search(r'class="lang-toggle".*?</div>', read(p), re.S).group(0)
                for href in (cl["en"], cl["mr"], cl["hi"]):
                    if href != p:
                        self.assertIn('href="%s"' % href, sw, p)


class HindiContent(unittest.TestCase):
    ALLOWED = {"EN", "NashikTourism.com"}

    def test_devanagari_font_loads(self):          # published or not
        for p in i18n.HI_PATHS:
            themefonts.assert_devanagari_ready(self, read(p), p)

    def text(self, h):
        h = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
        return htmllib.unescape(re.sub(r"<[^>]+>", " ", h[h.index("<header>"):h.rindex("</footer>")]))

    def test_no_english_in_body_nav_or_footer(self):
        for p in i18n.HI_PATHS:
            toks = set(re.findall(r"[A-Za-z][A-Za-z0-9.\-]*", self.text(read(p)))) - self.ALLOWED
            toks = {t for t in toks if not re.fullmatch(r"[a-z.]+\.gov\.in\.?", t)}
            self.assertEqual(toks, set(), "%s: %s" % (p, sorted(toks)))

    def test_aria_labels_are_hindi(self):
        for p in i18n.HI_PATHS:
            for label in re.findall(r'aria-label="([^"]*)"', read(p)):
                self.assertFalse(re.search(r"[A-Za-z]{3,}", label.replace("EN", "")), "%s: %r" % (p, label))

    def test_every_chip_uses_the_hindi_vocabulary(self):
        vocab = set(i18n.STATUS_HI.values()) | {"संपादक का अनुमान — गूगल मैप्स की माप नहीं"}     # + the Sula estimate label (PR E5)
        for p in i18n.HI_PATHS:
            for txt in re.findall(r'<span class="st st-fact st-\w+"><span class="st-i"[^>]*>[^<]*</span>([^<]*)</span>', read(p)):
                head_ = "सत्यापित" if txt.startswith("सत्यापित ") else txt
                self.assertIn(head_, vocab, "%s: %r" % (p, txt))

    def test_labels_are_never_upgraded(self):
        for p in ("/hi/kumbh-mela-e-pass/", "/hi/kumbh-mela-mein-rehne-ki-vyavastha/"):
            h = read(p)
            box = re.search(r'<div class="official-dates">.*?</div>', h, re.S).group(0)
            strip = re.search(r'<div class="kumbh-strip".*?</button></div></div>', h, re.S).group(0)
            self.assertNotIn("st-verified", h.replace(box, "").replace(strip, ""), p)

    def test_dates_come_from_the_facts(self):
        import json
        f = {x["id"]: x for x in json.load(open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8"))["facts"]}
        h = read("/hi/kumbh-mela-2027-snan-tithiyan/")
        for fid in ("kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak"):
            self.assertIn(i18n.hi_date(f[fid]["value"], weekday=True), h)
        self.assertEqual(i18n.hi_date("2027-08-02", weekday=True), "सोमवार, 2 अगस्त 2027")

    def test_each_page_links_to_the_other_four_and_nothing_else_english_but_its_twins_and_the_form(self):
        asset = re.compile(r"\.(webp|png|ico|js|css|json|xml|txt|webmanifest|woff2)$")
        for cl in i18n.CLUSTERS:
            h = read(cl["hi"])
            for other in i18n.HI_PATHS:
                if other != cl["hi"]:
                    self.assertIn('href="%s"' % other, h)
            allowed = {cl["en"], cl["mr"], "/kumbh-mela-2027/plan-my-trip/"}
            for href in set(re.findall(r'href="(/[^"#?]*)', h)):
                if asset.search(href) or href.startswith("/hi/"):
                    continue
                self.assertIn(href, allowed, "%s links outside its own language: %s" % (cl["hi"], href))

    def test_hindi_stay_page_links_to_the_enquiry_form_and_others_do_not(self):
        self.assertIn('href="/kumbh-mela-2027/plan-my-trip/"', read("/hi/kumbh-mela-mein-rehne-ki-vyavastha/"))
        for p in i18n.HI_PATHS:
            if "rehne" not in p:
                self.assertNotIn("plan-my-trip", read(p), p)

    def test_hindi_strip_and_band_are_hindi_and_hub_has_the_countdown(self):
        h = read("/hi/kumbh-mela-2027/")
        self.assertIn("NT-KUMBH-COUNTDOWN", h)
        self.assertIn("अगले अमृत स्नान तक", h)
        strip = re.search(r'<div class="kumbh-strip".*?</button></div></div>', h, re.S).group(0)
        self.assertEqual(re.findall(r"[A-Za-z]{2,}", htmllib.unescape(re.sub(r"<[^>]+>", " ", strip))), [])
        self.assertIn('href="/hi/kumbh-mela-2027/"', strip)

    def test_no_affiliate_links_no_event_markup(self):
        for p in i18n.HI_PATHS:
            h = read(p)
            self.assertNotIn("aff-mark", h)
            self.assertNotIn('"@type": "Event"', h)


if __name__ == "__main__":
    unittest.main()

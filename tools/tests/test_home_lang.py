"""The homepage in Hindi and Marathi (data/home-translations.json -> /godavari/home-lang.json, switched by /godavari/home.js).

Promises: nothing fixed on the page is left untranslated; a translation never outlives its English; it never changes a number, a date,
a link or a status; what comes and goes with data (updates, guide cards, events) may be in English until someone translates it, so
publishing a notice can never break the build.
"""
import importlib.util
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, ".."))
ROOT = os.path.normpath(os.path.join(TOOLS, "..", "nashiktourism"))
sys.path.insert(0, TOOLS)
spec = importlib.util.spec_from_file_location("bhl", os.path.join(TOOLS, "build-home-lang.py"))
bhl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bhl)
from nt import i18n  # noqa: E402

DEVANAGARI = re.compile(r"[\u0900-\u097F]")
SAME_IN_EVERY_LANGUAGE = {"IMD"}


def numbers(s):
    return sorted(re.findall(r"\d+", s))


class Table(unittest.TestCase):
    def setUp(self):
        self.d = bhl.load()
        self.rows = self.d["text"] + self.d["notices"]

    def test_every_row_has_both_languages_in_devanagari_with_ordinary_digits(self):
        for r in self.rows:
            for lang in bhl.LANGS:
                self.assertRegex(r[lang], DEVANAGARI, r["en"])
                self.assertNotRegex(r[lang], r"[०-९]", "the site writes 2027, not २०२७: " + r["en"])
        self.assertEqual(len({r["en"] for r in self.rows}), len(self.rows), "an English text is listed twice")

    def test_no_translation_changes_a_number(self):
        for r in self.rows:
            if re.match(r"^\d(st|nd|rd) ", r["en"]):
                continue                                    # "1st Amrut Snan" is written as a word
            for lang in bhl.LANGS:
                self.assertEqual(numbers(r[lang]), numbers(r["en"]), (r["en"], r[lang]))

    def test_status_words_are_the_ones_the_hindi_and_marathi_pages_use(self):
        for en, key in (("Verified", "verified"), ("Reported by sources", "reported"), ("Sources differ", "disputed"), ("Check before you go", "not_verified")):
            self.assertEqual(self.d["_index"][en]["hi"], i18n.STATUS_HI[key])
            self.assertEqual(self.d["_index"][en]["mr"], i18n.STATUS_MR[key])


class Rules(unittest.TestCase):
    def setUp(self):
        self.d = bhl.load()

    def t(self, s, lang):
        return bhl.translate(s, lang, self.d)

    def test_dates_and_statuses(self):
        self.assertEqual(self.t("Monday 2 August 2027", "hi"), i18n.hi_date("2027-08-02", weekday=True))
        self.assertEqual(self.t("14 Dec 2026", "mr"), i18n.mr_date("2026-12-14"))
        self.assertIn("दोपहर 12:02 बजे", self.t("31 October 2026, 12:02 PM", "hi"))
        self.assertIn("रात्री 12:05", self.t("1 Jan 2027, 12:05 am IST", "mr"))
        self.assertIn("पहाटे 4:30", self.t("1 Jan 2027, 4:30 am IST", "mr"))
        self.assertIn(i18n.STATUS_HI["reported"], self.t("Parking plan: Reported by sources.", "hi"))
        self.assertNotIn(i18n.STATUS_MR["verified"], self.t("Parking plan: Reported by sources.", "mr"))

    def test_edited_or_unknown_english_is_never_given_an_old_translation(self):
        row = self.d["notices"][0]["en"]
        self.assertIsNotNone(self.t(row, "hi"))
        self.assertIsNone(self.t(row.replace("31 January", "28 February"), "hi"))
        self.assertIsNone(self.t(row + " Then it reopens.", "mr"))
        self.assertIsNone(self.t("Verified by someone", "hi"))
        self.assertIsNone(self.t("First Amrut Snan · Something new", "hi"), "no half-translated line")


class BuiltPage(unittest.TestCase):
    def setUp(self):
        self.page = bhl.read_page()
        self.d = bhl.load()
        self.payload, self.missing = bhl.build(self.page, self.d)

    def test_only_data_driven_text_may_wait_for_a_translation(self):
        fixed = [s for s, changing in self.missing if not changing and s not in SAME_IN_EVERY_LANGUAGE]
        self.assertEqual(fixed, [], "add these to data/home-translations.json")
        self.assertGreater(len(self.payload["hi"]["text"]), 200)

    def test_an_unlisted_notice_falls_back_to_english_without_failing(self):
        p = bhl.Page()
        p.feed('<body><img src="x" alt="Ramkund" /><div class="update-list"><h4>A brand new notice</h4></div><p>Search</p></body>')
        p.title = "Ramkund"
        payload, missing = bhl.build(p, self.d)
        self.assertEqual(missing, [("A brand new notice", True)])
        self.assertEqual(set(payload["hi"]["text"]), {"Ramkund", "Search"})

    def test_sentences_with_links_keep_exactly_the_same_links(self):
        with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as fh:
            h = fh.read()
        self.assertEqual(sorted(self.page.blocks), sorted(self.d["blocks"]))
        for b in self.page.blocks:
            en = re.search(r'<(\w+)[^>]*data-t="%s"[^>]*>(.*?)</\1>' % b, h, re.S).group(2)
            for lang in bhl.LANGS:
                t = self.d["blocks"][b][lang]
                self.assertEqual(sorted(re.findall(r'href="([^"]+)"', t)), sorted(re.findall(r'href="([^"]+)"', en)), (b, lang))
                self.assertEqual(set(re.findall(r"</?(\w+)", t)), set(re.findall(r"</?(\w+)", en)), (b, lang))

    def test_links_go_to_pages_and_sections_that_exist(self):
        for lang in bhl.LANGS:
            links = self.payload[lang]["links"]
            if lang == "mr" or i18n.hindi_live():
                self.assertEqual(links["/kumbh-mela-2027/"], (i18n.EN_TO_HI if lang == "hi" else i18n.EN_TO_MR)["/kumbh-mela-2027/"])
            for en, to in links.items():
                path, _, frag = to.partition("#")
                f = os.path.join(ROOT, path.strip("/"), "index.html")
                self.assertTrue(os.path.isfile(f), to)
                if frag:
                    self.assertIn('id="%s"' % frag, open(f, encoding="utf-8").read(), to)

    def test_the_file_is_loaded_only_on_demand(self):
        with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as fh:
            self.assertNotIn("home-lang.json", fh.read())
        with open(bhl.OUT, encoding="utf-8") as fh:
            self.assertEqual(set(json.load(fh)), {"hi", "mr"})


if __name__ == "__main__":
    unittest.main()

"""The painted map (/kumbh-mela-2027/map/): it says what the site's own records say, before, during and after a notice or a bathing day;
nothing that is sold or private is in the public folder; and every picture, link and translation it can ask for exists."""
import copy
import html as htmllib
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

from nt import store  # noqa: E402
from nt.paths import STANDALONE  # noqa: E402

spec = importlib.util.spec_from_file_location("build_kumbh_map", os.path.join(TOOLS, "build-kumbh-map.py"))
km = importlib.util.module_from_spec(spec)
spec.loader.exec_module(km)

FOLDER = os.path.join(ROOT, km.PATH.strip("/"))


def read(path):
    with open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8") as fh:
        return fh.read()


def with_data(name, change):
    """Every store.load(name) gives a changed copy of the real data."""
    real = store.load
    data = copy.deepcopy(real(name))
    change(data)
    return mock.patch.object(store, "load", lambda n, *a, **k: data if n == name else real(n, *a, **k))


def fact(data, fid):
    return next(f for f in data["facts"] if f["id"] == fid)


class SaysWhatTheRecordsSay(unittest.TestCase):
    def test_bathing_dates_are_the_facts(self):
        facts = {f["id"]: f for f in store.load("facts")["facts"]}
        got = km.days(facts)
        self.assertEqual([d[4] for d in got], [facts[i]["value"] for i, _n, _w in km.SNANS])
        for d, (fid, _n, where) in zip(got, km.SNANS):
            self.assertIn(d[1], facts[fid]["display"], "weekday")
            self.assertEqual(d[3], where)
        self.assertIn("DAYS=%s" % km.js(got), read(km.PATH))

    def test_a_date_that_is_no_longer_certain_is_left_out(self):
        for status in ("not_verified", "disputed"):
            data = copy.deepcopy(store.load("facts"))
            fact(data, "kumbh.snan.2")["status"] = status
            got = km.days({f["id"]: f for f in data["facts"]})
            self.assertEqual(len(got), len(km.SNANS) - 1)
            self.assertNotIn("Second Amrut Snan", [d[2] for d in got])

    def test_parking_is_the_same_as_the_route_finder_in_the_parking_guide(self):
        """Same roads, same places. Only the punctuation differs: 'Moh (1); Chincholi (2)' there, 'Moh (1) or Chincholi (2)' here."""
        words = lambda t: re.sub(r"[^a-z0-9/]+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", t)).lower().replace(" and ", " ").replace(" or ", " ")).split()  # noqa: E731
        rows = re.findall(r"<tr[^>]*data-tags=\"(nashik|trimbakeshwar)\"[^>]*>(.*?)</tr>", read("/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/"), re.S)
        guide = [(town, [words(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", body, re.S)]) for town, body in rows]
        roads = km.data()["parking"]["roads"]
        self.assertEqual(len(guide), len(roads))
        for (town, cells), r in zip(guide, roads):
            with self.subTest(road=r["road"], town=town):
                self.assertEqual(town[0], r["town"])
                self.assertEqual(sorted(w for w in cells[0] if w != "via"), sorted([w for w in words(r["road"]) if w != "via"] + [town]))
                if r["outer"]:
                    self.assertEqual(cells[1], words(r["outer"]))
                else:
                    self.assertEqual(cells[1][:2], ["none", "listed"])
                self.assertEqual(cells[2][:len(words(r["inner"]))], words(r["inner"]))
                self.assertEqual(cells[3], words(r["ghat"]) if r["ghat"] else ["not", "announced"])

    def test_every_road_has_its_signs_on_the_painting_and_the_neighbours_point_at_real_roads(self):
        src = open(os.path.join(km.SRC, "page.html"), encoding="utf-8").read()
        block = re.search(r"RG=\{(.*?)\},\nR=ROADS", src, re.S).group(1)
        self.assertEqual(re.findall(r"'([a-z-]+)':\['", block), [r["id"] for r in km.data()["parking"]["roads"]])
        for r in km.data()["parking"]["roads"]:
            spot = re.search(r"'%s':\['\w+',(.)" % r["id"], block).group(1)
            self.assertEqual(spot != "0", bool(r["ghat"]), "%s: a listed ghat needs a place on the painting, and only a listed one" % r["id"])

    def test_the_day_the_parking_page_was_read_is_the_fact(self):
        read_on = fact(store.load("facts"), "kumbh.parking.official")["lastCheckedAt"][:10]
        self.assertIn('READ="%s"' % read_on, read(km.PATH))

    def test_helplines_come_from_the_fact_and_a_dropped_number_stops_the_build(self):
        def drop(data):
            f = fact(data, km.HELPLINES)
            f["display"] = f["display"].replace("1098", "")
        self.assertIn('CALLS=[["108"', read(km.PATH))
        with with_data("facts", drop), self.assertRaises(SystemExit):
            km.build()


class TempleNotice(unittest.TestCase):
    """before, while and after the update is live. The browser makes the same choice from 'until' (tools/qa/kumbh-map.js)."""
    def setUp(self):
        self.n = km.data()["templeNotice"]
        self.u = next(u for u in store.load("updates")["updates"] if u["id"] == self.n["updateId"])

    def at(self, day):
        return km.temple_notice(store.parse_dt(day))

    def test_before_during_and_after(self):
        published, expires = store.parse_dt(self.u["publishedAt"]), store.parse_dt(self.u["expiresAt"])
        self.assertEqual(self.at("2026-12-01")["until"], 0)
        for t in (published, "2027-01-31T23:59:00+05:30"):
            got = km.temple_notice(t if not isinstance(t, str) else store.parse_dt(t))
            self.assertEqual((got["until"], got["now"]), (int(expires.timestamp() * 1000), self.n["now"]))
        for day in ("2027-02-01", "2027-02-03"):               # the closure ran through 31 January
            after = self.at(day)
            self.assertEqual((after["until"], after["now"]), (0, ""), day)
        self.assertIn("Check", after["then"])

    def test_the_words_match_the_update_and_never_say_open(self):
        until = re.search(r"until (\d+ \w+ \d{4})", self.u["title"]).group(1)
        self.assertIn(until, self.n["now"])
        for t in (self.n["now"], self.n["then"]):
            self.assertNotRegex(t.lower(), r"\bopen|reopen")

    def test_a_replaced_or_withdrawn_update_takes_the_old_words_away(self):
        def withdraw(data):
            next(u for u in data["updates"] if u["id"] == self.n["updateId"])["contentStatus"] = "archived"
        with with_data("updates", withdraw):
            self.assertEqual(self.at("2026-12-23")["now"], "")


class NothingSoldNothingPrivate(unittest.TestCase):
    def test_the_public_page_has_no_payment_and_no_preview_code(self):
        h = read(km.PATH)
        for word in ("₹", "UPI", "/api/poster", "payee", "window.claude", "design preview", "//#if", "//#else", "@@"):
            self.assertNotIn(word, h)
        for lang in ("mr", "hi"):
            t = open(os.path.join(FOLDER, "lang", lang + ".json"), encoding="utf-8").read()
            self.assertNotRegex(t, "₹|UPI")

    def test_no_payment_file_is_in_the_web_folder(self):
        for dp, _d, files in os.walk(ROOT):
            for f in files:
                self.assertNotRegex(f.lower(), r"^payee|upi-?qr", os.path.join(dp, f))

    def test_the_paid_parts_are_kept_for_later_in_the_preview_only(self):
        page, _lang = km.build(preview=True)
        self.assertIn("/api/poster/", page)
        self.assertNotIn("//#", page.split("<script>")[-1].replace("https://", ""))


class EverythingItAsksForExists(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.h = read(km.PATH)
        cls.mr, cls.hi = [json.load(open(os.path.join(FOLDER, "lang", x + ".json"), encoding="utf-8")) for x in ("mr", "hi")]

    def pic(self, name):
        self.assertTrue(os.path.isfile(os.path.join(FOLDER, "img", name)), name)

    def test_pictures(self):
        for name in set(re.findall(r"img/([\w-]+\.(?:webp|jpg|json))", self.h)):
            self.pic(name)
        rows = re.findall(r"^\w+:\['[^']+','[^']+',-?\d+,-?\d+,'([\w-]+)',", self.h, re.M)
        self.assertGreater(len(rows), 60)
        for k in set(rows) | {"procession", "road"}:
            self.pic("t-%s.webp" % k)
        for k in re.findall(r"(\w+):\['", re.search(r"FT=\{(.*?)\},FK=", self.h, re.S).group(1)):
            self.pic("f-%s.webp" % k)
        for t in "hndepq":                                             # city, district and Panchavati, by day and in the evening
            for r in range(4):
                for c in range(4):
                    self.pic("%s%d%d.webp" % (t, r, c))
        for k in ("nm", "em", "qm", "dm", "pm", "walker", "walker-w", "pilgrim", "pilgrim-w", "face-m", "face-w"):
            self.pic(k + ".webp")
        for k in ("lights", "lights-pan"):
            self.pic(k + ".json")

    def test_every_link_to_the_site_goes_to_a_page(self):
        paths = {"/blog/" + p for p in re.findall(r"B\+'([^']+)'", self.h)} | set(re.findall(r"(?:\bS\+'|\$\{S\}|href=\")(/[a-z][^'\"`#$]*/)", self.h))
        paths |= {"/blog/%s/" % s for s in re.findall(r"'([a-z0-9]+(?:-[a-z0-9]+){2,})'\]", re.search(r"FT=\{(.*?)\},FK=", self.h, re.S).group(1))}
        paths |= {"/transport/" + p for p in re.findall(r"\bT\+'([^']+)'", self.h)}
        self.assertGreater(len(paths), 45)
        for p in sorted(paths):
            self.assertTrue(os.path.isfile(os.path.join(ROOT, p.strip("/"), "index.html")), p)

    def test_every_sentence_has_marathi_and_hindi(self):
        self.assertEqual(set(self.mr), set(self.hi))
        script = self.h[self.h.rindex("const $=i=>"):]
        names = set(re.findall(r"^\w+:\['([^']+)','", script, re.M))
        said = set(re.findall(r"""(?<![\w$])_\('((?:[^'\\]|\\.)+)'""", script))
        self.assertGreater(len(said), 150)
        self.assertEqual(sorted(t for t in said if t not in self.mr and t not in names), [])
        for d in (self.mr, self.hi):
            for en, t in d.items():
                self.assertTrue(t.strip(), en)
                self.assertEqual(sorted(re.findall(r"\{\d\}|</?\w+>", en)), sorted(re.findall(r"\{\d\}|</?\w+>", t)), en)

    def test_an_untranslated_road_stops_the_build(self):
        with with_data("kumbh-map", lambda d: d["parking"]["roads"][0].update(outer="A new parking")), self.assertRaises(SystemExit):
            km.build()


class APageOfTheSite(unittest.TestCase):
    def test_it_stands_alone_but_leads_back(self):
        h = read(km.PATH)
        self.assertEqual(STANDALONE, (km.PATH,))
        self.assertNotIn("<footer>", h)
        for p in ("/kumbh-mela-2027/", "/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/", "/privacy/#map", "/privacy/#analytics-choices"):
            self.assertIn(p, h)
        self.assertIn("data-privacy-choices", h)
        self.assertIn('id="map"', read("/privacy/"))

    def test_the_hub_and_the_homepage_lead_to_it(self):
        for p in ("/kumbh-mela-2027/", "/"):
            self.assertIn('href="%s"' % km.PATH, read(p))

    def test_plain_html_says_the_same_for_readers_without_javascript(self):
        static = re.search(r'<div id="static">(.*?)\n</div>', read(km.PATH), re.S).group(1)
        text = htmllib.unescape(re.sub(r"<[^>]+>", "", static))
        for r in km.data()["parking"]["roads"]:
            self.assertIn(r["inner"], text)
        for w in ("Ramkund", "Kushavarta", "Kalaram Temple", "112", "Dugarwadi waterfall"):
            self.assertIn(w, text)
        self.assertIn("The forest department stopped visitors", text)
        self.assertGreater(static.count("<li>"), 65)

    def test_the_host_does_not_switch_off_location_or_compass(self):
        headers = open(os.path.join(ROOT, "_headers"), encoding="utf-8").read().lower()
        self.assertNotRegex(headers, r"permissions-policy|feature-policy")


if __name__ == "__main__":
    unittest.main()

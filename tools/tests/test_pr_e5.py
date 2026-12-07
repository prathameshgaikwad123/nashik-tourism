"""PR E5: the Shirdi and Sula figures live in data/distances.json only, and every page that shows them reads them from there."""
import json
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
ROOT = os.path.join(REPO, "nashiktourism")
D = json.load(open(os.path.join(REPO, "data", "distances.json"), encoding="utf-8"))
H = D["headline"]
ROW = {r["id"]: r for r in D["rows"]}


def read(path):
    return open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8").read()


def variants(figure):
    """'100–110' also as '100&ndash;110', '100-110' and '100 to 110', so a hard-coded copy cannot hide behind the dash."""
    a, b = re.split(r"[–-]", figure)
    return [figure, "%s&ndash;%s" % (a, b), "%s-%s" % (a, b), "%s to %s" % (a, b)]


FIGURES = {"shirdi km": H["shirdiKm"], "shirdi time": H["shirdiTime"].split(" ")[0], "shirdi busy time": H["shirdiTimeBusy"].split(" ")[0],
           "sula km": H["sulaKm"], "sula time": H["sulaTime"].split(" ")[0]}


class NoHardCodedDistances(unittest.TestCase):
    """Fails if a Shirdi or Sula distance or time is typed into a template, generator or other data file instead of read from distances.json."""

    def files(self):
        for base in ("tools", "data"):
            for dp, _d, fs in os.walk(os.path.join(REPO, base)):
                if os.sep + "tests" in dp or "__pycache__" in dp or os.sep + "pipeline" in dp or os.sep + "state" in dp:
                    continue
                for f in fs:
                    full = os.path.join(dp, f)
                    if f.endswith(".py") or (base == "data" and f.endswith(".json") and f not in ("distances.json", "changelog.json", "redirects.json")):
                        yield full

    def test_no_template_types_a_shirdi_or_sula_figure(self):
        bad = []
        for full in self.files():
            txt = open(full, encoding="utf-8").read()
            for label, fig in FIGURES.items():
                for v in variants(fig):
                    for m in re.finditer(re.escape(v), txt):
                        near = txt[max(0, m.start() - 12):m.end() + 14]
                        wide = txt[max(0, m.start() - 400):m.end() + 400].lower()
                        about_these_routes = any(w in wide for w in ("shirdi", "sula", "शिर्डी", "सुला"))
                        if about_these_routes and (re.search(r"km|किमी|कि\.मी|minute|hour|मिनि|घंटे|तास|min\b|hr\b", near) or "headline" in near):
                            bad.append("%s: %r (%s)" % (os.path.relpath(full, REPO), v, label))
        self.assertEqual(bad, [], "distance strings hard-coded outside data/distances.json")

    def test_the_guard_itself_catches_a_hard_coded_figure(self):
        sample = 'x = "About %s km by road"' % H["shirdiKm"]
        self.assertTrue(re.search(re.escape(H["shirdiKm"]) + r".{0,14}km", sample))


class ShirdiRow(unittest.TestCase):
    def test_reported_with_source_dates_and_other_figures(self):
        r = ROW["shirdi"]
        self.assertEqual((r["status"], r["timeStatus"]), ("reported", "reported"))
        self.assertNotIn("verifiedBy", r)
        self.assertEqual((r["sourceDate"], r["accessedOn"]), ("2026-10-04", "2026-12-07"))
        self.assertEqual(r["sources"][0]["url"], "https://samruddhicabs.com/blog/shirdi-to-trimbakeshwar-distance-route-travel-time")
        self.assertEqual(len(r["otherFigures"]), 3)

    def test_figure_appears_wherever_the_row_is_shown(self):
        for path in ("/transport/shirdi-to-trimbakeshwar/", "/blog/trimbakeshwar-to-nashik-distance-route/"):
            self.assertIn(H["shirdiKm"], read(path), path)
        for path in ("/hi/trimbakeshwar-se-nashik-doori/", "/mr/trimbakeshwar-te-nashik-antar/"):
            h = read(path)
            self.assertIn(H["shirdiKm"], h, path)
            self.assertNotIn("76–125", h, path)

    def test_old_disagreement_headline_is_gone_from_the_lead_places(self):
        h = read("/transport/shirdi-to-trimbakeshwar/")
        title = re.search(r"<title>(.*?)</title>", h).group(1)
        self.assertNotIn("disagree", title.lower())
        kumbh = read("/kumbh-mela-2027/")
        self.assertNotIn("Published distances disagree", kumbh)


class SulaRow(unittest.TestCase):
    LABEL = "Editor's estimate — not a Google Maps measurement"

    def test_label_not_verified_no_source_and_a_live_traffic_link(self):
        r = ROW["sula"]
        self.assertEqual(r["label"], self.LABEL)
        self.assertEqual((r["status"], r["timeStatus"]), ("not_verified", "not_verified"))
        self.assertEqual(r["sources"], [])
        self.assertTrue(r["liveMapUrl"].startswith("https://www.google.com/maps/dir/?api=1&"))
        self.assertNotIn("key=", r["liveMapUrl"])           # a plain link, no API key

    def test_page_and_matrix_show_figure_label_and_link(self):
        import html
        for path in ("/transport/trimbakeshwar-to-sula-vineyards/", "/blog/trimbakeshwar-to-nashik-distance-route/"):
            h = html.unescape(read(path))
            self.assertIn(H["sulaKm"], h, path)
            self.assertIn(self.LABEL, h, path)
            self.assertIn("Check live traffic on Google Maps" if "blog" in path else "check live traffic on Google Maps", h, path)
        page = read("/transport/trimbakeshwar-to-sula-vineyards/")
        page_ = re.sub(r'<div class="kumbh-strip".*?</button></div></div>', "", page, flags=re.S)
        self.assertNotIn("st-verified", re.sub(r"<!-- BEGIN:NT-KUMBH-BLOCK -->.*?<!-- END:NT-KUMBH-BLOCK -->", "", page_, flags=re.S))
        desc = html.unescape(re.search(r'name="description" content="([^"]*)"', page).group(1))
        self.assertLessEqual(len(desc), 155)
        self.assertLessEqual(len(re.search(r"<title>(.*?)</title>", page).group(1)), 60)

    def test_hindi_and_marathi_carry_the_label(self):
        self.assertIn("संपादक का अनुमान", read("/hi/trimbakeshwar-se-nashik-doori/"))
        self.assertIn("संपादकाचा अंदाज", read("/mr/trimbakeshwar-te-nashik-antar/"))


if __name__ == "__main__":
    unittest.main()

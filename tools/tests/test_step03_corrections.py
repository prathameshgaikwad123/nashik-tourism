"""Step 03 review corrections: the Parvakal Muhurat counts are quoted correctly everywhere, the Marathi and Hindi snan pages use the same
calendar data as the English page, the parking and senior guides no longer contradict the Authority's published parking page, the closure
notice reaches the Sula route and the Ramkund guide, and the paired guides link to each other. Facts stay Reported until a named editor signs."""
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
ROOT = os.path.join(REPO, "nashiktourism")
sys.path.insert(0, os.path.join(REPO, "tools"))

from nt import kumbhcal  # noqa: E402

SNAN = "blog/kumbh-mela-2027-all-snan-dates"
MR = "mr/kumbhmela-2027-snan-tarkha"
HI = "hi/kumbh-mela-2027-snan-tithiyan"


def page(rel):
    with open(os.path.join(ROOT, rel, "index.html"), encoding="utf-8") as fh:
        return fh.read()


def visible(h):
    h = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))


class Calendar(unittest.TestCase):
    def test_counts_match_the_authority_and_the_overlap_is_stated(self):
        cal = kumbhcal.load()
        st = kumbhcal.stats(cal)
        self.assertEqual((st["n"], st["t"]), (cal["officialCounts"]["nashik"], cal["officialCounts"]["trimbakeshwar"]))
        self.assertEqual((st["n"], st["t"], st["entries"], st["different"], len(st["both"])), (65, 41, 106, 98, 8))
        self.assertEqual(len(st["amrut_listed"]), 3)

    def test_the_calendar_fact_stays_reported_and_unsigned(self):
        with open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8") as fh:
            facts = {f["id"]: f for f in json.load(fh)["facts"]}
        for fid in ("kumbh.snan.parvakal", "kumbh.portal.status", "kumbh.parking.official", "kumbh.sadhugram.locations"):
            self.assertIn(facts[fid]["status"], ("reported", "not_verified"), fid)
            self.assertFalse(facts[fid].get("verifiedBy"), fid)

    def test_nobody_calls_the_entries_106_days(self):
        bad = re.compile(r"106 (additional|further|unique|separate|different|more|bathing)|106 (अतिरिक्त|वेगळे|अलग)|additional bathing days", re.I)
        for rel in (SNAN, MR, HI, "kumbh-mela-2027"):
            with self.subTest(page=rel):
                t = visible(page(rel))
                for m in bad.finditer(t):
                    ctx = t[max(0, m.start() - 40):m.end() + 40]
                    self.assertRegex(ctx, r"not|नव्हेत|नहीं", "%s: %r" % (rel, ctx))

    def test_marathi_and_hindi_pages_list_every_entry_from_the_same_data(self):
        cal = kumbhcal.load()
        n_days = len(cal["nashik"]) + len(cal["trimbakeshwar"])
        for rel in (MR, HI):
            with self.subTest(page=rel):
                h = page(rel)
                m = re.search(r'<table class="key-facts parvakal-table">.*?</table>', h, re.S)
                self.assertIsNotNone(m, "no Parvakal table")
                cells = re.findall(r"<td>(.*?)</td>", m.group(0))
                days = [x for c in cells for x in re.findall(r"\d+", re.sub(r"<[^>]+>", " ", c))]
                self.assertEqual(len(days), n_days)
                self.assertIn("65", visible(h))
                for old in ("स्नान के सभी दिनों की सूची घोषित नहीं हुई है", "स्नान के सभी दिनों की पूरी सूची", "स्नानाच्या सर्व दिवसांची यादी जाहीर झालेली नाही", "संपूर्ण यादी मात्र जाहीर झालेली नाही"):
                    self.assertNotIn(old, visible(h))
                self.assertIn('id="parvakal-muhurat"', h)

    def test_stale_other_days_not_announced_statements_are_gone(self):
        self.assertNotIn("इतर स्नानाचे दिवस अजून जाहीर झालेले नाहीत", visible(page(MR)))
        self.assertNotIn("स्नान के अन्य दिन अभी घोषित नहीं हुए हैं", visible(page(HI)))
        self.assertNotIn("Other bathing days not announced", page(SNAN))

    def test_the_marathi_and_hindi_structured_dates_follow_the_edit_but_not_the_verification_date(self):
        for rel, ver in ((MR, "2026-11-30"), (HI, "2026-12-01")):
            h = page(rel)
            self.assertIn('"dateModified": "2026-12-15"', h)
            self.assertIn('<time datetime="%s">' % ver, h, "the visible byline keeps the verification date")


class KeyDates(unittest.TestCase):
    """The dates guide once listed about thirty 'unconfirmed' festival rows; several were two weeks out. Only verified facts may be listed."""

    def test_the_key_dates_table_holds_only_dates_from_verified_facts(self):
        import datetime as dt
        with open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8") as fh:
            facts = json.load(fh)["facts"]
        known = {d for f in facts if f["id"].startswith("kumbh.") and f["status"] == "verified"
                 for d in re.findall(r"\d{4}-\d{2}-\d{2}", str(f.get("value")))}
        table = re.search(r'<table class="snan-table">.*?</table>', page(SNAN), re.S).group(0)
        rows = [[visible(c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)] for r in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S)]
        rows = [r for r in rows if r]
        self.assertGreaterEqual(len(rows), 6)
        for r in rows:
            with self.subTest(row=r[0]):
                d = dt.datetime.strptime(r[0], "%d %b %Y")
                self.assertIn(d.date().isoformat(), known)
                self.assertEqual(d.strftime("%A"), r[1])
        self.assertNotIn("unconfirmed", visible(table))


class Parking(unittest.TestCase):
    STALE = ("No official parking or traffic plan for the Mela has been located", "The names and map of the parking locations",
             "locations have not been published", "have not been named in the reports we read")

    def test_parking_guide_separates_published_from_pending(self):
        h = page("blog/nashik-kumbh-mela-2027-parking-shuttle-bus")
        t = visible(h)
        for s in self.STALE:
            self.assertNotIn(s, t)
        self.assertIn("directions-to-ghats-and-parking", h)
        self.assertIn("Published by the Authority", t)
        self.assertIn("Still pending", t)
        self.assertIn("Press-reported only", t)
        self.assertIn("shuttle timings", t.lower())

    def test_senior_guide_matches_the_authority_page(self):
        t = visible(page("blog/nashik-kumbh-mela-for-senior-citizens-2027"))
        self.assertNotIn("No official parking or traffic plan for the Mela has been located", t)
        self.assertIn("park-and-ride", t)
        self.assertNotIn("the location of medical camps", t)

    def test_sadhugram_and_naga_sadhu_guides_cite_the_authority_proposal(self):
        for rel in ("blog/sadhugram-nashik-kumbh-mela-2027-visitor-guide", "blog/naga-sadhus-kumbh-mela-nashik-2027"):
            t = visible(page(rel))
            self.assertIn("Tapovan", t, rel)
            self.assertRegex(t, r"proposes|proposed", rel)


class Alerts(unittest.TestCase):
    def test_closure_notice_reaches_the_sula_route_and_the_ramkund_guide_once(self):
        from test_site_alert import require_live_or_skip      # the notice exists only while its update is live; see there
        require_live_or_skip(self)
        for rel in ("transport/trimbakeshwar-to-sula-vineyards", "blog/ramkund-ghat-nashik-guide"):
            h = page(rel)
            self.assertEqual(h.count("<!-- BEGIN:NT-SITE-ALERT -->"), 1, rel)
            self.assertEqual(h.count("<!-- BEGIN:NT-SITE-ALERT-CHIP -->"), 1, rel)


class PairedGuides(unittest.TestCase):
    def test_both_elderly_guides_exist_and_link_to_each_other(self):
        a, b = "kumbh-mela-2027/elderly-children-wheelchair-guide", "blog/nashik-kumbh-mela-for-senior-citizens-2027"
        self.assertIn("/" + b + "/", page(a))
        self.assertIn("/" + a + "/", page(b))
        with open(os.path.join(REPO, "data", "redirects.json"), encoding="utf-8") as fh:
            srcs = {r["from"] for r in json.load(fh)["redirects"]}
        self.assertFalse({"/" + a + "/", "/" + b + "/"} & srcs)

    def test_both_food_guides_exist_and_link_to_each_other(self):
        a, b = "blog/nashik-misal-pav-food-guide", "blog/maharashtrian-thali-nashik-food-guide"
        self.assertIn("/" + b + "/", page(a))
        self.assertIn("/" + a + "/", page(b))

    def test_wine_route_is_still_not_redirected(self):
        with open(os.path.join(REPO, "data", "redirects.json"), encoding="utf-8") as fh:
            srcs = {r["from"] for r in json.load(fh)["redirects"]}
        self.assertNotIn("/wine-route", srcs)
        self.assertNotIn("/wine-route/", srcs)
        self.assertIn("/trirashmi-caves", srcs)


class Sources(unittest.TestCase):
    def test_sadhugram_fact_cites_the_working_faq_and_stays_proposed_and_reported(self):
        with open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8") as fh:
            f = {x["id"]: x for x in json.load(fh)["facts"]}["kumbh.sadhugram.locations"]
        self.assertEqual(f["source"]["url"], "https://simhasthamahakumbh.maharashtra.gov.in/faqs")
        self.assertEqual(f["status"], "reported")
        self.assertIn("Proposed", f["value"])
        self.assertFalse(f.get("verifiedBy"))

    def test_no_page_links_the_unavailable_akhada_camp_locations_url(self):
        for dp, _d, files in os.walk(ROOT):
            for n in files:
                if n.endswith(".html"):
                    with open(os.path.join(dp, n), encoding="utf-8") as fh:
                        self.assertNotIn("akhara-camp-locations", fh.read(), os.path.join(dp, n))


if __name__ == "__main__":
    unittest.main()

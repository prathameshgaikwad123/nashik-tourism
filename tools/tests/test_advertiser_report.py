"""Advertiser report (ENG-001). Every number below is SYNTHETIC TEST DATA built in this file; no real analytics are in the repository."""
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))

from nt import advreport, sponsors  # noqa: E402

A, B = "kaal-sarp-pitra-dosh-puja-guide", "kaal-sarp-dosh-types-remedies"

# SYNTHETIC. GA4 writes '#' comment lines first; numbers are invented.
EXPORT = """# ----------------------------------------
# SYNTHETIC TEST EXPORT
# ----------------------------------------

Event name,content_id,placement,link domain,Event count,Total users
sponsor_impression,{a},blog_card,(not set),"1,200",900
sponsor_click,{a},blog_card,(not set),30,28
sponsor_article_view,{a},(not set),(not set),400,350
partner_click,{a},article,trimbakeshwarpandit.org,50,44
sponsor_impression,{b},blog_card,(not set),0,0
sponsor_article_view,{b},(not set),(not set),10,9
partner_click,{b},article,trimbakpurohit.com,3,3
partner_click,{b},article,unexpected.example,1,1
sponsor_impression,not-in-registry,blog_card,(not set),5,5
page_view,(not set),(not set),(not set),99999,5000
Grand total,,,,100000,6000
""".format(a=A, b=B)


class Parse(unittest.TestCase):
    def test_comments_totals_not_set_and_thousands_separators(self):
        rows, has_date = advreport.parse(EXPORT)
        self.assertFalse(has_date)
        self.assertEqual(len(rows), 10)          # the Grand total line is dropped
        r = rows[0]
        self.assertEqual((r["event_name"], r["content_id"], r["event_count"], r["total_users"]), ("sponsor_impression", A, 1200, 900))
        self.assertEqual(r["link_domain"], "")

    def test_a_missing_required_column_is_explained(self):
        with self.assertRaises(advreport.ReportError) as cm:
            advreport.parse("Event name,Event count\nx,1\n")
        self.assertIn("content_id", str(cm.exception))

    def test_nothing_to_parse(self):
        with self.assertRaises(advreport.ReportError):
            advreport.parse("# only comments\n\n")


class Compute(unittest.TestCase):
    def setUp(self):
        rows, has_date = advreport.parse(EXPORT)
        self.res = advreport.compute(rows, has_date, "beecodes")

    def test_counts_and_rates(self):
        a = self.res["content"][A]
        self.assertEqual(a["counts"], {"sponsor_impression": 1200, "sponsor_click": 30, "sponsor_article_view": 400, "partner_click": 50})
        self.assertAlmostEqual(a["card_ctr"], 0.025)
        self.assertAlmostEqual(a["partner_rate"], 0.125)
        self.assertEqual(a["users"]["sponsor_article_view"], 350)

    def test_division_by_zero_is_n_a_not_a_crash(self):
        b = self.res["content"][B]
        self.assertIsNone(b["card_ctr"])
        self.assertEqual(advreport.pct(None), "n/a")

    def test_partner_clicks_split_by_destination_and_unexpected_destination_flagged(self):
        b = self.res["content"][B]
        self.assertEqual(b["partner"], {"trimbakpurohit.com": 3, "unexpected.example": 1})
        self.assertTrue(any("unexpected.example" in w for w in self.res["warnings"]))

    def test_unknown_content_and_other_events_are_reported_not_counted(self):
        self.assertEqual(self.res["unknown"], ["not-in-registry"])
        self.assertNotIn("not-in-registry", self.res["content"])
        self.assertEqual(sum(self.res["content"][A]["counts"].values()), 1200 + 30 + 400 + 50)   # page_view ignored

    def test_unknown_sponsor(self):
        with self.assertRaises(advreport.ReportError):
            advreport.compute([], False, "nobody")

    def test_a_date_split_export_does_not_add_up_users(self):
        csv = "Date,Event name,content_id,Event count,Total users\n20261201,sponsor_article_view,%s,5,4\n20261202,sponsor_article_view,%s,6,5\n" % (A, A)
        rows, has_date = advreport.parse(csv)
        res = advreport.compute(rows, has_date, "beecodes")
        self.assertEqual(res["content"][A]["counts"]["sponsor_article_view"], 11)
        self.assertIsNone(res["content"][A]["users"]["sponsor_article_view"])
        self.assertIn("split by date", advreport.markdown(res, "2026-12"))

    def test_empty_content_is_flagged(self):
        res = advreport.compute(advreport.parse("Event name,content_id,Event count\nsponsor_click,%s,1\n" % A)[0], False, "beecodes")
        self.assertTrue(any(B in w and "no events" in w for w in res["warnings"]))


class Output(unittest.TestCase):
    def setUp(self):
        rows, has_date = advreport.parse(EXPORT)
        self.res = advreport.compute(rows, has_date, "beecodes")

    def test_markdown_has_the_numbers_the_definitions_and_no_commercial_terms(self):
        md = advreport.markdown(self.res, "2026-12")
        self.assertIn("1,200", md)
        self.assertIn("2.5%", md)
        self.assertIn("lower bound", md)
        self.assertIn("Totals only", md)
        for w in ("price", "invoice", "₹", "paid", "revenue", "contract"):
            self.assertNotIn(w, md.lower())

    def test_csv(self):
        text = advreport.csv_text(self.res, "2026-12")
        self.assertEqual(text.splitlines()[0], "period,sponsor_id,content_id,card_impressions,card_clicks,card_click_rate,article_views,partner_clicks,partner_click_rate")
        self.assertIn("2026-12,beecodes,%s,1200,30,0.025,400,50,0.125" % A, text)


class Safety(unittest.TestCase):
    def test_a_tracked_path_inside_the_repo_is_refused_and_an_ignored_or_outside_one_is_not(self):
        self.assertTrue(advreport.inside_repo_and_tracked(os.path.join(REPO, "data", "export.csv")))
        self.assertFalse(advreport.inside_repo_and_tracked(os.path.join(REPO, "reports", "advertisers", "x.csv")))
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(advreport.inside_repo_and_tracked(os.path.join(d, "x.csv")))

    def test_cli_end_to_end_writes_only_to_the_output_folder(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "export.csv")
            with open(src, "w", encoding="utf-8") as fh:
                fh.write(EXPORT)
            out = os.path.join(d, "out")
            r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "advertiser-report.py"), "--sponsor", "beecodes", "--period", "2026-12", "--input", src, "--out", out],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(sorted(os.listdir(out)), ["beecodes-2026-12.csv", "beecodes-2026-12.md"])

    def test_cli_refuses_an_input_that_git_would_track_and_a_bad_period(self):
        py = [sys.executable, "-I", os.path.join(REPO, "tools", "advertiser-report.py")]
        r = subprocess.run(py + ["--sponsor", "beecodes", "--period", "2026-12", "--input", os.path.join(REPO, "data", "sponsors.json")], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("outside Git", r.stderr)
        r = subprocess.run(py + ["--sponsor", "beecodes", "--period", "../x", "--input", "/dev/null"], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)

    def test_no_report_or_export_is_tracked_by_git(self):
        out = subprocess.run(["git", "-C", REPO, "ls-files", "reports"], capture_output=True, text=True).stdout.strip()
        self.assertEqual(out, "", "reports/ must stay out of Git")


class Registry(unittest.TestCase):
    def test_registry_has_only_identifying_fields_no_commercial_ones(self):
        import json
        with open(os.path.join(REPO, "data", "sponsors.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        allowed = {"_about", "sponsors", "id", "name", "placements", "contentId", "path", "partnerDomains", "blogCard"}

        def keys(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    yield k
                    yield from keys(v)
            elif isinstance(o, list):
                for v in o:
                    yield from keys(v)
        self.assertEqual(set(keys(data)) - allowed, set(), "the registry is public: identifiers only, never prices or terms")
        self.assertEqual(sponsors.problems(), [])


if __name__ == "__main__":
    unittest.main()

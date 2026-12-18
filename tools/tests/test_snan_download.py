"""Public calendar file and links must mirror only verified, source-backed dates."""
import copy
import datetime as dt
import importlib.util
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from nt.paths import ROOT, TOOLS  # noqa: E402
from nt import statuslang  # noqa: E402

spec = importlib.util.spec_from_file_location("snan_download", os.path.join(TOOLS, "apply-snan-download.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def page(path):
    with open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8") as fh:
        return fh.read()


def events(ics):
    unfolded = re.sub(r"\r\n[ \t]", "", ics)
    return re.findall(r"BEGIN:VEVENT\r\n(.*?)\r\nEND:VEVENT", unfolded, re.S)


class SnanDownload(unittest.TestCase):
    def setUp(self):
        self.facts = statuslang.facts(mod.IDS)
        self.verified = sorted(mod.verified_dates(self.facts), key=lambda f: (f["value"], f["id"]))

    def test_download_matches_the_verified_facts(self):
        with open(os.path.join(ROOT, mod.FILE.lstrip("/")), "rb") as fh:
            raw = fh.read()
        self.assertEqual(raw.decode("utf-8"), mod.calendar(self.facts))
        self.assertTrue(raw.startswith(b"BEGIN:VCALENDAR\r\n"))
        self.assertTrue(raw.endswith(b"END:VCALENDAR\r\n"))
        self.assertTrue(all(len(line) <= 75 for line in raw.split(b"\r\n")))
        self.assertNotIn(b"\n", raw.replace(b"\r\n", b""))
        entries = events(raw.decode("utf-8"))
        self.assertEqual(len(entries), len(self.verified))
        for entry, f in zip(entries, self.verified):
            start = dt.date.fromisoformat(f["value"])
            end = start + dt.timedelta(days=1)
            self.assertIn("UID:" + f["id"] + "@nashiktourism.com", entry)
            self.assertIn("DTSTART;VALUE=DATE:" + start.strftime("%Y%m%d"), entry)
            self.assertIn("DTEND;VALUE=DATE:" + end.strftime("%Y%m%d"), entry)
            self.assertIn(f["source"]["url"], entry)
            self.assertIn(f["verifiedAt"], entry)
            self.assertIn("do not update automatically", entry)
            self.assertNotIn("DTSTART:", entry)

    def test_status_changes_omit_unverified_dates(self):
        altered = copy.deepcopy(self.facts)
        for f in altered:
            f["status"] = "reported"
        self.assertEqual(events(mod.calendar(altered)), [])
        altered[0]["status"] = "verified"
        if altered[0].get("verifiedAt") and altered[0].get("source", {}).get("url"):
            self.assertEqual(len(events(mod.calendar(altered))), 1)
            self.assertIn(altered[0]["id"], events(mod.calendar(altered))[0])
        for path in (mod.HUB, mod.GUIDE):
            without = mod.apply(page(path), path, 0)
            self.assertNotIn(mod.B, without)
            self.assertNotIn(mod.FILE, without)
            with_one = mod.apply(without, path, 1)
            self.assertIn("Import 1 verified principal date entry", with_one)
            self.assertEqual(mod.apply(with_one, path, 1), with_one)

    def test_download_is_discoverable_and_not_a_booking_or_key_event(self):
        for path in (mod.HUB, mod.GUIDE):
            h = page(path)
            self.assertEqual(h.count(mod.B), 1 if self.verified else 0)
            if self.verified:
                self.assertIn('href="%s" download=' % mod.FILE, h)
                self.assertIn('data-track="snan_calendar_download"', h)
                self.assertIn("not a live subscription", h)
                if path == mod.HUB:
                    self.assertLess(h.index('id="h-dates"'), h.index(mod.B))
                    self.assertLess(h.index(mod.B), h.index('id="h-loc"'))
                else:
                    self.assertLess(h.index('id="the-3-most-important-dates-amrit-snan"'), h.index(mod.B))
                    self.assertLess(h.index(mod.B), h.index('id="authority-parvakal-muhurat-dates"'))
        with open(os.path.join(ROOT, "_headers"), encoding="utf-8") as fh:
            self.assertIn(mod.FILE + "\n  Content-Type: text/calendar; charset=utf-8\n  X-Robots-Tag: noindex", fh.read())
        with open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8") as fh:
            self.assertNotIn(mod.FILE, fh.read())

    def test_accommodation_enquiry_appears_after_area_comparison(self):
        h = page("/blog/where-to-stay-nashik-kumbh-mela/")
        self.assertEqual(h.count('class="trip-cta"'), 1)
        self.assertLess(h.index('id="area-by-area"'), h.index('class="trip-cta"'))
        self.assertLess(h.index('class="trip-cta"'), h.index('id="budget"'))
        self.assertIn('href="/kumbh-mela-2027/plan-my-trip/" data-track="enquiry_cta"', h)


if __name__ == "__main__":
    unittest.main()

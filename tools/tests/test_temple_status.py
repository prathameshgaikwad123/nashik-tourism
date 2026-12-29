"""Is Trimbakeshwar temple open? Checked before, during and after the closure, with fixed times (never the real clock)."""
import datetime as dt
import html
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))

from nt import content, store, temple_status  # noqa: E402

SAYS_OPEN = re.compile(r"(?i)has reopened|is open to devotees|darshan has (started|resumed)(?! again)|^Yes")
OPENED = {"id": "test-reopened", "status": "confirmed", "contentStatus": "published", "approvedBy": "editor", "approvedAt": "2027-02-02",
          "publishedAt": "2027-02-02T09:00:00+05:30", "verifiedAt": "2027-02-02", "expiresAt": "2027-03-15", "sourceUrl": "https://www.trimbakeshwartrust.com/",
          "sourceName": "Temple Trust", "summary": "The Trust says darshan has resumed."}


def at(s):
    return dt.datetime.fromisoformat(s + "+05:30")


class TempleStatus(unittest.TestCase):
    def setUp(self):
        self.cfg = temple_status.config()
        self.ups = content.all_updates()
        self.closure = next(u for u in self.ups if u["id"] == self.cfg["closureUpdateId"])
        self.end = store.parse_dt(self.closure["expiresAt"])
        self.none = dict(self.cfg, reopenedUpdateId=None)
        self.yes = dict(self.cfg, reopenedUpdateId="test-reopened")

    def test_closed_until_the_last_second_then_unconfirmed_never_open(self):
        last = self.end - dt.timedelta(seconds=1)
        during = temple_status.texts(last, self.none, self.ups)
        self.assertEqual(during["state"], "closed")
        self.assertIn(self.closure["title"].partition(" until ")[2], during["faq"], "the last closed day matches the approved notice")
        for when in (self.end, self.end + dt.timedelta(days=1), self.end + dt.timedelta(days=200)):
            after = temple_status.texts(when, self.none, self.ups)
            self.assertEqual(after["state"], "unconfirmed")
            self.assertNotIn("Closed Until", after["title"])
            for k in ("title", "description", "html", "faq"):
                self.assertNotRegex(after[k], SAYS_OPEN)

    def test_before_the_notice_was_published_it_is_not_called_closed(self):
        self.assertNotEqual(temple_status.state(at("2026-12-01T12:00:00"), self.none, self.ups)[0], "closed")

    def test_reopened_only_with_an_approved_confirmed_update(self):
        when = at("2027-02-03T12:00:00")
        self.assertEqual(temple_status.state(when, self.yes, self.ups + [OPENED])[0], "reopened")
        for bad in (dict(OPENED, approvedBy=None), dict(OPENED, status="developing"), dict(OPENED, contentStatus="draft"),
                    dict(OPENED, publishedAt="2027-02-04T09:00:00+05:30")):
            self.assertEqual(temple_status.state(when, self.yes, self.ups + [bad])[0], "unconfirmed")
        self.assertEqual(temple_status.state(when, self.yes, self.ups)[0], "unconfirmed", "an id that names no update changes nothing")

    def test_the_ordinary_guide_returns_after_the_reopening_news_expires(self):
        t = temple_status.texts(at("2027-03-20T12:00:00"), self.yes, self.ups + [OPENED])
        self.assertEqual((t["state"], t["title"]), ("normal", temple_status.GUIDE_TITLE))

    def test_an_extended_closure_moves_the_date_everywhere(self):
        longer = [dict(u, expiresAt="2027-02-16") if u is self.closure else u for u in self.ups]
        t = temple_status.texts(at("2027-02-10T12:00:00"), self.none, longer)
        self.assertEqual(t["state"], "closed")
        self.assertIn("15 Feb 2027", t["title"])
        self.assertIn("15 February 2027", t["faq"])

    def test_every_state_fits_the_search_result(self):
        for when, cfg, ups in ((self.end - dt.timedelta(days=1), self.none, self.ups), (self.end, self.none, self.ups),
                               (at("2027-02-03T12:00:00"), self.yes, self.ups + [OPENED]), (at("2027-03-20T12:00:00"), self.yes, self.ups + [OPENED])):
            t = temple_status.texts(when, cfg, ups)
            self.assertLessEqual(len(t["title"]), 60)
            self.assertLessEqual(len(t["description"]), 155)
            self.assertTrue(t["title"].startswith("Trimbakeshwar Temple"))

    def test_the_built_page_shows_one_consistent_answer(self):
        with open(os.path.join(REPO, "nashiktourism", "discover-nashik", "trimbakeshwar", "index.html"), encoding="utf-8") as fh:
            page = fh.read()
        # The committed page is from the last build, which can be older than a change of state (check-generated.py allows 7 days).
        title = html.unescape(re.search(r"<title>(.*?)</title>", page).group(1))
        built = [t for t in (temple_status.texts(store.now() - dt.timedelta(days=n)) for n in range(8)) if t["title"] == title]
        self.assertTrue(built, "the title is not the answer for any of the last 7 days: " + title)
        self.assertIn(built[0]["html"], page)
        self.assertIn(html.escape(built[0]["faq"]).replace("&#x27;", "'"), html.escape(html.unescape(page)).replace("&#x27;", "'"))
        self.assertIn('id="darshan-pass"', page)


if __name__ == "__main__":
    unittest.main()

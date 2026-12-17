"""Event schema regression tests: free only with evidence, no guessed times or performers."""
import copy
import importlib.util
import os
import sys
import unittest

TOOLS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, TOOLS)
from nt import event_schema, store  # noqa: E402
from nt.paths import SITE  # noqa: E402

spec = importlib.util.spec_from_file_location("build_events", os.path.join(TOOLS, "build-events.py"))
generator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)
CANONICAL = SITE + "/events/"


class EventSchema(unittest.TestCase):
    def setUp(self):
        self.record = copy.deepcopy(store.load("events")["events"][1])
        self.evidence = {
            "free": True, "currency": "INR",
            "sourceUrl": "https://example.org/official-admission",
            "publishedAt": "2026-12-01", "verifiedAt": "2026-12-02",
        }

    def test_current_records_have_valid_schema_and_no_guessed_prices(self):
        for record in store.load("events")["events"]:
            with self.subTest(event=record["id"]):
                node = generator.event_ld(record)
                self.assertIsNotNone(node)
                self.assertNotIn("performer", node)
                self.assertEqual(node["startDate"], event_schema.start_date(record))
                self.assertEqual("offers" in node, event_schema.free_offer(record, CANONICAL) is not None)
                self.assertEqual(event_schema.problems(node, CANONICAL, {record["id"]: record}), [])

    def test_unknown_or_paid_admission_never_generates_offer(self):
        for price in (None, 0, "Free", {"free": True}, {"free": False, "amount": 100},
                      {**self.evidence, "amount": 100}, {**self.evidence, "sourceUrl": None},
                      {**self.evidence, "publishedAt": None}, {**self.evidence, "verifiedAt": None},
                      {**self.evidence, "publishedAt": "2026-02-30"}):
            with self.subTest(price=price):
                node = generator.event_ld({**self.record, "price": price})
                self.assertNotIn("offers", node)

    def test_verified_free_offer_exact_shape(self):
        record = {**self.record, "price": self.evidence}
        node = generator.event_ld(record)
        self.assertEqual(node["offers"], {
            "@type": "Offer", "price": "0", "priceCurrency": "INR",
            "availability": "https://schema.org/InStock",
            "url": CANONICAL, "validFrom": "2026-12-01",
        })
        self.assertEqual(event_schema.problems(node, CANONICAL, {record["id"]: record}), [])
        node["offers"]["price"] = "25"
        self.assertTrue(event_schema.problems(node, CANONICAL, {record["id"]: record}))

    def test_unverified_or_unavailable_event_never_generates_offer(self):
        for status in ("cancelled", "postponed", "completed"):
            node = generator.event_ld({**self.record, "status": status, "price": self.evidence})
            self.assertNotIn("offers", node)
        self.assertIsNone(generator.event_ld({**self.record, "verificationStatus": "reported", "price": self.evidence}))

    def test_date_precision_and_venue_locality(self):
        events = store.load("events")["events"]
        self.assertEqual(generator.event_ld(events[1])["startDate"], "2027-08-02")
        self.assertEqual(generator.event_ld(events[-1])["startDate"], "2028-07-24T15:36:00+05:30")
        self.assertEqual(generator.event_ld(events[4])["location"]["address"]["addressLocality"], "Trimbakeshwar")
        self.assertEqual(
            {p["address"]["addressLocality"] for p in generator.event_ld(events[1])["location"]},
            {"Nashik", "Trimbakeshwar"},
        )

    def test_validator_rejects_invented_time_performer_and_offer(self):
        node = generator.event_ld(self.record)
        node["startDate"] += "T00:00:00+05:30"
        node["performer"] = {"@type": "Person", "name": "Nobody"}
        node["offers"] = {"@type": "Offer", "price": "0"}
        problems = event_schema.problems(node, CANONICAL, {self.record["id"]: self.record})
        self.assertTrue(any("date" in p for p in problems))
        self.assertTrue(any("performer" in p for p in problems))
        self.assertTrue(any("offers" in p for p in problems))


if __name__ == "__main__":
    unittest.main()

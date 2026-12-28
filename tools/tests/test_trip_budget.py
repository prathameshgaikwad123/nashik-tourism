"""The existing trip page includes a local, quote-only calculator; no form or price assertions are duplicated."""
import os
import unittest
from html.parser import HTMLParser

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "nashiktourism")


class Inputs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}
        self.forms = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids[attrs["id"]] = attrs
        if tag == "form":
            self.forms.append(attrs)


class TripBudget(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(ROOT, "kumbh-mela-2027", "plan-my-trip", "index.html"), encoding="utf-8") as fh:
            self.html = fh.read()
        self.parser = Inputs()
        self.parser.feed(self.html)

    def test_no_price_defaults_or_network_form(self):
        ids = self.parser.ids
        self.assertIn("hidden", ids["trip-budget"])
        for key in ("stay", "food", "transport", "extras"):
            self.assertNotIn("value", ids["tb-" + key])
            self.assertNotIn("name", ids["tb-" + key])
            if key != "extras":
                self.assertIn("required", ids["tb-" + key])
        calc = next(f for f in self.parser.forms if f.get("id") == "tripBudgetForm")
        self.assertNotIn("action", calc)
        enquiry = next(f for f in self.parser.forms if f.get("id") == "enquiryForm")
        self.assertTrue(enquiry["action"].startswith("https://formspree.io/"))
        self.assertEqual([f.get("id") for f in self.parser.forms if f.get("role") != "search"], ["tripBudgetForm", "enquiryForm"])
        self.assertIn("Confirmed 2027 Kumbh prices are not available here", self.html)
        self.assertIn("Travel to and from Nashik is not included", self.html)
        self.assertIn('href="#trip-enquiry"', self.html)
        self.assertRegex(self.html, r'<script src="/trip-budget\.js\?v=[0-9a-f]{10}" defer></script>')
        self.assertIn("consent", ids)

    def test_tracking_only_uses_page_path_and_no_storage(self):
        with open(os.path.join(ROOT, "trip-budget.js"), encoding="utf-8") as fh:
            script = fh.read()
        self.assertIn("NTA.track('trip_budget_calculated', { page_path: location.pathname }, { once: 'page' })", script)
        self.assertNotRegex(script, r"\b(?:fetch|localStorage|sessionStorage|XMLHttpRequest|sendBeacon)\b")
        self.assertNotIn("generate_lead", script)
        self.assertNotIn(".submit(", script)


if __name__ == "__main__":
    unittest.main()

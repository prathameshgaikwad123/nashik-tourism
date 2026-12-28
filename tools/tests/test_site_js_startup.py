"""site.js runs on every page: at start-up it must not make the browser lay the page out mid-script or load the date-formatting library.

Measured 28 Dec 2026 on a phone with a 4x slower CPU: 123 ms of start-up work before these rules, 9 ms after.
"""
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_JS = os.path.normpath(os.path.join(HERE, "..", "..", "nashiktourism", "site.js"))


class StartUp(unittest.TestCase):
    def setUp(self):
        with open(SITE_JS, encoding="utf-8") as fh:
            self.js = re.sub(r"(?m)//.*$|/\*.*?\*/", "", fh.read(), flags=0)

    def part(self, name):
        i = self.js.index("(function %s() {" % name)
        return self.js[i:self.js.index("})();", i)]

    def test_no_date_library(self):
        self.assertNotRegex(self.js, r"\bIntl\.|toLocale(Date|Time)?String")
        self.assertIn("(Date.now() + 198e5) / 864e5", self.part("kumbhBar"), "the day in India: UTC+5:30, no daylight saving")

    def test_first_measurements_wait_for_a_frame(self):
        self.assertRegex(self.part("desktopNav"), r"requestAnimationFrame\(onScroll\)")
        self.assertNotRegex(self.part("desktopNav"), r"(?m)^\s*onScroll\(\);")
        self.assertNotRegex(self.part("progress"), r"(?m)^\s*update\(\);")
        self.assertNotIn("getBoundingClientRect", self.part("reveal"))


if __name__ == "__main__":
    unittest.main()

"""PR G8: site-wide checks: pages.dev is noindex, llms.txt lists the sprint pages, no sponsored page is listed."""
import os
import unittest

WEB = os.path.join(os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")), "nashiktourism")


class Sitewide(unittest.TestCase):
    def test_pages_dev_noindex(self):
        h = open(os.path.join(WEB, "_headers")).read()
        self.assertIn("https://:project.pages.dev/*", h)
        self.assertIn("X-Robots-Tag: noindex", h.split("pages.dev/*")[1])

    def test_llms_lists_sprint_pages(self):
        t = open(os.path.join(WEB, "llms.txt")).read()
        for p in ("/kumbh-mela-2027/", "/blog/kumbh-mela-2027-all-snan-dates/", "/blog/trimbakeshwar-to-nashik-distance-route/", "/discover-nashik/trimbakeshwar/",
                  "/transport/", "/discover-nashik/sula-vineyards/", "/blog/ramkund-ghat-nashik-guide/", "/discover-nashik/panchavati/",
                  "/discover-nashik/things-to-do-in-trimbakeshwar/", "/discover-nashik/igatpuri/", "/discover-nashik/bhandardara/",
                  "/blog/igatpuri-vs-bhandardara/", "/blog/pind-daan-nashik-kumbh-mela-2027/"):
            self.assertIn("https://nashiktourism.com" + p, t, p)

    def test_llms_has_no_sponsored_page(self):
        t = open(os.path.join(WEB, "llms.txt")).read().lower()
        self.assertNotIn("beecodes", t)


if __name__ == "__main__":
    unittest.main()

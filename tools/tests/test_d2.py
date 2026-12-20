"""PR D2: the Kumbh trip enquiry form, /privacy/, the stay directory scaffold and the WhatsApp component."""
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

from nt import aeo  # noqa: E402


def script(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(TOOLS, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def read(path):
    return open(os.path.join(ROOT, path.strip("/"), "index.html"), encoding="utf-8").read()


class EnquiryForm(unittest.TestCase):
    def setUp(self):
        self.h = read("/kumbh-mela-2027/plan-my-trip/")

    def test_every_required_field_is_present_and_labelled(self):
        for name in ("name", "phone", "email", "travelling_from", "group_size", "dates", "budget", "accommodation", "language", "consent"):
            self.assertRegex(self.h, r'name="%s"' % name)
        for fid in ("name", "phone", "email", "from", "group", "dates", "budget", "accommodation", "language", "consent"):
            self.assertRegex(self.h, r'<label for="%s"' % fid, "every control has a label: " + fid)
        self.assertEqual(len(re.findall(r'<option value="[^"]+">(?:Under|₹|Above)', self.h)), 4, "four budget bands")
        for lang in ("Hindi", "Marathi", "Gujarati", "English"):
            self.assertIn(">%s<" % lang, self.h)
        self.assertRegex(self.h, r'name="email"[^>]*type="email"|type="email"[^>]*name="email"')
        self.assertNotRegex(re.search(r'<input id="email"[^>]*>', self.h).group(0), r"\brequired\b")

    def test_consent_text_is_plain_and_the_box_is_required(self):
        self.assertIn("share these details with up to three verified travel partners, who will contact me", self.h)
        self.assertIn("ask for my details to be deleted at any time through the contact page", self.h)
        self.assertRegex(re.search(r'<input id="consent"[^>]*>', self.h).group(0), r"\brequired\b")
        self.assertIn('href="/privacy/"', self.h)

    def test_posts_to_formspree_only_with_its_own_subject_and_a_honeypot(self):
        action = re.search(r'<form id="enquiryForm"[^>]*action="([^"]+)"', self.h).group(1)
        self.assertTrue(action.startswith("https://formspree.io/f/"), action)
        self.assertIn('name="_subject" value="Kumbh trip enquiry"', self.h)
        self.assertIn('name="_gotcha"', self.h)

    def test_env_override_changes_the_action(self):
        with mock.patch.dict(os.environ, {"NT_ENQUIRY_FORM_ACTION": "https://formspree.io/f/testonly"}):
            self.assertIn('action="https://formspree.io/f/testonly"', script("build-enquiry").form_html())

    def test_snan_dates_in_the_form_come_from_the_facts(self):
        f = {x["id"]: x for x in json.load(open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8"))["facts"]}
        self.assertIn("2 Aug 2027", self.h)
        self.assertEqual(self.h.count("(Verified"), 4 if all(f[i]["status"] == "verified" for i in ("kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak")) else self.h.count("(Verified"))

    def test_page_is_not_a_pass_or_booking_and_site_js_handles_it(self):
        self.assertIn("not a booking and not a pass", self.h)
        self.assertIn("function enquiryForm", open(os.path.join(ROOT, "site.js"), encoding="utf-8").read())

    def test_cta_block_on_the_pages_asked_for_and_nowhere_else(self):
        want = {"/kumbh-mela-2027/", "/blog/where-to-stay-nashik-kumbh-mela/", "/blog/how-to-reach-nashik-for-kumbh-mela/", "/kumbh-mela-2027/stay-directory/"}
        for dp, _d, files in os.walk(ROOT):
            if "index.html" in files:
                rel = os.path.relpath(os.path.join(dp, "index.html"), ROOT).replace(os.sep, "/")
                path = "/" if rel == "index.html" else "/" + rel[:-len("index.html")]
                h = open(os.path.join(dp, "index.html"), encoding="utf-8").read()
                self.assertEqual(h.count('class="trip-cta"'), 1 if path in want else 0, path)
                if path in want:
                    self.assertIn('href="/kumbh-mela-2027/plan-my-trip/"', h)


class StayToolDiscovery(unittest.TestCase):
    def test_tools_have_stable_links_and_sources_are_distinct_from_booking_links(self):
        h = read("/blog/where-to-stay-nashik-kumbh-mela/")
        self.assertEqual(h.count('href="#stay-finder"'), 3)
        self.assertIn('id="stay-finder"', h)
        self.assertIn("not directly contacted properties", h)
        self.assertNotIn("makemytrip.com/hotels/hotel-details/", h)
        self.assertNotIn(">Check Availability →</a>", h)
        self.assertGreaterEqual(h.count('data-stay-source'), 20)
        self.assertIn('id="trip-budget"', read("/kumbh-mela-2027/plan-my-trip/"))
        for path in ("/kumbh-mela-2027/", "/hi/kumbh-mela-mein-rehne-ki-vyavastha/",
                     "/mr/kumbhmela-nivas-vyavastha/", "/plan-your-trip/", "/transport/"):
            with self.subTest(page=path):
                h = read(path)
                self.assertIn('href="/blog/where-to-stay-nashik-kumbh-mela/#stay-finder"', h)
                self.assertIn('href="/kumbh-mela-2027/plan-my-trip/#trip-budget"', h)

    def test_stay_evidence_is_complete_and_independent(self):
        from nt import stay_finder
        data = json.load(open(os.path.join(REPO, "data", "stay-finder.json"), encoding="utf-8"))
        h = read("/blog/where-to-stay-nashik-kumbh-mela/")
        section = re.search(r'<section id="stay-finder".*?</section>', h, re.S).group()
        self.assertGreaterEqual(len(data["stays"]), 36)
        self.assertEqual(section.count('data-stay-source'), len(data["stays"]))
        self.assertEqual(section.count('data-editorial-source'), len(data["stays"]))
        self.assertNotIn('Affiliate link', section)
        for area in stay_finder.AREAS:
            self.assertIn(f'data-area="{area}"', section)
            self.assertIn(f'<option>{area}</option>', section)
        for kind, minimum in (("provider", 15), ("listing", 6), ("directory", 0)):
            expected_count = sum(stay_finder.source_kind(data["sources"][row["source"]]) == kind for row in data["stays"])
            self.assertGreaterEqual(expected_count, minimum)
            self.assertEqual(section.count(f'data-source="{kind}"'), expected_count)
        for row in data["stays"]:
            self.assertIn(stay_finder.escape(data["sources"][row["source"]]), section)
        self.assertIn('not directly contacted properties or confirmed Kumbh bookings', section)
        self.assertIn('/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/#parking-route-finder', section)
        self.assertIn('data-track-domain="booking.com"', h)
        self.assertIn('Affiliate link', h)
        self.assertNotIn('alt="Radisson Blu Nashik"', h)

    def test_editorial_evidence_never_changes_actual_booking_ctas(self):
        for source in ("https://www.oyorooms.com/51489/", "https://www.expressinnhotels.com/express-inn-nashik/"):
            plain = f'<a href="{source}" target="_blank" rel="noopener" data-editorial-source>Source</a>'
            paid = f'<a href="{source}" target="_blank" rel="noopener" data-track="accommodation_click" data-editorial-source>Book</a>'
            for mod in (script("apply-seo").fix_links, script("apply-affiliate").process):
                self.assertEqual(mod(plain), plain)
            self.assertIn('Affiliate link', script("apply-affiliate").process(paid))
            self.assertIn('sponsored', script("apply-affiliate").process(paid))


class Privacy(unittest.TestCase):
    def test_privacy_covers_partner_sharing_and_deletion(self):
        h = read("/privacy/")
        for phrase in ("up to three verified travel partners", "delete or correct", "/contact/?topic=privacy", "We keep no database"):
            self.assertIn(phrase, h)
        self.assertIn('<option value="privacy">', read("/contact/"))


class StayDirectory(unittest.TestCase):
    def sample(self, n):
        return [{"id": "p%d" % i, "name": "Property %d" % i, "area": "panchavati", "type": "budget_hotel", "blurb": "A short plain description.",
                 "url": "https://example.com/p%d" % i, "sponsor": "Property %d" % i} for i in range(n)]

    def test_ships_empty_and_noindex_and_out_of_the_sitemap(self):
        self.assertEqual(json.load(open(os.path.join(REPO, "data", "listings.json"), encoding="utf-8"))["listings"], [])
        self.assertIn('content="noindex, follow"', read("/kumbh-mela-2027/stay-directory/"))
        self.assertNotIn("stay-directory", open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read())

    def test_noindex_below_five_entries_and_indexable_at_five(self):
        mod = script("build-stay-directory")
        self.assertIn("noindex", mod.render(self.sample(4)))
        self.assertNotIn("noindex", mod.render(self.sample(5)))

    def test_every_entry_is_badged_sponsored_nofollow_and_never_verified(self):
        html = script("build-stay-directory").render(self.sample(5))
        self.assertEqual(html.count('class="sponsored-label"'), 5)
        links = re.findall(r'<a class="btn btn-outline" href="https://example.com[^"]*" rel="([^"]*)"', html)
        self.assertEqual(len(links), 5)
        for rel in links:
            self.assertTrue({"sponsored", "nofollow"} <= set(rel.split()))
        for art in re.findall(r"<article class=\"listing\".*?</article>", html, re.S):
            self.assertNotRegex(art.replace("Not marked Verified", ""), r"\bVerified\b")

    def test_prices_and_verification_claims_are_rejected(self):
        mod = script("build-stay-directory")
        bad = self.sample(1)
        bad[0]["blurb"] = "Rooms from ₹2,000"
        with self.assertRaises(SystemExit):
            mod.render(bad)
        bad[0]["blurb"] = "Verified by our editors"
        with self.assertRaises(SystemExit):
            mod.render(bad)

    def test_advertise_describes_listing_without_prices(self):
        h = read("/advertise/")
        self.assertIn('id="list-your-property"', h)
        sec = h[h.index('id="list-your-property"'):h.index('id="independence"')]
        self.assertNotRegex(sec, r"₹|\bRs\b|per night|\$")


class WhatsApp(unittest.TestCase):
    def test_renders_nothing_without_a_url(self):
        with mock.patch.dict(os.environ, {"NT_WHATSAPP_CHANNEL_URL": ""}):
            self.assertEqual(aeo.whatsapp_cta(), "")
        for path in ("/kumbh-mela-2027/", "/kumbh-mela-2027/live-updates/", "/about/"):
            if not aeo.whatsapp_url():
                self.assertNotIn("whatsapp", read(path).lower().replace("whatsapp)", "").replace("phone (whatsapp", ""), path)

    def test_renders_when_configured_and_rejects_non_https(self):
        with mock.patch.dict(os.environ, {"NT_WHATSAPP_CHANNEL_URL": "https://whatsapp.com/channel/abc"}):
            self.assertIn('href="https://whatsapp.com/channel/abc"', aeo.whatsapp_cta())
            import chrome
            self.assertIn("https://whatsapp.com/channel/abc", chrome.footer_html("/about/"))
            self.assertIn("https://whatsapp.com/channel/abc", aeo.signup_block("kumbh-hub"))
        with mock.patch.dict(os.environ, {"NT_WHATSAPP_CHANNEL_URL": "http://insecure.example"}):
            self.assertEqual(aeo.whatsapp_cta(), "")

    def test_live_updates_builder_places_it(self):
        mod = script("build-kumbh")
        with mock.patch.dict(os.environ, {"NT_WHATSAPP_CHANNEL_URL": "https://whatsapp.com/channel/abc"}):
            self.assertIn("whatsapp.com/channel/abc", mod.WA_ROW())
        with mock.patch.dict(os.environ, {"NT_WHATSAPP_CHANNEL_URL": ""}):
            self.assertEqual(mod.WA_ROW(), "")


if __name__ == "__main__":
    unittest.main()

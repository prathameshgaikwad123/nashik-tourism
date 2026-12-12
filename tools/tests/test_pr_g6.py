"""PR G6: Kumbh quick answers on the hub, the e-pass page and the helicopter page. No new pages; nothing Verified by this PR."""
import html as htmllib
import json
import os
import re
import unittest

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
HUB = "kumbh-mela-2027"
EPASS = "blog/nashik-kumbh-mela-e-pass-registration-2027"
HELI = "blog/nashik-kumbh-mela-helicopter-tour-2027"
LABELS = ("Verified", "Reported", "Sources differ", "Check before you go")


def read(rel):
    with open(os.path.join(REPO, "nashiktourism", rel, "index.html"), encoding="utf-8") as fh:
        return fh.read()


def text(h):
    return htmllib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)))


def faq_pairs(h):
    ld = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)]
    for blk in ld:
        for n in (blk.get("@graph", [blk]) if isinstance(blk, dict) else blk):
            if n.get("@type") == "FAQPage":
                return [(q["name"], q["acceptedAnswer"]["text"]) for q in n["mainEntity"]]
    return []


class Hub(unittest.TestCase):
    def test_quick_answers_section(self):
        h = read(HUB)
        self.assertIn('id="h-quick"', h)
        i = h.index('id="quick-answers"')
        sec = text(h[i:h.index("</section>", i)])
        for q in ("start and end", "Which river", "Where is it held", "How many people", "register or have a pass", "volunteer", "helicopter"):
            self.assertIn(q, sec)
        self.assertIn("Godavari", sec)

    def test_faq_entries_lead_with_status_and_are_40_to_60_words(self):
        h = read(HUB)
        found = 0
        for q, a in faq_pairs(h):
            if any(k in q for k in ("Which river", "Where is the Nashik Kumbh", "How long does", "How many people", "volunteer", "helicopter")):
                found += 1
                a = text(a)
                n = len(a.split())
                self.assertTrue(40 <= n <= 60, (q, n))
                self.assertTrue(any(l in " ".join(a.split(".")[:2]) for l in LABELS), q)
        self.assertEqual(found, 6)

    def test_attendance_not_given_as_one_number(self):
        h = read(HUB)
        i = h.index('id="quick-answers"')
        sec = text(h[i:h.index("</section>", i)])
        self.assertIn("No single official estimate", sec)
        self.assertNotIn("15", sec.split("How many people")[1].split("Do I need")[0])


class Pages(unittest.TestCase):
    def test_epass_page(self):
        h = read(EPASS)
        self.assertIn('id="kumbh-registration-and-volunteer-registration"', h)
        qs = [q for q, _ in faq_pairs(h)]
        self.assertTrue(any("volunteer" in q for q in qs))
        self.assertTrue(any("Where can I register" in q for q in qs))
        for q, a in faq_pairs(h):
            if "volunteer" in q or "Where can I register" in q:
                self.assertTrue(40 <= len(text(a).split()) <= 60, q)

    def test_helicopter_page(self):
        h = read(HELI)
        self.assertIn('id="can-you-book-a-helicopter-for-nashik-kumbh-mela-2027"', h)
        t = text(h[h.index("<article"):h.index("</article>")])
        self.assertNotIn("₹", t)
        for q, a in faq_pairs(h):
            if "cost" in q or "booking open" in q:
                self.assertTrue(40 <= len(text(a).split()) <= 60, q)
                self.assertRegex(text(a), r"Not announced|Not confirmed|Check before you go")

    def test_no_verified_chip_added_in_new_blocks(self):
        for p in (EPASS, HELI):
            h = read(p)
            for m in re.finditer(r"<!-- BEGIN:NT-G6-QA -->(.*?)<!-- END:NT-G6-QA -->", h, re.S):
                self.assertNotIn("Verified", re.sub(r"Check before you go|Not announced", "", m.group(1)))


if __name__ == "__main__":
    unittest.main()

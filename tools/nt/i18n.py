"""The Marathi layer: which English page has a Marathi twin, and the small Marathi
vocabulary the generated pages share.

This is deliberately NOT a translation system. There is no string table for the English
site. Five pages have an original Marathi page written for a Marathi reader (tools/marathi/);
this module is the single registry that says which pairs exist, so the hreflang tags, the
language toggle, the sitemap alternates, llms.txt and the tests can never disagree.
"""
from .paths import SITE

# (English path, Marathi path). Order = the order the Marathi pages list each other.
PAIRS = [
    ("/blog/trimbakeshwar-to-nashik-distance-route/", "/mr/trimbakeshwar-te-nashik-antar/"),
    ("/kumbh-mela-2027/", "/mr/kumbhmela-2027/"),
    ("/blog/kumbh-mela-2027-all-snan-dates/", "/mr/kumbhmela-2027-snan-tarkha/"),
    ("/blog/nashik-kumbh-mela-e-pass-registration-2027/", "/mr/kumbhmela-e-pass/"),
    ("/blog/where-to-stay-nashik-kumbh-mela/", "/mr/kumbhmela-nivas-vyavastha/"),
]
EN_TO_MR = dict(PAIRS)
MR_TO_EN = {m: e for e, m in PAIRS}
MR_PATHS = [m for _e, m in PAIRS]


def is_marathi(path):
    return path.startswith("/mr/")


def twin(path):
    """The other-language twin of `path`, or None when the page has none (toggle hidden)."""
    return EN_TO_MR.get(path) or MR_TO_EN.get(path)


def alternates(path):
    """[(hreflang, absolute url)] for a page that belongs to a pair, else []."""
    t = twin(path)
    if not t:
        return []
    en = path if path in EN_TO_MR else t
    mr = EN_TO_MR[en]
    return [("en", SITE + en), ("mr", SITE + mr), ("x-default", SITE + en)]


# ── Marathi calendar vocabulary ───────────────────────────────────────────────
MONTHS = ["जानेवारी", "फेब्रुवारी", "मार्च", "एप्रिल", "मे", "जून", "जुलै", "ऑगस्ट",
          "सप्टेंबर", "ऑक्टोबर", "नोव्हेंबर", "डिसेंबर"]
WEEKDAYS = ["सोमवार", "मंगळवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"]


def mr_date(iso, weekday=False):
    """'2027-08-02' -> '2 ऑगस्ट 2027' (Latin digits, as Marathi news sites use online and as readers type them)."""
    import datetime
    d = datetime.date.fromisoformat(str(iso)[:10])
    s = "%d %s %d" % (d.day, MONTHS[d.month - 1], d.year)
    return ("%s, %s" % (WEEKDAYS[d.weekday()], s)) if weekday else s


# The four labels. Same vocabulary and same meaning as the English claim chips:
# a Marathi page may never carry a stronger label than its English twin.
STATUS_MR = {
    "verified": "पडताळले",
    "reported": "वृत्तांनुसार, अद्याप पुष्टी नाही",
    "disputed": "स्रोतांत मतभेद",
    "not_verified": "अद्याप पडताळलेले नाही",
}

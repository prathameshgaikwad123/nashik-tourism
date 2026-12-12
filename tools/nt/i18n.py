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


# The Hindi layer (/hi/): same five clusters, same order as PAIRS.
HI_PATHS = ["/hi/trimbakeshwar-se-nashik-doori/", "/hi/kumbh-mela-2027/", "/hi/kumbh-mela-2027-snan-tithiyan/",
            "/hi/kumbh-mela-e-pass/", "/hi/kumbh-mela-mein-rehne-ki-vyavastha/"]
CLUSTERS = [{"en": e, "mr": m, "hi": h} for (e, m), h in zip(PAIRS, HI_PATHS)]
EN_TO_HI = {c["en"]: c["hi"] for c in CLUSTERS}
HI_TO_EN = {c["hi"]: c["en"] for c in CLUSTERS}
LANG_NAMES = {"en": "EN", "mr": "मराठी", "hi": "हिन्दी"}


def is_marathi(path):
    return path.startswith("/mr/")


def is_hindi(path):
    return path.startswith("/hi/")


def lang_of(path):
    return "mr" if is_marathi(path) else ("hi" if is_hindi(path) else "en")


def hindi_live():
    """True only when data/site-config.json > i18n.hindiIndexable is set, i.e. after a native-speaker proofread."""
    from . import store
    try:
        return bool(store.load("site-config").get("i18n", {}).get("hindiIndexable"))
    except (FileNotFoundError, SystemExit, KeyError):
        return False


def cluster(path):
    return next((c for c in CLUSTERS if path in c.values()), None)


def lang_links(path):
    """[(lang, path)] for the language switcher of `path`, in the order EN, मराठी, हिन्दी; [] when the page belongs to no cluster
    (the switcher is then not rendered). Hindi is offered from English and Marathi pages only once it is live; the Hindi pages
    themselves always show all three so a reviewer can move between them."""
    c = cluster(path)
    if not c:
        return []
    show_hi = hindi_live() or is_hindi(path)
    return [(l, c[l]) for l in ("en", "mr", "hi") if l != "hi" or show_hi]


def twin(path):
    """Back-compat: the Marathi/English twin of a page of the original five pairs (None for pages with no cluster)."""
    return EN_TO_MR.get(path) or MR_TO_EN.get(path) or (EN_TO_MR.get(HI_TO_EN.get(path)) if is_hindi(path) else None)


def alternates(path):
    """[(hreflang, absolute url)] for a page that belongs to a cluster, else []. en, mr (and hi when live) plus x-default -> English.
    A noindex Hindi page carries none, and the en/mr pages do not list it, so every alternate listed is indexable and reciprocal."""
    c = cluster(path)
    if not c or (is_hindi(path) and not hindi_live()):
        return []
    out = [("en", SITE + c["en"]), ("mr", SITE + c["mr"])]
    if hindi_live():
        out.append(("hi", SITE + c["hi"]))
    return out + [("x-default", SITE + c["en"])]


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
    "not_verified": "जाण्यापूर्वी तपासा",
}


# ── Hindi calendar vocabulary ─────────────────────────────────────────────────
MONTHS_HI = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]
WEEKDAYS_HI = ["सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"]


def hi_date(iso, weekday=False):
    import datetime
    d = datetime.date.fromisoformat(str(iso)[:10])
    s = "%d %s %d" % (d.day, MONTHS_HI[d.month - 1], d.year)
    return ("%s, %s" % (WEEKDAYS_HI[d.weekday()], s)) if weekday else s


STATUS_HI = {
    "verified": "सत्यापित",
    "reported": "रिपोर्टों के अनुसार, अभी पुष्टि नहीं",
    "disputed": "स्रोतों में मतभेद",
    "not_verified": "जाने से पहले जाँच लें",
}

#!/usr/bin/env python3
"""
Single source of truth for the shared page chrome: header/nav, search dialog,
footer and the deferred script tags.

Phase 4 redesign — MOBILE FIRST. The primary target is a phone in one hand, so:

  * the header is a logo, a search button and a menu button, all >= 44 px
  * the menu is a sheet that leads with the six things people come for
    (Discover, Plan, Kumbh, Updates, Events, Nashik Now) as large tiles, and
    keeps everything else in one compact list — it is not a dump of every link
  * search opens a native <dialog> (focus trap, Esc, inert page for free)
  * desktop (>= 1200 px) expands the same structure into a bar with dropdowns

ACCESSIBILITY CONTRACT — do not drop these when editing:
  * <a class="skip-link" href="#main"> stays the first element in <body>
    (owned by the pages, not by this module)
  * <header>, <nav aria-label="Primary">, <main id="main">, <footer>
  * dropdown triggers are real <button class="chevron-btn"> elements carrying
    aria-expanded + aria-controls. Hover alone is not keyboard accessible.
  * the hamburger carries aria-expanded + aria-controls="mobileMenu"
  * the search control is a real link to /search/ (works with JS off) that
    /site.js upgrades to open the dialog
  * "Independent Travel Guide" under the logo — never "Official". This site is
    not a government or official tourism body.

Every entry below points at a page that exists. Nothing here invents a URL.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import aeo, analytics, countdown, i18n, lifecycle  # noqa: E402

SITE = "https://nashiktourism.com"

# ─────────────────────────────────────────────────────────────────────────────
# Destinations — mirrored from data/destinations.json so the nav, the footer and
# the generated pages can never disagree.
# ─────────────────────────────────────────────────────────────────────────────
DESTINATION_LINKS = [
    ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple"),
    ("/discover-nashik/panchavati/", "Panchavati &amp; Ramkund"),
    ("/discover-nashik/sula-vineyards/", "Sula Vineyards"),
    ("/discover-nashik/pandavleni-caves/", "Pandavleni Caves"),
    ("/discover-nashik/igatpuri/", "Igatpuri"),
    ("/discover-nashik/bhandardara/", "Bhandardara"),
]

GUIDE_LINKS = [
    ("/blog/", "All Travel Guides"),
    ("/blog/#kumbh-mela", "Kumbh Mela Guides"),
    ("/blog/#planning", "Planning &amp; Budget"),
    ("/blog/#nashik-guides", "Nashik Place Guides"),
    ("/blog/#travel-tips", "Getting There &amp; Around"),
]

KUMBH_LINKS = [
    ("/kumbh-mela-2027/", "Kumbh hub"),
    ("/kumbh-mela-2027/#dates", "Dates &amp; calendar"),
    ("/kumbh-mela-2027/live-updates/", "Live updates"),
    ("/blog/how-to-reach-nashik-for-kumbh-mela/", "How to reach"),
    ("/blog/where-to-stay-nashik-kumbh-mela/", "Where to stay"),
    ("/kumbh-mela-2027/#what-to-pack", "What to pack"),
    ("/kumbh-mela-2027/#figures", "Figures &amp; sources"),
]

PLAN_LINKS = [
    ("/plan-your-trip/", "Trip planner"),
    ("/plan-your-trip/#itineraries", "1, 2 &amp; 3-day itineraries"),
    ("/transport/", "Transport hub"),
    ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance"),
    ("/accessible-nashik/", "Accessible Nashik"),
    ("/blog/best-time-to-visit-nashik/", "Best time to visit"),
    ("/blog/where-to-stay-nashik-kumbh-mela/#how-to-budget-for-kumbh-mela-2027", "Budget guide"),
]

UPDATES_LINKS = [
    ("/updates/", "Latest updates"),
    ("/nashik-now/", "Nashik Now"),
    ("/updates/archive/", "Archive"),
]

ABOUT_LINKS = [
    ("/about/", "About this site"),
    ("/editorial-policy/", "Editorial policy"),
    ("/sources/", "Our sources"),
    ("/disclaimer/", "Disclaimer"),
    ("/contact/", "Contact"),
]

# Which section does a page belong to? Drives the active state in the nav.
SECTION_OF_PREFIX = [
    ("/discover-nashik/", "/discover-nashik/"),
    ("/plan-your-trip/", "/plan-your-trip/"),
    ("/transport/", "/plan-your-trip/"),
    ("/accessible-nashik/", "/plan-your-trip/"),
    ("/kumbh-mela-2027/", "/kumbh-mela-2027/"),
    ("/updates/", "/updates/"),
    ("/nashik-now/", "/updates/"),
    ("/events/", "/events/"),
    ("/blog/", "/blog/"),
    ("/about/", "/about/"),
    ("/editorial-policy/", "/about/"),
    ("/sources/", "/about/"),
    ("/disclaimer/", "/about/"),
    ("/contact/", "/about/"),
]

SEARCH_ICON = ('<svg class="ico" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
               '<path fill="currentColor" d="M10.5 3a7.5 7.5 0 1 0 4.7 13.3l4.5 4.5 1.4-1.4-4.5-4.5A7.5 7.5 0 0 0 10.5 3Zm0 2a5.5 5.5 0 1 1 0 11 5.5 5.5 0 0 1 0-11Z"/></svg>')

ARROW_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
              '<path d="M4 12h16M13 5l7 7-7 7"/></svg>')


# Social profiles. One definition, used by the footer (every page, the mobile
# home for these links) and by the home hero (desktop only).
SOCIAL_LINKS = [
    ("Facebook", "https://www.facebook.com/nashiktourismdotcom",
     '<svg class="ico" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M13.5 22v-8.2h2.8l.5-3.3h-3.3V8.4c0-.9.4-1.7 1.8-1.7h1.6V3.8S15.6 3.5 14.3 3.5c-2.7 0-4.4 1.6-4.4 4.5v2.5H7v3.3h2.9V22h3.6Z"/></svg>'),
    ("Instagram", "https://www.instagram.com/nashiktrvl/",
     '<svg class="ico" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M7.8 2h8.4A5.8 5.8 0 0 1 22 7.8v8.4a5.8 5.8 0 0 1-5.8 5.8H7.8A5.8 5.8 0 0 1 2 16.2V7.8A5.8 5.8 0 0 1 7.8 2Zm-.2 2A3.6 3.6 0 0 0 4 7.6v8.8A3.6 3.6 0 0 0 7.6 20h8.8a3.6 3.6 0 0 0 3.6-3.6V7.6A3.6 3.6 0 0 0 16.4 4H7.6Zm9.65 1.5a1.25 1.25 0 1 1 0 2.5 1.25 1.25 0 0 1 0-2.5ZM12 7a5 5 0 1 1 0 10 5 5 0 0 1 0-10Zm0 2a3 3 0 1 0 0 6 3 3 0 0 0 0-6Z"/></svg>'),
]


def social_html(cls, label="Follow Nashik Tourism"):
    """Icon links to the social profiles. Real <a> elements with an accessible
    name; they open in a new tab so a visitor never loses their place."""
    links = "".join(
        '<li><a href="%s" target="_blank" rel="noopener noreferrer me" aria-label="%s on %s (opens in a new tab)">%s</a></li>'
        % (url, "Nashik Tourism", name, icon) for name, url, icon in SOCIAL_LINKS)
    return '<ul class="%s" aria-label="%s">%s</ul>' % (cls, label, links)


def section_of(page):
    for prefix, section in SECTION_OF_PREFIX:
        if page == prefix or page.startswith(prefix):
            return section
    return None


def kumbh_label():
    try:
        return lifecycle.profile().get("navLabel", "Kumbh 2027")
    except (FileNotFoundError, SystemExit, KeyError):
        return "Kumbh 2027"


# Photo cards for the desktop "Discover" panel. Same images the destination
# pages already use; decorative here (the visible label names the place).
_CLD = "https://res.cloudinary.com/duhuxaukd/image/upload/f_auto,q_auto,c_fill,g_auto,ar_3:2,w_360/"
MEGA_CARDS = [
    ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple", _CLD + "v1775379429/steptodown.com223977_zhfdrg.jpg"),
    ("/discover-nashik/panchavati/", "Panchavati &amp; Ramkund", _CLD + "v1775367941/steptodown.com803697_wj0xe2.jpg"),
    ("/discover-nashik/sula-vineyards/", "Sula Vineyards", "/img/hero/sula-vineyards-thumb.webp"),
    ("/discover-nashik/pandavleni-caves/", "Pandavleni Caves", _CLD + "v1775450823/dhanashree-chavan-UY0FS2_ehh4-unsplash_rsicgk.jpg"),
]
MEGA_MORE = [
    ("/discover-nashik/", "All destinations"),
    ("/discover-nashik/igatpuri/", "Igatpuri"),
    ("/discover-nashik/bhandardara/", "Bhandardara"),
]


def _mega(key="discover"):
    cards = "\n".join(
        '          <a class="mega-card" href="%s"><span class="mc-img"><img src="%s" alt="" width="360" height="240" loading="lazy" decoding="async" /></span><span class="mc-t">%s</span></a>' % (h, img, l)
        for h, l, img in MEGA_CARDS)
    more = "\n".join('          <a href="%s">%s</a>' % (h, l) for h, l in MEGA_MORE)
    return """        <div class="dropdown mega" id="dd-%s">
        <div class="mega-grid">
%s
        </div>
        <div class="mega-more">
%s
        </div>
        </div>""" % (key, cards, more)


def _dd(items, indent=10):
    pad = " " * indent
    return "\n".join('%s<a href="%s">%s</a>' % (pad, href, label) for href, label in items)


# ─────────────────────────────────────────────────────────────────────────────
# Language toggle (EN | मराठी) and the Marathi chrome.
#
# Rule: the toggle exists ONLY where a Marathi twin exists (five pairs, nt/i18n.py).
# Everywhere else it is not rendered at all — never a link to a generic /mr/ landing
# page, never a 404. The Marathi pages carry their own header and footer so no English
# string sits in their navigation.
# ─────────────────────────────────────────────────────────────────────────────
MR_NAV = [
    ("/mr/kumbhmela-2027/", "कुंभमेळा 2027", "तारखा, ठिकाणे, काय अपेक्षित"),
    ("/mr/kumbhmela-2027-snan-tarkha/", "स्नान तारखा", "अमृत स्नानाचे दिनांक"),
    ("/mr/kumbhmela-e-pass/", "ई-पास", "नोंदणी व पास: काय जाहीर"),
    ("/mr/kumbhmela-nivas-vyavastha/", "निवास", "कुठे राहावे, तंबू नगरी"),
    ("/mr/trimbakeshwar-te-nashik-antar/", "नाशिक–त्र्यंबक अंतर", "किलोमीटर, वेळ, मार्ग"),
]


HI_NAV = [
    ("/hi/kumbh-mela-2027/", "कुंभ मेला 2027", "तिथियाँ, स्थान, क्या उम्मीद करें"),
    ("/hi/kumbh-mela-2027-snan-tithiyan/", "स्नान तिथियाँ", "अमृत स्नान की तारीखें"),
    ("/hi/kumbh-mela-e-pass/", "ई-पास", "पंजीकरण और पास: क्या घोषित है"),
    ("/hi/kumbh-mela-mein-rehne-ki-vyavastha/", "ठहरने की व्यवस्था", "कहाँ रुकें, तंबू नगरी"),
    ("/hi/trimbakeshwar-se-nashik-doori/", "नाशिक–त्र्यंबकेश्वर दूरी", "किलोमीटर, समय, रास्ता"),
]
LOCALE = {
    "mr": {"nav": MR_NAV, "menu": "मुख्य मेनू", "logo_alt": "नाशिक टूरिझम", "open": "मेनू उघडा", "close": "मेनू बंद करा", "choose": "भाषा निवडा",
           "foot_nav": "तळटीप मेनू", "foot_h2": "मराठी मार्गदर्शक", "foot_h3": "कुंभमेळा मार्गदर्शक",
           "blurb": "नाशिक आणि सिंहस्थ कुंभमेळा 2026–28 साठी स्वतंत्र, सतत पडताळले जाणारे मार्गदर्शक. प्रत्येक माहितीसोबत तिचा स्रोत आणि ती कधी तपासली ते दिलेले असते.",
           "legal": "स्वतंत्र प्रवास मार्गदर्शक. कोणत्याही सरकारी यंत्रणेशी किंवा अधिकृत पर्यटन प्राधिकरणाशी संलग्न नाही.", "love": "नाशिकसाठी प्रेमाने तयार केले"},
    "hi": {"nav": HI_NAV, "menu": "मुख्य मेनू", "logo_alt": "नाशिक टूरिज़्म", "open": "मेनू खोलें", "close": "मेनू बंद करें", "choose": "भाषा चुनें",
           "foot_nav": "पाद मेनू", "foot_h2": "हिंदी मार्गदर्शिकाएँ", "foot_h3": "कुंभ मेला मार्गदर्शिकाएँ",
           "blurb": "नाशिक और सिंहस्थ कुंभ मेला 2026–28 के लिए एक स्वतंत्र, लगातार जाँची जाने वाली मार्गदर्शिका। हर जानकारी के साथ उसका स्रोत और उसे कब जाँचा गया, यह दिया होता है।",
           "legal": "स्वतंत्र यात्रा मार्गदर्शिका। किसी सरकारी निकाय या आधिकारिक पर्यटन प्राधिकरण से संबद्ध नहीं।", "love": "नाशिक के लिए प्रेम से बनाया गया"},
}


def lang_toggle(page, in_menu=False):
    """'EN | मराठी | हिन्दी' for the languages this page exists in (nt/i18n.py: lang_links); '' when it belongs to no cluster.
    The current language is a span, the others are links. Hindi is offered from English and Marathi pages only once it is live."""
    links = i18n.lang_links(page)
    if not links:
        return ""
    cur = i18n.lang_of(page)
    label = {"en": "Choose language"}.get(cur) or LOCALE[cur]["choose"]
    parts = []
    for lang, path in links:
        name = i18n.LANG_NAMES[lang]
        attr = "" if lang == "en" and cur == "en" else ' lang="%s"' % lang
        if lang == cur:
            parts.append('<span aria-current="true"%s>%s</span>' % (attr if lang != "en" else "", name))
        else:
            parts.append('<a href="%s" hreflang="%s" lang="%s">%s</a>' % (path, lang, lang, name))
    cls = "lang-toggle lang-toggle-menu" if in_menu else "lang-toggle"
    return '<div class="%s" role="group" aria-label="%s">%s</div>\n      ' % (cls, label, '<span class="lt-sep" aria-hidden="true">|</span>'.join(parts))


def nav_html_loc(page):
    """Header for the five Marathi or five Hindi pages: own-language labels, the five pages of that language only, no search box
    (search is English-only), logo returns to that language's Kumbh page. Same classes as the English header
    so style.css and site.js drive it unchanged."""
    lang = i18n.lang_of(page)
    L = LOCALE[lang]
    hub = L["nav"][0][0]
    def top(href, label):
        cur = ' aria-current="page"' if page == href else ""
        cls = ' class="active"' if page == href else ""
        return '      <li><a href="%s"%s%s>%s</a></li>' % (href, cls, cur, label)
    items = "\n".join(top(h, l) for h, l, _s in L["nav"])
    tiles = "\n    ".join(
        '<li><a href="%s" class="mm-tile"%s><span class="mm-t">%s</span><span class="mm-s">%s</span></a></li>'
        % (h, ' aria-current="page"' if page == h else "", l, sub) for h, l, sub in L["nav"])
    return countdown.strip_html(lang) + """
<nav class="nav solid" id="mainNav" aria-label="%(menu)s">
  <div class="nav-inner">
    <a href="%(hub)s" class="nav-logo">
      <img src="/logo-nav-240.webp" srcset="/logo-nav-80.webp 95w, /logo-nav-120.webp 142w, /logo-nav-160.webp 190w, /logo-nav-240.webp 284w, /logo-nav-320.webp 379w" sizes="(min-width: 1200px) 95px, 71px" alt="%(logo_alt)s" width="95" height="80" />
    </a>
    <ul class="nav-menu">
      <li class="nav-pill-li" aria-hidden="true"><span class="nav-pill"></span></li>
%(items)s
    </ul>
    <div class="nav-tools">
      %(toggle)s
      <button class="hamburger" id="hamburger" type="button" aria-label="%(open)s" data-label-open="%(open)s" data-label-close="%(close)s" aria-expanded="false" aria-controls="mobileMenu"><span></span><span></span><span></span></button>
    </div>
  </div>
</nav>

<div class="mobile-menu" id="mobileMenu">
  %(toggle_menu)s
  <ul class="mm-tiles">
    %(tiles)s
  </ul>
</div>""" % {"items": items, "tiles": tiles, "toggle": lang_toggle(page), "toggle_menu": lang_toggle(page, in_menu=True),
       "menu": L["menu"], "hub": hub, "logo_alt": L["logo_alt"], "open": L["open"], "close": L["close"]}


def footer_html_loc(page):
    L = LOCALE[i18n.lang_of(page)]
    links = "".join('<li><a href="%s">%s</a></li>' % (h, l) for h, l, _s in L["nav"])
    # Inert until mounted on desktop. site.js supplies the active language's accessible names.
    profiles = "".join('<a href="%s" target="_blank" rel="noopener noreferrer me">%s</a>' % (url, icon)
                       for _, url, icon in SOCIAL_LINKS)
    return """<footer>
  <div class="footer-top">
    <div class="footer-brand">
      <img src="/logo-white.png" srcset="/logo-white-112.webp 1x, /logo-white-224.webp 2x, /logo-white-336.webp 3x" alt="%(logo_alt)s" width="112" height="112" loading="lazy" decoding="async" />
      <p class="footer-brand-name">NashikTourism.com</p>
      <p>%(blurb)s</p>
    </div>
    <nav class="footer-cols" aria-label="%(foot_nav)s">
      <h2 class="sr-only">%(foot_h2)s</h2>
      <div class="footer-col">
        <h3>%(foot_h3)s</h3>
        <ul>%(links)s</ul>
      </div>
    </nav>
  </div>
  <div class="footer-bottom">
    <span>&copy; 2026 NashikTourism.com &mdash; %(legal)s</span>
    <span>%(love)s</span>
  </div>
  <template class="postcard-profiles">%(social)s</template>
</footer>""" % dict(L, links=links, social=profiles)


def nav_html(page="/"):
    """Header contents for `page` (an absolute site path, e.g. '/blog/')."""
    if i18n.lang_of(page) != "en":
        return nav_html_loc(page)
    here = section_of(page)

    def top(href, label):
        active = here == href or page == href
        cls = ' class="active"' if active else ""
        cur = ' aria-current="page"' if page == href else ""
        return '<a href="%s"%s%s>%s</a>' % (href, cls, cur, label)

    def item(href, label, links, key):
        if not links:
            return "      <li>%s</li>" % top(href, label)
        if key == "discover":
            panel = _mega(key)
        else:
            panel = """        <div class="dropdown" id="dd-%s">
%s
        </div>""" % (key, _dd(links))
        return """      <li>
        %s
        <button class="chevron-btn" type="button" aria-expanded="false" aria-controls="dd-%s" aria-label="%s submenu"><span class="chevron" aria-hidden="true">&#9662;</span></button>
%s
      </li>""" % (top(href, label), key, label, panel)

    kl = kumbh_label()
    items = "\n".join([
        item("/discover-nashik/", "Discover", [("/discover-nashik/", "All Destinations")] + DESTINATION_LINKS, "discover"),
        item("/plan-your-trip/", "Plan Your Trip", PLAN_LINKS, "plan"),
        item("/kumbh-mela-2027/", kl, KUMBH_LINKS, "kumbh"),
        item("/updates/", "Updates", UPDATES_LINKS, "updates"),
        item("/blog/", "Guides", GUIDE_LINKS, "guides"),
        item("/events/", "Events", None, "events"),
        item("/about/", "About", ABOUT_LINKS, "about"),
    ])

    def tile(href, label, sub, extra=""):
        active = ' aria-current="page"' if page == href else ""
        return ('<li><a href="%s" class="mm-tile%s"%s><span class="mm-t">%s</span><span class="mm-s">%s</span></a></li>'
                % (href, extra, active, label, sub))

    tiles = "\n    ".join([
        tile("/discover-nashik/", "Discover", "Temples, ghats, vineyards"),
        tile("/plan-your-trip/", "Plan", "Itineraries &amp; how to reach"),
        tile("/kumbh-mela-2027/", kl, "Dates, ghats, what to expect"),
        tile("/updates/", "Updates", "Verified, with sources"),
        tile("/events/", "Events", "What&rsquo;s on, and when"),
        tile("/nashik-now/", "Nashik Now", "Weather &amp; today&rsquo;s notices", " mm-tile-wide"),
    ])
    more = "\n    ".join('<li><a href="%s">%s</a></li>' % (h, l) for h, l in [
        ("/transport/", "Transport hub"),
        ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance"),
        ("/accessible-nashik/", "Accessible Nashik"),
        ("/blog/", "All travel guides"),
        ("/sources/", "Our sources"),
        ("/editorial-policy/", "Editorial policy"),
        ("/about/", "About this site"),
        ("/contact/", "Contact"),
    ])

    advertise_tile = "<a class=\"mm-tile mm-advertise\" href=\"/advertise/\"%(current)s><span class=\"mm-advertise-icon\"><svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\" focusable=\"false\"><path d=\"m3 10 14-5v14L3 14zM7 15l2 5M20 9v6\"/></svg></span><span class=\"mm-advertise-copy\"><span class=\"mm-t\">Advertise with us</span><span class=\"mm-s\">Advertising &amp; brand partnerships</span></span><span class=\"mm-advertise-arrow\" aria-hidden=\"true\">&rarr;</span></a>" % {"current": ' aria-current="page"' if page == "/advertise/" else ""}

    strip = countdown.strip_html("en")
    if page == "/kumbh-mela-2027/":
        # Match the hub's editorial spelling without modifying the source calendar or other pages.
        strip = strip.replace("Amrut Snan", "Amrit Snan")
    return strip + """
<nav class="nav solid" id="mainNav" aria-label="Primary">
  <div class="nav-inner">
    <a href="/" class="nav-logo">
      <img src="/logo-nav-240.webp" srcset="/logo-nav-80.webp 95w, /logo-nav-120.webp 142w, /logo-nav-160.webp 190w, /logo-nav-240.webp 284w, /logo-nav-320.webp 379w" sizes="(min-width: 1200px) 95px, 71px" alt="Nashik Tourism" width="95" height="80" />
    </a>
    <ul class="nav-menu">
      <li class="nav-pill-li" aria-hidden="true"><span class="nav-pill"></span></li>
%(items)s
    </ul>
    <div class="nav-tools">
      %(toggle)s<a href="/plan-your-trip/" class="nav-cta">Plan my trip %(arrow)s</a>
      <a href="/search/" class="nav-search" id="searchOpen" aria-label="Search Nashik" aria-haspopup="dialog" aria-controls="searchDialog">%(icon)s<span class="nav-search-label">Search</span></a>
      <button class="hamburger" id="hamburger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobileMenu"><span></span><span></span><span></span></button>
    </div>
  </div>
</nav>

<div class="mobile-menu" id="mobileMenu">
  %(toggle_menu)s<ul class="mm-tiles">
    %(tiles)s
  </ul>
  %(advertise_tile)s
  <p class="mm-heading">More</p>
  <ul class="mm-list">
    %(more)s
  </ul>
</div>

<dialog class="search-dialog" id="searchDialog" aria-labelledby="searchTitle">
  <form class="sd-form" role="search" action="/search/" method="get">
    <div class="sd-head">
      <h2 id="searchTitle" class="sd-title">What are you looking for in Nashik?</h2>
      <button class="sd-close" type="button" id="searchClose" aria-label="Close search">&times;</button>
    </div>
    <div class="sd-field">
      <label for="searchInput" class="sr-only">Search destinations, guides, updates, events and answers</label>
      %(icon)s
      <input id="searchInput" name="q" type="search" placeholder="Try &ldquo;Trimbakeshwar timing&rdquo;" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search" />
      <button class="sd-go" type="submit">Search</button>
    </div>
  </form>
  <p class="sd-status sr-only" id="searchStatus" role="status" aria-live="polite"></p>
  <div class="sd-body" id="searchBody">
    <p class="sd-try-label">Popular searches</p>
    <ul class="sd-try" id="searchTry">
      <li><a href="/search/?q=Trimbakeshwar+timing">Trimbakeshwar timing</a></li>
      <li><a href="/search/?q=Kumbh+parking">Kumbh parking</a></li>
      <li><a href="/search/?q=Nashik+airport">Nashik airport</a></li>
      <li><a href="/search/?q=Ramkund">Ramkund</a></li>
      <li><a href="/search/?q=Nashik+to+Trimbakeshwar">Nashik to Trimbakeshwar</a></li>
      <li><a href="/search/?q=Sula+Vineyards">Sula Vineyards</a></li>
      <li><a href="/search/?q=Kumbh+2027+dates">Kumbh 2027 dates</a></li>
      <li><a href="/search/?q=Nashik+events">Nashik events</a></li>
    </ul>
  </div>
</dialog>""" % {"items": items, "tiles": tiles, "more": more, "icon": SEARCH_ICON, "arrow": ARROW_ICON, "advertise_tile": advertise_tile,
       "toggle": lang_toggle(page), "toggle_menu": lang_toggle(page, in_menu=True)}


def footer_html(page="/"):
    """A navigation hub, grouped the way the site is actually organised."""
    if i18n.lang_of(page) != "en":
        return footer_html_loc(page)
    dest = "".join('<li><a href="%s">%s</a></li>' % (h, l) for h, l in DESTINATION_LINKS)
    kl = kumbh_label()
    return """<footer>
  <div class="footer-top">
    <div class="footer-brand">
      <img src="/logo-white.png" srcset="/logo-white-112.webp 1x, /logo-white-224.webp 2x, /logo-white-336.webp 3x" alt="Nashik Tourism" width="112" height="112" loading="lazy" decoding="async" />
      <p class="footer-brand-name">Nashik Tourism</p>
      <p>An independent, continuously verified guide to Nashik &mdash; the Godavari ghats, Trimbakeshwar, the vineyards, the Western Ghats and Simhastha Kumbh Mela 2026&ndash;28.</p>
      <p class="footer-follow">Follow us</p>
      %(social)s%(wa)s
    </div>
    <nav class="footer-cols" aria-label="Footer">
      <h2 class="sr-only">Site navigation</h2>
      <div class="footer-col">
        <h3>Discover</h3>
        <ul><li><a href="/discover-nashik/">All Destinations</a></li>%(dest)s</ul>
      </div>
      <div class="footer-col">
        <h3>Plan</h3>
        <ul>
          <li><a href="/plan-your-trip/">Plan Your Trip</a></li>
          <li><a href="/transport/">Transport Hub</a></li>
          <li><a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar Distance</a></li>
          <li><a href="/transport/nashik-road-station-to-trimbakeshwar/">Nashik Road Station to Trimbakeshwar</a></li>
          <li><a href="/transport/trimbakeshwar-to-panchavati-ramkund/">Trimbakeshwar to Ramkund</a></li>
          <li><a href="/transport/shirdi-to-trimbakeshwar/">Shirdi to Trimbakeshwar</a></li>
          <li><a href="/transport/nashik-airport-to-trimbakeshwar/">Airport to Trimbakeshwar</a></li>
          <li><a href="/transport/trimbakeshwar-to-sula-vineyards/">Trimbakeshwar to Sula</a></li>
          <li><a href="/accessible-nashik/">Accessible Nashik</a></li>
          <li><a href="/blog/best-time-to-visit-nashik/">Best Time to Visit</a></li>
          <li><a href="/blog/where-to-stay-nashik-kumbh-mela/">Where to Stay</a></li>
          <li><a href="/blog/where-to-stay-nashik-kumbh-mela/#how-to-budget-for-kumbh-mela-2027">What It Costs</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h3>%(kl)s</h3>
        <ul>
          <li><a href="/kumbh-mela-2027/">Kumbh Hub</a></li>
          <li><a href="/kumbh-mela-2027/#dates">Dates &amp; Calendar</a></li>
          <li><a href="/kumbh-mela-2027/live-updates/">Live Updates</a></li>
          <li><a href="/blog/how-to-reach-nashik-for-kumbh-mela/">How to Reach</a></li>
          <li><a href="/kumbh-mela-2027/#what-to-pack">What to Pack</a></li>
          <li><a href="/blog/nashik-kumbh-mela-e-pass-registration-2027/">Passes &amp; Registration</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h3>Right Now</h3>
        <ul>
          <li><a href="/nashik-now/">Nashik Now</a></li>
          <li><a href="/updates/">Latest Updates</a></li>
          <li><a href="/events/">Events</a></li>
          <li><a href="/updates/archive/">Update Archive</a></li>
          <li><a href="/blog/">All Travel Guides</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h3>About</h3>
        <ul>
          <li><a href="/about/">About This Site</a></li>
          <li><a href="/editorial-policy/">Editorial Policy</a></li>
          <li><a href="/sources/">Our Sources</a></li>
          <li><a href="/disclaimer/">Disclaimer</a></li>
          <li><a href="/privacy/">Privacy</a></li>
%(privacy_choices)s          <li><a href="/contact/">Contact</a></li>
          <li><a href="/press/">Press</a></li>
          <li><a href="/advertise/">Advertise</a></li>
          <li><a href="/sitemap.xml">Sitemap</a></li>
        </ul>
      </div>
    </nav>
  </div>
  <div class="footer-bottom">
    <span>&copy; 2026 NashikTourism.com &mdash; an independent travel guide. Not affiliated with any government body or official tourism authority.</span>
    <span>Made with &hearts; for Nashik</span>
  </div>
</footer>""" % {"dest": dest, "kl": kl, "social": social_html("footer-social"), "wa": aeo.whatsapp_cta("footer-wa", "WhatsApp channel"),
       "privacy_choices": ('          <li><a href="/privacy/#analytics-choices" data-privacy-choices>Privacy choices</a></li>\n' if analytics.enabled() else "")}


# The shared behaviour lives in one cached file instead of a copy inlined into
# every page. GA is left exactly where each page already had it — apply-chrome
# never adds analytics to a page that did not already carry it (unless the site
# owner sets analytics.sitewide in data/site-config.json).
SITE_JS = '<script src="/site.js" defer></script>'

GA = analytics.snippet()   # one block, defined in nt/analytics.py from data/site-config.json

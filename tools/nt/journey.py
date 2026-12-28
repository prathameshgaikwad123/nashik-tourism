"""Godavari navigation for Kumbh planning pages. Keep the original content and forms."""
import re

from . import store, i18n
from .render import esc

HI = "/hi/kumbh-mela-2027/"
MR = "/mr/kumbhmela-2027/"
HI_STAY = "/hi/kumbh-mela-mein-rehne-ki-vyavastha/"
MR_STAY = "/mr/kumbhmela-nivas-vyavastha/"
STAY = "/blog/where-to-stay-nashik-kumbh-mela/"
HOTELS = "/blog/hotels-near-trimbakeshwar/"
PLAN = "/kumbh-mela-2027/plan-my-trip/"
DIRECTORY = "/kumbh-mela-2027/stay-directory/"
ASHRAM = "/blog/dharamshalas-ashrams-nashik-kumbh-2027/"
LINKS = {
    HI: (("#tithiyan", "स्नान की तिथियाँ"), (HI_STAY, "कहाँ रुकें"), ("#parking", "पार्किंग"), ("#pass", "पास")),
    MR: (("#tarkha", "स्नानाच्या तारखा"), (MR_STAY, "कुठे राहावे"), ("#parking", "पार्किंग"), ("#pass", "पास")),
    HI_STAY: (("#kahan", "इलाके चुनें"), ("#dharamshala", "धर्मशालाएँ"), ("#trimbak", "त्र्यंबकेश्वर"), ("#kharch", "बजट")),
    MR_STAY: (("#kuthe", "भाग निवडा"), ("#dharmshala", "धर्मशाळा"), ("#trimbak", "त्र्यंबकेश्वर"), ("#kharch", "अंदाजपत्रक")),
    PLAN: (("#trip-enquiry", "Send an enquiry"), ("#trip-budget", "Estimate my budget"), (STAY + "#stay-finder", "Compare stay areas")),
    DIRECTORY: ((STAY + "#stay-finder", "Compare stay areas"), (PLAN + "#trip-enquiry", "Ask about a stay")),
    STAY: (("#find-a-stay", "Search hotels"), (PLAN + "#trip-enquiry", "Ask about a stay"), (ASHRAM, "Dharamshalas")),
    HOTELS: (("#find-a-stay", "Search hotels"), ("#hotel-to-temple-distances", "Temple distances"), ("#check", "Before booking")),
    ASHRAM: (("#areas", "Compare areas"), ("#booking", "How to book"), ("#scams", "Avoid scams")),
}
CSS = '<link rel="stylesheet" href="/godavari/journey.css" />'
START, END = "<!-- NT-JOURNEY -->", "<!-- /NT-JOURNEY -->"


def dates(lang):
    facts = {f["id"]: f for f in store.load("facts")["facts"]}
    if lang == "hi":
        heading, both, fmt = "अमृत स्नान की तिथियाँ", "दोनों स्थान", i18n.hi_date
    else:
        heading, both, fmt = "अमृत स्नानाच्या तारखा", "दोन्ही ठिकाणी", i18n.mr_date
    days = []
    for key, place in zip(("1", "2", "3.nashik", "3.trimbak"), (both, both, "रामकुंड, नाशिक", "कुशावर्त, त्र्यंबकेश्वर")):
        fact = facts["kumbh.snan." + key]
        if fact["status"] != "verified":
            return ""  # leave the detailed calendar and status labels in control
        iso = fact["value"]
        days.append('<li><time datetime="%s">%s</time><span>%s</span></li>' % (esc(iso), esc(fmt(iso)), place))
    return '<section class="river-days"><h2>%s</h2><ol>%s</ol></section>' % (heading, "".join(days))


def apply(html, path):
    if path not in LINKS:
        return html
    html = re.sub(re.escape(START) + '.*?' + re.escape(END), '', html, flags=re.S)
    if 'href="/godavari/journey.css' not in html:   # with or without its version
        html = html.replace("</head>", CSS + "\n</head>", 1)
    lang = i18n.lang_of(path)
    links = ''.join('<a href="%s">%s</a>' % (url, esc(label)) for url, label in LINKS[path])
    label = {"mr": "प्रवासाचे नियोजन", "hi": "यात्रा की योजना"}.get(lang, "Plan your visit")
    actions = START + '<nav class="river-links" aria-label="%s">%s</nav>' % (label, links) + END
    if path == STAY:
        pos = html.index('<div class="article-meta">', html.index('<div class="article-hero">'))
    else:
        pos = html.index('</p>', html.index('<p class="ph-lede">')) + 4
    html = html[:pos] + actions + html[pos:]
    if path in (HI, MR):
        pos = html.index("<!-- BEGIN:NT-KUMBH-BAND -->")
        html = html[:pos] + START + dates(lang) + END + html[pos:]
    return html

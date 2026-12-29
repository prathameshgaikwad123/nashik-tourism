"""Shared pieces for the five Marathi pages.

Original Marathi pages, not translations: each page module writes its own prose. What is shared
here is only structure (quick answer, byline, status chips, source list, FAQ, cross-links) and the
rule that every status chip is read from the same data the English page reads, so a Marathi page can
never carry a stronger label than its English twin. Dates come from data/facts.json; nothing is typed in.
"""
import json
import os

from nt import aeo, departures, i18n, pagekit, store
from nt.paths import SITE
from nt.render import FACT_BADGES, esc, ext_link

PUBLISHED = "2026-11-30"          # the day these pages were first written
MODIFIED = "2026-11-30"
ORG = "NashikTourism.com संपादकीय चमू"
HUB = "/mr/kumbhmela-2027/"

TITLES = {  # short Marathi names used in cross-links and breadcrumbs
    "/mr/trimbakeshwar-te-nashik-antar/": "नाशिक ते त्र्यंबकेश्वर अंतर आणि मार्ग",
    "/mr/kumbhmela-2027/": "कुंभमेळा 2027: सिंहस्थ मार्गदर्शक",
    "/mr/kumbhmela-2027-snan-tarkha/": "कुंभमेळा 2027 स्नान तारखा",
    "/mr/kumbhmela-e-pass/": "कुंभमेळा ई-पास आणि नोंदणी",
    "/mr/kumbhmela-nivas-vyavastha/": "कुंभमेळ्यात नाशिकमध्ये कुठे राहावे",
}
BLURBS = {
    "/mr/trimbakeshwar-te-nashik-antar/": "रस्त्याने किती कि.मी., किती वेळ, कोणत्या ठिकाणाहून किती.",
    "/mr/kumbhmela-2027/": "तारखा, दोन्ही ठिकाणे, पास, पार्किंग आणि सुरक्षा: एका पानावर.",
    "/mr/kumbhmela-2027-snan-tarkha/": "प्राधिकरणाने जाहीर केलेले अमृत स्नानाचे चार दिनांक.",
    "/mr/kumbhmela-e-pass/": "पास किंवा नोंदणी जाहीर झाली आहे का, आणि फसवणुकीपासून कसे वाचावे.",
    "/mr/kumbhmela-nivas-vyavastha/": "कोणत्या भागात राहावे, धर्मशाळा आणि खासगी तंबू नगरी.",
}


def fact(fid):
    return next(f for f in store.load("facts")["facts"] if f["id"] == fid)


def chip(status, date=None):
    """Marathi claim chip. Same markup/classes as the English chip, so style.css colours it identically.
    Only a 'verified' status ever shows a date inside the chip."""
    glyph, _ = FACT_BADGES[status]
    txt = i18n.STATUS_MR[status]
    if status == "verified" and date:
        txt += " " + i18n.mr_date(date)
    return '<span class="st st-fact st-%s"><span class="st-i" aria-hidden="true">%s</span>%s</span>' % (status, glyph, esc(txt))


def fchip(fid):
    f = fact(fid)
    return chip(f["status"], f.get("verifiedAt"))


def fdate(fid):
    return i18n.mr_date(fact(fid)["value"])


def side_list(rows):
    """Sidebar facts. Values and chips are built from the data (fdate/fchip/chip), never typed in a page module."""
    return '<ul class="date-list">%s</ul>' % "".join('<li><span class="dl">%s</span><span class="dv">%s</span></li>' % r for r in rows)


def src(url, name):
    return ext_link(url, esc(name), item="mr")


# Source names in Marathi script (proper nouns transliterated). The URL is the same one the English page links.
SRC = {
    "ntka-faq": ("https://simhasthamahakumbh.maharashtra.gov.in/faqs", "नाशिक–त्र्यंबकेश्वर कुंभमेळा प्राधिकरण: अधिकृत प्रश्नोत्तरे (पान 17 नोव्हेंबर 2026 रोजी अद्यतनित)"),
    "ntka-site": ("https://simhasthamahakumbh.maharashtra.gov.in/", "सिंहस्थ कुंभमेळा अधिकृत संकेतस्थळ"),
    "ntka": ("https://divcomnashik.maharashtra.gov.in/en/about-nashik-trimbakeshwar-authority/", "नाशिक–त्र्यंबकेश्वर कुंभमेळा प्राधिकरण (नाशिक विभागीय आयुक्त कार्यालय)"),
    "divcom-gr": ("https://divcomnashik.maharashtra.gov.in/en/acts-and-government-resolutions/", "नाशिक विभागीय आयुक्त: अधिनियम व शासन निर्णय"),
    "divcom-approvals": ("https://divcomnashik.maharashtra.gov.in/en/administrative-approvals/", "नाशिक विभागीय आयुक्त: प्रशासकीय मान्यता"),
    "dgipr": ("https://dgipr.maharashtra.gov.in/", "महाराष्ट्र माहिती व जनसंपर्क महासंचालनालय"),
    "pib": ("https://www.pib.gov.in/", "पत्र सूचना कार्यालय, भारत सरकार"),
    "pib-upgrade": ("https://www.pib.gov.in/PressReleasePage.aspx?PRID=2153377&reg=3&lang=2", "पत्र सूचना कार्यालय: नाशिकसाठी मोठी रेल्वे पायाभूत सुविधा घोषणा"),
    "fpj-attend": ("https://www.freepressjournal.in/pune/nashik-kumbh-mela-2027-govt-plans-tent-cities-helicopter-service-for-jyotirlinga-circuit", "फ्री प्रेस जर्नल (नाशिक)"),
    "fpj-devplan": ("https://www.freepressjournal.in/pune/nashik-cm-devendra-fadnavis-orders-speedy-completion-of-34732-crore-kumbh-development-plan", "फ्री प्रेस जर्नल: मुख्यमंत्र्यांचा आढावा"),
    "fpj-buses": ("https://www.freepressjournal.in/pune/nashik-4500-buses-planned-for-simhastha-kumbh-mela-2027-over-33-lakh-devotees-to-get-daily-transport", "फ्री प्रेस जर्नल: 4,500 बसचे नियोजन"),
    "fpj-health": ("https://www.freepressjournal.in/pune/nashik-136-health-centres-190-ambulances-to-be-deployed-for-simhastha", "फ्री प्रेस जर्नल: 136 आरोग्य केंद्रे, 190 रुग्णवाहिका"),
    "ntka-contact": ("https://divcomnashik.maharashtra.gov.in/en/contact-details/", "प्राधिकरणाचे अधिकृत संपर्क पान"),
    "mtdc": ("https://www.maharashtratourism.gov.in/", "महाराष्ट्र पर्यटन (एमटीडीसी)"),
    "msrtc": ("https://msrtc.maharashtra.gov.in/", "महाराष्ट्र राज्य रस्ते परिवहन महामंडळ (एसटी)"),
    "fpj-live": ("https://www.freepressjournal.in/pune/nashik-official-website-for-2027-simhastha-kumbh-goes-live-offers-pilgrim-information", "फ्री प्रेस जर्नल (4 नोव्हेंबर 2026)"),
    "punekar-live": ("https://www.punekarnews.in/?p=249172", "पुणेकर न्यूज"),
    "fpj-84": ("https://www.freepressjournal.in/pune/nashik-84-religious-organisations-complete-online-registration-for-simhastha-kumbh-2027", "फ्री प्रेस जर्नल"),
    "punekar-reg": ("https://www.punekarnews.in/?p=240955", "पुणेकर न्यूज"),
    "punekar-kd": ("https://www.punekarnews.in/kumbhdoot-ai-agent-for-every-pilgrimage-app-launched-to-support-devotees-at-nashik-simhastha-2027/", "पुणेकर न्यूज: कुंभदूत"),
    "fpj-tent": ("https://www.freepressjournal.in/pune/nashik-private-tent-cities-to-expand-accommodation-for-simhastha-2027-pilgrims", "फ्री प्रेस जर्नल (29 सप्टेंबर 2026)"),
    "punekar-tent": ("https://www.punekarnews.in/?p=245938", "पुणेकर न्यूज"),
    "erail": ("https://erail.in/info/nasik-road-railway-station-NK", "ईरेल: नाशिक रोड स्थानक"),
    "nashik-gov-trimbak": ("https://nashik.gov.in/tourist-place/trimbakeshwar/", "नाशिक जिल्हा प्रशासन: त्र्यंबकेश्वर पान (शहरापासून सुमारे 30 कि.मी.)"),
    "ntes": ("https://enquiry.indianrail.gov.in/ntes/", "राष्ट्रीय गाडी चौकशी प्रणाली"),
    "central-railway": ("https://cr.indianrailways.gov.in/", "मध्य रेल्वे"),
}


def s(key):
    u, n = SRC[key]
    return src(u, n)


# ── Components ───────────────────────────────────────────────────────────────
def quick(text_html):
    return ('<!-- BEGIN:NT-QA -->\n<div class="quick-answer" data-quick-answer>\n  <p class="qa-label">थोडक्यात उत्तर</p>\n'
            '  <p class="qa-text">%s</p>\n</div>\n<!-- END:NT-QA -->' % text_html)


def byline(verified_note):
    return ('<p class="byline" data-byline>%s &middot; अखेरचे अद्यतन <time datetime="%s">%s</time> &middot; प्रकाशित <time datetime="%s">%s</time>'
            ' &middot; अखेरची पडताळणी: %s</p>' % (esc(ORG), MODIFIED, esc(i18n.mr_date(MODIFIED)), PUBLISHED, esc(i18n.mr_date(PUBLISHED)), verified_note))


def status_help():
    return """<div class="status-notice" role="note"><p class="sn-title">आकडे आणि माहिती कशी वाचावी</p>
  <p>या पानावरील प्रत्येक आकड्यासोबत त्याची स्थिती दिलेली आहे. <strong>पडताळले</strong> म्हणजे आमच्या संपादकांनी दिलेला स्रोत स्वतः वाचला आणि तो त्या माहितीला आधार देतो. <strong>स्रोतांनुसार</strong> म्हणजे नमूद स्रोत ती माहिती देतात, पण संपादकांनी अजून तपासलेली नाही. <strong>स्रोतांत मतभेद</strong> म्हणजे प्रकाशित आकडे एकमेकांशी जुळत नाहीत, म्हणून आम्ही सर्व दाखवतो. <strong>जाण्यापूर्वी तपासा</strong> म्हणजे आम्ही त्या तपशीलाची पुष्टी करू शकलो नाही. मार्ग, भाडे आणि वेळापत्रके बदलतात; प्रवासापूर्वी संबंधित यंत्रणेकडे खात्री करा.</p></div>"""


def official_dates():
    """The six official dates, read from facts.json. If any of them is no longer verified, the box says so
    instead of showing a green tick it has not earned."""
    ids = ["kumbh.mela.opening", "kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak", "kumbh.mela.closing"]
    fs = [fact(i) for i in ids]
    d = {f["id"]: f["value"] for f in fs}
    allv = all(f["status"] == "verified" for f in fs)
    when = max(f.get("verifiedAt") or "" for f in fs)
    head = ("अधिकृत तारखा, 22 नोव्हेंबर 2026 रोजी प्राधिकरणाच्या प्रश्नोत्तरांशी पडताळलेल्या:" if allv
            else "प्राधिकरणाच्या प्रश्नोत्तरांतील तारखा (काही अद्याप पडताळलेल्या नाहीत; प्रत्येकीवरील चिन्ह पाहा):")
    chips = chip("verified", when) if allv else chip("reported")
    return ('<div class="official-dates"><p><strong>%s</strong> मेळा सुरू: %s &middot; अमृत स्नान: %s, %s, %s (नाशिक) आणि %s (त्र्यंबकेश्वर) &middot; मेळा समाप्त: %s. %s</p></div>'
            % (head, i18n.mr_date(d["kumbh.mela.opening"]), i18n.mr_date(d["kumbh.snan.1"]), i18n.mr_date(d["kumbh.snan.2"]),
               i18n.mr_date(d["kumbh.snan.3.nashik"]), i18n.mr_date(d["kumbh.snan.3.trimbak"]), i18n.mr_date(d["kumbh.mela.closing"]), chips))


def sources(groups, heading="दावेनिहाय स्रोत"):
    """groups: [(claim html, [source key from SRC])]"""
    items = "".join('<li><span class="sl-claim">%s</span> <span class="sl-src">%s</span></li>' % (c, "; ".join(s(k) if isinstance(k, str) else src(*k) for k in ks))
                    for c, ks in groups)
    return '<section class="source-list" aria-labelledby="sources-by-claim"><h2 id="sources-by-claim">%s</h2><ul>%s</ul></section>' % (esc(heading), items)


def verify(status_note, caveat):
    return """<aside class="verify-block" aria-labelledby="verify-h">
  <h2 id="verify-h">हे पान किती ताजे आहे?</h2>
  <p><strong>अखेरची पडताळणी:</strong> %s</p>
  <p class="verify-caveat">%s</p>
  <p class="verify-caveat">हे मराठी पान स्वतंत्रपणे मराठी वाचकासाठी लिहिलेले आहे आणि त्याच्या इंग्रजी जोडीदार पानाच्या स्थितीचे अनुसरण करते: इंग्रजी पानावर एखादी माहिती &ldquo;वृत्तांनुसार&rdquo; असेल, तर येथेही तीच स्थिती आहे. स्थिती कधीही वरच्या दर्जाची केली जात नाही.</p>
</aside>""" % (status_note, caveat)


def faq(pairs):
    items = "".join("<h3>%s</h3>\n    <p>%s</p>" % (esc(q), a) for q, a in pairs)
    return '<h2 id="faq">वारंवार विचारले जाणारे प्रश्न</h2>\n    %s' % items


def more_guides(path):
    links = "".join('<li><a href="%s">%s</a> <span class="muted">&mdash; %s</span></li>' % (p, TITLES[p], BLURBS[p]) for p in i18n.MR_PATHS if p != path)
    return '<h2 id="more">इतर मराठी मार्गदर्शक</h2><ul>%s</ul>' % links


def side(path, key_facts_html=""):
    links = "".join('<li><a href="%s">%s</a></li>' % (p, TITLES[p]) for p in i18n.MR_PATHS if p != path)
    cards = []
    if key_facts_html:
        cards.append('<div class="sidebar-card"><h3>महत्त्वाचे मुद्दे</h3>%s</div>' % key_facts_html)
    cards.append('<div class="sidebar-card"><h3>इतर मराठी मार्गदर्शक</h3><ul class="toc-list">%s</ul></div>' % links)
    return '<aside class="sidebar">\n%s\n  </aside>' % "\n".join(cards)


def crumbs(path, label):
    if path == HUB:
        return [("कुंभमेळा 2027", None)]
    return [("कुंभमेळा 2027", HUB), (label, None)]


def build(path, *, title, h1, lede, description, quick_html, body, faq_pairs, side_html, label, verified_note, caveat,
          eyebrow="मराठी मार्गदर्शक", about=None, modified=None):
    cr = crumbs(path, label)
    by = byline(verified_note)
    head = pagekit.page_head(h1, lede, crumbs=cr, eyebrow=eyebrow, extra=by, bc_label="ब्रेडक्रम्ब मार्ग")
    article = """<div class="article-wrap">
  <article class="article-body" data-reading-body>
%s
%s
%s
%s
%s
%s
%s
  </article>
  %s
</div>""" % (quick_html, status_help(), official_dates(), body, faq(faq_pairs), sources_block(path), verify(verified_note, caveat) + more_guides(path), side_html)
    mod = modified or MODIFIED   # structured-data / sitemap date; the visible byline keeps MODIFIED (the verification date)
    art = aeo.article_ld(path, h1, description, PUBLISHED, mod, pagekit.OG_DEFAULT, about=about)
    art["inLanguage"] = "mr"
    faq_ld = aeo.faq_ld([(q, aeo.plain(a)) for q, a in faq_pairs], path)
    org = aeo.organization_ld()
    org["name"] = aeo.seo()["organization"]["name"]
    html = pagekit.render(path, title, description, head + "\n" + article, crumbs=cr, jsonld=[art, faq_ld, org], raw_title=True,
                          extra_head=departures.HEAD + '<script src="/kumbh-mela-2027/hub.js" defer></script>' if path == "/mr/kumbhmela-2027/" else
                          ('<script src="/trip-origin.js" defer></script>' if path == departures.STAY["mr"] else ""),
                          page_type="WebPage", modified=mod, published=PUBLISHED, lang="mr")
    html = html.replace('<meta property="og:type" content="website" />', '<meta property="og:type" content="article" />', 1)
    pagekit.write(path, html)
    return html


_SOURCES = {}


def set_sources(path, groups):
    _SOURCES[path] = groups


def sources_block(path):
    return sources(_SOURCES[path])

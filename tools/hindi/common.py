"""Shared pieces for the five Hindi pages (/hi/), mirroring tools/marathi/common.py.

Original Hindi pages written for a pilgrim reader, not word-for-word renderings of the English. Structure only is shared; each page
module writes its own prose. Every status chip and every date is read from the same data as the English twin (facts.json,
distances.json), so a Hindi page can never carry a stronger label than its English page.

The pages are noindex (no hreflang, out of the sitemap) until data/site-config.json > i18n.hindiIndexable is set after a native-speaker proofread.
"""
from nt import aeo, departures, i18n, pagekit, store
from nt.render import FACT_BADGES, esc, ext_link

PUBLISHED = "2026-12-01"
MODIFIED = "2026-12-01"
ORG = "NashikTourism.com संपादकीय टीम"
HUB = "/hi/kumbh-mela-2027/"
FORM = "/kumbh-mela-2027/plan-my-trip/"

TITLES = {
    "/hi/trimbakeshwar-se-nashik-doori/": "त्र्यंबकेश्वर से नाशिक की दूरी और रास्ता",
    "/hi/kumbh-mela-2027/": "कुंभ मेला 2027: सिंहस्थ मार्गदर्शिका",
    "/hi/kumbh-mela-2027-snan-tithiyan/": "कुंभ मेला 2027 स्नान तिथियाँ",
    "/hi/kumbh-mela-e-pass/": "कुंभ मेला ई-पास और पंजीकरण",
    "/hi/kumbh-mela-mein-rehne-ki-vyavastha/": "कुंभ मेले में नाशिक में कहाँ रुकें",
}
BLURBS = {
    "/hi/trimbakeshwar-se-nashik-doori/": "सड़क से कितने किलोमीटर, कितना समय, किस जगह से कितनी दूरी।",
    "/hi/kumbh-mela-2027/": "तिथियाँ, दोनों स्थान, पास, पार्किंग और सुरक्षा: एक ही पन्ने पर।",
    "/hi/kumbh-mela-2027-snan-tithiyan/": "प्राधिकरण द्वारा घोषित अमृत स्नान की चार तारीखें।",
    "/hi/kumbh-mela-e-pass/": "पास या पंजीकरण की घोषणा हुई है या नहीं, और ठगी से कैसे बचें।",
    "/hi/kumbh-mela-mein-rehne-ki-vyavastha/": "किस इलाके में रुकें, धर्मशालाएँ और निजी तंबू नगरी।",
}


def fact(fid):
    return next(f for f in store.load("facts")["facts"] if f["id"] == fid)


def chip(status, date=None):
    glyph, _ = FACT_BADGES[status]
    txt = i18n.STATUS_HI[status]
    if status == "verified" and date:
        txt += " " + i18n.hi_date(date)
    return '<span class="st st-fact st-%s"><span class="st-i" aria-hidden="true">%s</span>%s</span>' % (status, glyph, esc(txt))


def fchip(fid):
    f = fact(fid)
    return chip(f["status"], f.get("verifiedAt"))


def fdate(fid):
    return i18n.hi_date(fact(fid)["value"])


def side_list(rows):
    return '<ul class="date-list">%s</ul>' % "".join('<li><span class="dl">%s</span><span class="dv">%s</span></li>' % r for r in rows)


def src(url, name):
    return ext_link(url, esc(name), item="hi")


SRC = {
    "ntka-faq": ("https://simhasthamahakumbh.maharashtra.gov.in/faqs", "नाशिक–त्र्यंबकेश्वर कुंभ मेला प्राधिकरण: आधिकारिक प्रश्नोत्तर (पृष्ठ 17 नवंबर 2026 को अपडेट)"),
    "ntka-site": ("https://simhasthamahakumbh.maharashtra.gov.in/", "सिंहस्थ कुंभ मेला आधिकारिक वेबसाइट"),
    "ntka": ("https://divcomnashik.maharashtra.gov.in/en/about-nashik-trimbakeshwar-authority/", "नाशिक–त्र्यंबकेश्वर कुंभ मेला प्राधिकरण (नाशिक संभागीय आयुक्त कार्यालय)"),
    "divcom-gr": ("https://divcomnashik.maharashtra.gov.in/en/acts-and-government-resolutions/", "नाशिक संभागीय आयुक्त: अधिनियम और शासन निर्णय"),
    "divcom-approvals": ("https://divcomnashik.maharashtra.gov.in/en/administrative-approvals/", "नाशिक संभागीय आयुक्त: प्रशासकीय स्वीकृतियाँ"),
    "dgipr": ("https://dgipr.maharashtra.gov.in/", "महाराष्ट्र सूचना एवं जनसंपर्क महानिदेशालय"),
    "pib": ("https://www.pib.gov.in/", "पत्र सूचना कार्यालय, भारत सरकार"),
    "pib-upgrade": ("https://www.pib.gov.in/PressReleasePage.aspx?PRID=2153377&reg=3&lang=2", "पत्र सूचना कार्यालय: नाशिक के लिए बड़ी रेल अवसंरचना घोषणा"),
    "fpj-attend": ("https://www.freepressjournal.in/pune/nashik-kumbh-mela-2027-govt-plans-tent-cities-helicopter-service-for-jyotirlinga-circuit", "फ्री प्रेस जर्नल (नाशिक)"),
    "fpj-devplan": ("https://www.freepressjournal.in/pune/nashik-cm-devendra-fadnavis-orders-speedy-completion-of-34732-crore-kumbh-development-plan", "फ्री प्रेस जर्नल: मुख्यमंत्री की समीक्षा"),
    "fpj-buses": ("https://www.freepressjournal.in/pune/nashik-4500-buses-planned-for-simhastha-kumbh-mela-2027-over-33-lakh-devotees-to-get-daily-transport", "फ्री प्रेस जर्नल: 4,500 बसों की योजना"),
    "fpj-health": ("https://www.freepressjournal.in/pune/nashik-136-health-centres-190-ambulances-to-be-deployed-for-simhastha", "फ्री प्रेस जर्नल: 136 स्वास्थ्य केंद्र, 190 एंबुलेंस"),
    "ntka-contact": ("https://divcomnashik.maharashtra.gov.in/en/contact-details/", "प्राधिकरण का आधिकारिक संपर्क पृष्ठ"),
    "mtdc": ("https://www.maharashtratourism.gov.in/", "महाराष्ट्र पर्यटन (एमटीडीसी)"),
    "msrtc": ("https://msrtc.maharashtra.gov.in/", "महाराष्ट्र राज्य सड़क परिवहन निगम (एमएसआरटीसी)"),
    "fpj-live": ("https://www.freepressjournal.in/pune/nashik-official-website-for-2027-simhastha-kumbh-goes-live-offers-pilgrim-information", "फ्री प्रेस जर्नल (4 नवंबर 2026)"),
    "punekar-live": ("https://www.punekarnews.in/?p=249172", "पुणेकर न्यूज़"),
    "fpj-84": ("https://www.freepressjournal.in/pune/nashik-84-religious-organisations-complete-online-registration-for-simhastha-kumbh-2027", "फ्री प्रेस जर्नल"),
    "punekar-reg": ("https://www.punekarnews.in/?p=240955", "पुणेकर न्यूज़"),
    "punekar-kd": ("https://www.punekarnews.in/kumbhdoot-ai-agent-for-every-pilgrimage-app-launched-to-support-devotees-at-nashik-simhastha-2027/", "पुणेकर न्यूज़: कुंभदूत"),
    "fpj-tent": ("https://www.freepressjournal.in/pune/nashik-private-tent-cities-to-expand-accommodation-for-simhastha-2027-pilgrims", "फ्री प्रेस जर्नल (29 सितंबर 2026)"),
    "punekar-tent": ("https://www.punekarnews.in/?p=245938", "पुणेकर न्यूज़"),
    "erail": ("https://erail.in/info/nasik-road-railway-station-NK", "ईरेल: नाशिक रोड स्टेशन"),
    "nashik-gov-trimbak": ("https://nashik.gov.in/tourist-place/trimbakeshwar/", "नाशिक जिला प्रशासन: त्र्यंबकेश्वर पृष्ठ (शहर से लगभग 30 किमी)"),
    "ntes": ("https://enquiry.indianrail.gov.in/ntes/", "राष्ट्रीय ट्रेन पूछताछ प्रणाली"),
    "central-railway": ("https://cr.indianrailways.gov.in/", "मध्य रेलवे"),
}


def s(key):
    u, n = SRC[key]
    return src(u, n)


def quick(text_html):
    return ('<!-- BEGIN:NT-QA -->\n<div class="quick-answer" data-quick-answer>\n  <p class="qa-label">संक्षिप्त उत्तर</p>\n'
            '  <p class="qa-text">%s</p>\n</div>\n<!-- END:NT-QA -->' % text_html)


def byline(verified_note):
    return ('<p class="byline" data-byline>%s &middot; अंतिम अपडेट <time datetime="%s">%s</time> &middot; प्रकाशित <time datetime="%s">%s</time>'
            ' &middot; अंतिम सत्यापन: %s</p>' % (esc(ORG), MODIFIED, esc(i18n.hi_date(MODIFIED)), PUBLISHED, esc(i18n.hi_date(PUBLISHED)), verified_note))


def status_help():
    return """<div class="status-notice" role="note"><p class="sn-title">आँकड़े और जानकारी कैसे पढ़ें</p>
  <p>इस पन्ने पर हर आँकड़े के साथ उसकी स्थिति दी गई है। <strong>सत्यापित</strong> का अर्थ है कि हमारे संपादकों ने दिया गया स्रोत स्वयं पढ़ा और वह उस जानकारी का समर्थन करता है। <strong>स्रोतों के अनुसार</strong> का अर्थ है कि बताए गए स्रोत यह जानकारी देते हैं, पर संपादकों ने उसे अभी जाँचा नहीं है। <strong>स्रोतों में मतभेद</strong> का अर्थ है कि प्रकाशित आँकड़े आपस में मेल नहीं खाते, इसलिए हम सभी दिखाते हैं। <strong>जाने से पहले जाँच लें</strong> का अर्थ है कि हम उस जानकारी की पुष्टि नहीं कर सके। रास्ते, किराए और समय-सारणियाँ बदलती रहती हैं; यात्रा से पहले संबंधित संस्था से पुष्टि कर लें।</p></div>"""


def official_dates():
    """The six official dates from facts.json. If any is no longer verified the box says so instead of showing a tick it has not earned."""
    ids = ["kumbh.mela.opening", "kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak", "kumbh.mela.closing"]
    fs = [fact(i) for i in ids]
    d = {f["id"]: f["value"] for f in fs}
    allv = all(f["status"] == "verified" for f in fs)
    when = max(f.get("verifiedAt") or "" for f in fs)
    head = ("आधिकारिक तिथियाँ, 22 नवंबर 2026 को प्राधिकरण के प्रश्नोत्तर से सत्यापित:" if allv
            else "प्राधिकरण के प्रश्नोत्तर की तिथियाँ (कुछ अभी सत्यापित नहीं; हर तिथि पर लगा चिह्न देखें):")
    chips = chip("verified", when) if allv else chip("reported")
    return ('<div class="official-dates"><p><strong>%s</strong> मेला शुरू: %s &middot; अमृत स्नान: %s, %s, %s (नाशिक) और %s (त्र्यंबकेश्वर) &middot; मेला समाप्त: %s. %s</p></div>'
            % (head, i18n.hi_date(d["kumbh.mela.opening"]), i18n.hi_date(d["kumbh.snan.1"]), i18n.hi_date(d["kumbh.snan.2"]),
               i18n.hi_date(d["kumbh.snan.3.nashik"]), i18n.hi_date(d["kumbh.snan.3.trimbak"]), i18n.hi_date(d["kumbh.mela.closing"]), chips))


def sources(groups, heading="दावे के अनुसार स्रोत"):
    items = "".join('<li><span class="sl-claim">%s</span> <span class="sl-src">%s</span></li>' % (c, "; ".join(s(k) if isinstance(k, str) else src(*k) for k in ks))
                    for c, ks in groups)
    return '<section class="source-list" aria-labelledby="sources-by-claim"><h2 id="sources-by-claim">%s</h2><ul>%s</ul></section>' % (esc(heading), items)


def verify(status_note, caveat):
    return """<aside class="verify-block" aria-labelledby="verify-h">
  <h2 id="verify-h">यह पन्ना कितना ताज़ा है?</h2>
  <p><strong>अंतिम सत्यापन:</strong> %s</p>
  <p class="verify-caveat">%s</p>
  <p class="verify-caveat">यह हिंदी पन्ना हिंदी पाठक के लिए अलग से लिखा गया है और अपने अंग्रेज़ी पन्ने की स्थिति का पालन करता है: अंग्रेज़ी पन्ने पर कोई जानकारी &ldquo;रिपोर्टों के अनुसार&rdquo; है, तो यहाँ भी वही स्थिति है। स्थिति को कभी ऊपर के दर्जे में नहीं बदला जाता।</p>
</aside>""" % (status_note, caveat)


def faq(pairs):
    items = "".join("<h3>%s</h3>\n    <p>%s</p>" % (esc(q), a) for q, a in pairs)
    return '<h2 id="faq">अक्सर पूछे जाने वाले प्रश्न</h2>\n    %s' % items


def more_guides(path):
    links = "".join('<li><a href="%s">%s</a> <span class="muted">&mdash; %s</span></li>' % (p, TITLES[p], BLURBS[p]) for p in i18n.HI_PATHS if p != path)
    return '<h2 id="more">अन्य हिंदी मार्गदर्शिकाएँ</h2><ul>%s</ul>' % links


def side(path, key_facts_html=""):
    links = "".join('<li><a href="%s">%s</a></li>' % (p, TITLES[p]) for p in i18n.HI_PATHS if p != path)
    cards = []
    if key_facts_html:
        cards.append('<div class="sidebar-card"><h3>मुख्य बातें</h3>%s</div>' % key_facts_html)
    cards.append('<div class="sidebar-card"><h3>अन्य हिंदी मार्गदर्शिकाएँ</h3><ul class="toc-list">%s</ul></div>' % links)
    return '<aside class="sidebar">\n%s\n  </aside>' % "\n".join(cards)


def crumbs(path, label):
    if path == HUB:
        return [("कुंभ मेला 2027", None)]
    return [("कुंभ मेला 2027", HUB), (label, None)]


_SOURCES = {}


def set_sources(path, groups):
    _SOURCES[path] = groups


def build(path, *, title, h1, lede, description, quick_html, body, faq_pairs, side_html, label, verified_note, caveat,
          eyebrow="हिंदी मार्गदर्शिका", about=None, modified=None):
    cr = crumbs(path, label)
    head = pagekit.page_head(h1, lede, crumbs=cr, eyebrow=eyebrow, extra=byline(verified_note), bc_label="ब्रेडक्रम्ब मार्ग")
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
</div>""" % (quick_html, status_help(), official_dates(), body, faq(faq_pairs), sources(_SOURCES[path]), verify(verified_note, caveat) + more_guides(path), side_html)
    mod = modified or MODIFIED   # structured-data / sitemap date; the visible byline keeps MODIFIED (the verification date)
    art = aeo.article_ld(path, h1, description, PUBLISHED, mod, pagekit.OG_DEFAULT, about=about)
    art["inLanguage"] = "hi"
    faq_ld = aeo.faq_ld([(q, aeo.plain(a)) for q, a in faq_pairs], path)
    org = aeo.organization_ld()
    robots = "index, follow, max-image-preview:large" if i18n.hindi_live() else "noindex, follow"
    html = pagekit.render(path, title, description, head + "\n" + article, crumbs=cr, jsonld=[art, faq_ld, org], raw_title=True,
                          extra_head=departures.HEAD + '<script src="/kumbh-mela-2027/hub.js" defer></script>' if path == "/hi/kumbh-mela-2027/" else
                          ('<script src="/trip-origin.js" defer></script>' if path == departures.STAY["hi"] else ""),
                          page_type="WebPage", modified=mod, published=PUBLISHED, lang="hi", robots=robots)
    html = html.replace('<meta property="og:type" content="website" />', '<meta property="og:type" content="article" />', 1)
    pagekit.write(path, html)
    return html

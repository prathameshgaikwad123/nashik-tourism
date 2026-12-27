#!/usr/bin/env python3
"""
The Kumbh visual identity, applied to the Kumbh section only (the Kumbh ends in 2028; the brand must outlive it).

A page belongs to the Kumbh section when its path contains "kumbh": the hub, its live-updates page, the ten Kumbh
guides, and the three Marathi Kumbh pages. For each such page this script (idempotent, marker based):

  1. adds class "kumbh-theme" to <main id="main">  -> the shared section-header treatment and accent in style.css
  2. inserts the imagery band straight after the page head (hub + guides + Marathi pages)
  3. on the two hubs (/kumbh-mela-2027/ and /mr/kumbhmela-2027/) inserts the countdown module

IMAGES: only photographs the repo already uses on live pages, each with the alt text recorded in
data/destinations.json. Nothing new is added. The brief also names processions; the repo owns no procession
photograph, so that slot is left out rather than filled.

Usage:  python3 tools/apply-kumbh.py [--check]
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import countdown, i18n, journey  # noqa: E402
from nt.paths import DATA, ROOT, STANDALONE  # noqa: E402
from nt.render import esc  # noqa: E402

BAND = ("<!-- BEGIN:NT-KUMBH-BAND -->", "<!-- END:NT-KUMBH-BAND -->")
CD = ("<!-- BEGIN:NT-KUMBH-COUNTDOWN -->", "<!-- END:NT-KUMBH-COUNTDOWN -->")
HUBS = {"/kumbh-mela-2027/": "en", "/mr/kumbhmela-2027/": "mr", "/hi/kumbh-mela-2027/": "hi"}
CLD = "https://res.cloudinary.com/duhuxaukd/image/upload/"
HERO_PHOTO = "v1775450543/rishu-bhosale-LO0KOsgTEA0-unsplash_hqa4n3.jpg"   # the homepage hero: the Godavari riverfront at dusk


def dest_image(slug):
    for d in json.load(open(os.path.join(DATA, "destinations.json"), encoding="utf-8"))["destinations"]:
        if d["slug"] == slug:
            im = d["images"][0]
            return im["cloudinary"], im["alt"]
    raise SystemExit("destinations.json has no %s" % slug)


def slots(lang):
    ramkund, ramkund_alt = dest_image("panchavati")
    trimbak, trimbak_alt = dest_image("trimbakeshwar")
    if lang == "hi":
        return [(HERO_PHOTO, "शाम के समय नाशिक में गोदावरी नदी का किनारा", "गोदावरी के घाट", "नाशिक"),
                (ramkund, "पंचवटी में रामकुंड के पास गोदावरी की ओर उतरती सीढ़ियाँ", "रामकुंड", "पंचवटी, नाशिक"),
                (trimbak, "नाशिक के पश्चिम की पहाड़ियों की पृष्ठभूमि में त्र्यंबकेश्वर मंदिर", "त्र्यंबकेश्वर", "कुशावर्त तीर्थ के पास")]
    if lang == "mr":
        return [(HERO_PHOTO, "संध्याकाळच्या वेळी नाशिकमधील गोदावरी नदीकाठ", "गोदावरीचा काठ", "नाशिक"),
                (ramkund, "पंचवटीतील रामकुंडाजवळ गोदावरीकडे उतरणाऱ्या पायऱ्या", "रामकुंड", "पंचवटी, नाशिक"),
                (trimbak, "नाशिकच्या पश्चिमेकडील डोंगरांच्या पार्श्वभूमीवर त्र्यंबकेश्वर मंदिर", "त्र्यंबकेश्वर", "कुशावर्त तीर्थाजवळ")]
    return [(HERO_PHOTO, "The Godavari riverfront at Nashik at dusk", "The Godavari ghats", "Nashik"),
            (ramkund, ramkund_alt, "Ramkund", "Panchavati, Nashik"),
            (trimbak, trimbak_alt, "Trimbakeshwar", "Beside Kushavarta Tirth")]


def band_html(lang):
    figs = []
    for i, (img, alt, cap, sub) in enumerate(slots(lang)):
        base = CLD + "f_auto,q_auto,c_fill,g_auto,ar_3:2,"
        # The band sits near the top of <main>: its first image is inside the first mobile viewport and is the
        # LCP element on several guides, so it must not be lazy-loaded. The other two stay lazy.
        lazy = "" if i == 0 else ' loading="lazy"'
        figs.append('<figure class="kb-fig"><img src="%sw_640/%s" srcset="%sw_480/%s 480w, %sw_640/%s 640w, %sw_960/%s 960w" sizes="(min-width: 900px) 360px, 90vw" '
                    'alt="%s" width="640" height="427"%s decoding="async" /><figcaption><strong>%s</strong><span>%s</span></figcaption></figure>'
                    % (base, img, base, img, base, img, base, img, esc(alt), lazy, esc(cap), esc(sub)))
    label = {"mr": "कुंभमेळा: घाट आणि तीर्थस्थळे", "hi": "कुंभ मेला: घाट और तीर्थस्थल"}.get(lang, "The two Kumbh sites and the river between them")
    return '%s<section class="kumbh-band" aria-label="%s"><div class="kb-inner" tabindex="0">%s</div></section>%s\n' % (BAND[0], esc(label), "".join(figs), BAND[1])


def cd_html(lang):
    lead = ("<p class=\"kc-lead\">%s</p>" % {"mr": "पडताळलेली किंवा वृत्तांनुसार असलेली तारीखच येथे गणली जाते; ती कोणत्या स्थितीत आहे ते खाली दिसते.",
                                              "hi": "केवल सत्यापित या रिपोर्ट की गई तारीख़ की ही गिनती होती है; वह किस स्थिति में है, यह नीचे दिखता है."}.get(
        lang, "Counted from the date in our fact file, with the same status label and source as the rest of the site."))
    return '%s<section class="kumbh-countdown" aria-label="%s"><div class="kcd-inner">%s%s</div></section>%s\n' % (
        CD[0], {"mr": "उलटगणती", "hi": "उलटी गिनती"}.get(lang, "Countdown"), countdown.module_html(lang, cls="kc-count"), lead, CD[1])


def strip(html, pair):
    return re.sub(r"[ \t]*" + re.escape(pair[0]) + r".*?" + re.escape(pair[1]) + r"\n?", "", html, flags=re.S)


HEAD_END = re.compile(r'(<section class="page-head">.*?</section>\n?)', re.S)
NO_BAND = {"/kumbh-mela-2027/live-updates/", "/kumbh-mela-2027/plan-my-trip/", "/kumbh-mela-2027/stay-directory/"}      # data and form pages; the band is for the hub and the guides


def attach(html, extra, path):
    """Hand-written guides carry a nested-div hero, so they are anchored on the article wrapper that follows it;
    generated pages carry a .page-head section, so the extra goes straight after that."""
    main = html.index('<main id="main"')
    wrap = html.find('<div class="article-wrap"', main)
    if wrap != -1 and html.find('<section class="page-head">', main) == -1:
        return html[:wrap] + extra + html[wrap:]
    html, n = HEAD_END.subn(lambda m: m.group(1) + extra, html, count=1)
    if n != 1:
        raise SystemExit("ERROR: %s has neither a .page-head nor an .article-wrap to attach the Kumbh band to" % path)
    return html


def apply(html, path):
    lang = i18n.lang_of(path)
    html = strip(strip(html, BAND), CD)
    html, n = re.subn(r'<main id="main"(?: class="[^"]*")?>', '<main id="main" class="kumbh-theme">', html, count=1)
    if n != 1:
        raise SystemExit("ERROR: %s has no <main id=\"main\">" % path)
    if path == "/kumbh-mela-2027/" and "<!-- HUB-PHOTOS -->" in html:
        html = html.replace("<!-- HUB-PHOTOS -->", "<!-- HUB-PHOTOS -->" + band_html(lang), 1)
        return attach(html, cd_html(lang), path)
    band = "" if path in NO_BAND else band_html(lang)
    if band and path in journey.LINKS:
        label = {"mr": "घाटांची छायाचित्रे", "hi": "घाटों की तस्वीरें"}.get(lang, "View photos of the ghats")
        band = band.replace(BAND[0], BAND[0] + '<details class="river-photos"><summary>' + label + '</summary>').replace(BAND[1], '</details>' + BAND[1])
    extra = (cd_html(lang) if path in HUBS else "") + band
    return attach(html, extra, path) if extra else html


def kumbh_pages():
    out = []
    for dp, _d, files in os.walk(ROOT):
        if "index.html" in files:
            rel = os.path.relpath(os.path.join(dp, "index.html"), ROOT).replace(os.sep, "/")
            path = "/" if rel == "index.html" else "/" + rel[:-len("index.html")]
            if "kumbh" in path and not path.startswith("/embed/") and path not in STANDALONE:
                out.append(path)
    return sorted(out)


def main():
    check = "--check" in sys.argv
    changed = 0
    pages = kumbh_pages() + [journey.HOTELS]
    for path in pages:
        full = os.path.join(ROOT, path.strip("/"), "index.html")
        before = open(full, encoding="utf-8").read()
        themed = apply(before, path) if path != journey.HOTELS else before
        after = journey.apply(themed, path)
        if after != before:
            changed += 1
            if not check:
                open(full, "w", encoding="utf-8").write(after)
    print("%s %d of %d Kumbh page(s)" % ("would update" if check else "updated", changed, len(pages)))


if __name__ == "__main__":
    main()

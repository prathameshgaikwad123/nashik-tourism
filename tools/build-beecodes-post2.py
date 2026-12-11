#!/usr/bin/env python3
"""
BEECODES sponsored post #2 (Kaal Sarp Dosh at Trimbakeshwar). Same two-step flow as post #1 (tools/build-beecodes-preview.py).

STEP 1 (data/beecodes-post2.json mode "preview"): the page is written to /preview/bc-<12 hex>/ with noindex, nofollow, a fixed PREVIEW banner and no
link to it from anywhere on the site. The sitemap skips it because it carries noindex; robots.txt has Disallow: /preview/ and _headers sends
X-Robots-Tag for /preview/*. It is not in posts.json, pages.json, the search index, llms.txt or any feed.
STEP 2 (mode "live", only when the editor says "BEECODES paid post 2"): the page is served at finalPath, indexable, in the sitemap and in the blog
index marked Sponsored; the preview folder is deleted.

Exactly two outbound links, both rel="sponsored nofollow" (the docx had three; the first was removed on the sponsor deal's two-link limit).
The disclosure box and the Sponsored badge are part of the page. The artwork is used as supplied and captioned as the sponsor's.

Usage:  python3 tools/build-beecodes-post2.py
"""
import importlib.util
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nt import aeo, pagekit  # noqa: E402
from nt.paths import DATA, ROOT, SITE  # noqa: E402
from nt.render import esc  # noqa: E402

_spec = importlib.util.spec_from_file_location("bc1", os.path.join(HERE, "build-beecodes-preview.py"))
bc1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bc1)               # shared sponsored-page CSS and rel attribute

TITLE = "Kaal Sarp Dosh: Types, Remedies & Puja at Trimbakeshwar"
H1 = "Kaal Sarp Dosh: Understanding Its Types, Traditional Remedies and Puja at Trimbakeshwar"
DESC = ("A sponsored guide to Kaal Sarp Dosh: the twelve traditional types, how astrologers read them and what to know about "
        "puja at Trimbakeshwar. No outcome is guaranteed.")
IMG = "/img/blog/kaal-sarp-dosh-trimbakeshwar-hero.webp"
OG = "/img/blog/kaal-sarp-dosh-trimbakeshwar-og.webp"
ALT = "Illustration of Trimbakeshwar Temple with a Shivling, puja offerings and an astrology chart, for a Kaal Sarp Dosh guide"
REL = bc1.REL
LINK_PUJA = "https://trimbakpurohit.com/kaal-sarp-dosh-nivaran-puja-in-trimbakeshwar/"
LINK_BOOKING = "https://trimbakpurohit.com/trimbakeshwar-kaal-sarp-puja-dates-price-with-booking-procedure/"

CSS = bc1.CSS + """
    .spons-fig { margin: 0 0 1.25rem; }
    .spons-fig img { margin: 0; }
    .spons-fig figcaption { font-size: 0.82rem; color: #5d5a66; margin-top: 0.4rem; }
    .article-body h3 { margin-top: 1.4rem; }"""
CSS_LIVE = bc1.CSS_LIVE + CSS[len(bc1.CSS):]

TYPES = [
    ("Anant", "In Anant Kaal Sarp Dosh, Rahu occupies the first house, while Ketu occupies the seventh house. Astrologers relate this configuration to identity, confidence and partnerships."),
    ("Kulik", "Kulik kaal sarp dosh occurs when Rahu occupies the second house and Ketu the eighth."),
    ("Vasuki", "Vasuki Kaal Sarp Dosh occurs when Rahu occupies the third house, and Ketu occupies the ninth house. Astrologers associate this placement with communication, courage and beliefs."),
    ("Shankhpal", "Shankhpal Kaal Sarp Dosh occurs when Rahu occupies the fourth house, and Ketu occupies the tenth house."),
    ("Padma", "In Padma Kaal Sarp Dosh, Rahu occupies the fifth house, while Ketu occupies the eleventh house."),
    ("Mahapadma", "Mahapadma Kaal Sarp Dosh occurs when Rahu occupies the sixth house, and Ketu occupies the twelfth house."),
    ("Takshak", "Takshak Kaal Sarp Dosh occurs when Rahu occupies the seventh house, and Ketu occupies the first house. Astrologers associate this placement with marriage, partnerships and personal life."),
    ("Karkotak", "In Karkotak Kaal Sarp Dosh, Rahu occupies the eighth house, while Ketu occupies the second house."),
    ("Shankhachood", "Shankhachood Kaal Sarp Dosh occurs when Rahu occupies the ninth house, and Ketu occupies the third house."),
    ("Ghatak", "Ghatak Kaal Sarp Dosh occurs when Rahu occupies the tenth house, and Ketu occupies the fourth house."),
    ("Vishdhar", "Vishdhar Kaal Sarp Dosh occurs when Rahu occupies the eleventh house, and Ketu occupies the fifth house."),
    ("Sheshnag", "Sheshnag Kaal Sarp Dosh occurs when Rahu occupies the twelfth house, and Ketu occupies the sixth house."),
]

BODY = """
    <figure class="spons-fig"><img class="spons-hero" src="%(img)s" alt="%(alt)s" width="1600" height="900" loading="lazy" />
      <figcaption>Illustration supplied by the sponsor.</figcaption></figure>
    <div class="spons-box" data-sponsored-disclosure><p><strong>Sponsored post.</strong> This is a sponsored post written by a partner. NashikTourism.com has not verified the services or claims of the sites it links to. For our own sourced guide, see <a href="/discover-nashik/trimbakeshwar/">Trimbakeshwar Temple, Nashik &ndash; Visitor Guide</a>.</p></div>

    <h2 id="introduction">Introduction</h2>
    <p><strong>Kaal Sarp Dosh</strong> features in traditional Vedic astrology. Astrologers associate it with Rahu and Ketu, the shadow planets. According to one view, <strong>Kaal Sarp Dosh</strong> forms when all seven planets fall between Rahu and Ketu in a person&rsquo;s birth chart or horoscope.</p>

    <h2 id="what-does-kaal-sarp-dosh-mean-in-vedic-astrology">What Does Kaal Sarp Dosh Mean in Vedic Astrology?</h2>
    <p>Rahu and Ketu in Vedic astrology are the north and south nodes of the moon. The astrologers study these positions based on the location of the Sun, Moon, Mars, Mercury, Jupiter, Venus and Saturn. The traditional definition applies when all seven planets lie between Rahu and Ketu.</p>
    <p>Astrologers analyse the horoscope to examine the houses occupied by Rahu and Ketu, the positions and strengths of the other planets, and the overall chart.</p>
    <p>The rules of astrological schools may vary, so a competent astrologer or pandit can explain the chart in a particular context.</p>

    <h2 id="types-of-kaal-sarp-dosh">Types of Kaal Sarp Dosh and Their Traditional Interpretations</h2>
    <p>There are twelve types recognised in traditional astrology. Astrologers identify each type of Kaal Sarp Dosh by a distinct name that indicates the positions of Rahu and Ketu in the respective houses. The twelve types are listed below.</p>
%(types)s
    <p>Astrologers base these interpretations on astrological beliefs. Science has not established that Kaal Sarp Dosh causes problems in a person&rsquo;s life.</p>

    <h2 id="commonly-discussed-effects">Commonly Discussed Effects of Kaal Sarp Dosh</h2>
    <p>Some traditions attribute delays, uncertainty, and obstacles in a person&rsquo;s career to kaal sarp dosh. Astrologers can discuss with the person his/her career, finances, relationships, family responsibilities or confidence depending on the horoscope. They also take into account other planetary combinations.</p>
    <p>Individuals should not make fear-based statements or attribute all failures to kaal sarp dosh. People should use practical judgment and seek professional advice when making decisions about their health, finances, and relationships.</p>

    <h2 id="why-do-devotees-perform-kaal-sarp-dosh-puja-at-trimbakeshwar">Why Do Devotees Perform Kaal Sarp Dosh Puja at Trimbakeshwar?</h2>
    <p>The Trimbakeshwar Jyotirlinga, located in the Nashik district of Maharashtra, has a significant role in Hindu pilgrimage. Devotees visit Trimbakeshwar to worship Lord Shiva and to seek the blessings of Lord Shiva as part of their pilgrimage.</p>
    <p>Many devotees consider Trimbakeshwar Temple a spiritually important place for performing various rituals. When devotees plan a ritual at this pilgrimage centre, they often read up on the <strong><a href="%(puja)s" %(rel)s>Kaal Sarp Dosh Nivaran Puja Trimbakeshwar</a></strong> before they travel.</p>
    <p>Devotees perform <strong>Kaal Sarp Dosh Puja</strong> out of faith; however, the ritual does not guarantee benefits related to health, finances, or relationships.</p>

    <h2 id="kaal-sarp-dosh-puja-vidhi">Kaal Sarp Dosh Puja Vidhi: Understanding the Traditional Ritual Process</h2>
    <p>The <strong>kaal sarp dosh</strong> puja starts with a traditional Sankalp (or formal statement of intention) from the pandit. The devotee then joins in worship. The ritual consists of Ganesh worship, prayers to deities, Navagraha worship, mantra recitation and offering.</p>
    <p>The pandit usually leads the prayers and other rituals till the completion of the puja. Devotees should enquire about the personal details required, the timings of the puja and whether the pandit provides the samagri/things required for the puja.</p>
    <p>Many devotees regard <strong>Kaal Sarp Dosh Puja</strong> as a traditional remedy because it allows them to express their faith and find spiritual comfort. An experienced pandit can provide the meaning of each mantra and offering before conducting the puja.</p>
    <p>People can decide whether to perform <strong>Kaal Sarp Dosh Puja</strong> after considering the pandit&rsquo;s explanation and their family traditions. However, no ritual can guarantee a certain outcome.</p>
    <p>Devotees should make the arrangements for the puja in advance, particularly if multiple family members are attending the puja.</p>

    <h2 id="how-to-plan-and-book-kaal-sarp-dosh-puja-in-trimbakeshwar">How to Plan and Book Kaal Sarp Dosh Puja in Trimbakeshwar</h2>
    <p>Devotees should discuss their requirements before travelling to Trimbakeshwar temple. <strong><a href="%(booking)s" %(rel)s>Trimbakeshwar Kaal Sarp Dosh Puja booking</a></strong> requires reaching out to the pandit to verify the date, time, duration, and location of the puja.</p>
    <p>An experienced pandit can explain the overall costs and services offered for conducting the puja. Devotees can also enquire about lodging, food or transportation facilities available for conducting the puja.</p>
    <p>Devotees need to discuss the experience of the pandit and the process to conduct the puja. They can verify the pandit&rsquo;s identity and his contact information, and ask about the cancellation policy through written confirmation before making payment.</p>

    <h2 id="what-should-devotees-know-before-visiting-trimbakeshwar">What Should Devotees Know Before Visiting Trimbakeshwar</h2>
    <p>Trimbakeshwar lies close to Nashik and is an important pilgrimage destination. Devotees should verify the timings of the temple, travel details and visitor instructions before leaving. Devotees must also reserve time taking into account the traffic congestion, festival season and accommodation factors.</p>
    <p>For routes and travel times, see our <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar guide</a>.</p>
    <p>Devotees need to reserve their time for having darshan and conducting puja. Devotees should have appropriate clothes, necessary medicines and items as requested by the pandit.</p>

    <h2 id="conclusion">Conclusion</h2>
    <p><strong>Kaal Sarp Dosh</strong> is an astrological placement in which the seven main planets lie between Rahu and Ketu. Tradition recognises twelve types, each with its own interpretation.</p>
    <p>However, the astrologers evaluate the effects of the kaal sarp dosh only after studying the entire horoscope of the concerned person. The Trimbakeshwar temple has religious significance for the devotees for conducting the <strong>kaal sarp dosh nivaran puja at Trimbakeshwar</strong>.</p>
    <p>The devotees should take the advice of an experienced pandit/astrologer about conducting the <strong>kaal sarp dosh</strong> puja. Devotees who choose to perform the puja should arrange it with a pandit before travelling to Trimbakeshwar.</p>
"""


def _types_html():
    return "\n".join('    <h3 id="type-%s">%s</h3>\n    <p>%s</p>' % (n.lower(), n, t) for n, t in TYPES)


def build():
    with open(os.path.join(DATA, "beecodes-post2.json"), encoding="utf-8") as fh:
        cfg = json.load(fh)
    live = cfg["mode"] == "live"
    published = cfg["published"]
    old = os.path.join(ROOT, "preview", "bc-%s" % cfg["previewId"])
    if live and os.path.isdir(old):
        shutil.rmtree(old)                      # the preview link stops working
        try:
            os.rmdir(os.path.dirname(old))      # drop /preview/ itself once empty
        except OSError:
            pass
    path = cfg["finalPath"] if live else "/preview/bc-%s/" % cfg["previewId"]
    crumbs = [("Home", "/"), ("Guides", "/blog/"), ("Kaal Sarp Dosh guide", path)]
    y, m, d = published.split("-")
    pretty = "%d %s %s" % (int(d), ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][int(m) - 1], y)
    byline = ('<p class="byline" data-byline>Sponsored post &middot; Published <time datetime="%s">%s</time> '
              '&middot; Not verified by NashikTourism.com</p>' % (published, pretty))
    head = pagekit.page_head(H1, None, crumbs=crumbs[:-1] + [("Kaal Sarp Dosh guide", None)], eyebrow=None, extra=byline)
    head = head.replace('<section class="page-head">', '<section class="page-head">\n  <img class="ph-bg" src="%s" alt="" width="1600" height="900" fetchpriority="high" />' % IMG, 1)   # backdrop, as on post #1
    head = head.replace("<h1", '<div class="spons-top"><span class="sponsored-label" data-sponsored>Sponsored</span></div>\n<h1', 1)   # badge above the H1
    art = '<div class="article-wrap">\n  <article class="article-body" data-reading-body>%s  </article>\n</div>' % (
        BODY % {"img": IMG, "alt": esc(ALT), "puja": LINK_PUJA, "booking": LINK_BOOKING, "rel": REL, "types": _types_html()})
    banner = "" if live else '<div class="pv-banner" role="status">PREVIEW &mdash; not published.</div>'
    art_ld = aeo.article_ld(path, TITLE, DESC, published, published, SITE + OG)
    art_ld["author"] = {"@type": "Organization", "name": "Sponsored post"}
    html = pagekit.render(path, TITLE, DESC, banner + head + "\n" + art, crumbs=crumbs, jsonld=[art_ld, aeo.organization_ld()], css=CSS if not live else CSS_LIVE,
                          raw_title=True, og_image=SITE + OG, og_alt=ALT, robots="index, follow, max-image-preview:large" if live else "noindex, nofollow", modified=published,
                          published=published, og_size=(1200, 675))
    html = html.replace('<meta property="og:type" content="website" />', '<meta property="og:type" content="article" />', 1)
    pagekit.write(path, html)
    print("built %s %s" % ("LIVE sponsored post #2" if live else "private preview #2", path))


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""
BEECODES sponsored post #1, STEP 1: a private preview (nothing public).

The page is written to /preview/bc-<12 hex>/ (the id is in data/beecodes-post1.json) with noindex, nofollow, a fixed
"PREVIEW" banner, and no link to it from anywhere on the site. The sitemap skips it because it carries noindex; robots.txt
has Disallow: /preview/ and _headers sends X-Robots-Tag for /preview/*. It is not in posts.json, pages.json, the search index,
llms.txt or any feed. Going live (STEP 2) happens only after the editor confirms "BEECODES paid".

Exactly two outbound links, both rel="sponsored nofollow". The disclosure box and the Sponsored badge are part of the page.

Usage:  python3 tools/build-beecodes-preview.py
"""
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import aeo, pagekit  # noqa: E402
from nt.paths import DATA, ROOT, SITE  # noqa: E402
from nt.render import esc  # noqa: E402

TITLE = "Trimbakeshwar Pilgrimage Guide: Kaal Sarp & Pitra Dosh Puja"
H1 = "Trimbakeshwar Pilgrimage Guide: Temple Visit, Kaal Sarp Dosh and Pitra Dosh Puja"
DESC = ("A sponsored guide to planning a Trimbakeshwar pilgrimage: the temple visit, Kaal Sarp Dosh and Pitra Dosh puja, "
        "choosing a pandit, travel tips and the best time to visit.")
PUBLISHED = "2026-12-07"
IMG = "/img/blog/trimbakeshwar-pilgrimage-guide-hero.webp"
OG = "/img/blog/trimbakeshwar-pilgrimage-guide-og.webp"
ALT = "Trimbakeshwar Temple with illustrations of temple visit, Kaal Sarp Dosh and Pitra Dosh puja"
REL = 'rel="sponsored nofollow"'
LINK_PITRA = "https://trimbakeshwarpandit.org/pitra-dosh-nivaran-puja-in-trimbakeshwar-nashik-with-cost-dates-benefits/"
LINK_KAAL = "https://trimbakeshwarpandit.org/kaal-sarp-dosh-puja-nashik-maharashtra-at-trimbakeshwar-temple/"

CSS = """    .pv-banner { position: fixed; top: 0; left: 0; right: 0; z-index: 10000; background: #B3261E; color: #fff; text-align: center;
      font: 400 0.72rem/1.3 system-ui, sans-serif; padding: 0.3rem 0.75rem; letter-spacing: 0.01em; }
    body { padding-top: 1.9rem; }
    .page-head { position: relative; overflow: hidden; isolation: isolate; }
    .page-head .ph-bg { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: center; z-index: -2; }
    .page-head::after { content: ""; position: absolute; inset: 0; z-index: -1; background: linear-gradient(90deg, #FFF3DF 30%, rgba(255,243,223,0.86) 60%, rgba(255,243,223,0.5)); }
    .page-head h1 { font-size: clamp(1.3rem, 3.1vw, 2.1rem); font-weight: 600; line-height: 1.25; max-width: 46ch; }
    .page-head .sponsored-label { font-weight: 600; font-size: 0.86rem; letter-spacing: 0.08em; padding: 0.1rem 0.5rem; }
    .page-head .byline { font-weight: 400; }
    .spons-box { background: #FFF6DA; border: 1px solid rgba(127,92,24,0.45); border-left: 5px solid #E8731A; border-radius: 8px; padding: 0.9rem 1rem; margin: 0 0 1.5rem; color: #3b2a00; }
    .spons-box p { margin: 0; }
    .spons-hero { width: 100%; height: auto; border-radius: 10px; margin: 0 0 1.25rem; display: block; }
    .spons-top { margin: 0 0 0.75rem; }"""

CSS_LIVE = "\n".join(l for l in CSS.splitlines() if not l.lstrip().startswith((".pv-banner", "font: 400 0.72rem", "body { padding-top")))

BODY = """
    <img class="spons-hero" src="%(img)s" alt="%(alt)s" width="1600" height="900" loading="lazy" />
    <div class="spons-box" data-sponsored-disclosure><p><strong>Sponsored post.</strong> This is a sponsored post written by a partner. NashikTourism.com has not verified the services or claims of the sites it links to. For our own sourced guide, see <a href="/discover-nashik/trimbakeshwar/">Trimbakeshwar Temple, Nashik &ndash; Visitor Guide</a>.</p></div>

    <h2 id="introduction">Introduction</h2>
    <p>One of Maharashtra&rsquo;s major religious and tourist destinations is Nashik. The city attracts Hindu pilgrims, spiritual seekers, and tourists who wish to explore its ancient temples and religious traditions.</p>
    <p>Trimbakeshwar near Nashik is of special significance as the famous Shiva temple is one of the twelve Jyotirlingas of Lord Shiva. The temple is a popular pilgrimage site for devotees, who come to witness the darshan and perform traditional rituals.</p>

    <h2 id="trimbakeshwar-an-important-spiritual-destination-near-nashik">Trimbakeshwar &ndash; An Important Spiritual Destination Near Nashik</h2>
    <p>Hindu mythology attaches great significance to Trimbak town, where the Trimbakeshwar Temple stands. The town is a popular destination for pilgrims due to its association with Lord Shiva and the 12 Jyotirlingas.</p>
    <p>The Trimbakeshwar Temple serves as the centre of religious activities in the town. The nearby Brahmagiri Hills also contribute to the area&rsquo;s spiritual significance, as tradition connects them with the origin of the Godavari River. Hindus consider the Godavari River sacred, and they visit sites associated with its origin.</p>
    <p>Kushavarta Kund is a holy water reservoir in Trimbakeshwar, which is of great religious significance. Devotees come here to pray and practice traditional rituals with the holy water. Kushavarta Kund is also a part of the temple circuit for many devotees due to its association with the Godavari River.</p>
    <p>The religious places make Trimbakeshwar a significant place to visit all year round. The town also provides the opportunity for the devotees to conduct temple worship, spiritual exploration, and traditional religious activities in a single pilgrimage.</p>

    <h2 id="popular-religious-activities-and-rituals-in-trimbakeshwar">Popular Religious Activities and Rituals in Trimbakeshwar</h2>
    <p>The devotees perform several religious activities during their Trimbakeshwar pilgrimage. A majority of the devotees start their spiritual journey with Lord Shiva&rsquo;s darshan at Trimbakeshwar Temple. They pray, attend traditional worship, and ask for blessings for peace and welfare.</p>
    <p>Rudrabhishek is one of the significant forms of worshipping Lord Shiva. In this ritual, the devotees present or provide sacred substances/items to the Shiva Lingam, and the Pandits recite Vedic mantras and Rudra hymns.</p>
    <p>Devotees practise Rudrabhishek as a form of spiritual cleansing, devotion, and worship of Lord Shiva. Vedic astrology links rituals such as Kaal Sarp Dosh Puja Nashik and <strong><a href="%(pitra)s" %(rel)s>Pitra Dosh Nivaran Puja in Trimbakeshwar</a></strong> to planetary influences and ancestral practices.</p>

    <h2 id="kaal-sarp-dosh-puja-in-trimbakeshwar-nashik">Kaal Sarp Dosh Puja in Trimbakeshwar, Nashik</h2>
    <p>According to traditional Vedic astrology, Kaal Sarp Dosh occurs when all seven major planets occupy positions between Rahu and Ketu in a person&rsquo;s birth chart or Kundali.</p>
    <p>Astrologers have various interpretations of this planetary combination and believe it brings trouble, hindrances, and personal experiences.</p>
    <p>Rahu and Ketu are of special importance in Vedic astrology. Vedic astrology refers to Rahu and Ketu as shadow planets or lunar nodes and associates them with desire, detachment, transformation, and karmic experiences.</p>
    <p>Trimbakeshwar temple&rsquo;s religious association with Lord Shiva and its Vedic ritual practices attract devotees who visit the town to perform <strong><a href="%(kaal)s" %(rel)s>Kaal Sarp Dosh Puja Nashik</a></strong>.</p>
    <p>Many devotees visit Trimbakeshwar to conduct Kaal Sarp Dosh Puja and get spiritual guidance from experienced pandits.</p>
    <p>The pandit will usually check the astrological details before giving details about the required puja arrangements. Depending on the prescribed vidhi, the ritual may include Ganesh worship, Sankalp, Navagraha Puja, and the chanting of specific Rahu-Ketu mantras.</p>
    <p>Devotees should also be aware that astrology is a traditional belief system and that there is no particular outcome for money, health, or relationships that can be guaranteed by conducting any particular ritual.</p>

    <h2 id="pitra-dosh-and-ancestral-rituals-in-trimbakeshwar">Pitra Dosh and Ancestral Rituals in Trimbakeshwar</h2>
    <p>Ancestors are important to remember and honour in Hindu traditions. Devotees and their families pay homage to their ancestors by praying, offering, and performing certain rituals based on traditional customs.</p>
    <p>These rituals follow the principle that individuals should honour their family history and recognise the contributions of past generations. Vedic astrology associates Pitra Dosh with planetary positions and ancestral karma.</p>
    <p><strong>Pitra Dosh Nivaran Puja in Trimbakeshwar</strong> is a ritual conducted to cleanse the ancestral sins or dosh. The pandit during this ritual guides the devotees through the specified processes that include chanting of mantras and offerings based on the appropriate religious procedures.</p>
    <p>Devotees consider Trimbakeshwar Temple one of the sacred temples for performing <strong>Pitra Dosh Nivaran Puja in Trimbakeshwar</strong> because of its association with Vedic ceremonies and ancestral rituals. Devotees visit this temple to pay their respects to their ancestors and to undertake religious practices.</p>

    <h2 id="how-to-choose-the-right-pandit-for-puja-in-trimbakeshwar">How to Choose the Right Pandit for Puja in Trimbakeshwar</h2>
    <p>Selecting or choosing an experienced pandit plays an important role in planning a religious ritual. Devotees must find a pandit who has knowledge of Vedic mantras, puja vidhi and conducting other pujas.</p>
    <p>Before choosing the best pandit in Trimbakeshwar, devotees should consider a few practical factors. First, devotees should inquire about the pandit&rsquo;s experience with the particular puja they wish to undertake.</p>
    <p>Devotees can also ask the pandit for a detailed description of the ritual process, its length and the required samagri/items needed for conducting the puja.</p>
    <p>Devotees should also check the date of the puja, appropriate timing, the need for accommodation and other arrangements before travelling to Trimbakeshwar. A knowledgeable pandit should explain the traditional meaning of each important ritual step to devotees without guaranteeing any results.</p>

    <h2 id="travel-tips-for-planning-a-trimbakeshwar-pilgrimage">Travel Tips for Planning a Trimbakeshwar Pilgrimage</h2>
    <p>Devotees can make their plan to visit Trimbakeshwar through Nashik, where they can access the major transport facilities. Before deciding on a route, devotees should look at the bus, rail and road transport options that are available.</p>
    <p>For routes and travel times from Nashik, see our <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar guide</a>.</p>
    <p>Devotees should check the temple&rsquo;s darshan timings and follow the local guidelines. Devotees should pay special attention to accommodation arrangements, especially when they visit with their families to conduct special pujas.</p>
    <p>It is advisable to book suitable hotel, lodge or other accommodation well in advance during busy pilgrimages. Devotees should have with them documents pertaining to their identification/residential status and have medicines in case of health emergencies.</p>

    <h2 id="best-time-to-visit-trimbakeshwar">Best Time to Visit Trimbakeshwar</h2>
    <p>Although Trimbakeshwar Temple Trust welcomes devotees throughout the year, certain days and seasonal conditions may influence their overall experience. The weather is usually nice for visiting temples and doing local sightseeing in the winter.</p>
    <p>A large number of devotees come to Trimbakeshwar temple to attend religious festivals and special days like Mahashivratri and Shravan.</p>
    <p>Visiting on these days offers a lively spiritual atmosphere but may impact your darshan arrangements, transport and accommodation availability due to heavy pilgrim traffic.</p>
    <p>Before travelling, devotees should be aware of the latest weather forecast, check temple arrangements and review local travel information. If special pujas are to be held, the dates must be arranged in advance with the pandit and suitable arrangements must be made in advance, particularly during major religious festivals.</p>

    <h3 id="conclusion">Conclusion</h3>
    <p>Trimbakeshwar temple offers a meaningful pilgrimage experience through its sacred Jyotirlinga, natural surroundings and the conduct of traditional Vedic rituals. Devotees can worship Lord Shiva along with conducting religious activities like <strong>Kaal Sarp Dosh Puja Nashik</strong> and <strong>Pitra Dosh Nivaran Puja in Trimbakeshwar</strong>.</p>
    <p>With proper planning and direction from a knowledgeable pandit, devotees can gain insight into the ancient traditions, rituals and customs. Devotees can immerse themselves in the spiritual legacy of Trimbakeshwar and experience their pilgrimage with a sense of joy.</p>
"""


def build():
    with open(os.path.join(DATA, "beecodes-post1.json"), encoding="utf-8") as fh:
        cfg = json.load(fh)
    live = cfg["mode"] == "live"
    old = os.path.join(ROOT, "preview", "bc-%s" % cfg["previewId"])
    if live and os.path.isdir(old):
        shutil.rmtree(old)                      # the preview link stops working (404; a static host cannot send 410 from _redirects)
        try:
            os.rmdir(os.path.dirname(old))      # drop /preview/ itself once empty
        except OSError:
            pass
    path = cfg["finalPath"] if live else "/preview/bc-%s/" % cfg["previewId"]
    crumbs = [("Home", "/"), ("Guides", "/blog/"), ("Trimbakeshwar Pilgrimage Guide", path)]
    byline = ('<p class="byline" data-byline>Sponsored post &middot; Published <time datetime="%s">7 Dec 2026</time> '
              '&middot; Not verified by NashikTourism.com</p>' % PUBLISHED)
    head = pagekit.page_head(H1, None, crumbs=crumbs[:-1] + [("Trimbakeshwar Pilgrimage Guide", None)], eyebrow=None, extra=byline)
    head = head.replace('<section class="page-head">', '<section class="page-head">\n  <img class="ph-bg" src="%s" alt="%s" width="1600" height="900" fetchpriority="high" />' % (IMG, esc(ALT)), 1)
    head = head.replace("<h1", '<div class="spons-top"><span class="sponsored-label" data-sponsored>Sponsored</span></div>\n<h1', 1)   # badge sits above the H1
    art = '<div class="article-wrap">\n  <article class="article-body" data-reading-body>%s  </article>\n</div>' % (
        BODY % {"img": IMG, "alt": esc(ALT), "pitra": LINK_PITRA, "kaal": LINK_KAAL, "rel": REL})
    banner = "" if live else '<div class="pv-banner" role="status">PREVIEW &mdash; not published.</div>'
    art_ld = aeo.article_ld(path, TITLE, DESC, PUBLISHED, PUBLISHED, SITE + OG)
    art_ld["author"] = {"@type": "Organization", "name": "Sponsored post"}
    html = pagekit.render(path, TITLE, DESC, banner + head + "\n" + art, crumbs=crumbs, jsonld=[art_ld, aeo.organization_ld()], css=CSS if not live else CSS_LIVE,
                          raw_title=True, og_image=SITE + OG, og_alt=ALT, robots="index, follow, max-image-preview:large" if live else "noindex, nofollow", modified=PUBLISHED,
                          published=PUBLISHED, og_size=(1200, 675))
    html = html.replace('<meta property="og:type" content="website" />', '<meta property="og:type" content="article" />', 1)
    pagekit.write(path, html)
    print("built %s %s" % ("LIVE sponsored post" if live else "private preview", path))


if __name__ == "__main__":
    build()

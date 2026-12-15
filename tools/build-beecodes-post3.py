#!/usr/bin/env python3
"""
BEECODES sponsored post #3 (A Pilgrim's Guide to Kaal Sarp Dosh Puja in Trimbakeshwar). Same two-step flow as posts #1 and #2.

STEP 1 (data/beecodes-post3.json mode "preview"): the page is written to /preview/bc-<12 hex>/ with noindex, nofollow, a fixed PREVIEW banner and no
link to it from anywhere on the site. The sitemap skips it because it carries noindex; robots.txt has Disallow: /preview/ and _headers sends
X-Robots-Tag for /preview/*. It is not in posts.json, pages.json, the search index, llms.txt or any feed.
STEP 2 (mode "live", only when the editor says "BEECODES paid post 3"): the page is served at finalPath, indexable, in the sitemap and in the blog
index marked Sponsored; the preview folder is deleted.

Exactly two outbound links, both rel="sponsored nofollow" (the docx has exactly two, both to trimbakeshwarpujapandit.com). The disclosure box and the
Sponsored badge are part of the page. The artwork is used as supplied (resized and converted only) and captioned as the sponsor's. This page is not
cross-linked with sponsored post #3.

Usage:  python3 tools/build-beecodes-post3.py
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

TITLE = "Kaal Sarp Dosh Puja at Trimbakeshwar: A Pilgrim's Guide"
H1 = "A Pilgrim's Guide to Kaal Sarp Dosh Puja in Trimbakeshwar"
DESC = ("What to know before a Kaal Sarp Dosh puja at Trimbakeshwar: the ritual, questions to ask a pandit, planning the visit and travel basics.")
IMG = "/img/blog/kaal-sarp-dosh-puja-trimbakeshwar-pilgrim-guide-hero.webp"
OG = "/img/blog/kaal-sarp-dosh-puja-trimbakeshwar-pilgrim-guide-og.webp"
ALT = "Illustration of Trimbakeshwar Temple with devotees, a puja thali, coconut kalash and a cobra idol, for a Kaal Sarp Dosh puja guide"
REL = bc1.REL
LINK_PUJA = "https://trimbakeshwarpujapandit.com/kalsarpa-shanti-pooja-at-trimbakeshwar-with-cost/"
LINK_MANDIR = "https://trimbakeshwarpujapandit.com/kaal-sarp-puja-in-trimbakeshwar-mandir/"
# Distances are the site's own figures (data/distances.json, measured on Google Maps 22 Nov 2026), not the docx's (28 km / 39 km).
KM_CITY = "29\u201330 km"
KM_STATION = "37\u201339 km"

CSS = bc1.CSS + """
    .spons-fig { margin: 0 0 1.25rem; }
    .spons-fig img { margin: 0; }
    .spons-fig figcaption { font-size: 0.82rem; color: #5d5a66; margin-top: 0.4rem; }"""
CSS_LIVE = bc1.CSS_LIVE + CSS[len(bc1.CSS):]

BODY = """
    <figure class="spons-fig"><img class="spons-hero" src="%(img)s" alt="%(alt)s" width="1600" height="900" loading="lazy" />
      <figcaption>Illustration supplied by the sponsor.</figcaption></figure>
    <div class="spons-box" data-sponsored-disclosure><p><strong>Sponsored post.</strong> This is a sponsored post written by a partner. NashikTourism.com has not verified the services or claims of the sites it links to. For our own sourced guide, see <a href="/discover-nashik/trimbakeshwar/">Trimbakeshwar Temple, Nashik &ndash; Visitor Guide</a>.</p></div>

    <h2 id="introduction">Introduction</h2>
    <p>Trimbakeshwar temple is a well-renowned temple where people come to seek Lord Shiva&rsquo;s blessings and perform traditional Hindu rituals. The temple is of special importance as it is home to one of the twelve Jyotirlingas.</p>
    <p>Trimbakeshwar is also a place where many devotees visit for conducting <strong>Kaal Sarp Dosh Puja Trimbakeshwar.</strong> Before planning their pilgrimage, devotees should understand the rituals and consult a knowledgeable Pandit before going to this temple.</p>

    <h2 id="why-devotees-travel-to-trimbakeshwar-for-religious-ceremonies">Why Devotees Travel to Trimbakeshwar for Religious Ceremonies</h2>
    <p>Trimbakeshwar is a significant pilgrimage site for the Hindu community. It is famous for its Shiva Temple, which is close to the Brahmagiri Hills, believed to be the source of the Godavari River. The temple has a three-faced Jyotirlinga that represents Lord Brahma, Lord Vishnu, and Lord Shiva.</p>
    <p>Trimbakeshwar thus provides a platform for the pilgrims to engage in the Hindu traditions and enjoy a sacred ambience. It has a religious history, which makes it a sacred place for families to visit for conducting religious rituals or ceremonies.</p>

    <h2 id="kaal-sarp-dosh-puja-understanding-the-ritual-and-its-purpose">Kaal Sarp Dosh Puja &ndash; Understanding the Ritual and Its Purpose</h2>
    <p>According to Vedic astrology, all seven major planets must occupy positions between Rahu and Ketu in the horoscope for Kaal Sarp Dosh to occur.</p>
    <p>An astrologer studies the positions of Rahu and Ketu to interpret the kundli (horoscope). In traditional astrology, astrologers associate this dosh with various experiences, such as delays or obstacles in a person&rsquo;s life.</p>
    <p>However, there are different astrological traditions and different interpretations. Astrologers also consider the positions of the other planets across the houses of the kundli.</p>
    <p><strong><a href="%(puja)s" %(rel)s>Kaal Sarp Dosh Puja Trimbakeshwar</a></strong> involves worshipping Lord Shiva to invoke spiritual blessings. The puja involves certain processes such as Sankalp, Ganesh puja, Navagraha puja, chanting of Rahu-Ketu mantras and prayers related to Naga. The Pandit may also conduct Shiva Abhishek, Havan and Aarti.</p>
    <p>Devotees should keep in mind that the puja is a symbol of faith and religion. It does not guarantee solving financial, health, career or relationship challenges or issues.</p>

    <h2 id="what-should-devotees-know-before-performing-kaal-sarp-puja">What Should Devotees Know Before Performing Kaal Sarp Puja</h2>
    <p>Devotees should know the traditional process of performing kaal sarp dosh puja. The first step is to get a consultation from an astrologer or knowledgeable pandit who will tell you about the combination of planets in your birth chart or horoscope.</p>
    <p>The Pandit may ask you to share your birth date, birth time, birthplace and Gotra. The astrologer can then discuss the traditional interpretation and appropriate religious practices.</p>
    <p>The exact puja requirements may vary according to the Pandit&rsquo;s tradition and your specific arrangements. Before booking, devotees should confirm:</p>
    <ul>
      <li><strong>Date and Muhurat:</strong> Request the Pandit to let you know when the auspicious day and time are.</li>
      <li><strong>Puja Samagri:</strong> Make sure to verify with the Pandit whether he will bring or purchase the items required for the puja and/or the items you will need to bring.</li>
      <li><strong>Duration:</strong> Inquire about the time required for the ceremony.</li>
      <li><strong>Charges:</strong> Devotees should ask for a breakdown of the fees and services.</li>
    </ul>
    <p>The devotees who want to perform <strong><a href="%(mandir)s" %(rel)s>Kaal Sarp Puja Trimbakeshwar</a></strong> should settle these details before travelling to Trimbakeshwar.</p>

    <h2 id="how-to-find-a-knowledgeable-pandit-for-trimbakeshwar-puja">How to Find a Knowledgeable Pandit for Trimbakeshwar Puja</h2>
    <p>A learned Pandit instructs and guides the devotees about the ancient ritual and its significance. Therefore, devotees must consider the pandit&rsquo;s experience, his Vedic knowledge and communication skills before selecting him for conducting the ritual.</p>
    <p>Devotees should check that the pandit knows the appropriate Vedic mantras, Sankalp and other ritualistic practices. It is advisable to also ask for a detailed explanation of the entire puja procedure.</p>
    <p>When choosing a Pandit, devotees should:</p>
    <ul>
      <li>Select a person who knows the traditional procedure of Kaal Sarp Dosh Puja.</li>
      <li>Ask about experience with similar Vedic ceremonies.</li>
      <li>Verify the materials needed and the time expected to complete the puja.</li>
      <li>Discuss the charges and additional arrangements in advance.</li>
      <li>Verify the contact information and get a clear confirmation of the booking.</li>
    </ul>
    <p>When choosing a pandit in Trimbakeshwar, devotees should consider his expertise, knowledge, experience and transparency in conducting the puja.</p>

    <h2 id="planning-your-puja-visit-from-booking-to-temple-darshan">Planning Your Puja Visit &ndash; From Booking to Temple Darshan</h2>
    <p>Planning your puja visit makes it easier to conduct the kaal sarp puja in Trimbakeshwar without any hassles. Devotees should consult with the Pandit before making their travel arrangements.</p>
    <p>Devotees must allocate adequate time for the puja and darshan at the temple. There are some ceremonies that take several hours and some traditional ceremonies that may need extra arrangements.</p>
    <p>It is advisable to refer to the current darshan timings of the temple and look for official announcements. Shri Trimbakeshwar Devasthan Trust publishes the updates on its official website.</p>
    <p>Devotees must follow the timeline that the temple authorities provide before planning their visit. They should make transport arrangements and check puja timings in consultation with the pandit.</p>

    <h2 id="travel-essentials-for-visitors-coming-to-trimbakeshwar">Travel Essentials for Visitors Coming to Trimbakeshwar</h2>
    <p>Trimbakeshwar temple in Trimbak town stands about %(km_city)s from Nashik city. State transport buses and private taxis provide road access to the town. Nashik Road Railway Station is the nearest major railway station to the temple, at a distance of about %(km_station)s.</p>
    <p>Nashik (Ozar) Airport is an option for travellers arriving by air. Visitors from further away can combine air, rail and road connections.</p>
    <p>For routes and travel times, see our <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar guide</a>.</p>
    <p>A few practical points:</p>
    <ul>
      <li><strong>Book Transport Early:</strong> Book train or bus tickets after fixing the puja date.</li>
      <li><strong>Arrange Accommodation:</strong> Select a hotel or appropriate accommodation as per the length of the visit.</li>
      <li><strong>Carry Essentials:</strong> Carry identification documents, medications, booking papers and personal belongings.</li>
      <li><strong>Wear Comfortable Clothing:</strong> Select appropriate dress for temple visits and other surrounding places.</li>
      <li><strong>Check Seasons and Festivals:</strong> Devotees should take into account seasonal changes during their visit (such as rainfall during monsoon months) and as such carry appropriate clothing. During festivals there is a huge crowd, and devotees should also book their tickets in advance to avoid a last-minute rush.</li>
    </ul>

    <h2 id="making-your-trimbakeshwar-pilgrimage-more-meaningful">Making Your Trimbakeshwar Pilgrimage More Meaningful</h2>
    <p>A pilgrimage is more than just a religious ritual. Do some research on the history, local customs and religious traditions of the temple before you visit. This type of information enables you to value the destination.</p>
    <p>Obey the instructions of the temple and respect local religion. Keep the area clean, make no unnecessary noise and observe the rules of photography and personal belongings. Give other devotees enough space during darshan.</p>
    <p>Plan sufficient time for your puja, temple visit and other religious activities. Try to avoid rushing from ceremonies to travel time. Devotees can also visit nearby attractions such as Brahmagiri Hill and Kushavarta Kund.</p>
    <p>Devotees must engage with all religious practices with faith and realistic expectations. They should know its traditional aspects and ask their Pandit if they need clarification.</p>

    <h2 id="conclusion">Conclusion</h2>
    <p>For devotees, Trimbakeshwar is an important place to worship Lord Shiva and conduct traditional Vedic rituals. To be able to conduct <strong>Kaal Sarp Dosh Puja Trimbakeshwar</strong>, it is important that the devotees know the process of the ritual by consulting an experienced pandit so the ritual follows Vedic tradition.</p>
    <p>Devotees should check the latest notices from Shri Trimbakeshwar Devasthan Trust so they can plan their trip. With proper preparation, devotees can experience a more organised and fulfilling pilgrimage to the Trimbakeshwar temple.</p>
"""


def build():
    with open(os.path.join(DATA, "beecodes-post3.json"), encoding="utf-8") as fh:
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
    crumbs = [("Home", "/"), ("Guides", "/blog/"), ("Kaal Sarp Dosh puja guide", path)]
    y, m, d = published.split("-")
    pretty = "%d %s %s" % (int(d), ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][int(m) - 1], y)
    byline = ('<p class="byline" data-byline>Sponsored post &middot; Published <time datetime="%s">%s</time> '
              '&middot; Not verified by NashikTourism.com</p>' % (published, pretty))
    head = pagekit.page_head(H1, None, crumbs=crumbs[:-1] + [("Kaal Sarp Dosh puja guide", None)], eyebrow=None, extra=byline)
    head = head.replace('<section class="page-head">', '<section class="page-head">\n  <img class="ph-bg" src="%s" alt="" width="1600" height="900" fetchpriority="high" />' % IMG, 1)   # backdrop, as on post #1
    head = head.replace("<h1", '<div class="spons-top"><span class="sponsored-label" data-sponsored>Sponsored</span></div>\n<h1', 1)   # badge above the H1
    art = '<div class="article-wrap">\n  <article class="article-body" data-reading-body>%s  </article>\n</div>' % (
        BODY % {"img": IMG, "alt": esc(ALT), "puja": LINK_PUJA, "mandir": LINK_MANDIR, "rel": REL, "km_city": KM_CITY, "km_station": KM_STATION})
    banner = "" if live else '<div class="pv-banner" role="status">PREVIEW &mdash; not published.</div>'
    art_ld = aeo.article_ld(path, TITLE, DESC, published, published, SITE + OG)
    art_ld["author"] = {"@type": "Organization", "name": "Sponsored post"}
    html = pagekit.render(path, TITLE, DESC, banner + head + "\n" + art, crumbs=crumbs, jsonld=[art_ld, aeo.organization_ld()], css=CSS if not live else CSS_LIVE,
                          raw_title=True, og_image=SITE + OG, og_alt=ALT, robots="index, follow, max-image-preview:large" if live else "noindex, nofollow", modified=published,
                          published=published, og_size=(1200, 675))
    html = html.replace('<meta property="og:type" content="website" />', '<meta property="og:type" content="article" />', 1)
    pagekit.write(path, html)
    print("built %s %s" % ("LIVE sponsored post #3" if live else "private preview #3", path))


if __name__ == "__main__":
    build()

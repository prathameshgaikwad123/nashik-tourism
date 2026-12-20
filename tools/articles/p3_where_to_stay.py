"""Page 3: add an area-by-area table to /blog/where-to-stay-nashik-kumbh-mela/ (URL unchanged). The existing text that ranks is not touched;
the block lives between markers, so a rebuild replaces it in place and never duplicates it."""
import os
import re

from nt.paths import ROOT
from nt import stay_finder, store
from . import kit
from .kit import chip, table, dist_cell

PATH = "/blog/where-to-stay-nashik-kumbh-mela/"
B, E = "<!-- BEGIN:NT-AREA-TABLE -->", "<!-- END:NT-AREA-TABLE -->"
BLOCK = re.compile(r"[ \t]*" + re.escape(B) + r".*?" + re.escape(E) + r"\n?", re.S)
ANCHOR = "<!-- BUDGET TABLE -->"
FINDER_ITEM = '<li><a href="#stay-finder">Compare stays</a></li>'
SUMMARY = ('<!-- NT-STAY-TOOLS -->\n<p><a href="#stay-finder">Compare hotels, dharamshalas and resorts</a> by area, facilities and source type, '
           'or <a href="/kumbh-mela-2027/plan-my-trip/#trip-budget">estimate your Kumbh trip budget</a> using your own quotes.</p>\n'
           '<!-- /NT-STAY-TOOLS -->\n')
TOC_ITEM = '<li><a href="#area-by-area">Area by area</a></li>'


def block():
    nr = kit.F("transport.nashik-road.distance")
    from nt import aeo
    rows = [
        ["Panchavati", "Ramtirth (Ramkund), where the Vaishnava akhadas bathe, is in Panchavati. %s<br>To the Trimbakeshwar temple by road: %s" % (chip("kumbh.akhada.bathing-sites"), dist_cell("ramkund")),
         "Pilgrims bathing at Ramtirth who can manage short walks. Expect high demand.", "Vehicles are kept away from the ghats on snan days and you walk from the inner parking. %s" % chip("kumbh.parking.official")],
        ["Trimbakeshwar", "Close to the temple and Kushavarta Tirth, where the Shaiva akhadas bathe. %s<br>From the Nashik CBS: %s" % (chip("kumbh.kushavarta.description"), dist_cell("cbs")),
         "Pilgrims bathing at Kushavarta on 12 September 2027 or visiting the Jyotirlinga.", "Four approach roads with outer and inner parking; no ghat named yet. See <a href=\"/blog/hotels-near-trimbakeshwar/\">hotels near Trimbakeshwar</a>."],
        ["Nashik Road", "About %s from Ramkund (sources differ). %s<br>Station to Trimbakeshwar: %s" % (kit.esc(nr["value"].replace("About ", "").replace(" from Ramkund (sources differ)", "")), chip("transport.nashik-road.distance"), dist_cell("station")),
         "Arrivals by train who want the station close.", "The Authority says pick-up points from railway stations will be published closer to the Mela. Arrive the day before."],
        ["Gangapur Road", "Not yet confirmed. %s" % chip("area.gangapur-road.distance"),
         "Visitors who prefer quieter outskirts and can travel to the ghat.", "The Authority lists an outer parking (Tomato Market) and an inner parking (NMC School) on Gangapur Road; the ghat for it is not yet announced."],
        ["Igatpuri (overflow)", "To Trimbakeshwar by road: %s" % dist_cell("igatpuri"),
         "Only if Nashik and Trimbakeshwar are full. We have no sourced distance, journey time or snan-day plan.", "Not covered by the Authority's parking and routes pages that we read."],
    ]
    t = table("Where to stay by area: distance, who it suits and snan-day access", ["Area", "Distance and status", "Who it may suit", "Snan-day access"], rows)
    return """%s
    <h2 id="area-by-area">Area by area: distance, who it suits and snan-day access</h2>
    <p>The Nashik Simhastha has two bathing sites, Ramtirth in Nashik and Kushavarta Tirth in Trimbakeshwar, about 28 km apart by the Authority's reckoning %s. The Authority advises pilgrims to stay in one place and bathe there, and to arrive the day before an Amrut Snan. The table shows each area's distance with its status. &ldquo;Who it may suit&rdquo; is our own judgement, not a fact.</p>
    %s
    <p>Distances shown as Verified are Google Maps road routes measured on 22 November 2026. Where a figure is not yet confirmed we show none and never add or subtract one figure to get another. For more on each stay type, read our guides to <a href="/blog/dharamshalas-ashrams-nashik-kumbh-2027/">dharamshalas and ashrams</a> and <a href="/blog/hotels-near-trimbakeshwar/">hotels near Trimbakeshwar</a>, and see <a href="/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/">Ramkund or Trimbakeshwar</a> to decide where to bathe.</p>
    %s
""" % (B, chip("kumbh.sites.two"), t, E)


def apply(html):
    html = BLOCK.sub("", html)
    html = re.sub(r'<!-- NT-FINDER -->.*?<!-- /NT-FINDER -->\n', '', html, flags=re.S)
    anchor = '<h2 id="areas">'
    if html.count(anchor) != 1:
        raise ValueError("Stay guide anchor changed")
    # Above the commercial booking card, make the independent tools discoverable.
    html = re.sub(r'<!-- NT-STAY-TOOLS -->.*?<!-- /NT-STAY-TOOLS -->\n', '', html, flags=re.S)
    qa_end = '<!-- END:NT-STATUS -->'
    if html.count(qa_end) != 1:
        raise ValueError("Stay guide status marker changed")
    html = re.sub(re.escape(qa_end) + r"\n+", lambda _: qa_end + "\n\n" + SUMMARY + "\n", html, count=1)
    # These legacy cards were not verified property deep links. Keep one clearly
    # labelled city search destination, without preset travel dates or availability claims.
    html = re.sub(r'href="https://www\.makemytrip\.com/hotels/hotel-details/\?[^"]+"',
                  'href="https://www.makemytrip.com/hotels/nashik-hotels.html"', html)
    html = html.replace('>Check Availability →</a>', '>Search Nashik hotels →</a>')
    html = html.replace('>Search Panchavati Hotels →</a>', '>Search Nashik hotels →</a>')
    # Replace the legacy stock-photo examples and identical city-search links
    # with sourced descriptions. Preserve both established section anchors.
    data = store.load("stay-finder")
    examples = {row["source"]: row for row in data["stays"]}
    city_examples = []
    for key in ("radisson", "express", "ibis"):
        row = examples[key]
        city_examples.append(f'<li><a href="{kit.esc(data["sources"][key])}" target="_blank" rel="noopener" data-editorial-source>{kit.esc(row["name"])}</a> — {kit.esc(row["note"])}.</li>')
    hotels = (
        '<h2 id="luxury">Example Hotels in Nashik</h2>\n'
        '<p>These hotels have provider websites for checking their room types and facilities. They are examples, not ranked recommendations or confirmed Kumbh bookings.</p>\n'
        '<ul>' + "".join(city_examples) + '</ul>\n'
        '<p>Compare these with other options in the Stay Finder above. Confirm transport and the rate for your exact dates before booking.</p>\n'
        '<h2 id="midrange">Hotels Near Ramkund (Panchavati)</h2>\n'
        '<p>Start with Panchavati if bathing at Ramkund. The finder includes hotels and pilgrim stays around the area, including Advani Dharamshala, Dada Jethanand Pagarani Dharamshala and Jalaram Bhavan. Filter by Panchavati to find their source links. No room rate, availability, distance or Snan-day vehicle access is guaranteed.</p>\n'
        '    ')
    html, n = re.subn(r'<h2 id="luxury">.*?(?=<h2 id="dharamshalas">)', lambda _: hotels, html, flags=re.S)
    if n != 1:
        raise ValueError("Stay guide hotel examples anchor changed")
    html = html.replace(anchor, '<!-- NT-FINDER -->' + stay_finder.render() + '<!-- /NT-FINDER -->\n' + anchor)
    if '/stay-finder.js' not in html:
        html = html.replace('</head>', '<link rel="stylesheet" href="/stay-finder.css" />\n<script defer src="/stay-finder.js"></script>\n</head>', 1)
    if ANCHOR not in html:
        raise SystemExit("ERROR: %s lost its '%s' anchor" % (PATH, ANCHOR))
    html = html.replace(ANCHOR, block() + "    " + ANCHOR, 1)
    # Both the article and sidebar TOCs get the stable finder link, once.
    html = re.sub(r'[ \t]*' + re.escape(FINDER_ITEM) + r'\n?', '', html)
    html = re.sub(r'(?m)^([ \t]*)(<li><a href="#areas">[^<]*</a></li>)',
                  lambda m: m.group(1) + FINDER_ITEM + "\n" + m.group(1) + m.group(2), html)
    # contents lists: one extra link, added once
    if 'href="#area-by-area"' not in re.sub(BLOCK, "", html):
        html = re.sub(r'(<li><a href="#areas">[^<]*</a></li>)', lambda m: m.group(1) + "\n          " + TOC_ITEM, html)
    return html


def run():
    full = os.path.join(ROOT, PATH.strip("/"), "index.html")
    before = open(full, encoding="utf-8").read()
    after = apply(before)
    if after != before:
        open(full, "w", encoding="utf-8").write(after)

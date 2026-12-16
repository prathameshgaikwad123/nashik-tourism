"""PR G3: /discover-nashik/panchavati/ rebuilt as the 'places to see in Panchavati' page.

SOURCING RULE (standing): nothing here is Verified. Descriptions are attributed to the Nashik District site and the Maharashtra Tourism
department page for Kalaram, read 8 Dec 2026; the Naroshankar details are Reported from travel sites. Opening hours differ between sources, so we publish none and say
'check locally'. No walking distance or time between sites is given: we found no source. The map is our own schematic drawing, not to scale.
The Panchavati/Ramkund to Trimbakeshwar figure is read from data/distances.json.
"""
from nt import aeo, render, store
from nt.render import esc
from . import common

CHECKED = "2026-12-08"
PUBLISHED = "2026-11-21"
NV = aeo.claim("not_verified", short=True)
REP = aeo.claim("reported", short=True)

TITLE = "Panchavati Nashik: Places to Visit, Timings & Map"
DESCRIPTION = "Panchavati Nashik: Ramkund, Kalaram Mandir, Sita Gufa, Kapaleshwar and Naroshankar in walking order, timings status, distance to Trimbakeshwar, Kumbh 2027."
H1 = "Panchavati Nashik: Places to Visit, Timings and Walking Map"

NAV = [("places-to-see-in-panchavati", "Places to see"), ("panchavati-walking-map", "Walking map"), ("panchavati-timings", "Timings"),
       ("where-is-panchavati", "Where is it"), ("panchavati-to-trimbakeshwar-distance", "To Trimbakeshwar")]
FAQS = []

NIC = ("Nashik District site: Panchvati", "https://nashik.gov.in/tourist-place/panchvati/")
KAL = ("Nashik District site: Kalaram Mandir", "https://nashik.gov.in/tourist-place/shree-kalaram-mandir/")
MTD = ("Maharashtra Tourism: Kalaram", "https://maharashtratourism.gov.in/?p=8253")
NARO = ("Pilgrimaide: Naroshankar temple", "https://www.pilgrimaide.com/temples/naroshankar-temple")
RK = ("Nashik District site: Ramkund", "https://nashik.gov.in/tourist-place/ramkund/")
TRAWELL = ("Trawell: Sita Gufaa", "https://trawell.in/maharashtra/nashik/sita-gufaa-sita-gumpha")


def _row():
    return next(x for x in store.load("distances")["rows"] if x["id"] == "ramkund")


def top():
    r = _row()
    box = common.answer_box([
        ("<strong>What it is:</strong> the old riverside quarter of Nashik on the Godavari, named for five banyan trees, with Ramkund, Kalaram Mandir and Sita Gufa within it.", "reported", CHECKED),
        ("<strong>Timings:</strong> sources disagree on temple hours, so we publish none. Check at each temple.", "disputed", CHECKED),
        ("<strong>To Trimbakeshwar:</strong> %s by road, %s (Google Maps, measured by us)." % (esc(r["km"].lower()), esc(r["time"].lower())), r["status"], r.get("verifiedAt")),
        ("<strong>Kumbh 2027:</strong> Ramkund is the Nashik bathing site; see the Kumbh hub for dates and arrangements.", "reported", CHECKED),
    ])
    return '<section id="panchavati-answers" class="x-top">%s</section>' % box


def _place(i, name, body, status_html, src):
    return ('<li class="place-step"><h3>%d. %s</h3><p>%s</p><p class="muted">%s Source: <a href="%s" rel="noopener noreferrer" target="_blank">%s</a>.</p></li>'
            % (i, name, body, status_html, esc(src[1]), esc(src[0])))


def after_history():
    r = _row()
    places = [
        ("Ramkund", "The holiest spot in Nashik in the district site&rsquo;s words, believed to be where Rama bathed. It also holds the Asthivilay tirth, where people immerse the ashes of the dead. Open ghat; see the <a href=\"/blog/ramkund-ghat-nashik-guide/\">Ramkund guide</a> for the Goda Aarti time, rules and Kumbh dates.", REP, RK),
        ("Kalaram Mandir", "A temple to Rama in Panchavati, known for its black stone images of Rama, Sita and Lakshmana. The district site says it was built in 1782; the Maharashtra Tourism page says construction began in 1788 and finished in 1792, so the sources differ. Hours differ between guides, so <strong>check locally</strong>.", aeo.claim("disputed", short=True), KAL),
        ("Sita Gufa", "The cave where Sita is believed to have stayed, close to Kalaram and the old banyan trees that give Panchavati its name. Maharashtra Tourism calls it a short walk from Kalaram Mandir. Visitor reports describe a very narrow entrance, so it may not suit everyone; check locally. See our <a href='/blog/sita-gufa-nashik-ramayana-visitor-guide/'>Sita Gufa guide</a>.", REP, MTD),
        ("Kapaleshwar Temple", "A Shiva temple listed among the temples in and around Panchavati by the district site. Our Ramkund guide reports it across the river from the ghat; we found no distance or timings. <strong>Check locally.</strong> See our <a href='/blog/kapaleshwar-temple-nashik-nandi-tradition/'>Kapaleshwar guide</a>.", REP, NIC),
        ("Naroshankar Temple", "An 18th-century stone temple on the Godavari bank, associated with Shiva, built by Naroshankar Rajebahaddur in 1747 according to travel sites, and known for a large bell tied to a Maratha victory over the Portuguese. Dates and attributions come from travel sites, not records. Check hours locally.", REP, NARO),
        ("Tapovan", "The Nashik district administration describes the All-religion Temple in Tapovan, in the Panchavati area near the meeting of the Kapila and Godavari rivers. Its Ram Darbar depicts episodes from the Ramayana. Opening hours, fees and walking distances have not been confirmed; check locally.", REP, ("Nashik District site: All-religion Temple Tapovan", "https://nashik.gov.in/en/tourist-place/all-religion-temple-tapovan/")),
    ]
    lis = "".join(_place(i + 1, n, b, st, s) if s[1] else
                  '<li class="place-step"><h3>%d. %s</h3><p>%s</p><p class="muted">%s</p></li>' % (i + 1, n, b, st)
                  for i, (n, b, st, s) in enumerate(places))
    svg = _map_svg([p[0] for p in places])
    return """      <section id="places-to-see-in-panchavati">
        <h2>Places to see in Panchavati</h2>
        <p>Panchavati takes its name from <em>panch</em> (five) and <em>vati</em> (banyan), after old banyan trees near Kalaram that tradition links to five original trees (Nashik District site). The temples are close together, so most visitors walk. We give them in a sensible order; we have found <strong>no sourced walking distances or times</strong> between them, so none are shown. Plan about half a day, and keep any aarti or temple closing time in mind.</p>
        <ol class="place-steps">%(lis)s</ol>
      </section>

      <section id="panchavati-walking-map">
        <h2>Panchavati walking order map</h2>
        %(svg)s
        <p class="muted">Our own schematic drawing of the suggested order. It is not to scale and shows no distances or exact positions; use a maps app on the day.</p>
      </section>

      <section id="panchavati-timings">
        <h2>Panchavati timings</h2>
        <p>There is no single set of Panchavati timings. Ramkund is an open ghat; its hours and the evening Goda Aarti are covered, with sources and status, in the <a href="/blog/ramkund-ghat-nashik-guide/#goda-aarti-timings">Ramkund guide</a>. For Kalaram Mandir, guides give different opening and closing times (one lists early morning to 10 PM, another a split day with an afternoon break), and the official pages we read give none, so we publish none %(nv)s. Temples in Nashik commonly close for part of the afternoon, so check at the gate and avoid planning a tight connection.</p>
      </section>

      <section id="where-is-panchavati">
        <h2>Where is Panchavati?</h2>
        <p>Panchavati is on the left bank of the Godavari in Nashik city, about 3 km from the Nashik Central Bus Stand per the district site %(rep)s. The nearest railway station is Nashik Road, which the same page puts at about 10 km. A cab or auto from either is the usual way; see <a href="/transport/">Nashik transport guides</a>.</p>
      </section>

      <section id="panchavati-to-trimbakeshwar-distance">
        <h2>Panchavati to Trimbakeshwar distance</h2>
        <p>%(km)s by road, %(tm)s, from Panchavati and Ramkund to the Trimbakeshwar temple (Google Maps, %(d)s). Times vary with traffic. See <a href="/transport/trimbakeshwar-to-panchavati-ramkund/">Trimbakeshwar to Panchavati and Ramkund</a> for bus, jeep and cab options, and the <a href="/discover-nashik/trimbakeshwar/">Trimbakeshwar temple guide</a> for what to do there.</p>
      </section>
""" % {"lis": lis, "svg": svg, "nv": NV, "rep": REP, "km": esc(r["km"]), "tm": esc(r["time"].lower()), "d": esc(render.fmt_date(r["measuredOn"], short=True))}


def _map_svg(names):
    """A schematic walking-order drawing: numbered stops on a river curve. Not to scale."""
    n = len(names)
    w, h = 720, 250
    xs = [60 + i * (w - 120) / (n - 1) for i in range(n)]
    ys = [150 - (35 if i % 2 == 0 else -5) for i in range(n)]
    river = "M0,205 C140,170 260,235 380,205 S600,170 720,205"
    pts = " ".join("%d,%d" % (x, y) for x, y in zip(xs, ys))
    nodes = "".join(
        '<g><circle cx="%d" cy="%d" r="15" fill="#B34A0D"/><text x="%d" y="%d" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">%d</text>'
        '<text x="%d" y="%d" text-anchor="middle" font-size="12.5" fill="#241a2e">%s</text></g>'
        % (x, y, x, y + 5, i + 1, x, y - 24 if i % 2 == 0 else y + 36, esc(nm)) for i, (x, y, nm) in enumerate(zip(xs, ys, names)))
    return ('<figure class="place-map"><svg viewBox="0 0 %d %d" role="img" aria-labelledby="pm-t pm-d" xmlns="http://www.w3.org/2000/svg">'
            '<title id="pm-t">Panchavati walking order</title><desc id="pm-d">A schematic, not-to-scale line showing the suggested order of stops: %s, beside the Godavari.</desc>'
            '<rect width="%d" height="%d" rx="12" fill="#FFF6EA"/><path d="%s" fill="none" stroke="#6BA6C9" stroke-width="16" stroke-linecap="round" opacity=".55"/>'
            '<text x="%d" y="%d" font-size="12" fill="#3b6d8a" text-anchor="end">River Godavari</text>'
            '<polyline points="%s" fill="none" stroke="#B34A0D" stroke-width="2.5" stroke-dasharray="6 5"/>%s</svg>'
            '<figcaption>Suggested order. Schematic, not to scale.</figcaption></figure>'
            % (w, h, ", ".join(names), w, h, river, w - 14, h - 8, pts, nodes))


def reach():
    return ""


def stay():
    return ""


def kumbh_changes():
    return ""


def article_ld(url_path, modified, image=None):
    return aeo.article_ld(url_path, "Panchavati Nashik: places to visit, timings and walking map", DESCRIPTION, PUBLISHED, modified, image,
                          about={"@id": "https://nashiktourism.com" + url_path + "#attraction"})

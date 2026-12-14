"""PR G5: /discover-nashik/igatpuri/ rebuilt with a monsoon focus.

SOURCING RULE (standing): nothing is Verified. Sights, distances and seasons are Reported from the Maharashtra Tourism page for Igatpuri and the Nashik District site
(read 8 Dec 2026). Mumbai figures differ between sources, so both are shown as 'Sources differ'. We found no source for an Igatpuri to Pune distance, so none is given.
No opening hours, fees or prices; trek times are not given. Safety lines are general advice, not an official notice.
"""
from nt import aeo
from nt.render import esc
from . import common

CHECKED = "2026-12-08"
PUBLISHED = "2026-11-21"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
DIS = aeo.claim("disputed", short=True)

TITLE = "Igatpuri Waterfalls, Places to Visit & Monsoon Guide"
DESCRIPTION = "Igatpuri guide: waterfalls, places to visit, best time (monsoon and winter), safety, and how to reach from Nashik, Mumbai and Pune. Reported, not verified."
H1 = "Igatpuri: Waterfalls, Places to Visit, Best Time and How to Reach"
NAV = [("igatpuri-waterfalls", "Waterfalls"), ("places-to-visit-in-igatpuri", "Places to visit"), ("igatpuri-best-time-to-visit", "Best time"),
       ("igatpuri-monsoon-safety", "Monsoon safety"), ("how-to-reach", "Reach"), ("igatpuri-to-bhandardara-distance", "To Bhandardara")]
FAQS = []

MT = ("Maharashtra Tourism: Igatpuri", "https://maharashtratourism.gov.in/nature/igatpuri/")
DG = ("Nashik District site: Dhammagiri", "https://nashik.gov.in/tourist-place/dhammagiri-vipassana-centre/")
WIKI = ("Wikipedia: Igatpuri", "https://en.wikipedia.org/wiki/Igatpuri")
MTB = ("Maharashtra Tourism: Bhandardara Dam", "https://maharashtratourism.gov.in/nature/bhandardara-dam/")


def top():
    box = common.answer_box([
        ("<strong>Where:</strong> a hill town in the Western Ghats in Nashik district, on the Mumbai&ndash;Nashik road, about 45 km from Nashik.", "reported", CHECKED),
        ("<strong>Best time:</strong> the monsoon (June to September) for waterfalls and mist; winter (October to February) is called the best season for comfort.", "reported", CHECKED),
        ("<strong>Waterfalls:</strong> Vihigaon (a seasonal fall of about 120 feet), the Camel Valley falls and Ashoka (Vaitarna) Waterfall, mostly in the monsoon.", "reported", CHECKED),
        ("<strong>From Mumbai:</strong> sources differ: about 120 km (Maharashtra Tourism) to 136&ndash;137 km (travel guides).", "disputed", CHECKED),
        ("<strong>From Pune:</strong> we found no source for this distance, so we give none.", "not_verified", None),
    ])
    table = common.facts_table([
        ("Distance from Nashik", "About 45 km, on the Mumbai&ndash;Nashik road", "reported", MT, CHECKED),
        ("Distance from Mumbai", "About 120 km (Maharashtra Tourism); 136&ndash;137 km in travel guides", "disputed", MT, CHECKED),
        ("Distance from Pune", "No source found", "not_verified", ("No source found", None), None),
        ("Railway station", "Igatpuri, on the Central Railway line; about 4 km from Dhammagiri", "reported", DG, CHECKED),
        ("Best time", "Monsoon June to September; winter October to February", "reported", MT, CHECKED),
        ("Opening hours, fees", "Not confirmed for any sight", "not_verified", ("No source found", None), None),
    ], "Igatpuri key facts")
    return '<section id="igatpuri-answers" class="x-top">%s<h2>Igatpuri key facts</h2>%s</section>' % (box, table)


def after_history():
    return """      <section id="igatpuri-waterfalls">
        <h2>Igatpuri waterfalls</h2>
        <p>Maharashtra Tourism names these falls around Igatpuri, all best seen in the monsoon %(rep)s:</p>
        <ul>
          <li><strong>Vihigaon Waterfall:</strong> a seasonal fall of about 120 feet with a natural pool below, known for rappelling and adventure sports.</li>
          <li><strong>Camel Valley:</strong> near the Bhatsa River Valley, with several falls cascading from cliffs in the monsoon.</li>
          <li><strong>Ashoka (Vaitarna) Waterfall:</strong> a spot for nature walks and monsoon photography.</li>
        </ul>
        <p>Falls are seasonal, so a dry spell can leave little water. We found no verified access rules, fees, timings or distances for any of them; ask locally and check recent conditions before you go. For a larger lake-and-falls trip, see the <a href="/discover-nashik/bhandardara/">Bhandardara guide</a>.</p>
      </section>

      <section id="places-to-visit-in-igatpuri">
        <h2>Places to visit in Igatpuri</h2>
        <ul>
          <li><strong>Tringalwadi Fort:</strong> at about 3,000 feet, a moderate trek with views and a Hanuman temple at the base %(rep)s. Trek times in listings differ; we give none.</li>
          <li><strong>Bhatsa River Valley and Camel Valley:</strong> scenic valleys, best at sunrise, sunset and in the monsoon %(rep)s.</li>
          <li><strong>Ghatandevi Temple:</strong> a temple to the goddess of the ghats, in a setting of high peaks %(rep)s.</li>
          <li><strong>Vipassana International Academy (Dhamma Giri):</strong> a large Vipassana centre offering 10-day courses; Maharashtra Tourism says visitors can see the campus even without joining a course. Check access rules with the centre first %(rep)s.</li>
          <li><strong>Further out:</strong> Kalsubai Peak (reported at 5,400 feet), Sandhan Valley and Kasara Ghat are listed as adventure add-ons %(rep)s.</li>
        </ul>
      </section>

      <section id="igatpuri-best-time-to-visit">
        <h2>Igatpuri best time to visit</h2>
        <p>Maharashtra Tourism calls the <strong>monsoon (June to September)</strong> the most scenic time, with waterfalls, mist and green hills, and the <strong>winter months (October to February)</strong> the best for comfort, with temperatures it gives as 19&deg;C to 29&deg;C. It calls March to May uncomfortable in the day, with temperatures it gives as up to 36&deg;C %(rep)s. Trails are slippery and heavy rain can disrupt travel in the monsoon, so the choice is between scenery and ease. See also our <a href="/blog/best-time-to-visit-nashik/">month-by-month Nashik guide</a>.</p>
      </section>

      <section id="igatpuri-monsoon-safety">
        <h2>Igatpuri in the monsoon: safety</h2>
        <p>These are general precautions, not an official notice:</p>
        <ul>
          <li>Keep away from waterfall edges, wet rock and fast or rising water, and do not swim in a fall in heavy rain.</li>
          <li>Treat trails as slippery; do not trek in heavy rain without a local guide.</li>
          <li>Ghat roads have low visibility in cloud and rain. Drive slowly and avoid night driving.</li>
          <li>Follow local notices and instructions from police or forest staff; in an emergency call 112.</li>
        </ul>
      </section>

      <section id="igatpuri-to-bhandardara-distance">
        <h2>Igatpuri to Bhandardara distance</h2>
        <p>The nearest railway station for Bhandardara is Igatpuri. Maharashtra Tourism&rsquo;s Bhandardara page gives Igatpuri as 44 km away by train, and other sources give 35&ndash;45 km %(rep)s; we found no measured road route, so check a maps app. Read the full <a href="/blog/igatpuri-vs-bhandardara/">Igatpuri vs Bhandardara comparison</a> to choose between them.</p>
      </section>
""" % {"rep": REP}


def reach():
    return """        <h3>How to reach Igatpuri from Nashik, Mumbai and Pune</h3>
        <ul>
          <li><strong>From Nashik:</strong> about 45 km on the Mumbai&ndash;Nashik road, by bus, taxi or car %(rep)s.</li>
          <li><strong>From Mumbai:</strong> sources differ, from about 120 km (Maharashtra Tourism) to 136&ndash;137 km (travel guides) %(dis)s. The road is the Mumbai&ndash;Agra national highway; trains also stop at Igatpuri.</li>
          <li><strong>From Pune:</strong> we found no sourced distance. Maharashtra Tourism says Igatpuri station connects to Pune on the Central Railway; check trains on the railways&rsquo; own systems.</li>
          <li><strong>In town:</strong> taxis and autorickshaws are reported for getting around.</li>
        </ul>
        <p>See <a href="/blog/how-to-reach-nashik-for-kumbh-mela/">how to reach Nashik</a> for the Mumbai and Pune legs.</p>""" % {"rep": REP, "dis": DIS}


def stay():
    return ""


def kumbh_changes():
    return ""


def article_ld(url_path, modified, image=None):
    return aeo.article_ld(url_path, "Igatpuri: waterfalls, places to visit, best time and how to reach", DESCRIPTION, PUBLISHED, modified, image,
                          about={"@id": "https://nashiktourism.com" + url_path + "#attraction"})

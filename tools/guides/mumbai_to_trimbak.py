"""/transport/mumbai-to-trimbakeshwar/  (PR H1). Ends at Trimbakeshwar; the Nashik leg is left to the existing Mumbai train and Kasara guides.
Every figure comes from the mumbai row of data/distances.json or from a named page that was opened; nothing is derived by adding or subtracting."""
from . import common, route_pages as rp

PATH = "/transport/mumbai-to-trimbakeshwar/"
chip = rp.chip
L = common.ext_link_s


def build():
    r = common.row("mumbai")
    reported, differ, nv = chip("reported"), chip("disputed"), chip("not_verified")
    rome, ghum = r["sources"][0], r["sources"][1]
    mp, chiku = r["sources"][3], r["sources"][2]
    title = "Mumbai to Trimbakeshwar: Distance, Road and Train Options"            # 57 characters
    rp.page({
        "published": "2026-12-12", "path": PATH, "row": "mumbai", "a": "Mumbai", "b": "Trimbakeshwar", "crumb": "Mumbai to Trimbakeshwar", "title": title,
        "h1": "Mumbai to Trimbakeshwar: Distance, Road, Train and One-Day Trip Options",
        "desc": "Mumbai to Trimbakeshwar by road via Kasara and Nashik: published distances of about 166–193 km, train to Nashik Road or Igatpuri, then onward. Kumbh 2027 notes.",
        "lede": "The road, the train and the one-day question for pilgrims coming from Mumbai, with every figure labelled by source.",
        "quick": ("Mumbai to Trimbakeshwar is about 166 to 193 km by road, depending on the source and the pickup point, usually via Thane, Kasara, Igatpuri and Nashik. "
                  "One cab operator gives 4.5 to 6 hours. By train, go to Nashik Road or Igatpuri, then continue by bus or cab. These figures are reported, not verified."),
        "intro": """<p>Most Mumbai pilgrims reach Trimbakeshwar (also written Trimbak or Tryambakeshwar) by car or cab, or by train to Nashik and then a short road leg. This guide covers the whole journey as far as the temple. For the Mumbai to Nashik leg itself, see our <a href="/blog/mumbai-to-nashik-train-guide/">Mumbai to Nashik train guide</a> and, if you start on the suburban line, the <a href="/blog/kasara-to-nashik-bus-shared-taxi-guide/">Kasara to Nashik guide</a>. Nothing here is marked Verified: the figures are published by the named sources and our editor has not measured them.</p>""",
        "h_far": "How far is Trimbakeshwar from Mumbai?",
        "caption": "Road distance to Trimbakeshwar from Mumbai: published figures",
        "far_extra": """<p>Published road figures disagree %s. %s says %s, %s says %s, and a cab operator says about 180&ndash;190 km depending on the pickup point in Mumbai %s. Maharashtra Planet describes the route as Thane, Kasara and Igatpuri (%s), and the cab operator names the same towns plus Nashik. Pick the figure that matches your own starting point in Mumbai, and trust a live map over any figure here.</p>
    <h3 id="other-figures">Other figures you may see</h3>
    <p>Sites that quote a time as well as a distance mostly take it from a car-routing engine or a cab operator. The only travel time we found on a page we could open is the cab operator&rsquo;s %s. Our older Nashik access guide carries a Mumbai figure with no source, which we have not copied here.</p>""" % (
            differ, L(rome["name"].split(" (")[0], rome["url"]), "166 km", L("Ghumakkar", ghum["url"]), "193 km", reported,
            L("Maharashtra Planet", mp["url"]), L("Chiku Cab, 28 Jan 2026", chiku["url"])),
        "modes": [
            ("Car or cab (door to door):", "The simplest way to do it in one go, and the way most of the published distances are measured. The usual route named by sources is Mumbai, Thane, Kasara, Igatpuri, Nashik, then Trimbakeshwar. We publish no fare because none is verified; agree the fare, tolls, waiting time and return before you set off. %s" % nv),
            ("Train to Nashik Road, then onward:", "Our <a href=\"/blog/mumbai-to-nashik-train-guide/\">Mumbai to Nashik train guide</a> lists what third-party sites show for Mumbai CSMT to Nashik Road. From Nashik Road the last leg is by bus via the CBS or by cab: see <a href=\"/transport/nashik-road-station-to-trimbakeshwar/\">Nashik Road station to Trimbakeshwar</a> and <a href=\"/transport/nashik-cbs-to-trimbakeshwar/\">Nashik CBS to Trimbakeshwar</a>. %s" % reported),
            ("Train to Igatpuri, then onward:", "Igatpuri is on the Mumbai&ndash;Nashik line before Nashik Road, and HexaHome describes it as an alternative if your train does not stop at Nashik Road. See <a href=\"/transport/igatpuri-to-trimbakeshwar/\">Igatpuri to Trimbakeshwar</a> for the road leg. Whether it saves time is not verified. %s" % nv),
            ("Suburban line to Kasara:", "If you live on the Central Line, the <a href=\"/blog/kasara-to-nashik-bus-shared-taxi-guide/\">Kasara guide</a> covers what is known about continuing by road; there is no verified timetable. %s" % nv),
            ("Direct bus:", "We have not verified a direct Mumbai to Trimbakeshwar bus. The sensible plan is to reach Nashik first and change; for the Nashik end, see <a href=\"/blog/pune-to-nashik-bus-guide/\">our MSRTC booking notes</a> (written for Pune, but the booking steps are the same) and check MSRTC for timings. %s" % nv),
        ],
        "long": """<p>A cab operator&rsquo;s page (%s) estimates 4.5 to 5 hours early in the morning and 5 to 6 hours in traffic, and says a one-day return trip is possible if you leave between 4 and 5 am %s. We have not timed the journey. A one-day round trip means roughly the same time again for the return, plus the darshan queue, which can be long on Mondays, festival days and holidays. If darshan is your main purpose, an early start and a cab you control give you the best chance; if you want Nashik and Panchavati as well, stay a night. Do not treat the one-day plan as a promise: it is one operator&rsquo;s view.</p>""" % (L("Chiku Cab", chiku["url"]), reported),
        "kumbh": rp.kumbh_section("Expect long delays on the Mumbai&ndash;Nashik road on bathing dates; no official road-traffic plan for the Mumbai approach has been located, so travelling on a quieter day is safer."),
        "mr_h": "मुंबई ते त्र्यंबकेश्वर किती कि.मी.?",
        "mr": "रस्त्याने सुमारे १६६ ते १९३ कि.मी. (स्रोतानुसार वेगळे), सहसा ठाणे, कसारा, इगतपुरी आणि नाशिकमार्गे. एका कॅब ऑपरेटरच्या मते ४.५ ते ६ तास (नोंदवलेले, अद्याप पडताळलेले नाही). निघण्यापूर्वी नकाशा अ‍ॅप तपासा.",
        "hi_h": "मुंबई से त्र्यंबकेश्वर कितने किलोमीटर?",
        "hi": "सड़क मार्ग से लगभग 166 से 193 किमी (स्रोत के अनुसार अलग), आमतौर पर ठाणे, कसारा, इगतपुरी और नाशिक होकर। एक कैब ऑपरेटर के अनुसार 4.5 से 6 घंटे (रिपोर्ट किया गया, अभी सत्यापित नहीं)। निकलने से पहले मैप ऐप जाँच लें।",
        "next": [("/blog/mumbai-to-nashik-train-guide/", "Mumbai to Nashik by train"),
                 ("/blog/kasara-to-nashik-bus-shared-taxi-guide/", "Kasara to Nashik: bus and shared taxi"),
                 ("/transport/nashik-road-station-to-trimbakeshwar/", "Nashik Road station to Trimbakeshwar"),
                 ("/transport/igatpuri-to-trimbakeshwar/", "Igatpuri to Trimbakeshwar"),
                 ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance: the full table"),
                 ("/blog/how-to-reach-nashik-for-kumbh-mela/", "How to reach Nashik for Kumbh Mela 2027"),
                 ("/transport/", "Transport hub"), ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide")],
        "side_extra": [("Direct train", "None found")],
        "faq": [
            ("How far is Trimbakeshwar from Mumbai?", "Published road figures run from about 166 km to about 193 km, depending on the source and where in Mumbai you start (Rome2Rio 166 km, Ghumakkar 193 km, a cab operator 180–190 km). They are reported, not measured by our editor."),
            ("How long does it take to go from Mumbai to Trimbakeshwar by road?", "One cab operator estimates 4.5 to 5 hours early in the morning and up to 5 to 6 hours in traffic (reported, not verified). Allow more for tolls, the Kasara ghat and the Nashik city stretch."),
            ("Is there a direct train from Mumbai to Trimbakeshwar?", "We have not found one. Trimbakeshwar has no railway station that we could find. Take a train to Nashik Road (or Igatpuri), then continue by bus or cab."),
            ("Which route does the road from Mumbai to Trimbakeshwar take?", "Sources describe it as Mumbai, Thane, Kasara, Igatpuri and Nashik, then on to Trimbakeshwar. Check a live map for tolls, road works and any faster option."),
            ("Can I visit Trimbakeshwar from Mumbai in one day?", "One cab operator says yes, if you leave very early. It is a long day with a darshan queue in the middle, so we would not plan it for a Monday, a festival day or a Kumbh date."),
            ("Is Mumbai to Trimbakeshwar the same distance as Trimbakeshwar to Mumbai?", "Yes. It is the same road, so the kilometres are the same; the time depends on traffic."),
            ("Is there a bus from Mumbai to Trimbakeshwar?", "We have not verified a direct bus. Reach Nashik first and change; check MSRTC for timings."),
            ("How will Kumbh Mela 2027 affect this journey?", "No official traffic or parking plan for the Mumbai approach has been located. Expect delays on Amrut Snan dates (11 and 12 September 2027 for the third snan) and check live updates before travelling."),
        ],
        "sources": [("Mumbai to Trimbakeshwar road distance (published figures; none measured by us)", [(s["name"], s["url"]) for s in r["sources"]]),
                    ("Train to Nashik Road or Igatpuri", [("HexaHome: Trimbakeshwar nearest railway station (2 Dec 2026)", "https://www.hexahome.in/blog/guides/trimbakeshwar-nearest-railway-station/")]),
                    ("MSRTC bus services", ["msrtc"]), ("Kumbh dates and arrangements", ["ntka"])],
        "about": {"@type": "TouristAttraction", "name": "Trimbakeshwar Shiva Temple", "url": "https://nashiktourism.com/discover-nashik/trimbakeshwar/"},
    })

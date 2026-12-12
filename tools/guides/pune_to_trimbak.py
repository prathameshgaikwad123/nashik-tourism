"""/transport/pune-to-trimbakeshwar/  (PR H1). Ends at Trimbakeshwar; the Pune to Nashik bus leg stays in /blog/pune-to-nashik-bus-guide/.
Distances come from the pune row of data/distances.json. No travel time for the whole route was found on a page we could open, so none is given."""
from . import common, route_pages as rp

PATH = "/transport/pune-to-trimbakeshwar/"
chip = rp.chip
L = common.ext_link_s


def build():
    r = common.row("pune")
    reported, differ, nv = chip("reported"), chip("disputed"), chip("not_verified")
    rome, mp, ghum = r["sources"]
    title = "Pune to Trimbakeshwar: Distance, Route and Bus Options"               # 53 characters
    rp.page({
        "published": "2026-12-12", "path": PATH, "row": "pune", "a": "Pune", "b": "Trimbakeshwar", "crumb": "Pune to Trimbakeshwar", "title": title,
        "h1": "Pune to Trimbakeshwar: Distance, Route, Bus and Cab Options",
        "desc": "Pune to Trimbakeshwar by road via Nashik: published distances of about 209\u2013240 km, bus change at Nashik, cab, self-drive and Kumbh 2027 notes.",
        "lede": "How far it is, which way the road runs, and how to split the journey, for pilgrims coming from Pune.",
        "quick": ("Pune to Trimbakeshwar is about 209 to 240 km by road, depending on the source and the route counted, which a travel blog describes as passing Sangamner and Sinnar before Nashik. "
                  "We found no verified travel time or direct bus. Most people go to Nashik first, then change. These figures are reported, not verified."),
        "intro": """<p>Pune sits in the south-west of Maharashtra, and Trimbakeshwar (also written Trimbak or Tryambakeshwar) is beyond Nashik. This guide ends at the temple. For the Pune to Nashik leg, including MSRTC booking, see our <a href="/blog/pune-to-nashik-bus-guide/">Pune to Nashik bus guide</a>; this page does not repeat it. Nothing here is marked Verified: the figures are published by the named sources and our editor has not measured them.</p>""",
        "h_far": "How far is Trimbakeshwar from Pune?",
        "caption": "Road distance to Trimbakeshwar from Pune: published figures",
        "far_extra": """<p>Published road figures disagree %s: about 231 km (%s), about 209 km (%s) and 240 km (%s). The spread is partly the route counted and partly where in Pune the trip starts; we have not worked out which. Use these only as a sense of the range, and trust a live map over any figure here.</p>
    <h3 id="other-figures">Other figures you may see</h3>
    <p>Our <a href="/blog/pune-to-nashik-bus-guide/">Pune to Nashik bus guide</a> quotes an independent route guide at about 210 km and 4.5 to 5 hours for Pune to Nashik alone; that is a different journey and is not added to anything on this page. The Ghumakkar trip report describes the road between Sangamner and Nashik as passing Sinnar, about 30 km before Nashik, with heavy traffic %s.</p>""" % (
            differ, L("Rome2Rio", rome["url"]), L("Maharashtra Planet", mp["url"]), L("Ghumakkar", ghum["url"]), reported),
        "modes": [
            ("MSRTC or private bus to Nashik, then a local bus:", "The common public route. Board a Nashik bus in Pune (our <a href=\"/blog/pune-to-nashik-bus-guide/\">bus guide</a> covers the stands and booking), then change at Nashik for Trimbakeshwar: see <a href=\"/transport/nashik-cbs-to-trimbakeshwar/\">Nashik CBS to Trimbakeshwar</a>. We have not verified a direct Pune to Trimbakeshwar bus, and no fares or timings are published here. %s" % nv),
            ("Train:", "Maharashtra Planet says trains run to Nashik from Pune, among other cities, and names Nashik as the nearest station to Trimbakeshwar. We have not verified any Pune to Nashik Road train, timing or fare, so check the railway&rsquo;s own enquiry channels. From Nashik Road, see <a href=\"/transport/nashik-road-station-to-trimbakeshwar/\">Nashik Road station to Trimbakeshwar</a>. %s" % reported),
            ("Cab or taxi:", "The practical door-to-door choice for a family or group. We publish no fare because none is verified; agree the fare, tolls, waiting time and return before you set off. %s" % nv),
            ("Self-drive:", "The route reported runs via Sangamner and Sinnar to Nashik, then on to Trimbakeshwar; we have not checked it ourselves. Tolls, road works and closures change, so use a live maps app on the day, and do not assume parking close to the temple or the Kushavarta Kund on busy days."),
        ],
        "long": """<p>We found no travel time for Pune to Trimbakeshwar on a page we could open, and we do not calculate one by adding legs together. Plan it as two stages: the Pune to Nashik journey (see the bus guide for what is known) and the Nashik to Trimbakeshwar leg, which is about 29&ndash;30 km and roughly 55&ndash;60 minutes by road from the CBS on our Google Maps check of 22 November 2026 (see the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">distance guide</a>). Leave room for a meal, a change of vehicle and a darshan queue, and do not plan to come back to Pune the same day unless you have a cab you control.</p>""",
        "kumbh": rp.kumbh_section("Expect long delays on the Pune&ndash;Nashik road on bathing dates; no official road-traffic plan for the Pune approach has been located, so travelling on a quieter day is safer."),
        "mr_h": "पुणे ते त्र्यंबकेश्वर किती कि.मी.?",
        "mr": "रस्त्याने सुमारे २०९ ते २४० कि.मी. (स्रोतानुसार वेगळे), नाशिकमार्गे. प्रवासाचा वेळ आम्हाला पडताळलेला सापडलेला नाही (नोंदवलेले, अद्याप पडताळलेले नाही). बहुतेक जण आधी नाशिकला जाऊन बस बदलतात. निघण्यापूर्वी नकाशा अ‍ॅप तपासा.",
        "hi_h": "पुणे से त्र्यंबकेश्वर कितने किलोमीटर?",
        "hi": "सड़क मार्ग से लगभग 209 से 240 किमी (स्रोत के अनुसार अलग), नाशिक होकर। यात्रा का समय हमें सत्यापित नहीं मिला (रिपोर्ट किया गया, अभी सत्यापित नहीं)। ज़्यादातर लोग पहले नाशिक जाकर बस बदलते हैं। निकलने से पहले मैप ऐप जाँच लें।",
        "next": [("/blog/pune-to-nashik-bus-guide/", "Pune to Nashik by bus"),
                 ("/transport/nashik-cbs-to-trimbakeshwar/", "Nashik CBS to Trimbakeshwar"),
                 ("/transport/nashik-road-station-to-trimbakeshwar/", "Nashik Road station to Trimbakeshwar"),
                 ("/transport/shirdi-to-trimbakeshwar/", "Shirdi to Trimbakeshwar"),
                 ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance: the full table"),
                 ("/blog/how-to-reach-nashik-for-kumbh-mela/", "How to reach Nashik for Kumbh Mela 2027"),
                 ("/transport/", "Transport hub"), ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide")],
        "side_extra": [("Direct train", "None found")],
        "faq": [
            ("How far is Trimbakeshwar from Pune?", "Published road figures run from about 209 km to 240 km (Maharashtra Planet 209 km, Rome2Rio about 231 km, Ghumakkar 240 km), depending on the route counted. They are reported, not measured by our editor."),
            ("How long does it take to go from Pune to Trimbakeshwar?", "We have not found a verified travel time and do not calculate one. Plan it as two stages: Pune to Nashik, then Nashik to Trimbakeshwar (about 55–60 minutes from the CBS on our Google Maps check of 22 November 2026)."),
            ("Is there a direct bus from Pune to Trimbakeshwar?", "We have not verified one. The usual plan is a bus to Nashik, then a local bus or cab to Trimbakeshwar. Check MSRTC for timings."),
            ("Which route does the road from Pune to Trimbakeshwar take?", "A travel blog describes the road from Sangamner to Nashik as passing Sinnar. We have not found a source describing the whole route, so check a live map."),
            ("Is there a train from Pune to Trimbakeshwar?", "Trimbakeshwar has no railway station that we could find. Maharashtra Planet says trains reach Nashik from Pune, but we have not verified any timing. Continue from Nashik Road by bus or cab."),
            ("Can I visit Trimbakeshwar from Pune in one day?", "It is a long journey each way and we have no verified travel time. A cab you control makes it possible on a quiet day; we would not plan it for a festival day or a Kumbh date."),
            ("Is Pune to Trimbakeshwar the same distance as Trimbakeshwar to Pune?", "Yes. It is the same road, so the kilometres are the same; the time depends on traffic."),
            ("How will Kumbh Mela 2027 affect this journey?", "No official traffic or parking plan for the Pune approach has been located. Expect delays on Amrut Snan dates (11 and 12 September 2027 for the third snan) and check live updates before travelling."),
        ],
        "sources": [("Pune to Trimbakeshwar road distance (published figures; none measured by us)", [(s["name"], s["url"]) for s in r["sources"]]),
                    ("MSRTC bus services", ["msrtc"]), ("Kumbh dates and arrangements", ["ntka"])],
        "about": {"@type": "TouristAttraction", "name": "Trimbakeshwar Shiva Temple", "url": "https://nashiktourism.com/discover-nashik/trimbakeshwar/"},
    })

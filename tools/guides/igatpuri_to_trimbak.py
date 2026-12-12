"""/transport/igatpuri-to-trimbakeshwar/  (PR H1). Distances from the igatpuri row of data/distances.json (published figures, none measured by us)."""
from . import common, route_pages as rp

PATH = "/transport/igatpuri-to-trimbakeshwar/"
chip = rp.chip
L = common.ext_link_s
LOK24 = "https://www.lokmattimes.com/nashik/shravan-maas-2024-additional-buses-arranged-for-brahmagiri-pradakshina-at-trimbakeshwar-during-sawan-month-a505/amp/"


def build():
    r = common.row("igatpuri")
    reported, differ, nv = chip("reported"), chip("disputed"), chip("not_verified")
    hexa, sav, d2 = r["sources"]
    title = "Igatpuri to Trimbakeshwar: Distance, Bus and Cab Options"             # 55 characters
    rp.page({
        "published": "2026-12-12", "path": PATH, "row": "igatpuri", "a": "Igatpuri", "b": "Trimbakeshwar", "crumb": "Igatpuri to Trimbakeshwar", "title": title,
        "h1": "Igatpuri to Trimbakeshwar: Distance, Bus and Cab Options",
        "desc": "Igatpuri to Trimbakeshwar by road: published figures of about 50–57 km and about an hour. Bus, cab and self-drive options, plus Kumbh 2027 notes.",
        "lede": "From the hill-station town on the Mumbai line to the Jyotirlinga: the distance, the time, and how to travel.",
        "quick": ("Igatpuri to Trimbakeshwar is about 50 to 57 km by road, depending on the source, and about an hour on one cab operator's listing. "
                  "Some calculators show 26 km, which is the straight-line figure, not the road. Buses run mainly on festival days, and no regular timetable is verified. These figures are reported, not verified."),
        "intro": """<p>Igatpuri sits on the Mumbai&ndash;Nashik railway line and highway, and many visitors use it as a base for waterfalls, forts and the Vipassana centre before going on to Trimbakeshwar (also written Trimbak or Tryambakeshwar). This guide covers the road between the two. For the town itself, see the <a href="/discover-nashik/igatpuri/">Igatpuri guide</a>, the <a href="/blog/dhamma-giri-igatpuri-vipassana-guide/">Dhamma Giri guide</a> and our <a href="/blog/igatpuri-vs-bhandardara/">Igatpuri vs Bhandardara comparison</a>. Nothing here is marked Verified: the figures are published by the named sources and our editor has not measured them.</p>""",
        "h_far": "How far is Trimbakeshwar from Igatpuri?",
        "caption": "Road distance to Trimbakeshwar from Igatpuri: published figures",
        "far_extra": """<p>Published road figures disagree %s: about 50 km (%s, an OpenStreetMap driving route measured on 2 December 2026), and about 57 km (%s and %s). We have not measured it on Google Maps. Trimbakeshwar to Igatpuri is the same road in the other direction.</p>
    <h3 id="other-figures">Other figures you may see</h3>
    <p>The distance calculator also shows about 26 km. That is the straight-line distance between the two towns, not a road distance, so do not plan a drive around it. The same calculator&rsquo;s travel time is worked out from an assumed speed, so we have not used it. The one time we found from a cab operator is about 1 hour 11 minutes for 57.1 km %s.</p>""" % (
            differ, L("HexaHome", hexa["url"]), L("Savaari", sav["url"]), L("distancebetween2.com", d2["url"]), reported),
        "modes": [
            ("MSRTC bus:", "We have no verified regular timetable. Lokmat Times (2 Aug 2024) reported 5 extra buses from Igatpuri to Trimbak, via Mhasurti and Vaitrana, on the special Shravan Mondays of 2024, arranged through the Nashik division. That was a festival arrangement, so do not assume a bus on an ordinary day; ask at the Igatpuri stand or check with MSRTC. %s" % reported),
            ("Train and onward:", "Igatpuri has its own railway station on the Mumbai&ndash;Nashik line. HexaHome says Igatpuri makes sense for Trimbakeshwar only if your train does not stop at Nashik Road or you are driving up from Mumbai. If you can reach Nashik Road instead, see <a href=\"/transport/nashik-road-station-to-trimbakeshwar/\">Nashik Road station to Trimbakeshwar</a>. %s" % reported),
            ("Shared jeep:", "A shared jeep from Igatpuri to Trimbakeshwar is not something we have found documented. Do not rely on one; ask locally. %s" % nv),
            ("Cab or taxi:", "The practical choice for a family or a group, and the way most published figures are quoted. We publish no fare because none is verified. Agree the fare, tolls, waiting time and return before you set off. %s" % nv),
            ("Self-drive:", "We have not checked the route ourselves. The extra Shravan buses reported above went via Mhasurti and Vaitrana, but a live maps app will show the best road on the day. Ghat roads can be slippery and foggy in the monsoon, and parking at the temple fills early on busy days."),
        ],
        "long": """<p>A cab operator&rsquo;s listing gives about 1 hour 11 minutes %s, and one other calculator gives a figure of the same size but works it out from an assumed speed, so we ignore it. We have not timed the drive. Allow more for the ghat sections, a meal, and the darshan queue, and far more on Amrut Snan days. If you are combining Igatpuri with Trimbakeshwar in a day, fix the return before you go: confirm the last bus or agree a return cab.</p>""" % reported,
        "kumbh": rp.kumbh_section("Expect delays on the Mumbai&ndash;Nashik highway and on the road into Trimbakeshwar on bathing dates; no official traffic plan for the Igatpuri approach has been located."),
        "mr_h": "इगतपुरी ते त्र्यंबकेश्वर किती कि.मी.?",
        "mr": "रस्त्याने सुमारे ५० ते ५७ कि.मी. (स्रोतानुसार वेगळे); एका कॅब ऑपरेटरच्या यादीनुसार सुमारे १ तास ११ मिनिटे (नोंदवलेले, अद्याप पडताळलेले नाही). काही कॅल्क्युलेटर २६ कि.मी. दाखवतात, ते सरळ रेषेतील अंतर आहे, रस्त्याचे नाही.",
        "hi_h": "इगतपुरी से त्र्यंबकेश्वर कितने किलोमीटर?",
        "hi": "सड़क मार्ग से लगभग 50 से 57 किमी (स्रोत के अनुसार अलग); एक कैब ऑपरेटर की सूची के अनुसार करीब 1 घंटा 11 मिनट (रिपोर्ट किया गया, अभी सत्यापित नहीं)। कुछ कैलकुलेटर 26 किमी दिखाते हैं, वह सीधी रेखा की दूरी है, सड़क की नहीं।",
        "next": [("/discover-nashik/igatpuri/", "Igatpuri: waterfalls, places to visit and best time"),
                 ("/blog/dhamma-giri-igatpuri-vipassana-guide/", "Dhamma Giri Vipassana guide"),
                 ("/blog/igatpuri-vs-bhandardara/", "Igatpuri vs Bhandardara"),
                 ("/transport/mumbai-to-trimbakeshwar/", "Mumbai to Trimbakeshwar"),
                 ("/transport/nashik-road-station-to-trimbakeshwar/", "Nashik Road station to Trimbakeshwar"),
                 ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance: the full table"),
                 ("/transport/", "Transport hub"), ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide")],
        "side_extra": [("Railway station", "Igatpuri (Mumbai–Nashik line)")],
        "faq": [
            ("How far is Trimbakeshwar from Igatpuri?", "Published road figures are about 50 km (HexaHome, OpenStreetMap route) and about 57 km (Savaari, distancebetween2.com). They are reported, not measured by our editor. Some calculators show 26 km, which is the straight-line distance."),
            ("How long does it take to go from Igatpuri to Trimbakeshwar?", "One cab operator lists about 1 hour 11 minutes for 57.1 km (reported, not verified). Allow more for the ghat roads, traffic and the darshan queue."),
            ("Is there a bus from Igatpuri to Trimbakeshwar?", "Lokmat Times reported extra Igatpuri to Trimbak buses on the special Shravan Mondays of 2024, via Mhasurti and Vaitrana. We have not verified a regular timetable, so ask at the stand or check with MSRTC."),
            ("Is Igatpuri a good place to stop on the way to Trimbakeshwar?", "It can be if you are coming from Mumbai and want waterfalls, forts or the Vipassana centre first. See the Igatpuri guide for what to see."),
            ("Is there a train from Igatpuri to Trimbakeshwar?", "Igatpuri has a railway station but Trimbakeshwar does not. Continue by bus or cab; for Nashik Road, see the station guide."),
            ("Is Trimbakeshwar to Igatpuri the same distance?", "Yes. It is the same road, so the kilometres are the same; the time depends on traffic."),
            ("What is the best way to travel from Igatpuri to Trimbakeshwar?", "For most families a pre-booked cab is the simplest; agree fare, tolls, waiting time and return in advance. Self-drive suits those comfortable with ghat roads."),
            ("How will Kumbh Mela 2027 affect this journey?", "No official traffic or parking plan for the Igatpuri approach has been located. Expect delays on Amrut Snan dates (11 and 12 September 2027 for the third snan) and check live updates before travelling."),
        ],
        "sources": [("Igatpuri to Trimbakeshwar distance and time (published figures; none measured by us)", [(s["name"], s["url"]) for s in r["sources"]]),
                    ("Buses from Igatpuri to Trimbak", [("Lokmat Times: extra buses for Brahmagiri Pradakshina (2 Aug 2024)", LOK24), "msrtc"]),
                    ("Kumbh dates and arrangements", ["ntka"])],
        "about": {"@type": "TouristAttraction", "name": "Trimbakeshwar Shiva Temple", "url": "https://nashiktourism.com/discover-nashik/trimbakeshwar/"},
    })

"""/transport/shirdi-to-trimbakeshwar/"""
from . import common, route_pages as rp

PATH = "/transport/shirdi-to-trimbakeshwar/"
chip = rp.chip


def build():
    r = common.row("shirdi")
    msrtc = "https://msrtc.maharashtra.gov.in/"
    rp.page({
        "path": PATH, "row": "shirdi", "a": "Shirdi", "b": "Trimbakeshwar", "crumb": "Shirdi to Trimbakeshwar",
        "title": "Shirdi to Trimbakeshwar: Distance, Time and How to Travel",
        "h1": "Shirdi to Trimbakeshwar: Distance, Bus, Shared Jeep, Cab and Self-Drive Options",
        "desc": "Shirdi to Trimbakeshwar is reported at about 125 km and nearly 3 hours by road, but sources differ (76–125 km). Not yet verified. Cab, bus and Kumbh 2027 notes.",
        "lede": "Two of Maharashtra's best-known pilgrimages, about a morning's drive apart: what is reported, what is disputed, and what to check.",
        "quick": ("Shirdi to Trimbakeshwar is reported at about 125 km and nearly three hours by road (Savaari, via NH60), but sources differ: other published figures run from about 76 to 90 km. "
                  "We have not measured it. Plan on a cab, or a change at Nashik, and check a live map and the day's traffic before you set out."),
        "intro": """<p>Many pilgrims combine Shirdi and Trimbakeshwar (also written Trimbak or Tryambakeshwar) on one trip. This guide covers the road between them. The published distances disagree widely, so we show every figure with its source rather than choosing one. The full table for other starting points is in the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar distance guide</a>.</p>""",
        "h_far": "How far is Trimbakeshwar from Shirdi?",
        "caption": "Road distance to Trimbakeshwar from Shirdi: the published figures differ",
        "far_extra": """<p>Savaari describes two road routes: about 125 km taking nearly three hours via NH60, described as the shortest and fastest, and about 144 km taking about three hours via the Aurangabad&ndash;Nashik highway, both with tolls (%s, %s). Other published figures are about 90 km (Kiomoi) and about 76 km (Maharashtra Planet), so the spread is too wide to use for planning. The figure and the time are %s and %s. Trimbakeshwar to Shirdi is the same road in the other direction.</p>""" % (
            common.ext_link_s(*rp.SAVAARI), chip("reported"), chip("disputed"), chip("not_verified")),
        "modes": [
            ("MSRTC bus:", "We have not found a verified direct bus from Shirdi to Trimbakeshwar, and the nearest verified bus link is the Nashik CBS to Trimbakeshwar service (reported). Whether to change at Nashik, and the timings and fares, are not yet verified; ask at the Shirdi bus stand or check with MSRTC. %s" % chip("not_verified")),
            ("Shared jeep:", "A shared jeep from Shirdi to Trimbakeshwar is not something we have found documented. Do not rely on one; ask locally. %s" % chip("not_verified")),
            ("Cab or taxi:", "The practical door-to-door choice for a family or a group. Savaari lists a Shirdi to Trimbakeshwar cab (%s) but publishes no fare here. Agree the fare, tolls, waiting time and whether it includes the return before you set off." % common.ext_link_s(*rp.SAVAARI)),
            ("Self-drive:", "Savaari names NH60 as the shortest route and the Aurangabad&ndash;Nashik highway as the alternative; both have tolls and the second may see road closures. Use a live maps app on the day, and do not assume parking close to the temple or the Kushavarta Kund on busy days."),
        ],
        "long": """<p>Savaari says nearly three hours by the NH60 route and about three hours by the longer one (%s); that is a single source and we have not timed it %s. Allow more for tolls, the Nashik city stretch, a meal and a darshan queue at Trimbakeshwar, and far more on festival and Amrut Snan days. If you want to be back in Shirdi the same day, we do not recommend leaving the return to chance: confirm the last bus or agree a return cab first.</p>""" % (common.ext_link_s(*rp.SAVAARI), chip("reported")),
        "kumbh": """<p>The Simhastha Kumbh Mela is at Ramkund in Nashik and Kushavarta Tirth in Trimbakeshwar; the third Amrut Snan is on 11 September 2027 (Nashik) and 12 September 2027 (Trimbakeshwar) per the Authority&rsquo;s official FAQ (see the <a href="/kumbh-mela-2027/#dates">dates table</a>). No official road-traffic, parking or shuttle plan for the Shirdi&ndash;Nashik&ndash;Trimbakeshwar route has been located, so expect long delays on bathing dates and consider travelling on a quieter day. Check <a href="/kumbh-mela-2027/live-updates/">live updates</a> first.</p>""",
        "mr_h": "शिर्डी ते त्र्यंबकेश्वर किती कि.मी.?",
        "mr": "प्रकाशित आकडे वेगवेगळे आहेत (स्रोतांत मतभेद): सावरीच्या वृत्तानुसार रस्त्याने सुमारे 125 कि.मी., साधारण तीन तास; इतर स्रोत सुमारे 76 ते 90 कि.मी. सांगतात. आम्ही अद्याप मोजलेले नाही; निघण्यापूर्वी नकाशा अ‍ॅपवर तपासा.",
        "hi_h": "शिर्डी से त्र्यंबकेश्वर कितने किलोमीटर?",
        "hi": "प्रकाशित आँकड़े अलग-अलग हैं (स्रोतों में मतभेद): सावारी के अनुसार सड़क मार्ग से लगभग 125 किमी, करीब तीन घंटे; अन्य स्रोत लगभग 76 से 90 किमी बताते हैं। हमने अभी इसे मापा नहीं है; निकलने से पहले मैप ऐप पर जाँच लें।",
        "next": [("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance: the full table"),
                 ("/transport/nashik-road-station-to-trimbakeshwar/", "Nashik Road station to Trimbakeshwar"),
                 ("/transport/", "Transport hub"), ("/kumbh-mela-2027/", "Kumbh Mela 2027 hub"),
                 ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide")],
        "side": '<ul class="date-list"><li><span class="dl">Road distance</span><span class="dv">About 76&ndash;125 km (sources differ)</span></li><li><span class="dl">Time</span><span class="dv">Nearly 3 hr (reported, one source)</span></li><li><span class="dl">Direct train</span><span class="dv">None found</span></li></ul>',
        "faq": [
            ("How far is Trimbakeshwar from Shirdi?", "About 125 km by road according to Savaari, but other sources say about 90 km and about 76 km, so sources differ. We have not measured it; check a live map."),
            ("How long does it take to go from Shirdi to Trimbakeshwar?", "Savaari reports nearly three hours by NH60 and about three hours by the longer Aurangabad&ndash;Nashik route. That is one reported source; allow more for tolls, traffic and queues."),
            ("Is there a direct bus from Shirdi to Trimbakeshwar?", "We have not verified one. Check with MSRTC or the Shirdi bus stand, and have a cab as a fallback."),
            ("Can I go by shared jeep from Shirdi to Trimbakeshwar?", "We have found no documented shared-jeep service on this route; do not rely on one."),
            ("What is the best way to travel from Shirdi to Trimbakeshwar?", "For most families and groups a pre-booked cab is the simplest; agree fare, tolls, waiting time and return in advance. Self-drive suits those comfortable with highway driving and tolls."),
            ("Can I visit Shirdi and Trimbakeshwar on the same day?", "It is possible on a quiet day if you start early, but with roughly three hours each way reported and a darshan queue at Trimbakeshwar it is a long day. On Kumbh dates we advise against it."),
            ("Is Trimbakeshwar to Shirdi the same distance?", "Yes. It is the same road, so the kilometres are the same; the time depends on traffic."),
            ("How will Kumbh Mela 2027 affect this journey?", "No official traffic, parking or shuttle plan for this route has been located. Expect delays on Amrut Snan dates (11 and 12 September 2027 for the third snan) and check live updates before travelling."),
        ],
        "sources": [("Shirdi to Trimbakeshwar distance and time", [rp.SAVAARI, ("Kiomoi: distance in Trimbakeshwar (about 90 km)", "https://www.kiomoi.com/attractions/trimbakeshwar-in-nashik/distance-1972"), ("Maharashtra Planet: How to reach Trimbakeshwar (about 76 km)", "https://maharashtraplanet.com/?p=2959")]),
                    ("MSRTC bus services", ["msrtc"]), ("Kumbh dates and arrangements", ["ntka"])],
        "about": {"@type": "TouristAttraction", "name": "Trimbakeshwar Shiva Temple", "url": "https://nashiktourism.com/discover-nashik/trimbakeshwar/"},
    })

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
        "desc": "Published figures for Shirdi to Trimbakeshwar disagree (about 76 to 125 km). Sources differ and none is verified. Cab, bus, self-drive and Kumbh 2027 notes.",
        "lede": "Two of Maharashtra's best-known pilgrimages, about a morning's drive apart: what is reported, what is disputed, and what to check.",
        "quick": ("Published figures for Shirdi to Trimbakeshwar disagree: about 76 km, about 90 km and about 125 km by road, plus a longer 144 km alternative route. Sources differ and none is verified; our editor has not yet measured it on Google Maps. "
                  "Plan on a cab or a change at Nashik, and check a live map first."),
        "intro": """<p>Many pilgrims combine Shirdi and Trimbakeshwar (also written Trimbak or Tryambakeshwar) on one trip. This guide covers the road between them. The published distances disagree widely, so we show every figure with its source rather than choosing one. The full table for other starting points is in the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar distance guide</a>.</p>""",
        "h_far": "How far is Trimbakeshwar from Shirdi?",
        "caption": "Road distance to Trimbakeshwar from Shirdi: the published figures differ",
        "far_extra": """<p>The published figures, none of them measured by us: about 125 km via NH60 and about 144 km by the longer Aurangabad&ndash;Nashik route (%s, a cab-booking site), about 90 km (%s) and about 76 km (%s). The spread is too wide to use for planning, so the distance is %s and the time is %s. This route is flagged for a Google Maps measurement by our editor; until then, trust a live map over any figure here. Trimbakeshwar to Shirdi is the same road in the other direction.</p>""" % (
            common.ext_link_s(*rp.SAVAARI), common.ext_link_s("Kiomoi", "https://www.kiomoi.com/attractions/trimbakeshwar-in-nashik/distance-1972"),
            common.ext_link_s("Maharashtra Planet", "https://maharashtraplanet.com/?p=2959"), chip("disputed"), chip("not_verified")),
        "modes": [
            ("MSRTC bus:", "We have not found a verified direct bus from Shirdi to Trimbakeshwar, and the only public link we know of is the reported Nashik CBS to Trimbakeshwar bus service. Whether to change at Nashik, and the timings and fares, are not yet verified; ask at the Shirdi bus stand or check with MSRTC. %s" % chip("not_verified")),
            ("Shared jeep:", "A shared jeep from Shirdi to Trimbakeshwar is not something we have found documented. Do not rely on one; ask locally. %s" % chip("not_verified")),
            ("Cab or taxi:", "The practical door-to-door choice for a family or a group. We publish no fare because none is verified. Agree the fare, tolls, waiting time and whether it includes the return before you set off. %s" % chip("not_verified")),
            ("Self-drive:", "One cab-booking site names NH60 as the shortest route and the Aurangabad&ndash;Nashik highway as an alternative, both with tolls; we have not checked that. Tolls, road works and closures change. Use a live maps app on the day, and do not assume parking close to the temple or the Kushavarta Kund on busy days."),
        ],
        "long": """<p>We have no verified time for this journey %s. One cab-booking site says about three hours, which we have not timed or confirmed. Allow more for tolls, the Nashik city stretch, a meal and a darshan queue at Trimbakeshwar, and far more on festival and Amrut Snan days. If you want to be back in Shirdi the same day, do not leave the return to chance: confirm the last bus or agree a return cab first.</p>""" % chip("not_verified"),
        "kumbh": """<p>The Simhastha Kumbh Mela is at Ramkund in Nashik and Kushavarta Tirth in Trimbakeshwar; the third Amrut Snan is on 11 September 2027 (Nashik) and 12 September 2027 (Trimbakeshwar) per the Authority&rsquo;s official FAQ (see the <a href="/kumbh-mela-2027/#dates">dates table</a>). No official road-traffic, parking or shuttle plan for the Shirdi&ndash;Nashik&ndash;Trimbakeshwar route has been located, so expect long delays on bathing dates and consider travelling on a quieter day. Check <a href="/kumbh-mela-2027/live-updates/">live updates</a> first.</p>""",
        "mr_h": "शिर्डी ते त्र्यंबकेश्वर किती कि.मी.?",
        "mr": "प्रकाशित आकडे वेगवेगळे आहेत (स्रोतांत मतभेद): सुमारे 76, सुमारे 90 आणि सुमारे 125 कि.मी., तसेच 144 कि.मी.चा पर्यायी मार्ग. यांपैकी एकही पडताळलेला नाही; आम्ही अद्याप मोजलेले नाही. निघण्यापूर्वी नकाशा अ‍ॅपवर तपासा.",
        "hi_h": "शिर्डी से त्र्यंबकेश्वर कितने किलोमीटर?",
        "hi": "प्रकाशित आँकड़े अलग-अलग हैं (स्रोतों में मतभेद): लगभग 76, लगभग 90 और लगभग 125 किमी, साथ में 144 किमी का वैकल्पिक मार्ग। इनमें से कोई भी सत्यापित नहीं है; हमने अभी इसे मापा नहीं है। निकलने से पहले मैप ऐप पर जाँच लें।",
        "next": [("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance: the full table"),
                 ("/transport/nashik-road-station-to-trimbakeshwar/", "Nashik Road station to Trimbakeshwar"),
                 ("/transport/", "Transport hub"), ("/kumbh-mela-2027/", "Kumbh Mela 2027 hub"),
                 ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide")],
        "side_extra": [("Direct train", "None found")],
        "faq": [
            ("How far is Trimbakeshwar from Shirdi?", "Published figures disagree: about 76 km, about 90 km and about 125 km (with a 144 km alternative route). Sources differ, and none is verified; check a live map."),
            ("How long does it take to go from Shirdi to Trimbakeshwar?", "We have no verified time. One cab-booking site says about three hours; allow more for tolls, traffic and queues."),
            ("Is there a direct bus from Shirdi to Trimbakeshwar?", "We have not verified one. Check with MSRTC or the Shirdi bus stand, and have a cab as a fallback."),
            ("Can I go by shared jeep from Shirdi to Trimbakeshwar?", "We have found no documented shared-jeep service on this route; do not rely on one."),
            ("What is the best way to travel from Shirdi to Trimbakeshwar?", "For most families and groups a pre-booked cab is the simplest; agree fare, tolls, waiting time and return in advance. Self-drive suits those comfortable with highway driving and tolls."),
            ("Can I visit Shirdi and Trimbakeshwar on the same day?", "It is possible on a quiet day if you start early, but the time is unverified and there is a darshan queue at Trimbakeshwar, so it may be a long day. On Kumbh dates we advise against it."),
            ("Is Trimbakeshwar to Shirdi the same distance?", "Yes. It is the same road, so the kilometres are the same; the time depends on traffic."),
            ("How will Kumbh Mela 2027 affect this journey?", "No official traffic, parking or shuttle plan for this route has been located. Expect delays on Amrut Snan dates (11 and 12 September 2027 for the third snan) and check live updates before travelling."),
        ],
        "sources": [("Shirdi to Trimbakeshwar distance and time (published figures that disagree; none authoritative)", [rp.SAVAARI, ("Kiomoi: distance in Trimbakeshwar (about 90 km)", "https://www.kiomoi.com/attractions/trimbakeshwar-in-nashik/distance-1972"), ("Maharashtra Planet: How to reach Trimbakeshwar (about 76 km)", "https://maharashtraplanet.com/?p=2959")]),
                    ("MSRTC bus services", ["msrtc"]), ("Kumbh dates and arrangements", ["ntka"])],
        "about": {"@type": "TouristAttraction", "name": "Trimbakeshwar Shiva Temple", "url": "https://nashiktourism.com/discover-nashik/trimbakeshwar/"},
    })

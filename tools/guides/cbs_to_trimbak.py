"""/transport/nashik-cbs-to-trimbakeshwar/  (PR H1). The bus-first page for the Nashik leg. Distance and time come from the cbs row of data/distances.json
(Google Maps, 22 Nov 2026). Bus facts are Reported from the news pages named in the sources list; fares and timetables are not published."""
from . import common, route_pages as rp

PATH = "/transport/nashik-cbs-to-trimbakeshwar/"
chip = rp.chip
L = common.ext_link_s
FPJ = "https://www.freepressjournal.in/pune/nashik-ac-electric-bus-service-launched-buses-every-30-minutes-on-trimbakeshwar-and-kasara-routes"
LOK24 = "https://www.lokmattimes.com/nashik/shravan-maas-2024-additional-buses-arranged-for-brahmagiri-pradakshina-at-trimbakeshwar-during-sawan-month-a505/amp/"
LOK25 = "https://www.lokmattimes.com/nashik/maha-shivratri-2025-additional-buses-arranged-for-mahashivratri-yatra-in-nashik-a519/amp"
GHUM = "https://www.ghumakkar.com/?p=94917"


def build():
    r = common.row("cbs")
    h = common.headline()
    km, tm = h["cbsKm"], h["cbsTime"]
    reported, nv, ver = chip("reported"), chip("not_verified"), chip("verified")
    title = "Nashik CBS to Trimbakeshwar: Bus, Time and Distance"                  # 50 characters
    rp.page({
        "published": "2026-12-12", "path": PATH, "row": "cbs", "a": "Nashik CBS", "b": "Trimbakeshwar", "crumb": "Nashik CBS to Trimbakeshwar", "title": title,
        "h1": "Nashik CBS to Trimbakeshwar: Bus, Time and Distance",
        "desc": "Nashik CBS to Trimbakeshwar is about %s km, roughly %s by road (Google Maps, 22 Nov 2026). Bus options, stand names, cab and Kumbh 2027 notes." % (km, tm),
        "lede": "The short hop from Nashik's central bus stand to the Jyotirlinga: the distance, the bus, and which stand to look for.",
        "quick": ("Nashik CBS (Central Bus Stand) is about %s km from Trimbakeshwar by road, roughly %s on Google Maps (22 November 2026), and MSRTC buses are the usual low-cost way. "
                  "A news report in May 2026 also described AC electric buses every 30 minutes. We have no verified fare or last-bus time." % (km, tm)),
        "intro": """<p>This is the Nashik leg for anyone who has already reached the city, by train at Nashik Road or by bus from Mumbai, Pune or Shirdi. It ends at Trimbakeshwar (also written Trimbak or Tryambakeshwar). If you are still deciding how to reach Nashik, start with our <a href="/blog/how-to-reach-nashik-for-kumbh-mela/">guide to reaching Nashik</a>; for city buses inside Nashik, see the <a href="/blog/nashik-citilinc-city-bus-guide/">Citilinc city bus guide</a>.</p>""",
        "h_far": "How far is Trimbakeshwar from the Nashik CBS?",
        "caption": "Road distance to Trimbakeshwar from the Nashik CBS: measured and reported figures",
        "far_extra": """<p>Google Maps showed driving routes of 29.3, 29.4 and 29.6 km from the CBS, fastest about 56 minutes, measured on 22 November 2026 in late-morning traffic %s. Trimbakeshwar to the CBS is the same road in the other direction.</p>
    <h3 id="other-figures">Other figures you may see</h3>
    <p>Other pages give slightly different figures, usually because they count from a different point in the city: about 28 km in the Kumbh Mela Authority&rsquo;s official FAQ, 28.3 km in an MSRTC fare list reported by Lokmat Times, and about 30 km on the Nashik district tourism site. %s They all point the same way; trust a live map for your own start.</p>""" % (
            ver, reported),
        "modes": [
            ("MSRTC bus:", "The usual low-cost choice. MSRTC runs Nashik to Trimbakeshwar buses and adds extra ones on pilgrim days: Lokmat Times (24 Feb 2025) reported 45 buses on the Nashik&ndash;Trimbakeshwar route for Mahashivratri. We publish no timetable or fare, because the figures on aggregator sites disagree; ask at the enquiry desk or check MSRTC. %s" % reported),
            ("AC electric city bus:", "The Free Press Journal (17 May 2026) reported AC electric buses on the Nashik&ndash;Trimbakeshwar route every 30 minutes from 5.30 am to 7.30 pm, via Mahiravani, Anjaneri and Pegalwadi, run by the Nashik municipal transport corporation. We have not ridden it or confirmed that it is still running; ask at the stand. %s" % reported),
            ("Shared jeep:", "We have found no documented shared-jeep service from the CBS. Do not rely on one; ask locally. %s" % nv),
            ("Cab or taxi:", "The practical choice for a family or a group, or if you arrive after the last bus. We publish no fare because none is verified; agree the fare, waiting time and return before you set off. %s" % nv),
            ("Self-drive:", "Use a live maps app on the day. Parking close to the temple and the Kushavarta Kund fills early on busy days, and we have no verified parking figures."),
        ],
        "long": """<p>Google Maps showed about 55&ndash;60 minutes by road on the late morning of 22 November 2026, and the Authority&rsquo;s FAQ says about an hour on an ordinary day %s. A bus will not necessarily match a car: add waiting time at the stand, stops on the way and the darshan queue at the temple. We have no verified last-bus time from Trimbakeshwar, so confirm it before you queue for darshan, and keep a cab as a fallback.</p>
    <h3 id="which-stand">Which stand should you look for?</h3>
    <p>Nashik has more than one bus stand, and the names are used loosely. Lokmat Times (2 Aug 2024) said the extra Shravan buses to Trimbakeshwar were arranged at the <strong>New CBS (Thakkar Bus Station)</strong>, and an older Ghumakkar trip report describes a separate Trimbakeshwar bus stand in Nashik. We have not confirmed which stand your bus will use on the day, and we found no source linking the Mahamarg stand to Trimbakeshwar services. Do not assume: ask the enquiry desk or read the board on your ticket. %s</p>""" % (reported, reported),
        "kumbh": rp.kumbh_section("Expect the CBS area and the Trimbakeshwar road to be crowded on bathing dates, and plan for the park-and-ride arrangement rather than a direct bus to the temple gate."),
        "mr_h": "नाशिक सीबीएस ते त्र्यंबकेश्वर किती कि.मी.?",
        "mr": "गूगल मॅप्सनुसार रस्त्याने सुमारे %s कि.मी., सुमारे ५५ ते ६० मिनिटे (२२ नोव्हेंबर २०२६, सकाळच्या उत्तरार्धातील वाहतूक). एसटी बस हा नेहमीचा स्वस्त पर्याय आहे; वेळापत्रक आणि भाडे आम्ही पडताळलेले नाही." % km,
        "hi_h": "नाशिक सीबीएस से त्र्यंबकेश्वर कितने किलोमीटर?",
        "hi": "गूगल मैप्स के अनुसार सड़क मार्ग से लगभग %s किमी, करीब 55 से 60 मिनट (22 नवंबर 2026, सुबह के आख़िरी हिस्से का ट्रैफ़िक)। एसटी बस आम सस्ता विकल्प है; समय-सारणी और किराया हमने सत्यापित नहीं किया है।" % km,
        "next": [("/transport/nashik-road-station-to-trimbakeshwar/", "Nashik Road station to Trimbakeshwar"),
                 ("/blog/nashik-citilinc-city-bus-guide/", "Nashik Citilinc city bus guide"),
                 ("/transport/trimbakeshwar-to-panchavati-ramkund/", "Trimbakeshwar to Panchavati and Ramkund"),
                 ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance: the full table"),
                 ("/blog/how-to-reach-nashik-for-kumbh-mela/", "How to reach Nashik for Kumbh Mela 2027"),
                 ("/transport/", "Transport hub"), ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide")],
        "side_extra": [("Direct train", "None found")],
        "faq": [
            ("How far is Trimbakeshwar from the Nashik CBS?", "About %s km by road, roughly %s, from Google Maps driving routes of 29.3, 29.4 and 29.6 km measured on 22 November 2026. Other pages say 28 to 30 km." % (km, tm)),
            ("How do I get from the Nashik CBS to Trimbakeshwar?", "By MSRTC bus from the CBS area, by cab, or in a private vehicle. A May 2026 news report also described AC electric buses every 30 minutes. Confirm bus details with MSRTC; we publish no timetable or fares."),
            ("Which bus stand in Nashik goes to Trimbakeshwar?", "Reports name the New CBS (Thakkar Bus Station) for extra Trimbakeshwar buses. We have not confirmed which stand serves your bus on the day, so ask the enquiry desk."),
            ("How often do buses run from Nashik to Trimbakeshwar?", "We have no verified frequency for MSRTC. A news report says the AC electric service runs every 30 minutes from 5.30 am to 7.30 pm; confirm it locally."),
            ("What is the last bus from Trimbakeshwar to Nashik?", "We have no verified last-bus time and do not publish one. Ask at the Trimbakeshwar stand and keep a cab as a fallback."),
            ("Is Trimbakeshwar to Nashik CBS the same distance?", "Yes. It is the same road, so the kilometres are the same; the time depends on traffic."),
            ("Is there a shared jeep from the Nashik CBS to Trimbakeshwar?", "We have found no documented shared-jeep service; do not rely on one."),
            ("How will Kumbh Mela 2027 affect this journey?", "The Authority says the trip takes several hours during the Mela, with roads closed and diversions, and that private vehicles stop at outer parking on Snan days. Check live updates before travelling."),
        ],
        "sources": [("Nashik CBS to Trimbakeshwar distance and time (Google Maps, 22 Nov 2026)", [(s["name"], s["url"]) for s in r["sources"]]),
                    ("Other published distances", [(o["name"] + " (" + o["km"] + ")", o["url"]) for o in r["otherFigures"]]),
                    ("Bus services and stands", [("Free Press Journal: AC electric buses every 30 minutes (17 May 2026)", FPJ),
                                                 ("Lokmat Times: extra buses at New CBS (Thakkar Bus Station), 2 Aug 2024", LOK24),
                                                 ("Lokmat Times: Mahashivratri extra buses, 24 Feb 2025", LOK25),
                                                 ("Ghumakkar: Trimbakeshwar Jyotirling yatra (trip report)", GHUM), "msrtc"]),
                    ("Kumbh dates and arrangements", ["ntka"])],
        "about": {"@type": "TouristAttraction", "name": "Trimbakeshwar Shiva Temple", "url": "https://nashiktourism.com/discover-nashik/trimbakeshwar/"},
    })

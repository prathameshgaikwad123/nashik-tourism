"""/transport/shirdi-to-trimbakeshwar/"""
from nt.render import fmt_date

from . import common, route_pages as rp

PATH = "/transport/shirdi-to-trimbakeshwar/"
chip = rp.chip


def build():
    r = common.row("shirdi")
    h = common.headline()
    km, tm, busy = h["shirdiKm"], h["shirdiTime"], h["shirdiTimeBusy"]          # every figure on this page comes from data/distances.json
    src = r["sources"][0]
    src_link = common.ext_link_s(src["name"], src["url"])
    reported = chip("reported")
    tn, bn = tm.split(" ")[0], busy.split(" ")[0]                                  # the numbers alone, for the Marathi and Hindi lines
    title = "Shirdi to Trimbakeshwar: %s km, %s by Road" % (km, tm.replace("hours", "Hours"))     # <= 60 characters (56)
    rp.page({
        "path": PATH, "row": "shirdi", "a": "Shirdi", "b": "Trimbakeshwar", "crumb": "Shirdi to Trimbakeshwar",
        "title": title,
        "h1": "Shirdi to Trimbakeshwar: About %s km, %s by Road" % (km, tm.replace("hours", "Hours")),
        "desc": "Shirdi to Trimbakeshwar via Sinnar and Nashik: %s km (reported). Check bus and cab options, then calculate your visit time and return drive." % km,
        "lede": "Two of Maharashtra's best-known pilgrimages, about a morning's drive apart: the route, the time, and how to travel.",
        "quick": ("Shirdi to Trimbakeshwar is about %s km by road via Sinnar and Nashik, roughly %s in normal traffic and %s on weekends or festival days, "
                  "as reported by a cab operator (4 October 2026). Our editor has not measured it on Google Maps. A pre-booked cab is the simplest choice; check a live map first." % (km, tm, busy)),
        "intro": """<p>Travelling both ways in one day? Use the <a href="#return-planner">return planner and driving directions</a> to work out when to leave Trimbakeshwar (also called Trimbak or Tryambakeshwar). The lead figure is a cab operator&rsquo;s published figure, so it is marked <strong>Reported</strong>, not Verified; other published figures are listed lower on the page. The full table for other starting points is in the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar distance guide</a>.</p>""",
        "h_far": "How far is Trimbakeshwar from Shirdi?",
        "caption": "Road distance to Trimbakeshwar from Shirdi: reported figure",
        "far_extra": """<p>About %s km by road via Sinnar and Nashik, and about %s in normal traffic (%s on weekends or festival days), according to %s, a cab operator (page dated %s, accessed %s) %s. It is not a Google Maps measurement by our editor. Trimbakeshwar to Shirdi is the same road in the other direction.</p>
    <h3 id="other-figures">Other figures you may see</h3>
    <p>Other sites publish different distances for this route, and we have not measured any of them: %s. %s Use these only as a sense of the spread, and trust a live map over any figure here.</p>""" % (
            km, tm, busy, src_link, fmt_date(r["sourceDate"], short=True), fmt_date(r["accessedOn"], short=True), reported, common.other_figures(r), chip("disputed")),
        "modes": [
            ("MSRTC bus:", "We have not found a verified direct bus from Shirdi to Trimbakeshwar, and the only public link we know of is the reported Nashik CBS to Trimbakeshwar bus service. Whether to change at Nashik, and the timings and fares, are unconfirmed; ask at the Shirdi bus stand or check with MSRTC. %s" % chip("not_verified")),
            ("Shared jeep:", "A shared jeep from Shirdi to Trimbakeshwar is not something we have found documented. Do not rely on one; ask locally. %s" % chip("not_verified")),
            ("Cab or taxi:", "The practical door-to-door choice for a family or a group, and the route the lead figure comes from. We publish no fare because none is verified. Agree the fare, tolls, waiting time and whether it includes the return before you set off. %s" % chip("not_verified")),
            ("Self-drive:", "The route reported runs via Sinnar and Nashik; we have not checked it ourselves. Tolls, road works and closures change. Use a live maps app on the day, and do not assume parking close to the temple or the Kushavarta Kund on busy days."),
        ],
        "long": """<p>The cab operator reports about %s in normal traffic and %s on weekends or festival days %s. We have not timed the journey ourselves. Allow more for tolls, the Nashik city stretch, a meal and a darshan queue at Trimbakeshwar, and far more on Amrut Snan days. If you want to be back in Shirdi the same day, do not leave the return to chance: confirm the last bus or agree a return cab first. If staying overnight for Kumbh, compare properties in the <a href="/blog/where-to-stay-nashik-kumbh-mela/#stay-finder">Stay Finder</a> and use your own accommodation and transport quotes in the <a href="/kumbh-mela-2027/plan-my-trip/#trip-budget">trip budget calculator</a>.</p>""" % (tm, busy, reported),
        "plan": """
    <h2 id="return-planner">When should I leave Trimbakeshwar to get back to Shirdi?</h2>
    <p>Before travelling for darshan, check the <a href="https://www.trimbakeshwartrust.com/news_feed_grid">temple Trust notices</a> for your date. A route can be open while the temple is closed.</p>
    <p><a href="https://www.google.com/maps/dir/?api=1&amp;origin=Shirdi+Maharashtra&amp;destination=Trimbakeshwar+Maharashtra&amp;travelmode=driving">Shirdi to Trimbakeshwar on Google Maps</a> &middot; <a href="https://www.google.com/maps/dir/?api=1&amp;origin=Trimbakeshwar+Maharashtra&amp;destination=Shirdi+Maharashtra&amp;travelmode=driving">Return drive to Shirdi</a></p>
    <p>Set your exact drop-off point on the return map. Work backwards from when you need to arrive in Shirdi. Subtract the return drive and extra time for stops, traffic and parking. Allow time to walk from the temple to your vehicle before departure.</p>
    <p>For a same-day trip, subtract your arrival time in Trimbakeshwar from your planned departure time. That window includes walking, queues and the visit itself.</p>
    <div id="shirdi-return" hidden>
      <div style="display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,12rem),1fr))">
        <label>Arrive in Shirdi by (IST)<input type="time" required style="display:block;width:100%;box-sizing:border-box;min-height:48px;font-size:1rem"></label>
        <label>Return drive (minutes)<input type="number" min="1" max="1439" required inputmode="numeric" style="display:block;width:100%;box-sizing:border-box;min-height:48px;font-size:1rem"></label>
        <label>Extra time (minutes)<input type="number" min="0" max="1439" required inputmode="numeric" style="display:block;width:100%;box-sizing:border-box;min-height:48px;font-size:1rem"></label>
      </div>
      <label>Arrive in Trimbakeshwar (IST, optional)<input type="time"></label>
      <p role="status" aria-live="polite"></p>
      <p id="shirdi-stay" hidden>Need more time? <a href="/blog/hotels-near-trimbakeshwar/">Check overnight options near the temple</a> or <a href="/kumbh-mela-2027/plan-my-trip/#trip-enquiry">ask about a different itinerary</a>.</p>
    </div>
    <script src="/shirdi-return.js" defer></script>
    <h2 id="break-the-journey">Can you break the journey on the way?</h2>
    <p>The route reported for this trip runs via Sinnar and Nashik, so Sinnar is the natural place to stop if you want a break. Our guides to <a href="/blog/gondeshwar-temple-sinnar-panchayatana-architecture/">Gondeshwar Temple</a> and the <a href="/blog/gargoti-museum-sinnar-family-guide/">Gargoti Museum</a>, both in Sinnar, give the sources&rsquo; figures for how far Sinnar is from Nashik city (about 28 to 32 km, reported and not measured by us, and the sources differ). Add the stop to your cab fare and time before you leave.</p>
    <p>If you would rather use public transport for the Shirdi&ndash;Nashik leg and change at Nashik, see <a href="/blog/nashik-to-shirdi-bus-travel-guide/">Nashik to Shirdi by bus</a>: it sets out what the Shirdi temple trust and an independent route guide say about the state bus (about 85 km and 2 to 2.5 hours, reported), and what to confirm on the MSRTC portal. The Nashik&ndash;Trimbakeshwar leg is in the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">distance guide</a>.</p>""",
        "kumbh": """<p>The Simhastha Kumbh Mela is at Ramkund in Nashik and Kushavarta Tirth in Trimbakeshwar; the third Amrut Snan is on 11 September 2027 (Nashik) and 12 September 2027 (Trimbakeshwar) per the Authority&rsquo;s official FAQ (see the <a href="/kumbh-mela-2027/#dates">dates table</a>). The Authority&rsquo;s own pages (read on 15 December 2026) say Nashik&ndash;Trimbakeshwar travel can take several hours during the Mela and that its transport plan is still to be published; nothing covers the Shirdi leg, so expect long delays on bathing dates and consider travelling on a quieter day. Check <a href="/kumbh-mela-2027/live-updates/">live updates</a> first. The <a href="/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/#parking-route-finder">parking route finder</a> covers the Authority&rsquo;s listed approach roads to Nashik and Trimbakeshwar; it does not confirm the Shirdi leg.</p>""",
        "mr_h": "शिर्डी ते त्र्यंबकेश्वर किती कि.मी.?",
        "mr": "सिन्नर आणि नाशिकमार्गे रस्त्याने सुमारे %s कि.मी., सामान्य वाहतुकीत सुमारे %s तास (शनिवार-रविवार किंवा सणाच्या दिवशी %s तास), असे एका कॅब ऑपरेटरने नोंदवले आहे (नोंदवलेले, अद्याप पडताळलेले नाही; आम्ही गूगल मॅप्सवर मोजलेले नाही). निघण्यापूर्वी नकाशा अ‍ॅपवर तपासा." % (km, tn, bn),
        "hi_h": "शिर्डी से त्र्यंबकेश्वर कितने किलोमीटर?",
        "hi": "सिन्नर और नाशिक होकर सड़क मार्ग से लगभग %s किमी, सामान्य ट्रैफ़िक में करीब %s घंटे (सप्ताहांत या त्योहार के दिन %s घंटे), ऐसा एक कैब ऑपरेटर ने बताया है (रिपोर्ट किया गया, अभी सत्यापित नहीं; हमने गूगल मैप्स पर नहीं मापा)। निकलने से पहले मैप ऐप पर जाँच लें।" % (km, tn, bn),
        "next": [("/blog/nashik-to-shirdi-bus-travel-guide/", "Nashik to Shirdi by bus: booking and planning"),
                 ("/blog/gondeshwar-temple-sinnar-panchayatana-architecture/", "Gondeshwar Temple, Sinnar: a stop on the road"),
                 ("/blog/gargoti-museum-sinnar-family-guide/", "Gargoti Museum, Sinnar: tickets, timings and family guide"),
                 ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance: the full table"),
                 ("/transport/nashik-road-station-to-trimbakeshwar/", "Nashik Road station to Trimbakeshwar"),
                 ("/transport/", "Transport hub"), ("/kumbh-mela-2027/", "Kumbh Mela 2027 hub"),
                 ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide")],
        "side_extra": [("Direct train", "None found")],
        "faq": [
            ("How far is Trimbakeshwar from Shirdi?", "About %s km by road via Sinnar and Nashik, as reported by a cab operator (Samruddhi Cabs, page dated 4 October 2026). It is a reported figure, not one our editor measured on Google Maps. Other sites publish different figures, listed on this page." % km),
            ("How long does it take to go from Shirdi to Trimbakeshwar?", "About %s in normal traffic and %s on weekends or festival days, according to the same cab operator (reported, not verified). Allow more for tolls, traffic and the darshan queue." % (tm, busy)),
            ("Is there a direct bus from Shirdi to Trimbakeshwar?", "We have not verified one. Check with MSRTC or the Shirdi bus stand, and have a cab as a fallback."),
            ("Can I go by shared jeep from Shirdi to Trimbakeshwar?", "We have found no documented shared-jeep service on this route; do not rely on one."),
            ("What is the best way to travel from Shirdi to Trimbakeshwar?", "For most families and groups a pre-booked cab is the simplest; agree fare, tolls, waiting time and return in advance. Self-drive suits those comfortable with highway driving and tolls."),
            ("Can I visit Shirdi and Trimbakeshwar on the same day?", "It is possible on a quiet day if you start early, but with a reported %s each way and a darshan queue at Trimbakeshwar it may be a long day. On Kumbh dates we advise against it." % tm),
            ("Is Trimbakeshwar to Shirdi the same distance?", "Yes. It is the same road, so the kilometres are the same; the time depends on traffic."),
            ("How will Kumbh Mela 2027 affect this journey?", "No official traffic, parking or shuttle plan for this route has been located. Expect delays on Amrut Snan dates (11 and 12 September 2027 for the third snan) and check live updates before travelling."),
        ],
        "sources": [("Shirdi to Trimbakeshwar distance and time (cab operator, reported; dated 4 Oct 2026, accessed 7 Dec 2026)", [(src["name"], src["url"])]),
                    ("Other published figures (shown lower on the page; none measured by us)", [(o["name"] + " (" + o["km"] + ")", o["url"]) for o in r["otherFigures"]]),
                    ("MSRTC bus services", ["msrtc"]), ("Kumbh dates and arrangements", ["ntka"])],
        "about": {"@type": "TouristAttraction", "name": "Trimbakeshwar Shiva Temple", "url": "https://nashiktourism.com/discover-nashik/trimbakeshwar/"},
    })

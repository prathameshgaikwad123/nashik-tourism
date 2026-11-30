"""/transport/trimbakeshwar-to-sula-vineyards/"""
from . import common, route_pages as rp

PATH = "/transport/trimbakeshwar-to-sula-vineyards/"


def build():
    c = rp.chip
    rp.page({
        "path": PATH, "row": "sula", "a": "Trimbakeshwar", "b": "Sula Vineyards", "crumb": "Trimbakeshwar to Sula Vineyards",
        "title": "Trimbakeshwar to Sula Vineyards: Distance and Options",
        "h1": "Trimbakeshwar to Sula Vineyards: Distance, Bus, Shared Jeep, Cab and Self-Drive Options",
        "desc": "No published road distance from Trimbakeshwar to Sula Vineyards was found; both are reached via Nashik. Not yet verified. Cab, bus and Kumbh 2027 notes.",
        "lede": "From the Jyotirlinga to the vineyards: what we can say, and what we cannot yet.",
        "quick": ("We have not found a published road distance or time from Trimbakeshwar to Sula Vineyards, so both are not yet verified. Sula is reported to be about 15 km west of Nashik, and Trimbakeshwar is about 29–30 km from the Nashik CBS (measured). "
                  "Check a live map; a cab is the practical choice, with extra time on Kumbh days."),
        "intro": """<p>Many visitors pair the Trimbakeshwar temple with a vineyard visit. This guide covers the journey from Trimbakeshwar (also written Trimbak or Tryambakeshwar) to Sula Vineyards. Honest answer first: nobody we could find publishes a road distance for this exact pair, and we will not manufacture one by adding two other figures, because the roads differ. See the <a href="/discover-nashik/sula-vineyards/">Sula Vineyards guide</a> and the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">distance hub</a>.</p>""",
        "h_far": "How far is Sula Vineyards from Trimbakeshwar?",
        "caption": "Road distance to Trimbakeshwar from Sula Vineyards: no published figure yet",
        "far_extra": """<p>Sula is reported to be about 15 km west of Nashik (distance not yet verified %s), and the Nashik CBS to Trimbakeshwar road distance is about 29&ndash;30 km, measured on Google Maps on 22 November 2026. There is no direct published figure for Sula to Trimbakeshwar %s. Sula Vineyards&rsquo; own site is the place to check opening hours and tasting arrangements.</p>""" % (c("not_verified"), c("not_verified")),
        "modes": [
            ("MSRTC bus:", "We have no verified bus between Trimbakeshwar and Sula. The reported public route is an MSRTC bus between Trimbakeshwar and the Nashik CBS; how to continue from the CBS to Sula, and all timings and fares, are not yet verified. %s" % c("not_verified")),
            ("Shared jeep:", "A common way to make the Nashik&ndash;Trimbakeshwar trip; whether any run to Sula, and from where, is not verified. Ask locally. %s" % c("not_verified")),
            ("Cab or taxi:", "The practical door-to-door option for a half-day combining both stops. Agree the fare, waiting time at each stop and the return before you set off; no fares are verified."),
            ("Self-drive:", "Use a live maps app for the route. Do not assume parking close to the Trimbakeshwar temple or the Kushavarta Kund on busy days; check Sula&rsquo;s own arrangements for its visitor hours."),
        ],
        "long": """<p>We have no verified time for this journey %s. It runs through or around Nashik, so allow for city traffic, and add time for a darshan queue at Trimbakeshwar and any tasting at Sula. Do not plan a tight connection, and keep the return leg flexible.</p>""" % c("not_verified"),
        "kumbh": """<p>The third Amrut Snan is on 11 September 2027 at Ramtirth (Ramkund), Nashik, and 12 September 2027 at Kushavarta Tirth, Trimbakeshwar, per the Authority&rsquo;s official FAQ (see the <a href="/kumbh-mela-2027/#dates">dates table</a>). No official traffic, parking or shuttle plan has been located, so on bathing dates expect long delays and consider doing the two on separate days. Check <a href="/kumbh-mela-2027/live-updates/">live updates</a> first.</p>""",
        "mr_h": "त्र्यंबकेश्वर ते सुला व्हाइनयार्ड्स किती कि.मी.?",
        "mr": "या दोन ठिकाणांमधील रस्त्याचे प्रकाशित अंतर आम्हाला सापडले नाही (अद्याप पडताळलेले नाही). सुला नाशिकच्या पश्चिमेस सुमारे 15 कि.मी. असल्याचे वृत्त आहे. निघण्यापूर्वी नकाशा अ‍ॅपवर तपासा.",
        "hi_h": "त्र्यंबकेश्वर से सुला वाइनयार्ड्स कितने किलोमीटर?",
        "hi": "इन दोनों स्थानों के बीच सड़क की प्रकाशित दूरी हमें नहीं मिली (अभी सत्यापित नहीं)। सुला नासिक के पश्चिम में लगभग 15 किमी बताया जाता है। निकलने से पहले मैप ऐप पर जाँच लें।",
        "next": [("/discover-nashik/sula-vineyards/", "Sula Vineyards guide"),
                 ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance: the full table"),
                 ("/transport/trimbakeshwar-to-panchavati-ramkund/", "Trimbakeshwar to Panchavati and Ramkund"),
                 ("/transport/", "Transport hub"), ("/kumbh-mela-2027/", "Kumbh Mela 2027 hub")],
        "side": '<ul class="date-list"><li><span class="dl">Road distance</span><span class="dv">Not yet verified</span></li><li><span class="dl">Sula from Nashik</span><span class="dv">About 15 km west (reported)</span></li><li><span class="dl">Time</span><span class="dv">Not yet verified</span></li></ul>',
        "faq": [
            ("How far is Sula Vineyards from Trimbakeshwar?", "We have not found a published road distance, so it is not yet verified. Sula is reported to be about 15 km west of Nashik and Trimbakeshwar is about 29&ndash;30 km from the Nashik CBS; we do not add them, because the roads differ. Check a live map."),
            ("How long does it take to go from Trimbakeshwar to Sula?", "We have no verified time. It runs through or around Nashik; allow generously and far longer on Kumbh days."),
            ("Is there a bus from Trimbakeshwar to Sula Vineyards?", "We have found no verified direct bus. The reported public route is an MSRTC bus from Trimbakeshwar to the Nashik CBS; how to continue to Sula is not verified."),
            ("Can I take a shared jeep to Sula?", "We have not verified one. Ask locally; do not rely on it."),
            ("What is the best way to combine Trimbakeshwar and Sula?", "A cab for a half-day is the simplest: agree fare, waiting time and return in advance."),
            ("Can I visit Trimbakeshwar and Sula on the same day?", "On a quiet day it is possible if you start early, but we have no verified times. On Kumbh dates we advise doing them on separate days."),
            ("Is Sula to Trimbakeshwar the same distance as Trimbakeshwar to Sula?", "It is the same road, so the kilometres are the same once a figure is published; the time depends on traffic."),
            ("How will Kumbh Mela 2027 affect this journey?", "No official traffic, parking or shuttle plan has been located. Expect delays on Amrut Snan dates and check live updates before you travel."),
        ],
        "sources": [("Visiting Sula (hours and tastings: check its own site; the 15 km figure is in our fact file with no source yet)", [("Sula Vineyards (official site)", "https://www.sulawines.com/")]),
                    ("Nashik CBS to Trimbakeshwar distance", [("Google Maps: CBS to Trimbakeshwar, 22 Nov 2026", "https://www.google.com/maps/dir/?api=1&origin=Nashik+Central+Bus+Stand&destination=Trimbakeshwar+Jyotirling+Mandir&travelmode=driving")]),
                    ("MSRTC bus services", ["msrtc"]), ("Kumbh dates and arrangements", ["ntka"])],
        "about": {"@type": "TouristAttraction", "name": "Sula Vineyards", "url": "https://nashiktourism.com/discover-nashik/sula-vineyards/"},
    })

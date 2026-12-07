"""/transport/trimbakeshwar-to-sula-vineyards/"""
from nt import aeo
from nt.render import esc

from . import common, route_pages as rp

PATH = "/transport/trimbakeshwar-to-sula-vineyards/"


def build():
    r = common.row("sula")
    h = common.headline()
    km, tm = h["sulaKm"], h["sulaTime"]                      # every figure on this page comes from data/distances.json
    est = aeo.claim("not_verified", short=True, label=r["label"])
    live = '<a href="%s" rel="noopener noreferrer" target="_blank">check live traffic on Google Maps</a>' % esc(r["liveMapUrl"])
    tn = tm.split(" ")[0]
    c = rp.chip
    rp.page({
        "path": PATH, "row": "sula", "a": "Trimbakeshwar", "b": "Sula Vineyards", "crumb": "Trimbakeshwar to Sula Vineyards",
        "title": "Trimbakeshwar to Sula Vineyards: About %s km by Car" % km,
        "h1": "Trimbakeshwar to Sula Vineyards: About %s km, Bus, Shared Jeep, Cab and Self-Drive Options" % km,
        "desc": "Trimbakeshwar temple to Sula Vineyards: about %s km, roughly %s by car (editor's estimate; check live traffic). Cab, bus, Kumbh notes." % (km, tm),
        "lede": "From the Jyotirlinga to the vineyards: our editor's estimate, what it is and is not, and how to check it.",
        "quick": ("From the Trimbakeshwar temple to Sula Vineyards is about %s km, roughly %s by car; check live traffic. This is our editor's estimate, not a Google Maps measurement, "
                  "and no published source gives it. A cab is the practical choice for both stops; allow extra time on Kumbh days." % (km, tm)),
        "intro": """<p>Many visitors pair the Trimbakeshwar temple with a vineyard visit. This guide covers the journey from the Trimbakeshwar temple (also written Trimbak or Tryambakeshwar) to Sula Vineyards. Honest answer first: the figure below is our editor&rsquo;s estimate. We found no published page that gives this road distance, so we credit no source, and we have not measured it on Google Maps. See the <a href="/discover-nashik/sula-vineyards/">Sula Vineyards guide</a> and the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">distance hub</a>.</p>""",
        "h_far": "How far is Sula Vineyards from Trimbakeshwar?",
        "caption": "Road distance from the Trimbakeshwar temple to Sula Vineyards: editor's estimate",
        "far_extra": """<p>About %s km, roughly %s by car; %s. %s It is an estimate by our editor, not a Google Maps measurement and not taken from any published source. Sula Vineyards&rsquo; own site is the place to check opening hours and tasting arrangements.</p>""" % (km, tm, live, est),
        "modes": [
            ("MSRTC bus:", "We have no verified bus between Trimbakeshwar and Sula. The reported public route is an MSRTC bus between Trimbakeshwar and the Nashik CBS; how to continue from the CBS to Sula, and all timings and fares, are not yet verified. %s" % c("not_verified")),
            ("Shared jeep:", "A common way to make the Nashik&ndash;Trimbakeshwar trip; whether any run to Sula, and from where, is not verified. Ask locally. %s" % c("not_verified")),
            ("Cab or taxi:", "The practical door-to-door option for a half-day combining both stops. Agree the fare, waiting time at each stop and the return before you set off; no fares are verified."),
            ("Self-drive:", "Use a live maps app for the route (%s). Do not assume parking close to the Trimbakeshwar temple or the Kushavarta Kund on busy days; check Sula&rsquo;s own arrangements for its visitor hours." % live),
        ],
        "long": """<p>Our editor&rsquo;s estimate is roughly %s by car %s; it is not a measured time, so %s. It runs through or around Nashik, so allow for city traffic, and add time for a darshan queue at Trimbakeshwar and any tasting at Sula. Do not plan a tight connection, and keep the return leg flexible.</p>""" % (tm, est, live),
        "kumbh": """<p>The third Amrut Snan is on 11 September 2027 at Ramtirth (Ramkund), Nashik, and 12 September 2027 at Kushavarta Tirth, Trimbakeshwar, per the Authority&rsquo;s official FAQ (see the <a href="/kumbh-mela-2027/#dates">dates table</a>). No official traffic, parking or shuttle plan has been located, so on bathing dates expect long delays and consider doing the two on separate days. Check <a href="/kumbh-mela-2027/live-updates/">live updates</a> first.</p>""",
        "mr_h": "त्र्यंबकेश्वर ते सुला व्हाइनयार्ड्स किती कि.मी.?",
        "mr": "सुमारे %s कि.मी., कारने साधारण %s मिनिटे; थेट वाहतूक तपासा. हा आमच्या संपादकाचा अंदाज आहे, गूगल मॅप्सवरील मोजमाप नाही, आणि कोणताही प्रकाशित स्रोत हे अंतर देत नाही. निघण्यापूर्वी नकाशा अ‍ॅपवर तपासा." % (km, tn),
        "hi_h": "त्र्यंबकेश्वर से सुला वाइनयार्ड्स कितने किलोमीटर?",
        "hi": "लगभग %s किमी, कार से करीब %s मिनट; लाइव ट्रैफ़िक जाँच लें। यह हमारे संपादक का अनुमान है, गूगल मैप्स की माप नहीं, और कोई प्रकाशित स्रोत यह दूरी नहीं देता। निकलने से पहले मैप ऐप पर जाँच लें।" % (km, tn),
        "next": [("/discover-nashik/sula-vineyards/", "Sula Vineyards guide"),
                 ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance: the full table"),
                 ("/transport/trimbakeshwar-to-panchavati-ramkund/", "Trimbakeshwar to Panchavati and Ramkund"),
                 ("/transport/", "Transport hub"), ("/kumbh-mela-2027/", "Kumbh Mela 2027 hub")],
        "side_extra": [],
        "faq": [
            ("How far is Sula Vineyards from Trimbakeshwar?", "About %s km, roughly %s by car; check live traffic. This is our editor's estimate, not a Google Maps measurement, and no published page we found gives the figure." % (km, tm)),
            ("How long does it take to go from Trimbakeshwar to Sula?", "Roughly %s by car, as an editor's estimate that we have not measured. It runs through or around Nashik; allow generously and far longer on Kumbh days." % tm),
            ("Is there a bus from Trimbakeshwar to Sula Vineyards?", "We have found no verified direct bus. The reported public route is an MSRTC bus from Trimbakeshwar to the Nashik CBS; how to continue to Sula is not verified."),
            ("Can I take a shared jeep to Sula?", "We have not verified one. Ask locally; do not rely on it."),
            ("What is the best way to combine Trimbakeshwar and Sula?", "A cab for a half-day is the simplest: agree fare, waiting time and return in advance."),
            ("Can I visit Trimbakeshwar and Sula on the same day?", "On a quiet day it is possible if you start early, but our time is an estimate and there is a darshan queue at Trimbakeshwar. On Kumbh dates we advise doing them on separate days."),
            ("Is Sula to Trimbakeshwar the same distance as Trimbakeshwar to Sula?", "It is the same road, so the kilometres are the same; the time depends on traffic."),
            ("How will Kumbh Mela 2027 affect this journey?", "No official traffic, parking or shuttle plan has been located. Expect delays on Amrut Snan dates and check live updates before you travel."),
        ],
        "sources": [("Visiting Sula (hours and tastings: check its own site)", [("Sula Vineyards (official site)", "https://www.sulawines.com/")]),
                    ("Live route and traffic (a maps link, not a source for our figure)", [("Google Maps: Trimbakeshwar Jyotirling Mandir to Sula Vineyards", r["liveMapUrl"])]),
                    ("MSRTC bus services", ["msrtc"]), ("Kumbh dates and arrangements", ["ntka"])],
        "about": {"@type": "TouristAttraction", "name": "Sula Vineyards", "url": "https://nashiktourism.com/discover-nashik/sula-vineyards/"},
    })

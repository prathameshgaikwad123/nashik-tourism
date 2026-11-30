"""/transport/nashik-airport-to-trimbakeshwar/"""
from . import common, route_pages as rp

PATH = "/transport/nashik-airport-to-trimbakeshwar/"
SRC = [("Ixigo: Trimbak (airport about 40 km)", "https://ixigo.com/plan/trimbak"),
       ("Maharashtra Planet: How to reach Trimbakeshwar (about 40 km)", "https://maharashtraplanet.com/?p=2959"),
       ("EaseIndiaTrip: How to reach Trimbakeshwar (about 55 km)", "https://www.easeindiatrip.com/blog/?p=4766")]


def build():
    c = rp.chip
    links = "; ".join(common.ext_link_s(n, u) for n, u in SRC)
    rp.page({
        "path": PATH, "row": "airport", "a": "Nashik airport", "b": "Trimbakeshwar", "crumb": "Nashik airport to Trimbakeshwar",
        "title": "Nashik (Ozar) Airport to Trimbakeshwar: Distance and Options",
        "h1": "Nashik (Ozar) Airport to Trimbakeshwar: Distance, Bus, Shared Jeep, Cab and Self-Drive Options",
        "desc": "Nashik (Ozar) airport is reported at about 40 km from Trimbakeshwar by road; one source says 55 km. Time not verified. Cab, bus and Kumbh 2027 notes.",
        "lede": "From the airport to the Jyotirlinga: what is reported about the distance, and why a taxi is the usual answer.",
        "quick": ("Nashik (Ozar) airport is reported at about 40 km from Trimbakeshwar by road, but sources differ and one lists about 55 km. We have no verified journey time. "
                  "A pre-booked taxi is the usual choice. Confirm which flights are operating before you plan around this airport, and allow far longer on Kumbh days."),
        "intro": """<p>Nashik&rsquo;s airport is at Ozar, outside the city. Travellers landing there and heading for Trimbakeshwar (also written Trimbak or Tryambakeshwar) have to cross or skirt Nashik and continue west. This guide covers that last leg. See the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar distance guide</a> for other starting points.</p>""",
        "h_far": "How far is Trimbakeshwar from Nashik airport?",
        "caption": "Road distance to Trimbakeshwar from Nashik (Ozar) airport: the published figures differ",
        "far_extra": """<p>Most listings say about 40 km (Ixigo, Maharashtra Planet); one says about 55 km (EaseIndiaTrip). The figure is %s and the journey time is %s. Sources: %s. The distance from Trimbakeshwar to the airport is the same road in the other direction. Before you build a plan around this airport, confirm with the operator and the Airports Authority which flights are actually running.</p>""" % (c("disputed"), c("not_verified"), links),
        "modes": [
            ("MSRTC bus:", "We have no verified bus from the airport to Trimbakeshwar. The reported public route is by road to the Nashik CBS and then an MSRTC bus to Trimbakeshwar; how you reach the CBS from the airport, and the timings and fares, are not yet verified. %s" % c("not_verified")),
            ("Shared jeep:", "Not verified for the airport. Shared jeeps are mentioned for the Nashik&ndash;Trimbakeshwar leg, but pickup points and fares are unknown. Ask locally. %s" % c("not_verified")),
            ("Cab or taxi:", "A pre-booked taxi is the usual choice from the airport (reported, no fare verified). Agree the fare, and whether it is one way or a day trip with waiting time, before you set off. App-based intercity cabs list a Nashik to Trimbakeshwar route; availability and fares vary."),
            ("Self-drive:", "Use a live maps app: the route runs through or around Nashik, and the road to Trimbakeshwar is the same one used from the city. Do not assume parking close to the temple or the Kushavarta Kund on busy days."),
        ],
        "long": """<p>We have no verified time for this journey %s. It depends on the route you take, Nashik traffic and the time of day; allow generously, and add time for any wait at arrivals and for a darshan queue. From the Nashik CBS the drive was roughly 55&ndash;60 minutes on Google Maps on 22 November 2026 (see the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">hub table</a>), but we do not add that to an airport leg, because the roads differ.</p>""" % c("not_verified"),
        "kumbh": """<p>The third Amrut Snan is on 11 September 2027 at Ramtirth (Ramkund), Nashik, and 12 September 2027 at Kushavarta Tirth, Trimbakeshwar, per the Authority&rsquo;s official FAQ (see the <a href="/kumbh-mela-2027/#dates">dates table</a>). The Authority has described new terminal works at the airport only as approved (see the <a href="/transport/">transport hub</a>), and no official traffic, parking or shuttle plan for this route has been located. On bathing dates expect long delays; check <a href="/kumbh-mela-2027/live-updates/">live updates</a> before you travel.</p>""",
        "mr_h": "नाशिक (ओझर) विमानतळ ते त्र्यंबकेश्वर किती कि.मी.?",
        "mr": "बहुतेक स्रोतांनुसार रस्त्याने सुमारे 40 कि.मी., एका स्रोतानुसार सुमारे 55 कि.मी. (स्रोतांत मतभेद). प्रवासवेळ अद्याप पडताळलेली नाही. आगाऊ बुक केलेली टॅक्सी हा नेहमीचा पर्याय; कोणती उड्डाणे सुरू आहेत ते तपासा.",
        "hi_h": "नासिक (ओझर) हवाई अड्डे से त्र्यंबकेश्वर कितने किलोमीटर?",
        "hi": "अधिकांश स्रोतों के अनुसार सड़क मार्ग से लगभग 40 किमी, एक स्रोत के अनुसार लगभग 55 किमी (स्रोतों में मतभेद)। यात्रा का समय अभी सत्यापित नहीं है। पहले से बुक की गई टैक्सी आम विकल्प है; कौन-सी उड़ानें चल रही हैं, यह जाँच लें।",
        "next": [("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance: the full table"),
                 ("/transport/nashik-road-station-to-trimbakeshwar/", "Nashik Road station to Trimbakeshwar"),
                 ("/transport/", "Transport hub"), ("/kumbh-mela-2027/", "Kumbh Mela 2027 hub"),
                 ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide")],
        "side": '<ul class="date-list"><li><span class="dl">Road distance</span><span class="dv">About 40&ndash;55 km (sources differ)</span></li><li><span class="dl">Time</span><span class="dv">Not yet verified</span></li><li><span class="dl">Usual choice</span><span class="dv">Pre-booked taxi</span></li></ul>',
        "faq": [
            ("How far is Trimbakeshwar from Nashik airport?", "About 40 km by road according to most listings, but one says about 55 km, so sources differ. We have not measured it."),
            ("How long does it take from Nashik airport to Trimbakeshwar?", "We have no verified time. It depends on your route, Nashik traffic and the hour; allow generously and far longer on Kumbh days."),
            ("Is there a bus from Nashik airport to Trimbakeshwar?", "We have found no verified direct bus. The reported public route is a bus to the Nashik CBS and then an MSRTC bus to Trimbakeshwar; confirm timings with MSRTC."),
            ("Can I take a shared jeep from the airport?", "We have not verified a shared jeep from the airport. Ask locally; do not rely on one."),
            ("What is the best way from Nashik airport to Trimbakeshwar?", "A pre-booked taxi is the usual choice. Agree fare, waiting time and return in advance."),
            ("Which flights land at Nashik airport?", "We do not publish flight schedules. Confirm with the airlines and the Airports Authority which services are operating before planning around this airport."),
            ("Is the distance the same from Trimbakeshwar to the airport?", "Yes, it is the same road. The time can differ with traffic."),
            ("How will Kumbh Mela 2027 affect this journey?", "No official traffic, parking or shuttle plan for this route has been located. Expect delays on Amrut Snan dates and check live updates before you travel."),
        ],
        "sources": [("Airport to Trimbakeshwar distance", SRC), ("Airport status and approvals", ["aai", "aai-vaoz", "divcom-approvals"]),
                    ("MSRTC bus services", ["msrtc"]), ("Kumbh dates and arrangements", ["ntka"])],
        "about": {"@type": "TouristAttraction", "name": "Trimbakeshwar Shiva Temple", "url": "https://nashiktourism.com/discover-nashik/trimbakeshwar/"},
    })

"""Page 4: /kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/ — the two Simhastha bathing sites compared."""
from nt import aeo
from . import kit
from .kit import chip, table, dist_cell

PATH = "/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/"


def body(fig):
    cmp_ = table("Ramtirth (Ramkund) in Nashik compared with Kushavarta Tirth in Trimbakeshwar", ["", "Ramtirth, Nashik (Ramkund)", "Kushavarta Tirth, Trimbakeshwar"], [
        ["Town", "Panchavati, on the Godavari in Nashik city.", "Trimbakeshwar, a short distance from the temple."],
        ["What it is", "A stone tank in the bed of the Godavari with ghats, small temples and priests' seats around it.", "A square tank with stone ghats and a mandapa around it, regarded as the visible source of the Godavari. %s" % chip("kumbh.kushavarta.description")],
        ["Who bathes there", "The Vaishnava akhadas. %s" % chip("kumbh.akhada.bathing-sites"), "The Shaiva akhadas, especially the Naga sadhus. %s" % chip("kumbh.akhada.bathing-sites")],
        ["Third Amrut Snan", "%s %s" % (kit.snan_date("kumbh.snan.3.nashik"), chip("kumbh.snan.3.nashik")), "%s %s" % (kit.snan_date("kumbh.snan.3.trimbak"), chip("kumbh.snan.3.trimbak"))],
        ["Why that tradition", "Panchavati is bound up with Ram, Sita and Lakshman's stay in exile, so it is sacred land for Vaishnava devotees.", "The Godavari's source is associated with Trimbakeshwar, one of the twelve jyotirlingas, and the Shaiva tradition."],
        ["Park-and-ride", "Outer and inner parking on each entry road into Nashik; the ghat to walk to is named for some roads and not yet for others. %s" % chip("kumbh.parking.official"),
         "Outer and inner parking on four approach roads; no ghat named yet, so follow signs from the inner parking. %s" % chip("kumbh.parking.official")],
        ["Our road measurement to the temple", "Ramkund to Trimbakeshwar Jyotirling Mandir: %s" % dist_cell("ramkund"), "Its own end point."],
    ])
    dates = table("Amrut Snan dates, from the Authority's FAQ", ["Snan", "Date", "Where the Authority's calendar places it"], [
        ["First Amrut Snan (Somvati Amavasya)", "%s %s" % (kit.snan_date("kumbh.snan.1"), chip("kumbh.snan.1")), "No single site named in the calendar."],
        ["Second Amrut Snan (Shravan Amavasya)", "%s %s" % (kit.snan_date("kumbh.snan.2"), chip("kumbh.snan.2")), "No single site named in the calendar."],
        ["Third Amrut Snan, Nashik", "%s %s" % (kit.snan_date("kumbh.snan.3.nashik"), chip("kumbh.snan.3.nashik")), "Ramtirth, Nashik."],
        ["Third Amrut Snan, Trimbakeshwar", "%s %s" % (kit.snan_date("kumbh.snan.3.trimbak"), chip("kumbh.snan.3.trimbak")), "Kushavarta Tirth, Trimbakeshwar."],
    ])
    return """
    %(fig)s
    <h2 id="two-sites">Why does the Nashik Kumbh Mela have two bathing places?</h2>
    <p>Unlike some Kumbh Melas, the Nashik–Trimbakeshwar Simhastha is held at two sacred sites on the Godavari: Ramtirth in Nashik, which most visitors call Ramkund, and Kushavarta Tirth in Trimbakeshwar. The Authority says they are about 28 km apart %(c_two)s. The reason is the two traditions that meet here: the Vaishnava akhadas bathe at Ramtirth and the Shaiva akhadas at Kushavarta %(c_akh)s.</p>
    <p>There are thirteen akhadas recognised by the Akhil Bharatiya Akhada Parishad: ten Shaiva and three Vaishnava (Bairagi). The order and timings of their bathing are decided jointly by the Parishad and the administration, and the Authority has not published them yet.</p>

    <h2 id="compare">Ramkund or Trimbakeshwar: how do they compare?</h2>
    %(cmp)s
    <p>You will see 28 km, 29&ndash;30 km and 30&ndash;31 km quoted for journeys between the two towns. They are different measurements: the Authority's figure is for the two bathing sites, and ours are Google Maps road routes between named start and end points. We show them side by side and never add or subtract one to get another. For route options see <a href="/transport/trimbakeshwar-to-panchavati-ramkund/">Trimbakeshwar to Ramkund</a>.</p>

    <h2 id="dates">Which snan is where?</h2>
    %(dates)s
    <p>The third Amrut Snan is on two days because the Vaishnava akhadas bathe at Ramtirth on Bhadrapad Shuddha Ekadashi and the Shaiva akhadas at Kushavarta the next day, Vaman Dwadashi. For the first two snans the Authority's calendar names no site; check the <a href="/kumbh-mela-2027/live-updates/">live updates</a> for how each akhada's schedule is announced. See also <a href="/blog/kumbh-mela-2027-all-snan-dates/">all snan dates</a>.</p>
    <p>The same calendar also lists 15 June 2027 as the day the &ldquo;major Mela period&rdquo; begins %(c_june)s, between the opening on 31 October 2026 and the first Amrut Snan. It does not say what changes on that day, so we make no claim about crowds, closures or access from it.</p>

    <h2 id="choose">Nashik or Trimbakeshwar for Kumbh Mela 2027: which should you visit?</h2>
    <p>&ldquo;Nashik Kumbh&rdquo; does not mean one bathing place. It is one Simhastha with two centres joined by the Godavari, so the first decision is which centre your trip is built around.</p>
    <ul>
      <li><strong>Choose Nashik</strong> if you want the Godavari ghats at Ramtirth, Panchavati&rsquo;s temple lanes and a city-based pilgrimage, with the services of a city around you. See our <a href="/discover-nashik/panchavati/">Panchavati and Ramkund guide</a>.</li>
      <li><strong>Choose Trimbakeshwar</strong> if your priority is the Jyotirlinga temple and Kushavarta Tirth, and a pilgrimage-town setting below the Brahmagiri hills; see our <a href="/discover-nashik/trimbakeshwar/">Trimbakeshwar temple guide</a>. Temple darshan and festival bathing can have different queues, schedules and entry arrangements, so confirm both with the temple and the Authority.</li>
      <li><strong>Choose your stay by approved access, not advertised distance.</strong> A hotel that is close to the river in ordinary conditions may still mean a long walk once vehicles are kept away from the ghats, as the Authority describes.</li>
      <li><strong>Start with your tradition and your purpose.</strong> If your devotion is to Ram and Panchavati, Ramtirth is the natural place. If it is to Shiva and the source of the Godavari, Kushavarta is.</li>
      <li><strong>Stay in one place.</strong> The Authority says pilgrims are usually advised to stay in one place and bathe there %(c_tr)s.</li>
      <li><strong>Choose from the officially listed ghats only.</strong> The Authority publishes a ghat register for Nashik; the new ghats at Trimbakeshwar will be named later %(c_park)s.</li>
      <li><strong>Be honest about walking.</strong> On snan days vehicles stop at the outer parking, a shuttle takes you to the inner parking, and you walk the rest. See our <a href="/kumbh-mela-2027/elderly-children-wheelchair-guide/">guide for elderly pilgrims, children and wheelchair users</a>.</li>
      <li><strong>Consider a quieter day.</strong> The Authority says the Simhastha has many auspicious bathing days besides the three Amrut Snans, and that coming on those is the simplest way to avoid the biggest crowds. For elderly pilgrims, people with mobility limits and families with small children, its guidance is to avoid the Amrut Snan days %(c_crowd)s. No date can be promised crowd-free, and neither centre is reliably quieter than the other.</li>
    </ul>

    <h2 id="both">Can you bathe at both Ramkund and Kushavarta on the same day?</h2>
    <p>We cannot give you a timed plan, because none has been published. The Authority says the journey between the two towns takes about an hour on an ordinary day but can take several hours during the Mela, with roads closed and traffic diverted %(c_tr)s. Because the third Amrut Snan is on two consecutive days, 11 and 12 September 2027, a pilgrim who stays within reach of both could attend one site each day, but the transport plan for that has not been announced. Shuttle timings and the final traffic plan are to be published closer to the Mela.</p>
    <p>If you want to see both places as a visitor, not to bathe, give each its own day and leave slack for transfers and rest. The Authority puts them about 28 km apart %(c_two)s, but that is a map distance, not a festival-day journey time.</p>
    <p>Choosing where to sleep matters more than choosing the site. Read <a href="/blog/hotels-near-trimbakeshwar/">hotels near Trimbakeshwar</a>, <a href="/blog/where-to-stay-nashik-kumbh-mela/">where to stay in Nashik</a> and <a href="/blog/dharamshalas-ashrams-nashik-kumbh-2027/">dharamshalas and ashrams</a>. If you want help planning, our <a href="/kumbh-mela-2027/plan-my-trip/">trip enquiry form</a> is open; it is an enquiry, not a booking.</p>

    <h2 id="terms">Ramkund, Ramtirth, Kushavarta, Kund and Tirth: what do the names mean?</h2>
    <p>The Authority's portal uses <em>Ramtirth</em> for the tank at Panchavati that most people call <em>Ramkund</em>, and <em>Kushavarta Tirth</em> for the tank at Trimbakeshwar that many call <em>Kushavarta Kund</em>. A <em>tirth</em> is a sacred crossing or bathing place, and a <em>kund</em> is a tank. They refer to the same places. Our <a href="/blog/ramkund-ghat-nashik-guide/">Ramkund guide</a> and <a href="/discover-nashik/kushavarta-kund/">Kushavarta Kund guide</a> cover each site.</p>
    """ % {"fig": fig, "cmp": cmp_, "dates": dates, "c_two": chip("kumbh.sites.two"), "c_akh": chip("kumbh.akhada.bathing-sites"),
           "c_tr": chip("kumbh.transport.nashik-trimbak"), "c_park": chip("kumbh.parking.official"), "c_crowd": chip("kumbh.crowd.advice"),
           "c_june": aeo.claim("reported", short=True)}


SPEC = {
    "path": PATH, "parent": ("Kumbh Mela 2027", "/kumbh-mela-2027/"), "label": "Kumbh Mela 2027",
    "title": "Nashik vs Trimbakeshwar Kumbh Mela 2027: Where to Go",
    "h1": "Nashik or Trimbakeshwar for Kumbh Mela 2027? Where to Take the Snan",
    "lede": "Ramkund in Nashik or Kushavarta in Trimbakeshwar? Which akhadas bathe where, what the dates are, and how to choose where to go.",
    "desc": "Nashik vs Trimbakeshwar for Kumbh Mela 2027: Ramkund and Kushavarta compared, which akhadas bathe where, Amrut Snan dates and how to choose.",
    "quick": "The Nashik Simhastha has two bathing sites: Ramtirth (Ramkund) in Nashik and Kushavarta Tirth in Trimbakeshwar, about 28 km apart, per the Authority. Vaishnava akhadas bathe at Ramtirth and Shaiva akhadas at Kushavarta. The third Amrut Snan is 11 September at Ramtirth and 12 September at Kushavarta.",
    "hero": ("/img/kumbh/ramkund-or-trimbakeshwar-hero.webp", "Illustration in two halves joined by a curving road: a river ghat with pilgrims at sunrise on the left and a stepped temple tank below misty hills on the right", "Illustration: a stylised comparison of two bathing places, not a photograph of either site."),
    "body": body,
    "faq": [
        ("Where is the shahi snan held in Nashik?", "At two places. The Authority says the Vaishnava akhadas bathe at Ramtirth (Ramkund) in Nashik and the Shaiva akhadas at Kushavarta Tirth in Trimbakeshwar. The Authority now uses the term Amrut Snan for the principal bathing days."),
        ("How far apart are Ramkund and Kushavarta?", "The Authority says about 28 km apart, and gives 28 to 30 km in its transport guide. Our own Google Maps measurement from Ramkund to the Trimbakeshwar temple is 30–31 km. These are different start and end points and are not reconciled."),
        ("Do I need to bathe at both places, or can I do both in one day?", "There is no general requirement for visitors; for a specific religious obligation, ask a trusted religious adviser. No timed plan for doing both in a day has been published. The Authority says the journey can take several hours during the Mela and advises staying in one place. The third Amrut Snan is on two consecutive days, 11 and 12 September 2027."),
        ("What is the date of the third Amrut Snan?", "11 September 2027 at Ramtirth in Nashik and 12 September 2027 at Kushavarta Tirth in Trimbakeshwar, per the Authority's FAQ."),
        ("Are Nashik and Trimbakeshwar two separate Kumbh Melas?", "No. They are two centres of one Nashik-Trimbakeshwar Simhastha. The Authority's calendar runs it from 31 October 2026 to 24 July 2028, with the bathing at Ramtirth in Nashik and Kushavarta Tirth in Trimbakeshwar."),
        ("Which location is better for Jyotirlinga darshan?", "Trimbakeshwar, which has the Jyotirlinga temple. Temple darshan and festival bathing can have different queues and arrangements, so confirm current darshan arrangements with the temple and the Authority."),
        ("Which location has fewer crowds?", "No source we found says one centre is reliably quieter. The Authority's advice is to avoid the Amrut Snan days if you are elderly, specially abled, unwell, pregnant or with small children, and to use the other auspicious days. Date, weather and access arrangements matter more than the town."),
    ],
    "sources": [
        ("Two bathing sites about 28 km apart; which akhadas bathe where; Amrut Snan dates; stay-in-one-place advice; journey time", [kit.NTKMA_FAQ]),
        ("13 akhadas, ten Shaiva and three Vaishnava; the order of bathing is decided jointly", [kit.NTKMA_AKHADA]),
        ("Amrut Snan dates; the third snan on two days; planetary basis", [kit.NTKMA_SNAN]),
        ("15 June 2027 as the start of the major Mela period (read 11 December 2026)", [("NTKMA: Snan Calendar", kit.PORTAL + "snan-calendar")]),
        ("Avoid the Amrut Snan days if elderly, specially abled, unwell, pregnant or with small children", [kit.NTKMA_TRANSPORT]),
        ("Ramtirth description and its Ramayana link; Kushavarta tank", [kit.NTKMA_TEMPLES, kit.NTKMA_PARIKRAMA]),
        ("Ghat register; park-and-ride by approach road; no ghat yet named for Trimbakeshwar", [kit.NTKMA_GHATS, kit.NTKMA_PARKING]),
        ("28 to 30 km between the two places", [kit.NTKMA_TRANSPORT]),
        ("Ramkund to Trimbakeshwar temple, 30–31 km (our measurement, 22 November 2026)", [("Google Maps: Ramkund, Panchavati to Trimbakeshwar Jyotirling Mandir", "https://www.google.com/maps/dir/?api=1&origin=Ramkund+Panchavati+Nashik&destination=Trimbakeshwar+Jyotirling+Mandir&travelmode=driving")]),
    ],
    "related": [("/discover-nashik/kushavarta-kund/", "Kushavarta Kund guide"), ("/blog/ramkund-ghat-nashik-guide/", "Ramkund ghat guide"), ("/blog/kumbh-mela-2027-all-snan-dates/", "All Amrut Snan dates"),
                ("/transport/trimbakeshwar-to-panchavati-ramkund/", "Trimbakeshwar to Ramkund"), ("/blog/hotels-near-trimbakeshwar/", "Hotels near Trimbakeshwar")],
    "dates_card": True,
}

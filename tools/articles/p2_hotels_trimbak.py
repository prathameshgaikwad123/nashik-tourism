"""Page 2: /blog/hotels-near-trimbakeshwar/ — town versus city, snan-day access from the Authority's parking pages, what to check before paying."""
from html import escape
from urllib.parse import urlencode
from nt import aeo
from . import kit
from .kit import chip, table, dist_cell

PATH = "/blog/hotels-near-trimbakeshwar/"

ROUTES = [  # from the Authority's 'Directions to Ghats and Parking' page, Trimbakeshwar section
    ("Mumbai route (via Ghoti)", "Bhilmal, Pahine, Samundi", "Mumbai Route Inner Parking"),
    ("Gujarat route (Jawhar, Mokhada, Dharampur)", "Amboli", "Sapgaon"),
    ("Saputara route (Vani, Dindori)", "Rohile", "Talwade"),
    ("Chh. Sambhajinagar and Pune route", "Khambale and one more", "Anjaneri"),
]


# Provider pages checked 21 December 2026. Reported distances are not measured
# routes; an empty value means that no figure was confirmed from that page.
HOTEL_ROUTES = [
    ("Hotel Shiva's Inn", "Trimbakeshwar", "walking", "500 m", "https://www.hotelshivasinn.com/about-us.html"),
    ("Hotel Dhruv Palace", "Trimbakeshwar", "walking", "200 m and 500 m (provider page differs)", "https://hoteldhruvpalace.com/about-us/"),
    ("Express Inn Nashik", "Nashik", "driving", "29.4 km", "https://www.expressinnhotels.com/express-inn-nashik/things-to-do.htm"),
    ("Courtyard by Marriott Nashik", "Nashik", "driving", "", "https://www.marriott.com/en-us/hotels/iskcn-courtyard-nashik/experiences/"),
    ("Radisson Blu Hotel & Spa Nashik", "Nashik", "driving", "", "https://www.radissonhotels.com/en-us/hotels/radisson-blu-spa-nashik"),
    ("Gateway Nashik", "Nashik", "driving", "", "https://www.gateway-hotels.com/en-in/hotels/gateway-nashik"),
    ("Palm Springs Resort Nashik", "Nashik", "driving", "", "https://www.palmspringsindia.com/contact"),
    ("Ginger Nashik", "Nashik", "driving", "", "https://www.gingerhotels.com/destinations/hotels-in-nashik"),
    ("7 Apple Hotel Nashik", "Nashik", "driving", "", "https://www.7applehotels.com/hotels/nashik/contact"),
    ("Four Points by Sheraton Nashik", "Nashik", "driving", "", "https://www.marriott.com/en-gb/hotels/iskfp-four-points-nashik/experiences/"),
    ("ibis Nashik", "Nashik", "driving", "", "https://all.accor.com/hotel/7347/index.in.shtml"),
]


def hotel_route_table():
    rows = []
    for name, locality, mode, distance, source in HOTEL_ROUTES:
        route = "https://www.google.com/maps/dir/?" + urlencode({
            "api": "1", "origin": f"{name}, {locality}, Maharashtra, India",
            "destination": "Trimbakeshwar Jyotirling Mandir, Trimbak, Maharashtra, India",
            "travelmode": mode,
        })
        source_link = f'<a href="{escape(source)}" target="_blank" rel="noopener" data-editorial-source>Hotel website</a>'
        route_label = "Walking directions" if mode == "walking" else "Driving directions"
        route_link = f'<a href="{escape(route)}" target="_blank" rel="noopener">{route_label}</a>'
        rows.append([f"{escape(name)}<br><small>{escape(locality)}</small>",
                     escape(distance or "Not confirmed"), source_link + "<br>" + route_link])
    return table("Hotels in Nashik and Trimbakeshwar: provider-reported distances to the temple",
                 ["Hotel", "Reported distance", "Source and route"], rows)


def body(fig):
    trade = table("Staying in Trimbakeshwar town or in Nashik city on a snan day", ["", "Trimbakeshwar town", "Nashik city"], [
        ["Distance to Kushavarta Tirth", "Close to the temple and Kushavarta, which the Authority describes as a short distance apart %s" % chip("kumbh.kushavarta.description"),
         "About 29–30 km from the Nashik CBS to the temple by road %s" % chip("dest.trimbakeshwar.distance")],
        ["Road on the day", "Vehicles are kept away from the ghats; you walk from the inner parking %s" % chip("kumbh.parking.official"),
         "Several hours between the two towns during the Mela, with roads closed and diversions %s" % chip("kumbh.transport.nashik-trimbak")],
        ["Choice of rooms", "A smaller town; we have no sourced count of rooms.", "A wider range of hotels; we have not verified availability."],
        ["Best if", "You plan to bathe at Kushavarta on 12 September 2027 or visit the temple.", "You plan to bathe at Ramtirth, or want to see both towns on quieter days."],
    ])
    routes = table("Trimbakeshwar park-and-ride by approach road (from the Authority's parking page)", ["Approach road", "Outer parking", "Inner parking"],
                   [[a, b, c] for a, b, c in ROUTES])
    slot = kit.affiliate_slot("Search Trimbakeshwar stays on Booking.com", "https://www.booking.com/searchresults.html?ss=Trimbakeshwar",
                              "Compare room types and cancellation terms. Prices and availability are the site's, not ours.")
    return """
    %(booking)s
    %(fig)s
    <h2 id="town-or-city">Should you stay in Trimbakeshwar or in Nashik for the Kumbh?</h2>
    <p>The Nashik Simhastha has two bathing sites, Ramtirth in Nashik and Kushavarta Tirth in Trimbakeshwar, about 28 km apart by the Authority's reckoning %(c_two)s. The Authority advises pilgrims to stay in one place and bathe there, and to choose a quieter day for darshan at the Trimbakeshwar Jyotirlinga rather than an Amrut Snan day. The trade-offs on a bathing day are in the table.</p>
    %(trade)s
    <p>Our own Google Maps measurement from the Nashik CBS to the temple is 29&ndash;30 km and 55&ndash;60 minutes in late-morning traffic on an ordinary day, which does not apply to a snan day. See <a href="/transport/trimbakeshwar-to-panchavati-ramkund/">Trimbakeshwar to Ramkund</a> for the Ramkund measurement.</p>

    <h2 id="hotel-to-temple-distances">Hotel to Trimbakeshwar temple distances</h2>
    <p>Comparing a hotel in Nashik with a stay near the temple? Use this table to check the route to Trimbakeshwar Jyotirling Mandir from the individual property, rather than assuming every hotel is the same distance from the temple.</p>
    <p>Hotel websites checked 21 December 2026. Figures are reported by the properties, not independently measured; where we could not confirm a figure, use the directions link instead. Confirm the starting pin before travelling.</p>
    %(hotel_routes)s
    <p>The map links are route planners, not measured distances or guarantees of access. Check live traffic and official snan-day diversions. This is an independent comparison, not a sponsored ranking or confirmation of room availability. <a href="#find-a-stay">Compare accommodation for your dates</a> or read our <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar transport guide</a>.</p>

    <h2 id="snan-days">How do snan days affect a hotel in Trimbakeshwar?</h2>
    <p>The third Amrut Snan is on %(d4)s at Kushavarta Tirth, the day after the Vaishnava akhadas bathe at Ramtirth on %(d3)s %(c_d)s. On bathing days and other busy days, as announced, the Authority says private vehicles are kept away from the ghats: you park at the outer parking on your approach road, take the official shuttle to the inner parking, and walk to the ghat %(c_park)s. The Authority's page lists the Trimbakeshwar approach roads below. No ghat is named yet for these roads, and shuttle timings and the final traffic plan are to be published closer to the Mela.</p>
    %(routes)s
    <p>Press reports say about 4,500 MSRTC shuttle buses are planned across the Mela %(c_plan)s, but those are planning figures. Ask your hotel whether its own road will be open to vehicles on the day, and which inner parking guests are expected to use. Do not rely on a maps app alone: the Authority warns that map apps may not show Mela closures and diversions.</p>

    <h2 id="prices">What do hotels near Trimbakeshwar cost?</h2>
    <p>We have no sourced room prices for Trimbakeshwar and have not invented any. Prices in any hill-town vary by season and rise around festival dates, so a rate you see today may not be the rate for 31 August or 12 September 2027. Compare the all-in price with taxes, and ask whether the rate is for the whole room or per person.</p>

    <h2 id="when-to-book">When should you book?</h2>
    <p>The Authority says rooms near Ramtirth and transport for the Mela season go early, and advises booking months ahead and arriving the day before an Amrut Snan %(c_adv)s. It gives no figure for how far ahead rooms will fill in Trimbakeshwar, and neither can we. Book as early as you can, ideally with free cancellation, and keep the confirmation in writing.</p>

    <p><a href="#find-a-stay">Find rooms and check availability</a>.</p>

    <h2 id="check">What should you check before you pay?</h2>
    <ul>
      <li><strong>Where it really is.</strong> Enter the hotel name and &ldquo;Trimbakeshwar Jyotirling Mandir&rdquo; in your own maps app and read the walking route.</li>
      <li><strong>Cancellation.</strong> Ask for the refund rule in writing, including what happens if a snan day is disrupted by weather. The Mela falls in the monsoon, and ghats can close at short notice.</li>
      <li><strong>The whole price.</strong> Ask for the all-in rate, any extra-person charge, and whether a deposit is returned.</li>
      <li><strong>Access.</strong> For elderly or disabled guests, ask about ground-floor rooms and lifts. See our <a href="/kumbh-mela-2027/elderly-children-wheelchair-guide/">guide for elderly pilgrims, children and wheelchair users</a>.</li>
      <li><strong>Who you are paying.</strong> Pay the business or its listed booking platform, not a personal account. The Authority warns of fake booking websites and agents.</li>
    </ul>
    <h2 id="temple-trust-lodging">Does the temple Trust run its own rooms?</h2>
    <p>Yes. The Shri Trimbakeshwar Devasthan Trust lists AC and non-AC rooms at Shivprasad Bhaktaniwas, near the Trimbakeshwar bus stand on Mahadevi Road. Its <a href="https://trimbakeshwartrust.com/bhaktniwas">booking page</a>, read on 29 December 2026, says online bookings are for families and not for single guests, check-in is after 1:00 pm and check-out is by 12 noon, and that a booking cannot be cancelled, refunded, transferred or moved to other dates %(rep)s. Rooms are also given on the spot, first come, first served, if any are free. We have not stayed there, and we have not found its arrangements for the Kumbh.</p>

    <p>If you would rather stay in a trust-run place, read our guide to <a href="/blog/dharamshalas-ashrams-nashik-kumbh-2027/">dharamshalas and ashrams</a>. For help comparing options for your dates, use our <a href="/kumbh-mela-2027/plan-my-trip/">trip enquiry form</a>; it is an enquiry, not a booking.</p>
    %(slot)s
    """ % {"booking": aeo.booking_stay_card("Find a stay near Trimbakeshwar", "Compare rooms, prices and availability on Booking.com before your visit.", [("Trimbakeshwar", "trimbak-stay", "Search Trimbakeshwar hotels")], anchor="find-a-stay"), "fig": fig, "trade": trade, "routes": routes, "hotel_routes": hotel_route_table(), "slot": slot, "rep": aeo.claim("reported", short=True), "c_two": chip("kumbh.sites.two"), "c_d": chip("kumbh.snan.3.trimbak"),
           "c_park": chip("kumbh.parking.official"), "c_plan": chip("kumbh.parking.plan"), "c_adv": chip("kumbh.stay.official-advice"),
           "d3": kit.snan_date("kumbh.snan.3.nashik"), "d4": kit.snan_date("kumbh.snan.3.trimbak")}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Stay near Trimbakeshwar",
    "title": "Hotels Near Trimbakeshwar for Kumbh 2027: Where to Stay",
    "h1": "Hotels Near Trimbakeshwar: Where to Stay for Kumbh Mela 2027",
    "lede": "Trimbakeshwar town or Nashik city? What changes on snan days, how the Authority's park-and-ride works, and what to check before you pay.",
    "desc": "Hotels near Trimbakeshwar for Kumbh 2027: town or Nashik city, snan-day park-and-ride, when to book and what to check before paying.",
    "quick": "Staying in Trimbakeshwar town puts you close to Kushavarta Tirth, where the third Amrut Snan is on 12 September 2027. Nashik city is about 29–30 km away and the Authority says the road can take hours during the Mela. We have no sourced room prices, so none are shown.",
    "hero": ("/img/blog/hotels-near-trimbakeshwar-hero.webp", "Illustration of a small hill-town street below green hills in monsoon mist, with guesthouses and pilgrims carrying umbrellas", "Illustration: a generic hill-town street, not a specific hotel or street."),
    "body": body,
    "faq": [
        ("Is it better to stay in Trimbakeshwar or Nashik for Kumbh Mela?", "It depends on where you will bathe. Kushavarta Tirth is in Trimbakeshwar and Ramtirth is in Nashik, about 28 km apart by the Authority's reckoning, and the Authority advises staying in one place and bathing there."),
        ("How far is Trimbakeshwar from Nashik?", "Our Google Maps measurement from the Nashik CBS to the Trimbakeshwar temple is 29–30 km and 55–60 minutes in late-morning traffic on 22 November 2026. During the Mela the Authority says the journey can take several hours."),
        ("Can I drive to a hotel in Trimbakeshwar on a snan day?", "Not announced for individual roads. The Authority says vehicles are kept away from the ghats on snan days and other busy days under park-and-ride. Ask your hotel which parking guests use and check the live updates the day before."),
        ("How much do Trimbakeshwar hotels cost during Kumbh?", "We have no sourced prices and show none. Rates vary by season and rise around festival dates. Ask for the all-in price with taxes and the cancellation rule in writing."),
        ("When should I book a hotel near Trimbakeshwar?", "As early as you can. The Authority advises booking months ahead and arriving the day before an Amrut Snan. It gives no figure for how early rooms fill."),
        ("Are there dharamshalas in Trimbakeshwar?", "The temple Trust runs Shivprasad Bhaktaniwas near the bus stand (Reported, from its website). We have found no official list of others. Read our guide to dharamshalas and ashrams for what to ask before paying."),
    ],
    "sources": [
        ("Two bathing sites about 28 km apart; stay-in-one-place advice; arrive the day before; rooms near Ramtirth fill early", [kit.NTKMA_FAQ]),
        ("Trimbakeshwar park-and-ride by approach road; map apps may not show closures", [kit.NTKMA_PARKING]),
        ("Kushavarta Tirth near the temple; Nashik and Trimbakeshwar journey time in the Mela", [kit.NTKMA_PARIKRAMA, kit.NTKMA_TRANSPORT]),
        ("Third Amrut Snan: 11 September at Ramtirth, 12 September at Kushavarta", [kit.NTKMA_SNAN]),
        ("Nashik CBS to Trimbakeshwar temple, 29–30 km (our measurement, 22 November 2026)", [("Google Maps: Nashik CBS to Trimbakeshwar Jyotirling Mandir", "https://www.google.com/maps/dir/?api=1&origin=Nashik+Central+Bus+Stand&destination=Trimbakeshwar+Jyotirling+Mandir&travelmode=driving")]),
        ("Shivprasad Bhaktaniwas: location, who can book, check-in and check-out times, no cancellation", [("Shri Trimbakeshwar Devasthan Trust: Bhaktniwas booking", "https://trimbakeshwartrust.com/bhaktniwas")]),
        ("About 4,500 MSRTC shuttle buses (press planning figure)", [("Free Press Journal: 4,500 buses planned for Simhastha 2027", "https://www.freepressjournal.in/pune/nashik-4500-buses-planned-for-simhastha-kumbh-mela-2027-over-33-lakh-devotees-to-get-daily-transport")]),
    ],
    "related": [("/blog/where-to-stay-nashik-kumbh-mela/", "Where to stay in Nashik for Kumbh 2027"), ("/blog/dharamshalas-ashrams-nashik-kumbh-2027/", "Dharamshalas and ashrams"),
                ("/discover-nashik/kushavarta-kund/", "Kushavarta Kund guide"), ("/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/", "Parking and shuttle buses"), ("/transport/trimbakeshwar-to-panchavati-ramkund/", "Trimbakeshwar to Ramkund")],
    "dates_card": True,
}

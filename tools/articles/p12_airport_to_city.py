"""/blog/nashik-airport-to-city-transport/: Ozar (Ojhar) airport to the city. The airport-to-Trimbakeshwar leg is /transport/nashik-airport-to-trimbakeshwar/.

The distance comes from data/facts.json (transport.ozar.distance, Sources differ). Taxi operators at the airport are NOT claimed: the municipal tourism page that was said to
mention them could not be opened on 11 December 2026.
"""
from . import kit
from .b01 import CHECKED, REP, NV, DIS, DIST_REACH

PATH = "/blog/nashik-airport-to-city-transport/"
WIKI = ("Wikipedia: Ozar Airport", "https://en.wikipedia.org/wiki/Ozar_Airport")
LOCAL_TRANSPORT = ("NTKMA: Local Transport Guide", kit.PORTAL + "local-transport-guide")


def body(fig):
    from dest_extra import common
    t = kit.F("airport.ozar.terminal")
    glance = common.facts_table([
        ("Distance from the city centre", "About 24 km (district administration) or about 20 km (Wikipedia)", kit.F("transport.ozar.distance")["status"], ("Nashik District: How to reach", DIST_REACH[1]), CHECKED),
        ("Airport name", "Ozar, also written Ojhar; the district calls it Ojhar Nashik International airport", "reported", ("Nashik District: How to reach", DIST_REACH[1]), CHECKED),
        ("ICAO code", "VAOZ", kit.F("airport.ozar.icao")["status"], (kit.F("airport.ozar.icao")["source"]["name"], kit.F("airport.ozar.icao")["source"]["url"]), kit.F("airport.ozar.icao").get("lastCheckedAt")),
        ("New terminal", t["display"], t["status"], (t["source"]["name"], t["source"]["url"]), t.get("lastCheckedAt")),
        ("Flights currently operating", "Not verified; we publish no schedule", "not_verified", ("No source found", None), None),
        ("Direct airport bus or fixed taxi fare", "Not verified", "not_verified", ("No source found", None), None),
    ], "Nashik (Ozar) Airport at a glance")
    options = kit.table("Ways to get from Ozar Airport into Nashik, and what to check", ["Option", "Useful for", "Check before you book"], [
        ["Hotel-arranged pickup", "Late arrivals and first-time visitors", "Driver contact, vehicle details and the full price"],
        ["Pre-booked taxi", "Travellers who want a fixed arrangement", "Total one-way fare in writing, waiting charges and payment terms"],
        ["App-based taxi", "Travellers who already use ride-hailing apps", "Whether a driver is actually available at the airport pickup point"],
        ["Public transport", "Travellers with flexible schedules", "Whether any service exists: we have not verified one, so confirm the route, stop and hours"],
    ])
    return """
    %(fig)s
    <h2 id="how-far-is-nashik-airport">How far is Nashik Airport from the city?</h2>
    <p>Nashik&rsquo;s airport is at Ozar, outside the urban area, so the transfer is part of planning your arrival. The district administration says it is about 24 km from the city centre %(rep)s, while Wikipedia says about 20 km from the city centre, northeast of it. The two figures differ and we have not reconciled them %(dis)s. Your own distance depends on your hotel and route, so allow a flexible transfer window and check the live route on a maps app instead of trusting a fixed journey time.</p>
    %(glance)s
    <p>The Ozar terminal is expected to change: an approval for a new integrated terminal is on record, but it is only an approval. We do not know which airlines fly from Ozar today, so confirm your flight and arrival details with the airline and the airport operator.</p>

    <h2 id="airport-transfer-options">What are your options for the transfer?</h2>
    %(options)s
    <p>We have not verified which taxi operators serve the airport, whether a direct airport bus runs, or any fare %(nv)s. Ask your airline, the airport or your hotel for the current position, and do not assume a public service exists. Whatever you choose, share the vehicle and driver details with someone you trust, especially if you travel alone, and avoid paying an unknown person in advance through an unverified booking link.</p>

    <h2 id="where-to-go-after-landing">Where should you go after landing?</h2>
    <h3>Panchavati and Ramkund</h3>
    <p>Choose this area if you plan to spend your time in the old-city temples and on the Godavari ghats. Ask your hotel about road access and luggage drop-off, because the last stretch through historic streets may be slower than a highway transfer. See our <a href="/discover-nashik/panchavati/">Panchavati and Ramkund guide</a>.</p>
    <h3>Central Nashik</h3>
    <p>A central base suits a trip that includes several different parts of the city. Look at your actual itinerary instead of choosing a hotel because its listing says &ldquo;city centre&rdquo;.</p>
    <h3>Gangapur Road and the western side</h3>
    <p>This can suit a trip built around the western side of Nashik. Confirm the property&rsquo;s exact location before you give directions to a driver.</p>
    <h3>Nashik Road railway station</h3>
    <p>If you are continuing by train, give the driver the full station name, not just &ldquo;Nashik Road&rdquo;. The railway station and the airport are different arrival points, so allow extra time between separate bookings. See <a href="/transport/nashik-road-station-to-trimbakeshwar/">Nashik Road station to Trimbakeshwar</a>.</p>

    <h2 id="airport-to-trimbakeshwar">What if you are going straight to Trimbakeshwar?</h2>
    <p>A city stop is not automatically needed. Ask an operator for a direct quotation and compare it with a stop in Nashik. We cover this leg, with the distance sources and why a pre-booked taxi is the usual choice, in <a href="/transport/nashik-airport-to-trimbakeshwar/">Nashik airport to Trimbakeshwar</a>.</p>

    <h2 id="what-to-confirm-with-your-driver">What should you confirm with the driver?</h2>
    <ul>
      <li>The total one-way price, and whether parking or waiting charges apply if your flight is late.</li>
      <li>Luggage capacity and the vehicle details.</li>
      <li>The exact drop-off point, especially in the old city.</li>
    </ul>

    <h2 id="during-kumbh">What changes during Kumbh Mela 2027?</h2>
    <p>The Authority&rsquo;s transport guide says that during the Kumbh, with roads closed and traffic diverted, a journey that takes about an hour on an ordinary day can take several hours %(rep)s. That guide is about travel between Nashik and Trimbakeshwar, but the same point applies to any transfer: do not book a tightly timed onward journey on the strength of normal traffic. See the <a href="/kumbh-mela-2027/">Kumbh Mela 2027 hub</a> and <a href="/blog/how-to-reach-nashik-for-kumbh-mela/">how to reach Nashik for the Kumbh</a>.</p>
    """ % {"fig": fig, "glance": glance, "options": options, "rep": REP, "dis": DIS, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Transport", "published": CHECKED,
    "title": "Nashik Airport to City Centre: Distance & Taxi Guide",
    "h1": "Nashik Airport to City Centre: Distance, Taxi Options and Arrival Guide",
    "lede": "How far Ozar (Ojhar) Airport is from Nashik, how to plan the transfer, and which area to choose for your stay.",
    "desc": "Landing at Ozar Airport? The distance to Nashik city (sources differ), transfer options, what to confirm with a driver and where to stay on arrival.",
    "quick": "Nashik's Ozar (Ojhar) Airport is about 24 km from the city centre per the district administration, but Wikipedia says about 20 km, so sources differ. We have not verified taxi fares, a bus service or which flights operate. Pre-book a hotel pickup or agree a written all-inclusive taxi fare before you set off.",
    "hero": ("/img/blog/nashik-airport-to-city-transport-hero.webp",
             "Illustration of a traveller with a suitcase outside a small regional airport terminal, with a taxi waiting on the curve of the road and green hills behind.",
             "Illustration: AI-generated artwork of an airport arrival, not a photograph of Ozar Airport."),
    "body": body,
    "faq": [
        ("How far is Nashik Airport from the city centre?", "The district administration says about 24 km; Wikipedia says about 20 km. The sources differ, and your distance depends on your destination and route. Allow a flexible window and check a maps app on the day."),
        ("Is Nashik Airport the same as Ozar Airport?", "Yes. The airport serving Nashik is at Ozar, also written Ojhar, and its ICAO code is VAOZ. Use the name on your airline ticket when you plan a transfer."),
        ("Does Nashik Airport have taxis?", "We have not verified which taxi operators serve the airport. Pre-book a hotel pickup or a taxi, and keep a backup for unusual arrival times."),
        ("Is there a direct airport bus to Nashik city?", "We have not verified a direct service or a timetable. Ask the airport, your airline or your hotel before you rely on one."),
        ("How much does a taxi from Nashik Airport cost?", "We have no verified fare. Get a written, all-inclusive quote for your destination, including any waiting or parking charges, before you travel."),
        ("Which flights land at Nashik Airport?", "We publish no schedule and have not verified which services operate. Confirm with your airline and the airport operator before you plan around this airport."),
    ],
    "sources": [
        ("About 24 km from the city centre; the airport name", [DIST_REACH]),
        ("About 20 km northeast of the city centre; IATA and ICAO codes", [WIKI]),
        ("ICAO code VAOZ", [("AAI eAIP: Ozar Airport (VAOZ)", kit.F("airport.ozar.icao")["source"]["url"])]),
        ("Administrative approval for a new integrated terminal", [(kit.F("airport.ozar.terminal")["source"]["name"], kit.F("airport.ozar.terminal")["source"]["url"])]),
        ("Journey times during the Kumbh", [LOCAL_TRANSPORT]),
    ],
    "related": [("/transport/nashik-airport-to-trimbakeshwar/", "Nashik airport to Trimbakeshwar"), ("/transport/", "Transport hub"),
                ("/blog/how-to-reach-nashik-for-kumbh-mela/", "How to reach Nashik for the Kumbh"), ("/blog/where-to-stay-nashik-kumbh-mela/", "Where to stay in Nashik")],
}

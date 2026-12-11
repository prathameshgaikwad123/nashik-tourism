"""/blog/nashik-ram-rath-yatra-2027-guide/: the annual Shri Ram Rath and Garud Rath processions from Kalaram Mandir; no 2027 date, time or route is known."""
from . import kit
from .b02 import CHECKED, REP, NV, TOI_RATH26, TOI_RATH17, DIST_KALARAM

PATH = "/blog/nashik-ram-rath-yatra-2027-guide/"


def body(fig):
    status = kit.table("Ram Rath Yatra: what is and is not known for 2027", ["Item", "Status"], [
        ["Annual processions of the Shri Ram Rath and Garud Rath, held with the Ram Navami celebrations", REP],
        ["Start and end at the east gate of Kalaram Mandir (2026 report)", REP],
        ["2027 date and start time", NV],
        ["2027 route and road closures", NV],
        ["Viewing areas and access", NV],
    ])
    return """
    %(fig)s
    <h2 id="what-is-the-ram-rath-yatra">What is the Ram Rath Yatra?</h2>
    <p>The Times of India reported on 28 March 2026 that the annual processions of the Shri Ram Rath and the Garud Rath are held as part of the Ram Navami celebrations, and that the tradition has continued in the city for centuries, with decorated chariots taken out from Kalaram Temple, dhol troupes leading them, arches along the route, and devotees distributing prasad %(rep)s. The paper says the processions return to their starting point at the East Gate of the Kalaram Temple %(rep)s. The same report calls the tradition &lsquo;Rathotsav&rsquo;. In an earlier report, from 2017, it said that after Ram Navami devotees pull the illuminated chariots of Ram and Garuda across the city %(rep)s. Garuda is revered as the vehicle of Vishnu. Do not confuse this with the Rath Yatra of other cities, or with the Amrut Snan processions of the Kumbh Mela.</p>
    %(status)s

    <h2 id="when-is-it-in-2027">When is it in 2027?</h2>
    <p>We do not know. The processions are tied to the Ram Navami festivities, which the district places in Chaitra (March&ndash;April) %(rep)s, but a general festival calendar does not give the departure time of a particular Nashik procession. As of 11 December 2026 we have found no announcement of the 2027 date, time or route %(nv)s. Look for notices from the temple and the Nashik city police closer to the day, and do not use an earlier year&rsquo;s timetable.</p>

    <h2 id="route">What did the route look like in past years?</h2>
    <p>The 2017 report listed a route that began at the east door of Kalaram Temple and passed places including Charan Paduka Chowk, Laxman Zulla, Saraf Bazaar, Bhandi Bazaar, the stretch from Ramkund to Parshuram road, Shani Chowk and Hanuman Chowk before returning to the east entrance %(rep)s. That tells you the processions go through the old city; it is not the 2027 route, and routes and restrictions can change. In 2026 the report said the entire procession route was closed to vehicles, major entry points were barricaded, and vehicles were barred from the route from 2 pm until the processions returned %(rep)s.</p>

    <h2 id="watching-respectfully">How to watch respectfully and safely</h2>
    <p>Check where visitors may stand, and choose a spot with a safe exit rather than moving through a dense crowd to chase the chariots. Do not stand in front of a moving chariot, interfere with those pulling it or cross a barricade, and follow police and organisers. Do not photograph worshippers up close without asking, and do not climb walls, vehicles or fixtures for a better view. Firecrackers are reported along the route; keep children and anyone sensitive to noise well back.</p>

    <h2 id="getting-to-panchavati">Getting to Panchavati on the day</h2>
    <p>Because vehicles have been kept off the route in past years, do not assume a taxi can reach the temple or that a city bus will stop in its usual place; see our <a href="/blog/nashik-citilinc-city-bus-guide/">city bus guide</a>. Allow time to walk, and if you travel with young children, older people or anyone who cannot stand for long, consider visiting the temple on a quieter day. For the temple&rsquo;s place in history, see the <a href="/blog/kalaram-temple-satyagraha-nashik-1930/">Kalaram Satyagraha guide</a>; for the area, see <a href="/discover-nashik/panchavati/">Panchavati</a>.</p>
    """ % {"fig": fig, "status": status, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Events", "published": CHECKED,
    "title": "Nashik Ram Rath Yatra 2027: Chariots of Panchavati",
    "h1": "Nashik Ram Rath Yatra 2027: The Two Chariots of Panchavati",
    "lede": "The annual Shri Ram Rath and Garud Rath processions from Kalaram Mandir: what the press reports say, and why the 2027 date, time and route are not yet known.",
    "desc": "Nashik Ram Rath Yatra 2027: the Shri Ram Rath and Garud Rath processions from Kalaram Mandir, past-year reports and what is not yet announced.",
    "quick": "Nashik's Ram Rath Yatra is the annual procession of the Shri Ram Rath and Garud Rath chariots from Kalaram Temple, held with the Ram Navami celebrations. As of 11 December 2026 no 2027 date, time or route has been announced in sources we found. Check temple and police notices, not an earlier year's plan.",
    "hero": ("/img/blog/nashik-ram-rath-yatra-2027-guide-hero.webp",
             "Illustration of a decorated wooden festival chariot with a pavilion-style roof and a saffron flag, on a street among old buildings, with a crowd of devotees around it.",
             "Illustration: a conceptual drawing, not a photograph of the chariots or of any year's procession."),
    "body": body,
    "faq": [
        ("What is the Nashik Ram Rath Yatra?", "It is the annual procession of the Shri Ram Rath and Garud Rath chariots from Kalaram Temple, held with the Ram Navami celebrations, according to the Times of India."),
        ("When is the Ram Rath Yatra in 2027?", "We have not found an announced date or time. Check the temple's announcements and the Nashik city police's advisories nearer the festival."),
        ("Are there two chariots?", "Yes. The press reports name the Shri Ram Rath and the Garud Rath as the two processions."),
        ("What is the route?", "It starts at Kalaram Temple's east gate and passes through the old city; the 2017 report named many stops. The 2027 route is not confirmed."),
        ("Are roads closed during the procession?", "In 2026 the report said the whole route was closed to vehicles and barricaded. Check the current police advisory rather than assume the same arrangement."),
        ("Is the Ram Rath Yatra the same as Ram Navami?", "No. Ram Navami celebrates Rama's birth; the chariot processions are held with those celebrations and their timing should be checked separately."),
    ],
    "sources": [
        ("The 2026 report: processions as part of Ram Navami, start and end at the East Gate, road closure from 2 pm, dhol troupes and prasad", [TOI_RATH26]),
        ("The 2017 report: the listed route, and chariots pulled after Ram Navami", [TOI_RATH17]),
        ("Kalaram Mandir and the Ram Navami festival in Chaitra", [DIST_KALARAM]),
    ],
    "related": [("/blog/kalaram-temple-satyagraha-nashik-1930/", "Kalaram Temple Satyagraha"), ("/discover-nashik/panchavati/", "Panchavati and Ramkund"),
                ("/events/", "Nashik events calendar"), ("/blog/nashik-citilinc-city-bus-guide/", "Nashik city bus guide")],
}

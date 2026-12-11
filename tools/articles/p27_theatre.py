"""/blog/marathi-theatre-nashik-kalidas-kalamandir/: Marathi theatre in Nashik. A dated news item on auditorium reservations and commercial listings; no ticket prices or show times."""
from . import kit
from .b03 import CHECKED, REP, NV, PUDHARI, MYR_VENUE, MYR_CITY

PATH = "/blog/marathi-theatre-nashik-kalidas-kalamandir/"


def body(fig):
    venues = kit.table("Theatres named on a commercial listing (read 11 December 2026)", ["Venue", "Note"], [
        ["Mahakavi Kalidas Kala Mandir", "Listed in Shalimar, Nashik 422001"],
        ["Parshuram Saikhedkar Natya Mandir", "Named on the same listing"],
        ["Spotlight Theatre at Mico Hall", "Named on the same listing"],
    ])
    return """
    %(fig)s
    <h2 id="where-to-watch">Where can you watch Marathi theatre in Nashik?</h2>
    <p>A commercial ticketing listing for Marathi plays in Nashik, read on 11 December 2026, showed 15 upcoming shows at three theatres %(rep)s. The same site lists the Mahakavi Kalidas Kala Mandir in Shalimar, Nashik 422001 %(rep)s.</p>
    %(venues)s
    <p>These are a seller&rsquo;s listings, so shows change, and we quote no show times, plays or prices %(nv)s. Tickets are sold by the ticketing partner linked from each show page, so buy from that page or from the venue, and keep the booking confirmation.</p>

    <h2 id="booking-news">What changed for the Kalidas Kalamandir in December 2026?</h2>
    <p>Pudhari reported on 5 December 2026 that the Nashik Municipal Corporation had temporarily suspended the online reservation system for the Mahakavi Kalidas Kalamandir auditorium; offline booking continues as before, and a final decision is to be taken at the corporation&rsquo;s general body meeting. The report also records concerns from the Marathi theatre council about deposits: about 50 shows needing Rs 7.5 lakh upfront, with three months&rsquo; deposit stuck %(rep)s. We read the report in Marathi.</p>
    <p>This concerns how producers and organisers <em>reserve the hall</em>, not how audiences buy tickets, so it does not by itself mean your seat is affected. It could affect which shows are scheduled, so check the show page before you travel. We take no side in the dispute and the position may have changed since; follow later reports.</p>

    <h2 id="going">Going to a Marathi play as a visitor</h2>
    <p>You do not need to speak fluent Marathi to enjoy a performance, but plan for it: check the language of the play, the age guidance and the start time, and arrive early. Phones should be silent, and photography and recording are usually not allowed during a performance. We have not verified the rules at each venue %(nv)s. A show can be a good evening after a day of sightseeing, but keep the journey back in mind; see the <a href="/blog/nashik-citilinc-city-bus-guide/">city bus guide</a>. For other events, see <a href="/blog/nashik-ram-rath-yatra-2027-guide/">the Ram Rath Yatra</a> and the <a href="/events/">events calendar</a>.</p>
    """ % {"fig": fig, "venues": venues, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Events", "published": CHECKED,
    "title": "Marathi Theatre in Nashik: Kalidas Kalamandir Guide",
    "h1": "Marathi Theatre in Nashik: Kalidas Kalamandir and Where to Watch a Play",
    "lede": "Which theatres a ticketing listing names, what changed for hall reservations in December 2026, and how to plan an evening as a visitor.",
    "desc": "Marathi theatre in Nashik: the venues on a ticketing listing, the December 2026 Kalidas Kalamandir booking change and tips for visitors.",
    "quick": "A ticketing listing read on 11 December 2026 showed 15 upcoming Marathi shows at three Nashik theatres, including the Mahakavi Kalidas Kala Mandir in Shalimar. Pudhari reported on 5 December that online hall reservation there was temporarily suspended, with offline booking continuing. That affects organisers, not ticket buyers directly.",
    "hero": ("/img/blog/marathi-theatre-nashik-kalidas-kalamandir-hero.webp",
             "Illustration of a stage play in a theatre: actors in traditional Marathi costume under carved arches, with the audience's heads in the foreground.",
             "Illustration: AI-generated artwork, not a photograph of any Nashik venue or performance. It was enlarged from a smaller original."),
    "body": body,
    "faq": [
        ("Where can I watch Marathi plays in Nashik?", "A ticketing listing names the Mahakavi Kalidas Kala Mandir, the Parshuram Saikhedkar Natya Mandir and the Spotlight Theatre at Mico Hall."),
        ("Is online booking at the Kalidas Kalamandir suspended?", "Pudhari reported on 5 December 2026 that online reservation of the auditorium was temporarily suspended and offline booking continues. That concerns hall reservation, not audience tickets."),
        ("How do I buy tickets?", "Use the ticketing partner linked on the show page, or the venue. Keep your confirmation."),
        ("Do I need to understand Marathi?", "Not necessarily, but check the language and the age guidance before you buy."),
        ("What are the ticket prices?", "We quote none. They vary by show and seller."),
        ("Where is the Kalidas Kala Mandir?", "A listing places it in Shalimar, Nashik 422001. Confirm the address and the entrance on the day."),
    ],
    "sources": [
        ("Temporary suspension of online hall reservation; offline booking continuing; the theatre council's deposit concerns (5 December 2026)", [PUDHARI]),
        ("The Kalidas Kala Mandir listing and its location", [MYR_VENUE]),
        ("15 upcoming shows at three theatres and the venues named", [MYR_CITY]),
    ],
    "related": [("/events/", "Events"), ("/blog/nashik-ram-rath-yatra-2027-guide/", "Ram Rath Yatra"),
                ("/blog/nashik-citilinc-city-bus-guide/", "City bus guide"), ("/blog/nashik-2-day-itinerary/", "Nashik in two days")],
}

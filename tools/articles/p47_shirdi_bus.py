"""/blog/nashik-to-shirdi-bus-travel-guide/: Nashik to Shirdi by bus. Distance and duration only from the independent guide; no fare, timetable or frequency quoted."""
from . import kit
from .b06 import CHECKED, REP, NV, SAI_REACH, MSRTC_PORTAL, ROUTE_GUIDE, TOI_EBUS

PATH = "/blog/nashik-to-shirdi-bus-travel-guide/"


def body(fig):
    t = kit.table("Planning checklist (we quote no fares or times)", ["Item", "How to settle it"], [
        ["Bus fare", "Use the official portal quote for your date and service class"],
        ["Boarding point", "Check the exact stop on your ticket or at the depot"],
        ["Return journey", "Confirm it before you join the temple queue"],
        ["Temple visit", "Check the Sansthan's current arrangements"],
    ])
    return """
    %(fig)s
    <h2 id="why">Why go by bus?</h2>
    <p>Shirdi is a separate pilgrimage town, and the Shri Saibaba Sansthan Trust lists Maharashtra State Transport buses from major cities including Nashik, Mumbai, Pune, Aurangabad and Manmad %(rep)s. Travellers staying in Nashik can go without hiring a whole vehicle. This is an outbound trip to Shirdi; it is a different journey from <a href="/transport/shirdi-to-trimbakeshwar/">Shirdi to Trimbakeshwar</a>, and a ticket to Nashik does not carry you onwards to Trimbakeshwar.</p>

    <h2 id="book">How to book</h2>
    <ol>
      <li>Open the official MSRTC reservation portal.</li>
      <li>Enter Nashik as the origin and Shirdi as the destination, and pick your date.</li>
      <li>Check the boarding location, departure time, service category and fare shown for that bus.</li>
      <li>Book when a suitable service is available, or ask the depot about non-reservable services.</li>
      <li>Save the ticket offline and check return travel separately.</li>
    </ol>
    <p>If a search returns nothing, that does not prove no bus runs; some services may not be bookable online, so ask the depot. Avoid unofficial messaging accounts and look-alike websites. We could not verify a current Nashik&ndash;Shirdi timetable or fare %(nv)s.</p>

    <h2 id="time">How much time should you allow?</h2>
    <p>An independent MSRTC route guide (not an MSRTC site; page updated 6 December 2026) gives about 85 km and 2 to 2.5 hours via the Nashik&ndash;Pune/Shirdi state highway through Sinnar %(rep)s. Treat that as a planning estimate, not a live journey time, and add time for stops and congestion. A July 2024 Times of India report said MSRTC started an electric bus from Nashik to Shirdi, leaving Nashik at 7 pm and Shirdi at 10 pm, after officials noted there had been no bus from Shirdi to Nashik between 9 pm and 1 am %(rep)s. That describes one service in 2024, not today&rsquo;s timetable, so do not count on a late return without checking.</p>
    %(t)s

    <h2 id="arrive">Arriving in Shirdi</h2>
    <p>Follow current directions from your arrival stop to the temple area and read the Sansthan&rsquo;s official site for darshan arrangements. Avoid agents selling &ldquo;guaranteed&rdquo; access. With older relatives, allow rest breaks and avoid a tightly timed same-day return, or consider an overnight stay. Compare this route with the <a href="/blog/pune-to-nashik-bus-guide/">Pune to Nashik bus guide</a> and the <a href="/transport/">transport hub</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Transport", "published": CHECKED,
    "title": "Nashik to Shirdi by Bus: MSRTC Booking and Planning",
    "h1": "Nashik to Shirdi by Bus: A Practical Guide for Sai Baba Pilgrims",
    "lede": "What the temple trust and an independent route guide say about the state bus to Shirdi, and what to confirm on the MSRTC portal.",
    "desc": "Nashik to Shirdi by MSRTC bus: the Sansthan lists state buses, an independent guide gives about 85 km and 2-2.5 hours. How to book; no fares quoted.",
    "quick": "The Shri Saibaba Sansthan Trust lists state transport buses from Nashik to Shirdi. An independent route guide gives about 85 km and 2 to 2.5 hours via Sinnar. Search the official MSRTC portal for your date, check the boarding point and confirm the return journey. No fare or timetable is verified here.",
    "hero": ("/img/blog/nashik-to-shirdi-bus-travel-guide-hero.webp",
             "AI-generated image of a red state transport bus on a rural highway with vineyards, hills and a temple spire in the distance.",
             "Illustration: AI-generated image, a representative scene only. Not a photograph and not the actual route, bus or surroundings."),
    "body": body,
    "faq": [
        ("Is there a direct Nashik to Shirdi bus?", "The Sansthan lists state transport buses from Nashik to Shirdi. Confirm a specific departure through MSRTC."),
        ("How far is Shirdi from Nashik by road?", "An independent route guide gives about 85 km and 2 to 2.5 hours. These are planning estimates, not a live route."),
        ("What is the fare?", "We have not verified a current fare. Older or third-party tables, including a figure of 115, may be out of date. Use the portal quote."),
        ("Can I do Nashik to Shirdi and back in one day?", "It may be possible, but timetables and temple queues decide. Allow enough time or consider an overnight stay."),
        ("Is there a late-evening bus back to Nashik?", "A 2024 report described an evening electric service and a gap after 9 pm. Check the current position before relying on one."),
        ("Does this ticket take me on to Trimbakeshwar?", "No. See our Shirdi to Trimbakeshwar page for that separate journey."),
    ],
    "sources": [
        ("State buses from Nashik to Shirdi", [SAI_REACH]),
        ("Where to search and book official services", [MSRTC_PORTAL]),
        ("About 85 km and 2 to 2.5 hours (planning estimate only; fares and timings not used)", [ROUTE_GUIDE]),
        ("The 2024 electric bus service and the late-evening gap (historical)", [TOI_EBUS]),
    ],
    "related": [("/transport/shirdi-to-trimbakeshwar/", "Shirdi to Trimbakeshwar"), ("/blog/pune-to-nashik-bus-guide/", "Pune to Nashik by bus"),
                ("/blog/kasara-to-nashik-bus-shared-taxi-guide/", "Kasara to Nashik"), ("/transport/", "Transport hub")],
}

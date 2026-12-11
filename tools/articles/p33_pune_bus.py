"""/blog/pune-to-nashik-bus-guide/: Pune to Nashik by bus. MSRTC portal and stand directory plus one independent route guide; no fares or timetable are quoted."""
from . import kit
from .b04 import CHECKED, REP, NV, MSRTC_PORTAL, MSRTC_STANDS, ROUTE_GUIDE

PATH = "/blog/pune-to-nashik-bus-guide/"


def body(fig):
    cmp_ = kit.table("What to compare before you buy", ["Consideration", "What to check"], [
        ["Total fare", "The final amount shown at payment, including any booking charge"],
        ["Seat type", "Ordinary, reserved, AC or another class actually offered for your date"],
        ["Boarding", "The full boarding address and reporting instructions on the ticket"],
        ["Arrival", "The Nashik stop named on the ticket, not just the city name"],
        ["Luggage", "The operator's baggage terms"],
        ["Change or cancellation", "The conditions for your specific ticket"],
    ])
    return """
    %(fig)s
    <h2 id="boarding">Where do Nashik buses leave from in Pune?</h2>
    <p>The MSRTC bus stand and depot directory lists a &ldquo;Shivajinagar &ndash; Nashik Bus Stand&rdquo; under Pune, with the enquiry number 020-25539455 as published, and separate entries for other Pune stands, among them Swargate, Pune Station and Pimpri Chinchwad %(rep)s. The directory gives contact numbers, not departure lists, so it does not tell you where any particular bus leaves from. We have not called the number. Read the full boarding address on your ticket, because a locality name alone may not be enough, and private operators may use roadside pickup points instead of a state terminal %(nv)s.</p>

    <h2 id="booking">How do you book an MSRTC bus?</h2>
    <p>MSRTC&rsquo;s booking portal says tickets can be bought at MSRTC counters, at authorised franchisee counters, or online through the website and mobile app with UPI, debit or credit cards or net banking %(rep)s. On the portal:</p>
    <ol>
      <li>Choose Pune as the origin, Nashik as the destination and your travel date, and look at any terminal variants offered.</li>
      <li>Compare departures, service classes and the actual boarding and drop-off addresses.</li>
      <li>Read the fare, cancellation terms and any concession rules shown for that journey.</li>
      <li>Pay through the official system and keep the confirmation.</li>
    </ol>
    <p>Some ordinary services may not be offered for advance online booking. If no suitable service shows, ask at the counter or on the operator&rsquo;s helpline instead of assuming no bus runs. We did not run a booking, so we quote no fare, frequency or first and last bus %(nv)s.</p>

    <h2 id="duration">How long does the journey take?</h2>
    <p>An independent route guide, which says it is not an MSRTC site and whose page was updated on 6 December 2026, gives the route as about 210 km, taking 4.5 to 5 hours via the Pune&ndash;Nashik highway (NH 60) %(rep)s. That is a planning estimate, not an operator timetable. A particular service can take another road, and traffic, stops, the departure terminal and roadworks all change the time. If you have a fixed temple slot, an exam or an event, do not rely on the shortest advertised time; allow for the transfer to your stay and for delays. During the Kumbh Mela, special arrangements may change arrival points, so see the <a href="/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/">parking and shuttle guide</a> and the Authority&rsquo;s notices.</p>

    <h2 id="compare">MSRTC or a private bus?</h2>
    %(cmp)s
    <p>No class, price or departure is guaranteed here. Choose the service that fits your arrival rather than a schedule copied from an older page.</p>

    <h2 id="after">After you reach Nashik</h2>
    <p>Look up your stay or destination from the exact drop-off point. If you are going on to Trimbakeshwar, confirm whether a separate bus or taxi is needed, since a bus marked Nashik does not necessarily continue to the temple; see our <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar guide</a>. For getting around the city, see the <a href="/blog/nashik-citilinc-city-bus-guide/">city bus guide</a>. For other routes into the city, see <a href="/blog/how-to-reach-nashik-for-kumbh-mela/">how to reach Nashik</a> and the <a href="/blog/mumbai-to-nashik-train-guide/">Mumbai train guide</a>. Regular intercity buses and Kumbh shuttles are separate services.</p>
    """ % {"fig": fig, "cmp": cmp_, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Transport", "published": CHECKED,
    "title": "Pune to Nashik Bus: MSRTC Booking and Boarding",
    "h1": "Pune to Nashik by Bus: Where to Board, How to Book and What to Check",
    "lede": "How MSRTC tickets can be bought, what the stand directory does and does not tell you, and what to confirm before you travel.",
    "desc": "Pune to Nashik by bus: how to book MSRTC tickets, the Shivajinagar stand listing, an independent 4.5 to 5 hour estimate and what to confirm.",
    "quick": "MSRTC runs buses between Pune and Nashik, and its stand directory lists a Shivajinagar to Nashik bus stand in Pune. An independent route guide estimates about 210 km and 4.5 to 5 hours. We quote no fare or timetable, so confirm the boarding address, drop-off stop and price on the MSRTC booking portal.",
    "hero": ("/img/blog/pune-to-nashik-bus-guide-hero.webp",
             "AI-generated image of a white and blue intercity bus on a highway through green hills with low cloud.",
             "Illustration: AI-generated image, not a photograph of any MSRTC bus or route."),
    "body": body,
    "faq": [
        ("Is there a direct Pune to Nashik bus?", "Intercity buses connect the two cities. Confirm a direct journey and its timings for your date before paying."),
        ("How long does the bus take?", "An independent guide estimates 4.5 to 5 hours for about 210 km. It is not an operator timetable."),
        ("Where do I board in Pune?", "The MSRTC directory lists a Shivajinagar to Nashik bus stand. Follow the boarding address printed on your ticket."),
        ("How do I book MSRTC tickets?", "At MSRTC counters or authorised franchisee counters, or online through the MSRTC website and app."),
        ("What is the fare?", "We quote none. It depends on date, class and rules; the portal shows the current figure."),
        ("Is a normal bus the same as a Kumbh shuttle?", "No. Regular intercity services and event shuttles have separate arrangements. Check the Authority's notices."),
    ],
    "sources": [
        ("How tickets can be bought and the online booking route", [MSRTC_PORTAL]),
        ("The Shivajinagar-Nashik bus stand entry, its published enquiry number and the other Pune stand entries", [MSRTC_STANDS]),
        ("An approximate distance, journey time and the NH 60 corridor (independent, not official)", [ROUTE_GUIDE]),
    ],
    "related": [("/blog/how-to-reach-nashik-for-kumbh-mela/", "How to reach Nashik"), ("/blog/mumbai-to-nashik-train-guide/", "Mumbai to Nashik by train"),
                ("/blog/nashik-citilinc-city-bus-guide/", "Nashik city bus guide"), ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar")],
}

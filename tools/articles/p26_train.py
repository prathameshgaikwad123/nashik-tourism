"""/blog/mumbai-to-nashik-train-guide/: Mumbai-Nashik by rail. Third-party listings only; times are examples, not a timetable."""
from . import kit
from .b03 import CHECKED, REP, NV, DIS, NTKMA_FAQ, IXIGO, CONFIRMTKT, DIST_REACH

PATH = "/blog/mumbai-to-nashik-train-guide/"


def body(fig):
    ex = kit.table("Three example trains from a third-party listing (12 December 2026)", ["Train", "Departs Mumbai", "Arrives Nashik Road", "Journey"], [
        ["12109 Panchavati Express", "18:15", "21:32", "3h 17m"],
        ["12105 Vidarbha Express", "19:05", "22:22", "3h 17m"],
        ["12534 Pushpak Express", "08:25", "11:35", "3h 10m"],
    ])
    return """
    %(fig)s
    <h2 id="overview">How long does the train from Mumbai to Nashik take?</h2>
    <p>On the ixigo listing for 12 December 2026, the three trains we read each took between about 3 hours 10 minutes and 3 hours 17 minutes from Mumbai CSMT to Nashik Road (station code NK) %(rep)s. A ConfirmTkt page gives about 179 km and a typical journey of around 3 hours 17 minutes %(rep)s. These are third-party listings, so confirm every time with the railway&rsquo;s own enquiry channels before you rely on one.</p>
    %(ex)s
    <p>The listing showed 38 trains from Mumbai CSMT to Nashik Road on that date; they are not all the same type or speed, and not all will run on your day. We quote no fares: the pages we read are third-party and fares depend on class, quota and date %(nv)s. Our own <a href="/transport/">transport hub</a> currently says &ldquo;about 2.5&ndash;3 hours&rdquo; for the fast train, which is unsourced; the listings above suggest slightly longer, so treat all of these as rough guides %(dis)s.</p>

    <h2 id="stations">Which station do you need?</h2>
    <p>Trains serve Nashik at Nashik Road, code NK. The district administration describes the station as on the Mumbai&ndash;Kalyan, Manmad&ndash;Bhusaval line and about 11 km from the city centre %(rep)s, so budget time and a road transfer after you arrive. The Mumbai end can be CSMT, or LTT for some services; check the station name on your ticket. The Kumbh Mela Authority&rsquo;s FAQ also lists Deolali, Odha, Kherwadi and Kasbe Sukene as stations near Nashik %(rep)s; see <a href="/blog/deolali-doolally-history-nashik/">our Deolali page</a>. A ticket for a different station may not be convenient for Panchavati or Ramkund.</p>

    <h2 id="plan">How to plan the journey</h2>
    <ol>
      <li><strong>Pick the train, then check it.</strong> Use the railway&rsquo;s own enquiry channels for the current schedule, running days and any change.</li>
      <li><strong>Choose the arrival to suit the onward trip.</strong> A late-evening arrival means a road transfer in the dark; plan where you will sleep and how you will leave the station.</li>
      <li><strong>Book early for busy periods.</strong> Demand around festivals can be high, and we have not found any special-train plan for the 2027 Mela announced yet %(nv)s.</li>
      <li><strong>Allow slack.</strong> Delays happen. Do not plan a tight connection with a flight or a ritual slot.</li>
    </ol>
    <p>Heading straight to the Jyotirlinga after arrival? Follow our <a href="/transport/nashik-road-station-to-trimbakeshwar/">Nashik Road railway station to Trimbakeshwar route guide</a>.</p>
    <p>For the road and air options, see <a href="/blog/how-to-reach-nashik-for-kumbh-mela/">how to reach Nashik for the Kumbh Mela</a> and <a href="/blog/nashik-airport-to-city-transport/">the airport guide</a>, and for Trimbakeshwar from the city, <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar</a>.</p>
    """ % {"fig": fig, "ex": ex, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Transport", "published": CHECKED,
    "title": "Mumbai to Nashik by Train: Time, Stations, Tips",
    "h1": "Mumbai to Nashik by Train: Journey Time, Stations and How to Plan",
    "lede": "What third-party listings show for the Mumbai to Nashik Road journey, which station to book, and what to confirm before you travel.",
    "desc": "Mumbai to Nashik by train: example journey times of about 3h10 to 3h17 from a listing, the Nashik Road station, and what to check before booking.",
    "quick": "Trains from Mumbai CSMT reach Nashik Road (code NK) in about 3 hours 10 to 17 minutes on the three examples in a 12 December 2026 third-party listing, which showed 38 trains in all. Nashik Road is about 11 km from the city centre. Check the railway's own enquiry channels for schedules; we quote no fares.",
    "hero": ("/img/blog/mumbai-to-nashik-train-guide-hero.webp",
             "Illustration of a blue passenger train curving along a stone viaduct through green forested hills.",
             "Illustration: AI-generated artwork, not a photograph of any real train or station. It was enlarged from a smaller original."),
    "body": body,
    "faq": [
        ("How long is the train journey from Mumbai to Nashik?", "The three examples we read took about 3 hours 10 to 17 minutes. Durations differ by train, so check your own."),
        ("Which station is the main railway station for Nashik?", "Nashik Road, code NK, about 11 km from the city centre according to the district administration."),
        ("Which Mumbai stations have trains to Nashik?", "The listings show Mumbai CSMT, and LTT for some services. Check the station name on your ticket."),
        ("What does the ticket cost?", "We quote no fares. They depend on train, class and date; check the railway booking channels."),
        ("Are special trains planned for the Kumbh Mela?", "We have not found an announced special-train plan. Watch the Authority and railway notices."),
        ("Are there other stations near Nashik?", "The Authority's FAQ lists Deolali, Odha, Kherwadi and Kasbe Sukene as stations also near Nashik."),
    ],
    "sources": [
        ("Example trains, times, journey durations and the number of trains on 12 December 2026 (third party)", [IXIGO]),
        ("Approximate distance and a typical journey time (third party)", [CONFIRMTKT]),
        ("Nashik Road station on the Mumbai-Kalyan, Manmad-Bhusaval line, about 11 km from the centre", [DIST_REACH]),
        ("Deolali, Odha, Kherwadi and Kasbe Sukene stations near Nashik", [NTKMA_FAQ]),
    ],
    "related": [("/transport/", "Transport hub"), ("/blog/how-to-reach-nashik-for-kumbh-mela/", "How to reach Nashik for Kumbh"),
                ("/blog/nashik-airport-to-city-transport/", "Airport to city"), ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar")],
}

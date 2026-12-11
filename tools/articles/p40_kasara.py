"""/blog/kasara-to-nashik-bus-shared-taxi-guide/: the Kasara road connection. No fare, timing or schedule is stated; none was verified."""
from . import kit
from .b05 import CHECKED, REP, NV, WIKI_KASARA, WIKIVOYAGE, MSRTC_PORTAL

PATH = "/blog/kasara-to-nashik-bus-shared-taxi-guide/"


def body(fig):
    t = kit.table("Ways to continue from Kasara (qualitative; no fares or times verified)", ["Option", "Advantage", "Limitation"], [
        ["Local train, then a state bus", "Can suit budget travellers", "Departure times and boarding point must be confirmed"],
        ["Local train, then a shared taxi", "Flexible, no fixed schedule", "Shared seating, waiting, varying fares; no late-night service"],
        ["Local train, then a prearranged cab", "Easier with luggage or family", "Higher cost; road delays possible"],
        ["Direct train to Nashik Road", "No road transfer at all", "Train availability and stops vary"],
    ])
    return """
    %(fig)s
    <h2 id="why">When does the Kasara route make sense?</h2>
    <p>Kasara (station code KSRA) is the final stop in the north-east sector of the Central Line of the Mumbai Suburban Railway. Wikipedia says slow locals take up to 162 minutes from Chhatrapati Shivaji Terminus and fast locals 136 minutes %(rep)s. The route is worth considering if you live near the suburban line or cannot find a convenient direct train, but it is not automatically cheapest or fastest. Our <a href="/blog/mumbai-to-nashik-train-guide/">Mumbai to Nashik train guide</a> covers the direct options.</p>

    <h2 id="options">Your options after Kasara</h2>
    %(t)s
    <p>Wikivoyage, a secondary travel guide, says Kasara has plenty of connecting buses to Nashik and many shared taxis, that vehicles can be cramped, and that there is no taxi service late at night, so a late arrival can leave you waiting until morning %(rep)s. We have not travelled the route and could not verify a Kasara&ndash;Nashik timetable, a boarding point or any current fare %(nv)s. We therefore quote none.</p>

    <h2 id="plan">Planning the road leg</h2>
    <ol>
      <li><strong>Reach Kasara.</strong> Confirm that your local train actually terminates at Kasara. Allow for weekend engineering blocks, and do not plan the last possible connection of the day without a fallback.</li>
      <li><strong>Arrange the road leg.</strong> Search the MSRTC reservation portal for the route, but do not assume a departure exists if the search returns nothing; ask at the bus station. For shared taxis, use authorised vehicles, ask the price per seat or for the whole vehicle before boarding, and confirm the drop location.</li>
      <li><strong>Choose the right drop.</strong> Nashik city, Nashik Road station and Trimbakeshwar are different places. Ask which stop your vehicle serves and budget for the onward leg to your hotel.</li>
    </ol>
    <p>If you arrive late, a prearranged cab or a confirmed alternative train is more reliable than hoping for a shared ride. During the Kumbh Mela period, road diversions may change normal transfers; check official notices, as this is not a confirmed 2027 transport plan. For the final stretch, see <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Trimbakeshwar to Nashik</a> and the <a href="/transport/">transport hub</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Transport", "published": CHECKED,
    "title": "Kasara to Nashik by Bus or Shared Taxi: Planning Guide",
    "h1": "Kasara to Nashik: How to Continue Your Journey After the Mumbai Local Train",
    "lede": "Kasara is where the suburban line ends. What is known about the road leg to Nashik, and what you must check yourself.",
    "desc": "Kasara to Nashik after the Mumbai local: bus, shared taxi or cab options, what Wikipedia and Wikivoyage report, and what to confirm. No fares quoted.",
    "quick": "Kasara is the last station on Mumbai's Central Line suburban network, and Nashik lies beyond it by road. Wikivoyage reports connecting buses and shared taxis, but there is no verified timetable, boarding point or fare, and no late-night taxi service. A direct train to Nashik Road avoids the transfer.",
    "hero": ("/img/blog/kasara-to-nashik-bus-shared-taxi-guide-hero.webp",
             "AI-generated painting of a red state transport bus at a railway station with a train on the next track.",
             "Illustration: AI-generated image, upscaled and soft. Not a photograph and not a picture of Kasara station."),
    "body": body,
    "faq": [
        ("Can I travel from Mumbai to Nashik entirely by local train?", "No. The suburban line ends at Kasara and you need an onward road connection. Direct intercity trains to Nashik Road are a separate option."),
        ("What is the Kasara to Nashik taxi fare?", "We have no verified fare, so we do not quote one. Ask for a quote per seat or for the whole vehicle before boarding."),
        ("How long does the road leg take?", "We have not verified a duration. It varies with pickup point, traffic and ghat conditions, so allow extra time."),
        ("How long does the local train take to Kasara?", "Wikipedia gives up to 162 minutes for slow locals and 136 for fast locals from CSMT."),
        ("Is there a taxi at night?", "Wikivoyage says there is no taxi service late at night, so you may be stuck until morning. Do not rely on a late connection."),
        ("Is there a direct bus from Kasara to Nashik?", "Wikivoyage reports connecting buses. We could not verify a current MSRTC schedule, so confirm at the bus station."),
    ],
    "sources": [
        ("Station code, terminus status and local train durations from CSMT", [WIKI_KASARA]),
        ("Connecting buses, shared taxis, cramped vehicles and no late-night taxis (secondary; old fares omitted)", [WIKIVOYAGE]),
        ("Where to search for MSRTC services", [MSRTC_PORTAL]),
    ],
    "related": [("/blog/mumbai-to-nashik-train-guide/", "Mumbai to Nashik by train"), ("/blog/trimbakeshwar-to-nashik-distance-route/", "Trimbakeshwar to Nashik"),
                ("/blog/how-to-reach-nashik-for-kumbh-mela/", "How to reach Nashik for Kumbh Mela"), ("/transport/", "Transport hub")],
}

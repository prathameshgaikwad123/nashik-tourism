"""/blog/nashik-citilinc-city-bus-guide/: what is and is not known about Nashik's city bus service.

The Citilinc portal returned only a title page when read, and the NMC pages did not load, so no route, fare or timetable is stated.
"""
from . import kit
from .b02 import CHECKED, REP, NV, PLAY_BUS, FPJ_DIGITAL, DIST_KALARAM

PATH = "/blog/nashik-citilinc-city-bus-guide/"
PORTAL_LINK = ("Citilinc portal (opened on 11 December 2026; it showed only a title page)", "https://citilinc.nmc.gov.in/")


def body(fig):
    res = kit.table("Where to look for city bus information", ["Resource", "What we could confirm"], [
        ["<a href=\"https://play.google.com/store/apps/details?id=com.nmpml\" rel=\"noopener noreferrer\">Nashik City Bus app (Google Play)</a>", "The listing describes bus information and real-time arrival status; published by Nashik Mahanagar Parivahan Mahamandal Ltd"],
        ["<a href=\"https://citilinc.nmc.gov.in/\" rel=\"noopener noreferrer\">Citilinc portal</a>", "When we opened it on 11 December 2026 it showed only a &ldquo;Nashik Web Portal&rdquo; title, so we cannot say what routes or fares it lists"],
        ["Stop signs, conductors and staff", "The only way to confirm direction, current fare and any change on the day"],
    ])
    return """
    %(fig)s
    <h2 id="what-is-citilinc">What is Citilinc?</h2>
    <p>Citilinc is Nashik&rsquo;s city bus service. The Nashik City Bus app on Google Play is published by Nashik Mahanagar Parivahan Mahamandal Ltd, and says it provides bus information and real-time arrival status for people in Nashik %(rep)s. A June 2026 Free Press Journal report names the operator as Nashik Municipal Transport Corporation Ltd (Citilinc) in one sentence and Nashik Mahanagar Parivahan Mahamandal Ltd in another, so we use &ldquo;Citilinc&rdquo; and the app publisher&rsquo;s name as given. The district administration notes that city buses and auto rickshaws run to Kalaram Mandir from various parts of the city %(rep)s.</p>

    <h2 id="where-to-check">Where can you find route and arrival information?</h2>
    %(res)s
    <p>We have not ridden any route, tested the app or checked a timetable, and we state no route number, fare or frequency %(nv)s. The Play listing shows an average of 3.4 stars from about 3,300 ratings when we read it, so check that the app works for you before relying on it, and keep a second plan.</p>

    <h2 id="tickets">How do you pay for a ticket?</h2>
    <p>The Free Press Journal reported on 25 June 2026 that Citilinc launched digital ticketing, so passengers can buy tickets on the bus using UPI, debit cards or credit cards, with the facility inaugurated at the Rajiv Gandhi Bhavan stop %(rep)s. We have not tested which methods work on which buses. Carry cash as well, confirm with the conductor and keep your ticket until the journey ends.</p>

    <h2 id="plan-first-journey">How to plan your first bus journey</h2>
    <ol>
      <li><strong>Name two stops, not two neighbourhoods.</strong> A temple, ghat or station may have several entrances; choose the one you want.</li>
      <li><strong>Check the direction.</strong> Make sure the bus is heading towards your destination, not back to the other end of its route.</li>
      <li><strong>Check the way back before you board.</strong> The return service may not use the same stop or run as late; find the last practical departure, especially after dark or on a holiday.</li>
      <li><strong>Allow slack for changes.</strong> If no direct bus exists, allow extra time to find the second stop, and do not plan a tight connection with a train.</li>
    </ol>

    <h2 id="not-the-same-as">City bus, intercity bus or Kumbh shuttle?</h2>
    <p>These are different services. A city bus serves the local network; regional and intercity buses are run by others such as MSRTC; and festival shuttles follow arrangements announced for the event. Do not assume a normal city route will run unchanged during road closures or a major gathering, and check the Authority&rsquo;s transport notices for the Kumbh. For Trimbakeshwar and the airport see our <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar guide</a> and our <a href="/blog/nashik-airport-to-city-transport/">airport to city guide</a>; the <a href="/transport/">transport hub</a> lists the rest.</p>
    <p>Save a screenshot of route information before you leave Wi-Fi. Ask whether the nearest stop needs a long walk if you have luggage, children or limited mobility, and do not assume every bus has step-free boarding.</p>
    """ % {"fig": fig, "res": res, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Getting around", "published": CHECKED,
    "title": "Nashik City Bus (Citilinc): App, Tickets & Tips",
    "h1": "How to Use Nashik City Buses: Citilinc, the App and Tickets",
    "lede": "What is confirmed about Nashik's Citilinc city buses, where to look for arrival information, how digital tickets were reported, and what we could not verify.",
    "desc": "Nashik Citilinc city bus guide: the Nashik City Bus app, UPI and card tickets reported in June 2026, and what routes and fares we could not verify.",
    "quick": "Citilinc is Nashik's city bus service. The Nashik City Bus app on Google Play lists bus information and real-time arrivals, and the Free Press Journal reported UPI and card ticketing in June 2026. We could not read the Citilinc portal, and state no route, fare or timetable; confirm them with the operator or staff.",
    "hero": ("/img/blog/nashik-citilinc-city-bus-guide-hero.webp",
             "AI-generated image of a green and white city bus at a covered roadside stop with passengers boarding, trees, a small temple and a hill behind.",
             "Illustration: AI-generated image of a city bus, not an exact Citilinc vehicle or a real stop."),
    "body": body,
    "faq": [
        ("What is Citilinc in Nashik?", "Citilinc is Nashik's city bus service. The Nashik City Bus app on Google Play is published by Nashik Mahanagar Parivahan Mahamandal Ltd."),
        ("Can I check bus arrivals on my phone?", "The Nashik City Bus app listing describes real-time arrival status. We have not tested its accuracy, so confirm with the stop or the conductor."),
        ("Can I pay for a Citilinc ticket with UPI?", "The Free Press Journal reported on 25 June 2026 that digital ticketing by UPI, debit and credit card was launched. We have not tested it on each bus, so carry cash as well."),
        ("Where can I find Citilinc routes and fares?", "We could not read the Citilinc portal when we opened it on 11 December 2026, so we state none. Check the app, the operator and the stop signs."),
        ("Is a city bus the same as a Kumbh shuttle?", "No. Festival services follow separate arrangements announced for the event, and normal routes may change during closures. Check the Authority's transport notices."),
        ("Can I take a city bus to the airport or Trimbakeshwar?", "We do not state a city-bus route for either. See our airport and Trimbakeshwar transport guides, and confirm with the operator."),
    ],
    "sources": [
        ("The app's publisher, its description of bus information and real-time arrivals, and its rating", [PLAY_BUS]),
        ("Digital ticketing by UPI, debit or credit card launched in June 2026; the operator's name as written", [FPJ_DIGITAL]),
        ("City buses and autos run to Kalaram Mandir from various parts of the city", [DIST_KALARAM]),
        ("The Citilinc portal, which showed only a title page when read", [PORTAL_LINK]),
    ],
    "related": [("/transport/", "Nashik transport hub"), ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar guide"),
                ("/blog/nashik-airport-to-city-transport/", "Nashik airport to the city"), ("/blog/how-to-reach-nashik-for-kumbh-mela/", "How to reach Nashik for Kumbh")],
}

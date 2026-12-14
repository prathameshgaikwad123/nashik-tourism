"""/blog/surat-to-nashik-bus-train-road-guide/: a transport comparison. Read on 14 Dec 2026: an unofficial GSRTC timetable listing (about 20 services, 5h35m to 7h45m), the etrain.info planner (Surat to Kalyan, Kalyan to Nasik Road), and two DistancesFrom route pages (232 and 263 km via Saputara). AbhiBus refused access, IRCTC, NTES and gsrtc.in were not opened. No fare, departure time or direct train is stated. The fuel cost is arithmetic on stated inputs."""
from . import kit
from .b09 import CHECKED, REP, NV, DIS, GSRTCBUS, ETRAIN, DISTFROM_232, DISTFROM_263

PATH = "/blog/surat-to-nashik-bus-train-road-guide/"


def body(fig):
    t = kit.table("Surat to Nashik: choosing a mode", ["Mode", "Best suited to", "What to check"], [
        ["Direct bus", "Avoiding transfers", "The operator, boarding point, drop-off and date"],
        ["Train with a change", "Travellers who prefer rail", "Both legs, the interchange station and the connection time"],
        ["Self-drive", "Flexible stops and luggage", "Live route, tolls, weather and fuel"],
        ["Private cab", "Door to door", "The all-inclusive price and driver arrangements"],
    ])
    t2 = kit.table("Journey details we found, and what they are not", ["Item", "What the listing says", "What to do"], [
        ["Bus services", "An unofficial listing shows about 20 services with durations from 5h35m to 7h45m, including one from Surat Central Bus Stand to Nasik Mahamarg Bus Stand at 6h50m", "Treat as examples; search GSRTC for your date"],
        ["Direct train", "None established", "Search IRCTC for Surat to Nasik Road"],
        ["Train via Kalyan", "A third-party planner shows trains from Surat to Kalyan Junction, and from Kalyan to Nasik Road", "Check both legs and the transfer time"],
        ["Road distance", "232 km and 263 km for two routes via Saputara", "Run your own navigation from your exact start"],
    ])
    return """
    %(fig)s
    <h2 id="mode">Bus, train or car?</h2>
    <p>A direct bus is usually the simplest thing to look for. Rail means a change, and a car gives the most flexibility but needs the most planning. We quote no live fare, schedule or seat availability, because we could not read any official booking system today.</p>
    %(t)s

    <h2 id="bus">Surat to Nashik by bus</h2>
    <p>Start with the <a href="https://www.gsrtc.in/">official GSRTC site</a>, which we have not opened for this page, and search Surat as the origin with both Nashik and Nasik as destination spellings. Pick your travel date and read the boarding point, arrival stop and bus type. An unofficial timetable site lists about 20 GSRTC services that pass through or start near Surat, with listed durations from 5 hours 35 minutes to 7 hours 45 minutes, and one from Surat Central Bus Stand to Nasik Mahamarg Bus Stand at 6 hours 50 minutes %(rep)s. A listing can be sold out or withdrawn, and an unofficial page is no proof of today&rsquo;s service %(nv)s. Overnight and private buses may use other pick-up points or roadside stops, so check where you will be dropped and how luggage and delays are handled. Our <a href="/blog/nashik-to-saputara-bus-guide/">Nashik to Saputara bus guide</a> shows how GSRTC searches work for a nearby route.</p>

    <h2 id="train">Surat to Nashik by train</h2>
    <p>Search Surat (ST) to Nasik Road (NK) in the official rail reservation system first. We did not establish a direct scheduled service. A third-party planner shows trains from Surat to Kalyan Junction (KYN) and from Kalyan to Nasik Road %(rep)s, so a change at Kalyan is one option. Make sure both trains really use the same interchange station, because Mumbai-area stations are not interchangeable, and reserve both legs where needed with generous transfer time. Separately booked tickets do not protect you if the first train is late. Use <a href="https://www.irctc.co.in/">IRCTC</a> for booking and <a href="https://enquiry.indianrail.gov.in/">NTES</a> for running status, neither of which we opened. Nashik Road station is not the city bus stand or Panchavati; see our <a href="/blog/mumbai-to-nashik-train-guide/">Mumbai to Nashik train guide</a> and <a href="/blog/nashik-citilinc-city-bus-guide/">city bus guide</a> for the last stretch.</p>
    %(t2)s

    <h2 id="road">Driving from Surat to Nashik</h2>
    <p>One route runs through southern Gujarat to the Saputara hills and then to Nashik. Two route calculators show 232 km and 263 km for routes via Saputara %(rep)s, and we do not know why they differ, so treat the distance as unconfirmed %(dis)s. Enter your exact start and end points in a navigation app, and check the ghat section for restrictions. As a worked example only: a 250 km trip at 15 km per litre uses about 16.7 litres. Multiply by the pump price and add tolls, meals and parking. In the monsoon, allow extra time, do not drive through standing water, and stop only in safe, legal places. See also the <a href="/blog/mumbai-to-nashik-by-car-road-trip/">Mumbai to Nashik by car guide</a> for how we handle fuel and tolls.</p>

    <h2 id="arrive">When you arrive</h2>
    <p>Choose a stay close to your first activity and budget for the final bus, auto or taxi leg. For a pilgrimage in the Kumbh period, check current arrangements, not assuming you can reach the ghats directly on crowded days. See the <a href="/blog/how-to-reach-nashik-for-kumbh-mela/">how to reach Nashik for Kumbh</a> guide.</p>
    """ % {"fig": fig, "t": t, "t2": t2, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Surat to Nashik", "published": CHECKED,
    "title": "Surat to Nashik: Bus, Train and Road Guide",
    "h1": "Surat to Nashik: Bus, Train Connections and Road-Trip Planning",
    "lede": "How to look for a bus, why a train needs a change, and why two road distances disagree, with a fuel-cost example you can adapt.",
    "desc": "Surat to Nashik by bus, train or car: how to search GSRTC, a Kalyan rail change, two road distances via Saputara and what to confirm before you book.",
    "quick": "A direct bus is usually the first thing to look for between Surat and Nashik. Rail needs a change, with planners showing Kalyan Junction. Road distance is reported at 232 and 263 km via Saputara. We quote no live fares or schedules, so confirm each leg on the official systems.",
    "hero": ("/img/blog/surat-to-nashik-bus-train-road-guide-hero.webp",
             "AI-generated image of a coach on a hill road beside a train in green Western Ghats scenery.",
             "Illustration: AI-generated image, not a real bus, train or timetable."),
    "body": body,
    "faq": [
        ("Is there a direct bus from Surat to Nashik?", "An unofficial listing shows direct GSRTC services. Verify the actual departure on the operator's booking system."),
        ("Is there a direct train?", "We did not establish one. Check IRCTC, and consider a Kalyan change."),
        ("How far is Nashik from Surat by road?", "Two route calculators show 232 and 263 km via Saputara. Calculate your own route."),
        ("How long does the bus take?", "The unofficial listing shows about 5.5 to 7.75 hours, with one service at 6 hours 50 minutes. Treat that as an example."),
        ("Which is the cheapest option?", "Compare live fares and transfer costs. No universal cheapest option is established."),
        ("Where does the train arrive?", "Nasik Road station, which is not the city bus stand or Panchavati."),
    ],
    "sources": [("Bus services, durations and the Surat Central to Nasik Mahamarg service (unofficial listing)", [GSRTCBUS]),
                ("Trains from Surat to Kalyan and from Kalyan to Nasik Road (third-party planner)", [ETRAIN]),
                ("A 232 km road route via Saputara (third-party)", [DISTFROM_232]),
                ("A 263 km road route via Saputara (third-party)", [DISTFROM_263])],
    "related": [("/blog/nashik-to-saputara-bus-guide/", "Nashik to Saputara by bus"), ("/blog/mumbai-to-nashik-by-car-road-trip/", "Mumbai to Nashik by car"),
                ("/blog/mumbai-to-nashik-train-guide/", "Mumbai to Nashik by train"), ("/blog/nashik-to-shirdi-bus-travel-guide/", "Nashik to Shirdi by bus"),
                ("/blog/how-to-reach-nashik-for-kumbh-mela/", "How to reach Nashik for Kumbh")],
}

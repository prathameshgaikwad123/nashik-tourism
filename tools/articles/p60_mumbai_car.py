"""/blog/mumbai-to-nashik-by-car-road-trip/: a self-drive planning guide. Read on 14 Dec 2026: the Maharashtra Highway Traffic Police list of highways (Mumbai-Thane-Nashik, 190 km), the Nashik district about page (about 190 km north of Mumbai), PIB 14 Feb 2026 (a planning statement expecting Mumbai-side traffic to use the Samruddhi interchange at Igatpuri) and the Times of India of 21 May 2026 (roadworks). The MSRDC and NHAI toll sites could not be opened, so no toll figure is given. No journey time is stated. The fuel example is arithmetic on stated inputs, not a price."""
from . import kit
from .b08 import CHECKED, REP, NV, DIS, HWP_LIST, PIB_ROADS, TOI_ROAD, DIST_ABOUT

PATH = "/blog/mumbai-to-nashik-by-car-road-trip/"


def body(fig):
    t = kit.table("Mumbai to Nashik by car: what the sources say", ["Item", "What we know", "What to do"], [
        ["Road distance", "190 km on the Highway Police list and on the district site. Our Kumbh travel page carries a shorter, unsourced figure of about 167 km", "Use your own start point in a navigation app"],
        ["Journey time", "No sourced figure. A May 2026 report describes traffic crawling at roadworks", "Check live navigation on the day and add a buffer"],
        ["Roadworks", "NHAI six-laning and flyover work between Gonde and Pimpri Phata was reported in May 2026", "Re-check before you leave, as works change"],
        ["Samruddhi Mahamarg", "A February 2026 PIB release expects Mumbai-side traffic to use the interchange at Igatpuri", "Confirm your entry and exit points on current maps"],
        ["Tolls", "No figure checked", "Use the official route-specific toll pages"],
    ])
    return """
    %(fig)s
    <h2 id="route">Which road should you take?</h2>
    <p>The Maharashtra Highway Traffic Police list the Mumbai&ndash;Thane&ndash;Nashik highway at 190 km %(rep)s, and the Nashik district site also says the city lies about 190 km north of Mumbai %(rep)s. That is a corridor length, not your door-to-door distance, which depends on where you start and finish. Our <a href="/blog/how-to-reach-nashik-for-kumbh-mela/">Kumbh travel page</a> carries an older, shorter figure of about 167 km with no source. We mark it check before you go, so use the 190 km listing as the sourced figure until an editor confirms one %(dis)s.</p>
    %(t)s
    <p>The older road is the Mumbai&ndash;Agra highway through Thane, the Kasara ghat and Igatpuri. The Times of India reported on 21 May 2026 that work to widen it to six lanes between Gonde and Pimpri Phata, with flyovers at several junctions, had been going on for more than four months and was slowing traffic to a crawl %(rep)s. The same report says many drivers prefer to join the Samruddhi expressway at Igatpuri, but must first cross the congested Nashik&ndash;Igatpuri stretch %(rep)s. PIB&rsquo;s February 2026 release says traffic from the Mumbai side is expected to use the expressway through the interchange at Igatpuri %(rep)s. That is a planning statement, and the expressway does not take you to every part of Nashik, so choose your exit from current navigation and official signs, and avoid unofficial ramps or shortcuts.</p>

    <h2 id="time">How long does it take?</h2>
    <p>We give no fixed time, because we found no sourced figure. Departure time, traffic around Thane, the works near Igatpuri and your destination in Nashik all change the answer, and an older guide&rsquo;s time may no longer hold. Check live navigation before you leave and again at a safe stop. If you have a darshan slot, a wedding or a train to catch, leave a generous buffer. Kumbh-related traffic arrangements may change routes in 2027, so see our <a href="/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/">parking and shuttle guide</a>.</p>

    <h2 id="cost">Working out the driving cost</h2>
    <p>Use your own car&rsquo;s mileage and the price at the pump. As an example only: 190 km one way in a car that does 15 km per litre uses about 12.7 litres, and at an assumed &#8377;100 a litre that is about &#8377;1,270 one way or &#8377;2,530 for the return. These are example inputs, not a verified fuel price. Add tolls, parking, meals and any night&rsquo;s stay. We could not open the NHAI or MSRDC toll pages today, so we quote no toll. Use the <a href="https://tis.nhai.gov.in/">NHAI toll information site</a> and <a href="https://msrdc.in/Site/Home/Index.aspx">MSRDC</a> for your route and vehicle class, and keep enough FASTag balance.</p>

    <h2 id="prep">Road-trip preparation</h2>
    <p>Check tyres, lights, brakes and wipers, and carry your vehicle documents, drinking water and a charging cable. Plan stops at proper service areas, never on an expressway shoulder, and do not take photos while driving or cross a median. On the ghat sections, slow down in rain and fog and follow posted limits. In Nashik, park close to your actual destination instead of driving through crowded heritage lanes; our <a href="/blog/nashik-airport-to-city-transport/">city transport</a> and <a href="/blog/nashik-citilinc-city-bus-guide/">city bus</a> guides help for the last stretch. If you would rather not drive, see the <a href="/blog/mumbai-to-nashik-train-guide/">train guide</a> and the <a href="/blog/kasara-to-nashik-bus-shared-taxi-guide/">Kasara transfer guide</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Mumbai to Nashik by car", "published": CHECKED,
    "title": "Mumbai to Nashik by Car: Routes, Roadworks, Costs",
    "h1": "Mumbai to Nashik by Car: Highway Routes, Roadworks and Trip Planning",
    "lede": "What the sources say about the highway, the Samruddhi interchange at Igatpuri and 2026 roadworks, plus a fuel-cost example you can adapt.",
    "desc": "Driving from Mumbai to Nashik: the 190 km highway corridor, 2026 roadworks near Igatpuri, the Samruddhi interchange and how to work out fuel and tolls.",
    "quick": "The Highway Traffic Police list Mumbai–Thane–Nashik at 190 km. You can take the Mumbai–Agra highway or join the Samruddhi expressway at Igatpuri. A May 2026 report described slow traffic at widening works. We give no fixed time or toll, so check live navigation and official toll pages.",
    "hero": ("/img/blog/mumbai-to-nashik-by-car-road-trip-hero.webp",
             "AI-generated image of a car on a green Western Ghats highway.",
             "Illustration: AI-generated image, not live road conditions."),
    "body": body,
    "faq": [
        ("How far is Mumbai from Nashik by road?", "The Highway Traffic Police list the corridor at 190 km, and the district site says about 190 km. Your own distance depends on your start and end points."),
        ("How long does the drive take?", "We found no sourced time. A May 2026 report described traffic crawling at roadworks, so check live navigation and allow a buffer."),
        ("Is the Samruddhi route always faster?", "Not necessarily. Drivers must still use connecting roads, and one report says the Nashik–Igatpuri stretch can be congested."),
        ("How much is the toll?", "We have no verified figure. Use the NHAI and MSRDC pages for your route and vehicle class, and keep FASTag balance."),
        ("How do I estimate fuel cost?", "Divide the distance by your car’s km per litre, then multiply by the pump price. Our worked example uses 190 km, 15 km per litre and an assumed ₹100."),
        ("Can I reach Nashik without a car?", "Yes. See our Mumbai to Nashik train guide and the Kasara transfer guide."),
    ],
    "sources": [("The 190 km Mumbai–Thane–Nashik highway listing", [HWP_LIST]),
                ("About 190 km north of Mumbai", [DIST_ABOUT]),
                ("The expected use of the Igatpuri interchange (a planning statement)", [PIB_ROADS]),
                ("The 2026 roadworks, six-laning, flyovers and the Igatpuri joining point", [TOI_ROAD])],
    "related": [("/blog/mumbai-to-nashik-train-guide/", "Mumbai to Nashik by train"), ("/blog/kasara-to-nashik-bus-shared-taxi-guide/", "Kasara to Nashik"),
                ("/blog/pune-to-nashik-bus-guide/", "Pune to Nashik by bus"), ("/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/", "Kumbh parking and shuttles"),
                ("/blog/how-to-reach-nashik-for-kumbh-mela/", "How to reach Nashik for Kumbh")],
}

"""/blog/dugarwadi-waterfall-nashik-access-safety/: a closure and safety guide. Read on 14 Dec 2026: Deshdoot (17 Jul 2026), Hindusthan Samachar (18 Jul 2026), and a Trivio guide used for location only. The two reports give different reasons, shown as a Sources differ table. No reopening order was found. The forest officer and the person who died are not named."""
from . import access, kit
from .b09 import CHECKED, REP, NV, DIS, DESHDOOT_DUG, HS_DUG, TRIVIO_DUG

PATH = "/blog/dugarwadi-waterfall-nashik-access-safety/"


def body(fig):
    t = kit.table("Dugarwadi waterfall: what the reports say", ["Item", "What we know", "What to do"], [
        ["Closure", "An order of 17 July 2026 by the Trimbakeshwar forest range banned tourist entry until further orders (Deshdoot). Hindusthan Samachar, 18 July, calls it an indefinite closure", "Do not go to the waterfall"],
        ["Reopening", "None found: we searched again on 28 December 2026", "Ask the Trimbakeshwar forest range office"],
        ["Penalty", "Both reports say legal action can follow for breaking the order", "Do not look for another way in"],
        ["Hours before the closure", "Entry only from 8 am to 4.30 pm (Free Press Journal, 17 July 2026)", "Do not assume the same hours after reopening"],
        ["Fees and paths", "None confirmed", "Do not rely on an online guide for these"],
    ])
    t2 = kit.table("Why it was closed: where the reports differ", ["Report", "Reason given"], [
        ["Deshdoot, 17 July", "The forest department took note of the attack on tourists at Bhavli Dam near Igatpuri and acted to prevent an unexpected accident"],
        ["Hindusthan Samachar, 18 July", "A fatal accident at the waterfall the previous day, after repeated appeals to visitors to take care; the order was issued on Friday morning"],
    ])
    return """
    %(fig)s
    <h2 id="open">Is Dugarwadi waterfall open now?</h2>
    <p><strong>No, not that we can confirm.</strong> Deshdoot reported on 17 July 2026 that the Trimbakeshwar forest range had banned tourist entry to the Dugarwadi waterfall area until further orders, with the order issued that day %(rep)s. Hindusthan Samachar reported on 18 July that the waterfall was closed indefinitely and that anyone who broke the order faced legal action %(rep)s. When we checked on 28 December 2026 we found no reopening order.</p>
    %(t)s
    <p>The two reports give different reasons, and we do not know whether one, both or something else was the cause %(dis)s. The closure itself is reported by both, and the safer reading is that access depends on the forest range office, not on the season. Our <a href="/blog/anjaneri-hills-trek-guide-nashik/">Anjaneri guide</a> covers the July 2026 forest guidelines that named Dugarwadi among several places.</p>
    %(t2)s

    <h2 id="where">Where is it?</h2>
    <p>A secondary guide places Dugarwadi about 30 km west of Nashik, near Trimbakeshwar %(rep)s, and Hindusthan Samachar puts it on the Nashik&ndash;Trimbak road %(rep)s. We use these for the general area only. We give no route, parking or walking distance, because access is the open question. It is a forest and gorge setting, quite different from the river cascade at <a href="/blog/someshwar-dudhsagar-waterfall-nashik/">Someshwar</a>, and the two should not be confused.</p>

    <h2 id="risk">Why waterfalls like this are risky</h2>
    <p>In the rains, water coming off the hills can rise quickly even when the sky above you looks calm, and wet rock is slippery. After the monsoon the flow drops, but pools and wet rock stay hazardous, and in summer there may be very little water. A good-looking season is no sign that access is allowed or safe. Never go down into a gorge, stand at an edge for a photo, swim in a pool or cross a flowing stream, and turn back at a closed gate instead of looking for another entrance.</p>

    <h2 id="after">If the forest department reopens it</h2>
    <p>Follow the route, hours, group limits and any guide rule in the new order. Stay behind barriers, cancel in heavy rain, thunder or poor visibility, and do not assume there is mobile signal, a toilet, parking or a rescue facility. We have verified none of these.</p>

    <h2 id="instead">What to do instead</h2>
    %(acc)s
    <p>Choose an open indoor or heritage outing: the <a href="/discover-nashik/pandavleni-caves/">Pandavleni Caves</a>, the <a href="/blog/coin-museum-anjaneri-money-history/">Coin Museum</a> or the <a href="/discover-nashik/igatpuri/">Igatpuri</a> area, each subject to its own access rules. Do not swap in another waterfall in severe weather. The <a href="/blog/harihar-fort-nashik-trek-safety/">Harihar Fort page</a> shows how another nearby place was closed in August.</p>
    """ % {"fig": fig, "t": t, "t2": t2, "acc": access.table("dugarwadi"), "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Dugarwadi waterfall", "published": CHECKED,
    "title": "Dugarwadi Waterfall Nashik: Closure and Safety",
    "h1": "Dugarwadi Waterfall Near Nashik: Closure Status and Safety",
    "lede": "What the July 2026 reports say about the forest ban, why the two accounts differ, and how to check before you travel.",
    "desc": "Dugarwadi waterfall near Trimbakeshwar was closed by a forest order in July 2026. What reports say, where they differ and how to confirm access first.",
    "quick": "Dugarwadi is a waterfall near Trimbakeshwar. Reports of 17 and 18 July 2026 say the forest range banned tourist entry until further orders, and we found no reopening order on 28 December 2026. Treat access as closed until the Trimbakeshwar forest range office confirms otherwise.",
    "hero": ("/img/blog/dugarwadi-waterfall-nashik-access-safety-hero.webp",
             "AI-generated image of a monsoon waterfall in green Western Ghats hills.",
             "Illustration: AI-generated image, not a photograph of the waterfall, a route or current access."),
    "body": body,
    "faq": [
        ("Is Dugarwadi waterfall open?", "No, not that we can confirm. Reports of 17 and 18 July 2026 describe an entry ban until further orders, and we found no reopening order on 28 December 2026. Check with the Trimbakeshwar forest range office."),
        ("Why was it closed?", "The two reports differ. One cites the Bhavli Dam attack on tourists, and the other a fatal accident at the waterfall."),
        ("Is the monsoon the best time to go?", "It is the most dramatic season, but flash-flood risk and closures are higher. Access and safety come before scenery."),
        ("Can I swim there?", "No. Pools, currents and sudden changes in water level are dangerous."),
        ("Is it the same as Someshwar?", "No. Someshwar is a river cascade near the city, and Dugarwadi is a forest waterfall near Trimbakeshwar."),
        ("Who should I ask before travelling?", "The Trimbakeshwar forest range office or the district administration."),
    ],
    "sources": [("The 17 July 2026 order, the Bhavli Dam reason and the legal-action warning", [DESHDOOT_DUG]),
                ("The indefinite closure, the fatal accident reason and the Nashik–Trimbak road location", [HS_DUG]),
                ("Entry hours of 8 am to 4.30 pm, reported the day the closure order was issued", [access.FPJ_JULY]),
                ("About 30 km west of Nashik near Trimbakeshwar (secondary, location only)", [TRIVIO_DUG])],
    "related": [("/blog/harihar-fort-nashik-trek-safety/", "Harihar Fort"), ("/blog/someshwar-dudhsagar-waterfall-nashik/", "Someshwar waterfall"),
                ("/blog/anjaneri-hills-trek-guide-nashik/", "Anjaneri Hills guide"), ("/discover-nashik/igatpuri/", "Igatpuri"),
                ("/discover-nashik/things-to-do-in-trimbakeshwar/", "Things to do in Trimbakeshwar")],
}

"""/blog/dhodap-fort-nashik-trek-hatti/: a trek planning guide. The Indiahikes page named in the draft could not be opened (HTTP 403) and is not cited; the guide rests on
Wikipedia (with a citations-needed banner), a 2024 Free Press Journal feature, Maharashtra Planet and Holidify. Their figures disagree and all are shown. No technical climb is recommended."""
from . import kit
from .b07 import CHECKED, REP, NV, DIS, WIKI_DHODAP, FPJ_DHODAP, MP_DHODAP, HOLIDIFY_DHODAP

PATH = "/blog/dhodap-fort-nashik-trek-hatti/"


def body(fig):
    t = kit.table("Dhodap: what the sources say (they differ)", ["Item", "What the sources say"], [
        ["Base village", "Hatti (all four sources); Wikipedia places the fort in Chandwad taluka and also names Dhodambe"],
        ["Road distance from Nashik to Hatti", "About 55 km (Wikipedia), about 62 km (Maharashtra Planet), about 78 km via NH160 (Free Press Journal)"],
        ["Height", "4,829 ft or 1,472 m (Wikipedia); about 4,760 ft (Free Press Journal)"],
        ["Time to the top", "About 2 to 2.5 hours (Free Press Journal), about 3 hours (Holidify), 3 to 4 hours (Maharashtra Planet)"],
        ["Difficulty", "Relatively straightforward (Free Press Journal), medium (Maharashtra Planet), medium to difficult (Holidify)"],
        ["Public transport to Hatti", "Described as challenging (Free Press Journal); state buses exist but run infrequently (Holidify); state bus available (Maharashtra Planet)"],
    ])
    return """
    %(fig)s
    <h2 id="why">Why is Dhodap worth visiting?</h2>
    <p>Dhodap is a hill fort in Chandwad taluka of Nashik district. Wikipedia says it rises to 4,829 feet and calls it the second-highest fort in the Sahyadris after <a href="/blog/salher-fort-unesco-nashik-guide/">Salher</a> %(rep)s,, and a 2024 Free Press Journal feature mentions caves and three temples on the fort %(rep)s. Its surviving features are heritage, not a place to scramble on unstable stone. For other forts, see our <a href="/blog/ramshej-fort-nashik-trek-history/">Ramshej</a> and <a href="/blog/anjaneri-hills-trek-guide-nashik/">Anjaneri</a> guides.</p>

    <h2 id="sources-differ">What the sources say, and where they differ</h2>
    %(t)s
    <p>The figures disagree on distance, height, time and difficulty %(dis)s, so treat every number as an estimate and confirm locally. Wikipedia&rsquo;s article carries a banner saying it needs more citations, and we could not open the trekking organisation page originally planned as a source (it refused access), so none of these is a trek-leader&rsquo;s report on current conditions.</p>

    <h2 id="start">Where should you start?</h2>
    <p>Hatti is the base village in all four sources. Maharashtra Planet describes routes via Ozar and Dindori, and Wikipedia mentions a second route from the Deola side. Plan the road journey separately from the walk. The Free Press Journal says reaching Hatti by public transport can be challenging and suggests a personal vehicle, and Holidify says state buses run to Hatti but infrequently %(rep)s. If you rely on a bus or shared vehicle, confirm the return before you start; do not count on transport appearing once you finish. Wikipedia says accommodation can be arranged through villagers %(rep)s; we have not verified this, and any camping may need permission.</p>

    <h2 id="rock">The rock sections are not a casual walk</h2>
    <p>Holidify describes a steep rock patch above the first plateau where suitable climbing gear may be needed, and Wikipedia describes a cliff on the eastern face as ideal for rock climbers %(rep)s. The Free Press Journal, by contrast, calls the terrain relatively straightforward. These accounts describe different parts and seasons, so the safe reading is: the ordinary trek has exposed and technical-looking sections, and a first-time visitor should stop before any section they cannot manage with their hands free, and turn back if footing or navigation is uncertain. A local guide or an organised group can set suitable limits, but no group should continue in unsafe weather. We do not recommend a technical climb, and we have no live report of current conditions.</p>

    <h2 id="prepare">When to go and what to carry</h2>
    <p>The Free Press Journal says winter is the prime season. Wikipedia says water is available at the summit but advises carrying enough, and we would not drink untreated tank water. Carry sturdy shoes, your own drinking water, food, a charged phone with an offline map and a first-aid kit. Tell someone your return time and leave early enough to descend in daylight. Do not trek during severe-weather warnings; the rains make surfaces slippery and cloud hides the path. If you are choosing between forts for a first trek, see <a href="/blog/best-time-to-visit-nashik/">the best time to visit Nashik</a>. The fort is not far from Chandwad, where our <a href="/blog/chandwad-rang-mahal-ahilyabai-holkar/">Rang Mahal guide</a> covers another heritage stop.</p>

    <h2 id="protect">Protect the fort</h2>
    <p>Avoid loud music, graffiti, removing stones or camping without permission, and leave shrines and water structures as you found them. Local rules may be newer than any article, including ours. We have verified no entry fee or permission policy %(nv)s.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Dhodap Fort", "published": CHECKED,
    "title": "Dhodap Fort Trek: Hatti Route and Safety Guide",
    "h1": "Dhodap Fort Near Nashik: Planning the Hatti Trek and Knowing Your Limits",
    "lede": "Where the Hatti route starts, how published figures differ, and why the rock sections are not a casual walk.",
    "desc": "Plan a Dhodap Fort trek from Hatti near Chandwad: where published distances, times and difficulty differ, what to carry and why to avoid technical rock.",
    "quick": "Dhodap is a hill fort in Chandwad taluka, with Hatti as the base village. Published distances, times and difficulty differ, from about 55 to 78 km from Nashik and from straightforward to medium to difficult. Rock sections may need climbing gear, so stop before anything technical and confirm conditions locally.",
    "hero": ("/img/blog/dhodap-fort-nashik-trek-hatti-hero.webp",
             "AI-generated image of a steep Sahyadri basalt pinnacle with grassy slopes and historic fort remains.",
             "Illustration: AI-generated image, not a photograph of Dhodap or its trail."),
    "body": body,
    "faq": [
        ("Is Dhodap suitable for beginners?", "Sources disagree: one calls the terrain relatively straightforward, another medium, another medium to difficult. A fit beginner should go with a local guide or group in good weather, and avoid technical rock."),
        ("Is there an entry fee for Dhodap?", "We have verified no entry fee or permission policy. Ask locally before you go."),
        ("Can I trek Dhodap alone?", "An unfamiliar, exposed hill route is better done with a competent companion or guide, and with someone told your return time."),
        ("How far is Hatti from Nashik?", "Sources differ: about 55 km, about 62 km and about 78 km. Check a maps app for your own route."),
        ("How long does the Dhodap trek take?", "Published estimates run from about 2 to 2.5 hours to about 3 to 4 hours to the top. Allow more time for the descent and a full day with road travel."),
        ("Do I need climbing gear?", "One source says suitable gear may be needed on a steep rock patch. We do not recommend a technical climb, so stop before any section you cannot manage safely."),
    ],
    "sources": [("Location, height, base village, routes, cliff, water and accommodation (the article carries a citations-needed banner)", [WIKI_DHODAP]),
                ("Hatti distance, trek time, terrain, public transport and winter season (2024 feature)", [FPJ_DHODAP]),
                ("Hatti distance, access routes, trek time and difficulty", [MP_DHODAP]),
                ("Rock patch, climbing gear, trek time, difficulty and state buses", [HOLIDIFY_DHODAP])],
    "related": [("/blog/ramshej-fort-nashik-trek-history/", "Ramshej Fort trek"), ("/blog/anjaneri-hills-trek-guide-nashik/", "Anjaneri Hills trek"),
                ("/blog/salher-fort-unesco-nashik-guide/", "Salher Fort"), ("/blog/chandwad-rang-mahal-ahilyabai-holkar/", "Chandwad Rang Mahal"),
                ("/blog/best-time-to-visit-nashik/", "Best time to visit Nashik")],
}

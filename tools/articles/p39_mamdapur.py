"""/blog/mamdapur-conservation-reserve-blackbuck-nashik/: Mamdapur. Area and notification date from Environment Statistics; access, safari and fees unverified."""
from . import kit
from .b05 import CHECKED, REP, NV, ENVSTAT, SAKAL_MAMDAPUR, MAHAFOREST

PATH = "/blog/mamdapur-conservation-reserve-blackbuck-nashik/"


def body(fig):
    t = kit.table("What is established, and what is not", ["Detail", "Evidence"], [
        ["Protected area name", "Mamdapur Conservation Reserve (Environment Statistics, Statement 1.10)"],
        ["Area", "54.46 sq km"],
        ["Notification date", "24 June 2014"],
        ["Deer and blackbuck near Yeola", "Reported by Sakal in August 2026; not a census"],
        ["Safari, entry points, timings and fees", "Check before you go"],
    ])
    return """
    %(fig)s
    <h2 id="what">What is Mamdapur?</h2>
    <p>Nashik is usually pictured as Western Ghats hills, vineyards and riverside temples. Mamdapur, in the Yeola region on the eastern side of the district, offers a drier landscape. The state&rsquo;s Environment Statistics lists Mamdapur Conservation Reserve at 54.46 sq km, notified on 24 June 2014 %(rep)s. The same table lists Anjaneri Conservation Reserve (5.69 sq km, notified 31 January 2017). A conservation reserve is a protected designation, not a national park, and it does not by itself mean a ticketed visitor facility exists.</p>

    <h2 id="blackbuck">Why blackbuck?</h2>
    <p>A Marathi report in Sakal, updated 22 August 2026, says the Rajapur&ndash;Mamdapur forest area near Yeola turns green after rain, with roughly four to five thousand deer and blackbuck roaming and tourists drawn to it %(rep)s. That figure is the newspaper&rsquo;s own estimate, not an official count, and the report is not an access permit. The blackbuck is an Indian antelope; mature males have spiralling horns and a dark coat with white markings, while females and young animals are lighter.</p>

    <h2 id="evidence">The evidence at a glance</h2>
    %(t)s

    <h2 id="visit">Can visitors go blackbuck watching?</h2>
    <p>We could not verify any safari, entry point, timing or fee %(nv)s. Start with the Maharashtra Forest Department website or the relevant local range office, and ask whether any authorised observation area exists, which approach roads are permitted and whether a guide is required. If no public access is confirmed, do not enter the reserve because a navigation app shows a road. If observation is allowed, keep noise low, stay on authorised routes, never feed or chase an animal, and do not use a drone. Cooler daylight hours are usually more comfortable than midday; bring binoculars and water.</p>

    <h2 id="nandur">How does it differ from Nandur Madhmeshwar?</h2>
    <p>Nandur Madhmeshwar is a wetland known for birds (see our <a href="/blog/nandur-madhmeshwar-bird-sanctuary-guide/">bird sanctuary guide</a>); Mamdapur is about grassland-type wildlife and blackbuck. They suit different interests and seasons, and neither guarantees a sighting. For hill walks instead, see the <a href="/blog/anjaneri-hills-trek-guide-nashik/">Anjaneri guide</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Wildlife", "published": CHECKED,
    "title": "Mamdapur Conservation Reserve Near Yeola: Blackbuck",
    "h1": "Mamdapur Conservation Reserve Near Yeola: Nashik's Blackbuck Landscape",
    "lede": "A 54.46 sq km conservation reserve in Nashik district. What official statistics and a recent report say, and what visitors must confirm first.",
    "desc": "Mamdapur Conservation Reserve near Yeola: 54.46 sq km, notified 24 June 2014, with blackbuck reported nearby. Check access and safari details locally.",
    "quick": "Mamdapur Conservation Reserve lies in the Yeola region of Nashik district. Maharashtra's Environment Statistics lists it at 54.46 sq km, notified on 24 June 2014. Sakal reports deer and blackbuck in the nearby Rajapur-Mamdapur forest. Safari, entry points, timings and fees are not verified, so confirm with forest officials.",
    "hero": ("/img/blog/mamdapur-conservation-reserve-blackbuck-nashik-hero.webp",
             "AI-generated painting of a male blackbuck with spiral horns and grazing deer in dry golden grassland.",
             "Illustration: AI-generated image, upscaled and soft. Not a photograph and not a picture of Mamdapur or its animals."),
    "body": body,
    "faq": [
        ("Is Mamdapur a national park?", "No. Maharashtra's Environment Statistics lists it as a conservation reserve."),
        ("How big is it and when was it notified?", "54.46 sq km, notified on 24 June 2014, per Environment Statistics of Maharashtra."),
        ("Are blackbuck sightings guaranteed?", "No. Wild animals move freely and sightings depend on conditions and chance."),
        ("Is a jeep safari available?", "We could not verify any official safari. Confirm with forest authorities before paying any operator."),
        ("Where do I ask about access?", "Start with the Maharashtra Forest Department and the local range office."),
        ("Is the animal count official?", "No. The four-to-five-thousand figure is Sakal's report, not a census."),
    ],
    "sources": [
        ("Area (54.46 sq km), notification date (24 June 2014) and the Anjaneri comparison", [ENVSTAT]),
        ("Deer and blackbuck near Yeola; the monsoon greening (a news report, not an access permit)", [SAKAL_MAMDAPUR]),
        ("Where to ask about current access", [MAHAFOREST]),
    ],
    "related": [("/blog/nandur-madhmeshwar-bird-sanctuary-guide/", "Nandur Madhmeshwar bird sanctuary"), ("/blog/anjaneri-hills-trek-guide-nashik/", "Anjaneri Hills guide"),
                ("/blog/yeola-paithani-weaving-nashik-guide/", "Yeola Paithani guide"), ("/discover-nashik/", "Discover Nashik")],
}

"""/blog/gangapur-dam-nashik-boating-sunset/: a reservoir and boat-club status guide. Read on 14 Dec 2026: Maharashtra Tourism (Gangapur Dam), Free Press Journal (25 Nov 2026), Times of India (6 Jul 2024). The MTDC booking page opened as a search form with no activity content, so it is cited only as the place to check. The Maharashtra Tourism page still describes a newly inaugurated boating club, which the 2026 report contradicts; that difference is shown."""
from . import kit
from .b08 import CHECKED, REP, NV, DIS, MT_GANGAPUR, FPJ_GANGAPUR, TOI_GANGAPUR, MTDC_BOOKING, DIST_POI

PATH = "/blog/gangapur-dam-nashik-boating-sunset/"


def body(fig):
    t = kit.table("The Gangapur boat club: what has been reported", ["When", "What was reported"], [
        ["December 2020", "The MTDC boat club on the backwaters became operational (Times of India, 2024)"],
        ["1 July 2024", "Rides were stopped because the water level had dropped, after four of the 11 boats had been withdrawn (Times of India, 6 July 2024)"],
        ["December 2025", "A five-year agreement with MTDC expired. Permission was extended briefly, and the new tourism policy requires a formal renewal (Free Press Journal, 25 November 2026)"],
        ["25 November 2026", "The club had been closed for four to five months since the monsoon, permission from the Water Resources Department was pending, and a decision was likely only after December (Free Press Journal)"],
        ["14 December 2026", "We have found no reopening announcement"],
    ])
    t2 = kit.table("Boating: where the sources differ", ["Item", "What the sources say", "What to do"], [
        ["Is there a boat club?", "The Maharashtra Tourism page describes a newly inaugurated club with rowboats, paddle boats and motorised tours. The November 2026 report says it has been closed for months", "Do not plan around boating until MTDC confirms"],
        ["Ride types, fares, hours", "None confirmed", "Ask the operator, not a seller at the gate"],
        ["Dam wall and shoreline", "The state page says the dam area is open 24 hours with no entry fee, but it is a general page and we cannot confirm it", "Follow signs and staff, and keep to open public areas"],
    ])
    return """
    %(fig)s
    <h2 id="what">What is Gangapur Dam?</h2>
    <p>Gangapur Dam is an earthfill dam on the Godavari, built to meet irrigation and drinking-water needs for Nashik and the area around it. Maharashtra Tourism describes it as the longest earthen dam in Asia, a claim we have not checked, and says the backwaters draw birds, especially in winter %(rep)s. It is a water-supply structure first and a viewpoint second, so some parts of it may be off limits. The same page puts it about 14 km from the city centre by road, via Gangapur Road %(rep)s.</p>

    <h2 id="boating">Is boating available at Gangapur Dam?</h2>
    <p>As of 14 December 2026 we cannot confirm it. The Free Press Journal reported on 25 November that the MTDC boat club had been closed since the monsoon, and that its reopening depended on renewing an agreement and getting Water Resources Department permission, with no date announced %(rep)s. This has happened before: in July 2024 MTDC stopped rides because of low water %(rep)s.</p>
    %(t)s
    %(t2)s
    <p>The MTDC booking page opens as a search form that shows no activity details until you pick a destination and date, so use it, or call MTDC, to check. Do not buy a ticket from an unofficial seller, and do not board a private boat because the official club is shut.</p>

    <h2 id="sunset">Can you watch the sunset without boating?</h2>
    <p>The state page says the dam area is accessible 24 hours and has no entry fee %(nv)s, but we cannot confirm either, and the same page warns visitors not to go close to deep water, especially in the monsoon. Use a sunset spot that is open to visitors, go in daylight, and plan to leave before dark. We have not verified a particular free-access shoreline, so do not use a satellite image or a reel to guess that an unmarked track is open.</p>
    <p>The state page notes orchards and vineyards around the dam, so ask before you enter any private land. Never climb dam structures, cross fences, swim or go down unstable banks for a photo, and remember that water releases and changing levels can create hazards that are not visible from a distance.</p>

    <h2 id="visit">Planning the trip from Nashik</h2>
    <p>Take Gangapur Road, set your destination to a specific open venue rather than just the dam, and arrange a return in daylight. The district site says Someshwar Temple lies on the way to Gangapur Dam, about 8 km from the Central Bus Stand %(rep)s, so you can pair the trip with the <a href="/blog/someshwar-dudhsagar-waterfall-nashik/">Someshwar waterfall guide</a>, whose river-safety advice does not give permission to enter the reservoir. <a href="/discover-nashik/sula-vineyards/">Sula Vineyards</a> sits on the Gangapur-Savargaon Road side, and the state page lists October to March as the better season %(rep)s. If the boat club is shut, choose another open attraction rather than an unofficial boat. For a date idea, see our <a href="/blog/nashik-cafes-for-couples-weekend/">guide to choosing a café</a>.</p>
    """ % {"fig": fig, "t": t, "t2": t2, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Gangapur Dam", "published": CHECKED,
    "title": "Gangapur Dam Nashik: Boating Status and Sunset",
    "h1": "Gangapur Dam in Nashik: Boat Club Status, Sunset Views and Safe Access",
    "lede": "What has been reported about the MTDC boat club, what the state tourism page says, and how to visit without assuming access.",
    "desc": "Gangapur Dam near Nashik: the MTDC boat club was reported closed in November 2026. What the sources say, what is unconfirmed, and how to plan safely.",
    "quick": "Gangapur Dam is a Godavari reservoir about 14 km from Nashik by road, according to Maharashtra Tourism. A November 2026 report said the MTDC boat club had been closed for months pending permissions, and we have found no reopening. Confirm with MTDC before travelling for boating.",
    "hero": ("/img/blog/gangapur-dam-nashik-boating-sunset-hero.webp",
             "AI-generated image of a quiet reservoir with wooded hills at sunset.",
             "Illustration: AI-generated image, not a photograph of the dam or an authorised access point."),
    "body": body,
    "faq": [
        ("Is Gangapur Dam boating open?", "We cannot confirm it. A report of 25 November 2026 said the MTDC boat club had been closed for months, and we found no reopening. Check with MTDC."),
        ("Why was the boat club closed?", "The 2026 report says an agreement with MTDC expired and a renewal needs Water Resources Department permission. In 2024 rides stopped for low water."),
        ("Is entry free?", "The state tourism page says there is no entry fee, but we could not confirm it. Individual facilities may charge or restrict entry."),
        ("Can I swim in the reservoir?", "No. Do not enter the water, and use only officially authorised activities."),
        ("How far is it from Nashik?", "Maharashtra Tourism gives about 14 km from the city centre by road, via Gangapur Road. Treat that as approximate."),
        ("When is the best time to visit?", "The state page says October to March, and warns that monsoon rain can restrict access and activities."),
    ],
    "sources": [("The dam, its purpose, the 14 km distance, the season, the older boating-club description", [MT_GANGAPUR]),
                ("The 2026 closure, the expired agreement and pending permissions", [FPJ_GANGAPUR]),
                ("The 2020 start and the 2024 suspension for low water", [TOI_GANGAPUR]),
                ("Someshwar Temple on the way to the dam, about 8 km from the Central Bus Stand", [DIST_POI]),
                ("Where to check boating (a search form only)", [MTDC_BOOKING])],
    "related": [("/blog/someshwar-dudhsagar-waterfall-nashik/", "Someshwar waterfall"), ("/discover-nashik/sula-vineyards/", "Sula Vineyards"),
                ("/blog/nashik-cafes-for-couples-weekend/", "Cafés for couples"), ("/blog/best-time-to-visit-nashik/", "Best time to visit Nashik"),
                ("/blog/nashik-2-day-itinerary/", "Nashik 2-day itinerary")],
}

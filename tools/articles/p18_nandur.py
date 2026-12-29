"""/blog/nandur-madhmeshwar-bird-sanctuary-guide/: the Ramsar wetland in Niphad taluka; the sources differ on its founding year and area."""
from . import kit
from .b02 import CHECKED, REP, NV, DIS, MTDC_NANDUR, II_NANDUR, PIB_RAMSAR

PATH = "/blog/nandur-madhmeshwar-bird-sanctuary-guide/"


def body(fig):
    diff = kit.table("Nandur Madhmeshwar: figures that differ between sources", ["Detail", "Maharashtra Tourism", "Other source", "Status"], [
        ["Year the sanctuary was established", "1950", "PIB: sanctuary formed in 1986", DIS],
        ["Area", "10,000 hectares, with a core protected area of 1,765 hectares", "PIB: 100 sq km (10,000 hectares); Incredible India: 1,765 hectares", DIS],
    ])
    return """
    %(fig)s
    <h2 id="what-is-nandur-madhmeshwar">What is Nandur Madhmeshwar?</h2>
    <p>Nandur Madhmeshwar (also written Nandur Madhameshwar or Madhyameshwar) is a bird sanctuary in Niphad taluka of Nashik district. The Press Information Bureau says it is Maharashtra&rsquo;s first Ramsar site, calls it a paradise for bird watchers and notes it is also called the &ldquo;Bharatpur&rdquo; of Maharashtra %(rep)s. Maharashtra Tourism says the wetland owes its existence to the Nandur Madhmeshwar weir at the confluence of the Godavari and Kadwa rivers, and that the sanctuary is a mix of lakes, marshland and riparian forest %(rep)s. We could not open the Ramsar Sites Information Service record, so we rely on the PIB for its Ramsar status.</p>
    %(diff)s
    <p>The sources disagree on the year and on the area, probably because they describe different boundaries or different designations. We show both and do not choose.</p>

    <h2 id="when-to-visit">When is the best time to visit?</h2>
    <p>Maharashtra Tourism and Incredible India both give October to March as the best time %(rep)s. Maharashtra Tourism says the sanctuary is open through the year and that migratory birds arrive in these months; Incredible India mentions a two-day bird festival in March, with no year given %(rep)s. We have found no confirmed 2027 festival date %(nv)s. No species is guaranteed on any day: birds move with water levels, food and disturbance.</p>

    <h2 id="birds">What birds might you see?</h2>
    <p>Maharashtra Tourism says the sanctuary is home to over 265 bird species, including 80 migratory ones from Europe, Central Asia and Siberia, and names the Eurasian spoonbill, common pochard, white stork and peregrine falcon %(rep)s. Incredible India says it is a wintering, stopover and breeding site for species including the common pochard, white stork, common crane, Eurasian spoonbill and glossy ibis, and lists the Eastern Imperial Eagle, bristled grassbird, woolly-necked stork and vultures among its endangered species %(rep)s. Look first for shapes and behaviour: waders in the shallows, ducks on open water, raptors overhead. Note size, bill and plumage, and check a field guide afterwards.</p>

    <h2 id="plan-your-visit">A beginner&rsquo;s visit plan</h2>
    <p>Maharashtra Tourism lists four watchtowers, boating on the reservoir and a Nature Interpretation Centre %(rep)s. We have not verified that any of them is open on a given day, or any entry fee, opening hours or guide arrangements %(nv)s, so confirm with the forest department before you go. The same page gives Niphad railway station as about 12 km away, and lists Sula Vineyards at about 75 km and Trimbakeshwar at about 80 km, which makes this a day out in its own right, not a quick add-on to a city trip. Bring binoculars, water, sun protection, quiet neutral clothing and a notebook, and give yourself time to stand still.</p>

    <h2 id="responsible-birdwatching">Responsible birdwatching</h2>
    <p>Stay within permitted routes and viewing areas. Avoid playing recorded bird calls, feeding birds, approaching nests, flying drones or playing loud music. Do not collect plants, shells or feathers, and take your waste out. A flock that bursts into flight because people moved too close is not a good sighting. This is a different trip from a hill trek such as <a href="/blog/anjaneri-hills-trek-guide-nashik/">Anjaneri</a>; for the district&rsquo;s other nature options see <a href="/discover-nashik/">Discover Nashik</a>.</p>
    """ % {"fig": fig, "diff": diff, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Nature", "published": CHECKED,
    "title": "Nandur Madhmeshwar Bird Sanctuary: Best Time to Visit",
    "h1": "Nandur Madhmeshwar Bird Sanctuary: A First-Time Birdwatcher's Guide",
    "lede": "Maharashtra's first Ramsar site, in Niphad taluka: when to go, which birds the sources name, where they disagree on figures, and how to watch responsibly.",
    "desc": "Best time to visit Nandur Madhmeshwar bird sanctuary: tourism bodies say October to March. Birds to look for, a beginner's plan and what to confirm first.",
    "quick": "Nandur Madhmeshwar is a bird sanctuary in Niphad taluka of Nashik district and, per the PIB, Maharashtra's first Ramsar site. Maharashtra Tourism and Incredible India give October to March as the best period. Sources differ on its founding year and area, and we have not verified fees, hours or watchtower access.",
    "hero": ("/img/blog/nandur-madhmeshwar-bird-sanctuary-guide-hero.webp",
             "AI-generated image of a birdwatcher with a camera and cap watching white wading birds in a reedy wetland at sunset, with low hills behind.",
             "Illustration: AI-generated image of a wetland, not a photograph of the sanctuary and not an identification of any species."),
    "body": body,
    "faq": [
        ("Is Nandur Madhmeshwar a Ramsar site?", "Yes. The Press Information Bureau lists it among India's Ramsar sites and calls it Maharashtra's first. We could not open the Ramsar Sites Information Service record itself."),
        ("What is the best time to visit Nandur Madhmeshwar?", "Maharashtra Tourism and Incredible India both give October to March. Individual days still depend on weather, water levels and the birds' movements."),
        ("Which birds can I see?", "The sources name the Eurasian spoonbill, common pochard, white stork, common crane and glossy ibis, among others. None is guaranteed on a given day."),
        ("What are the entry fees and opening hours?", "We have not verified them. Confirm with the forest department before you travel, along with whether boating, the watchtowers and the interpretation centre are open."),
        ("When was the sanctuary established?", "Sources differ: Maharashtra Tourism says 1950 and the PIB says 1986. We show both and do not choose."),
        ("Is it a good day trip from Nashik city?", "It is a full outing rather than a short detour. Maharashtra Tourism lists Niphad station at about 12 km and gives other Nashik attractions at 75 km or more; ask locally for the road distance from where you start."),
    ],
    "sources": [
        ("Established 1950; 10,000 hectares and a core area of 1,765 hectares; the weir at the Godavari and Kadwa confluence; over 265 species; four watchtowers, boating and an interpretation centre; October to March; Niphad station 12 km; nearby attractions", [MTDC_NANDUR]),
        ("Maharashtra's first Ramsar site; Niphad taluka; 100 sq km; sanctuary formed in 1986", [PIB_RAMSAR]),
        ("1,765 hectares; the bird species named; October to March; the two-day March bird festival", [II_NANDUR]),
    ],
    "related": [("/blog/mamdapur-conservation-reserve-blackbuck-nashik/", "Mamdapur blackbuck reserve"), ("/blog/anjaneri-hills-trek-guide-nashik/", "Anjaneri Hills trek guide"), ("/discover-nashik/", "Discover Nashik"),
                ("/blog/best-time-to-visit-nashik/", "Best time to visit Nashik"), ("/blog/nashik-2-day-itinerary/", "Nashik in two days")],
}

"""/blog/salher-fort-unesco-nashik-guide/: Salher Fort and the 2025 World Heritage listing; only the PIB-reported facts, no trail data."""
from . import kit
from .b02 import NTKMA_SAFETY
from .b03 import CHECKED, REP, NV, PIB_MARATHA

PATH = "/blog/salher-fort-unesco-nashik-guide/"


def body(fig):
    facts = kit.table("Salher Fort in the 2025 World Heritage listing", ["Detail", "As reported by PIB", "Status"], [
        ["Listing", "Maratha Military Landscapes of India: a group of 12 Maratha forts", REP],
        ["Decision", "Inscribed at the 47th session of the World Heritage Committee, Paris", REP],
        ["Criteria", "(iv) and (vi)", REP],
        ["Salher", "Salher Fort (Nashik, Maharashtra) is item 8 on the annexure of forts", REP],
    ])
    return """
    %(fig)s
    <h2 id="what-changed">What does the World Heritage listing mean for Salher?</h2>
    <p>In its release of 4 August 2025, the Press Information Bureau reported that &ldquo;Maratha Military Landscapes of India&rdquo; had been inscribed on the UNESCO World Heritage List, covering twelve Maratha forts, and its annexure names Salher Fort in Nashik, Maharashtra among them %(rep)s.</p>
    %(facts)s
    <p>This means Salher is one component of a serial listing, not a standalone UNESCO site, and the listing is about the fort landscape&rsquo;s significance and protection. It does not tell you how to reach the top, whether a path is safe today, what an entry fee is or when it opens. We could not read the UNESCO decision pages on 11 December 2026, so we cite only PIB and quote nothing from UNESCO%(nv)s.</p>

    <h2 id="before-you-go">What should you check before going?</h2>
    <p>We found no sourced information on the trail, distance, difficulty, tickets, hours, facilities or access road, so this page gives none %(nv)s. Before a trip, look for current information from the fort&rsquo;s managers and local authorities, and from people who have been recently, and keep in mind that a newly listed site can change its rules and its visitor numbers.</p>
    <p>The Kumbh Mela Authority&rsquo;s safety guidance is general to hill sites in the district: it says not to climb hills such as Brahmagiri or Anjaneri at night, during rain or alone, and to stay on marked paths %(rep)s. We suggest applying the same caution to any fort walk: go in daylight and dry weather, tell someone your plan, carry water, and turn back if the weather or the path worries you. During the monsoon the Authority warns that slopes become slippery and landslides can block roads, so a fort in that season needs extra caution.</p>

    <h2 id="respect">How to visit a heritage fort responsibly</h2>
    <p>Treat walls, gateways and carvings as fragile: do not climb on structures, write on stones or remove anything, and carry out your rubbish. A listing brings more visitors, so go early, avoid crowded weekends if you can and stay on established paths. For other historic outings near the city, see <a href="/blog/heritage-day-trips-near-nashik/">heritage day trips</a>, our <a href="/blog/anjaneri-hills-trek-guide-nashik/">Anjaneri trek guide</a> and the <a href="/blog/pandavleni-caves-history-nashik/">Pandavleni Caves history</a>.</p>
    """ % {"fig": fig, "facts": facts, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "History", "published": CHECKED,
    "title": "Salher Fort, Nashik: World Heritage Listing Explained",
    "h1": "Salher Fort Near Nashik: What the UNESCO Listing Does and Does Not Tell You",
    "lede": "What the Press Information Bureau reported about Salher in the 2025 World Heritage listing of Maratha forts, and what visitors still need to check.",
    "desc": "Salher Fort in Nashik district is one of 12 Maratha forts in the 2025 UNESCO listing. What PIB reports, and what to check before a visit.",
    "quick": "Salher Fort in Nashik district is item 8 among the 12 Maratha forts of Maratha Military Landscapes of India, inscribed on the UNESCO World Heritage List in 2025, according to the Press Information Bureau. We found no sourced trail, ticket or timing details, so check current information and follow hill-safety advice before you go.",
    "hero": ("/img/blog/salher-fort-unesco-nashik-guide-hero.webp",
             "Illustration of a hill fort with stone walls and a gateway on a green ridge, with a path climbing the slope and an orange flag on top.",
             "Illustration: AI-generated artwork, not a photograph of Salher Fort. It was enlarged from a smaller original."),
    "body": body,
    "faq": [
        ("Is Salher Fort a UNESCO World Heritage Site?", "It is part of Maratha Military Landscapes of India, a group of 12 Maratha forts inscribed on the World Heritage List, according to the Press Information Bureau."),
        ("When was it inscribed?", "At the 47th session of the World Heritage Committee in Paris; PIB reported it on 4 August 2025."),
        ("Is there an entry fee or fixed timing?", "We found no sourced fee or timing. Check current information before you go."),
        ("How hard is the climb?", "We found no sourced trail details. Treat any fort walk as a hill walk: go in daylight and dry weather, and not alone."),
        ("Can I visit Salher in the monsoon?", "The Authority warns that slopes become slippery and landslides can block roads in the district's monsoon. Take extra care."),
        ("Is Salher the only Maratha fort in the listing?", "No. It is one of twelve forts in the serial listing."),
    ],
    "sources": [
        ("The inscription of Maratha Military Landscapes of India, its 12 forts, the criteria and Salher Fort in the annexure", [PIB_MARATHA]),
        ("Hill-safety advice for Nashik district (night, rain, alone, marked paths; monsoon slopes)", [NTKMA_SAFETY]),
    ],
    "related": [("/blog/heritage-day-trips-near-nashik/", "Heritage day trips"), ("/blog/anjaneri-hills-trek-guide-nashik/", "Anjaneri trek guide"),
                ("/blog/pandavleni-caves-history-nashik/", "Pandavleni Caves history"), ("/blog/best-time-to-visit-nashik/", "Best time to visit Nashik")],
}

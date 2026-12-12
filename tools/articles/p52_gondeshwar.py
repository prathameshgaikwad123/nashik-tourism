"""/blog/gondeshwar-temple-sinnar-panchayatana-architecture/: an architecture guide that complements the roundup stop in the heritage day-trips guide.
Sources differ on style labels, the builder and the distance from Nashik Road; all are shown. No hours are stated (Devalayam gives none)."""
from . import kit
from .b07 import CHECKED, REP, NV, DIS, DIST_POI, DEVALAYAM, HDHERITAGE

PATH = "/blog/gondeshwar-temple-sinnar-panchayatana-architecture/"


def body(fig):
    t = kit.table("Terms you will meet at Gondeshwar", ["Term", "What it means here"], [
        ["Panchayatana", "A five-shrine plan: a central Shiva shrine with four smaller shrines at the corners"],
        ["Bhumija", "A Nagara tower made of rows of miniature spires (Devalayam)"],
        ["Hemadpanthi", "The district site's label for the style; widely used in Maharashtra for old stone temples"],
        ["Jagati", "The raised platform the shrines stand on"],
        ["Mandapa", "A hall or pavilion; a separate pavilion houses the Nandi"],
    ])
    return """
    %(fig)s
    <h2 id="panchayatana">What does panchayatana mean?</h2>
    <p>Gondeshwar is a temple group, not a single building. Devalayam describes a complete panchayatana, a central Shiva shrine with four smaller shrines at its corners, all of which survive, for Vishnu, Surya, Ganesha and Parvati %(rep)s. HD Heritage Walks names the same five deities (Shiva, Vishnu, Ganapati, Surya and Devi) and says a mandapa in front of the main entrance houses the Nandi %(rep)s. Look at the whole composition first, from an allowed open area, before you study individual carvings. Our <a href="/blog/heritage-day-trips-near-nashik/">heritage day-trips guide</a> covers Gondeshwar as one stop; this page is about reading it.</p>
    %(t)s

    <h2 id="bhumija-hemadpanthi">Bhumija or Hemadpanthi?</h2>
    <p>The sources use different labels. The district site calls it a Mahadeo temple in the Hemadpanthi style, one of the few of that style still in good shape %(rep)s. Devalayam calls it Nagara, in the Bhumija style, with towers made of rows of miniature spires %(rep)s. HD Heritage Walks describes the tower as vertical strings of reduced towers and the main shrine as built on seven projections (<em>saptaratha</em>) %(rep)s. These labels describe different things, the regional stone tradition and the tower design, so they do not contradict one another. A good way to look is to follow the tower from base to summit and note the repetition and the step from the large tower to the small ones.</p>

    <h2 id="age">How old is Gondeshwar?</h2>
    <p>Both Devalayam and HD Heritage Walks place it in the 12th century (HD Heritage Walks says towards the earlier part of that century), under the Yadava rulers of Sinnar %(rep)s. Devalayam adds that no foundation inscription is known and marks the date as probable, and HD Heritage Walks says tradition credits a builder from a Yadava family and that the temple may be named after a Yadava prince %(dis)s. The district site does not give a date. We therefore say 12th century, probably, and do not state a year or a builder as fact.</p>

    <h2 id="details">Details worth observing</h2>
    <ul>
      <li><strong>The platform and walls:</strong> HD Heritage Walks gives the platform as about 38 by 28 metres and says the surrounding wall is mostly damaged %(rep)s.</li>
      <li><strong>The stone:</strong> the same source says the temple is mostly built of locally abundant rock that has not weathered well, so small carvings look worn. Look without touching.</li>
      <li><strong>The Nandi pavilion:</strong> HD Heritage Walks says the present Nandi appears to be a later addition.</li>
    </ul>
    <p>Do not climb on the masonry. Devalayam says the Archaeological Survey of India protects the complex as a monument of national importance %(rep)s, so follow monument rules on photography and drones, which we have not verified.</p>

    <h2 id="visit">Practical visit information</h2>
    <p>The district site places Sinnar about 32 km from Nashik city, says state transport buses are the cheapest way, and puts Nashik Road station about 40 km away by road %(rep)s. Devalayam says about 30 km from Nashik and about 25 km from Nashik Road, so the sources differ %(dis)s. Opening hours, entry rules and current conservation limits are not stated by any source we read: Devalayam says timings change with seasons and festivals, so confirm before you travel %(nv)s. Daylight shows the exterior best. A longer Sinnar day can add the <a href="/blog/gargoti-museum-sinnar-family-guide/">Gargoti Museum</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Gondeshwar Temple", "published": CHECKED,
    "title": "Gondeshwar Temple Sinnar: Panchayatana Architecture",
    "h1": "Gondeshwar Temple in Sinnar: How to Read the Five-Shrine Architecture",
    "lede": "What the five-shrine plan and the tower mean, how the sources differ on style and age, and what to check before the drive to Sinnar.",
    "desc": "Gondeshwar Temple in Sinnar: the five-shrine plan, the Bhumija tower, the 12th-century dating and what to check before visiting.",
    "quick": "Gondeshwar Temple is a Shiva temple group in Sinnar with a central shrine and four corner shrines, a plan called panchayatana. Sources describe a Bhumija tower and a Hemadpanthi style, and place it in the 12th century under the Yadavas, probably. No firm year is known. Hours are not confirmed.",
    "hero": ("/img/blog/gondeshwar-temple-sinnar-panchayatana-architecture-hero.webp",
             "AI-generated image of a basalt temple complex with a central tower, four smaller corner shrines and a Nandi pavilion on a stone platform.",
             "Illustration: AI-generated image, not a photograph of Gondeshwar Temple."),
    "body": body,
    "faq": [
        ("Is Gondeshwar a single temple?", "It is a group: a central Shiva shrine with four smaller shrines at the corners, as described by Devalayam and HD Heritage Walks."),
        ("Is Gondeshwar the same as the Trimbakeshwar Temple?", "No. Gondeshwar is in Sinnar. Trimbakeshwar is a separate pilgrimage town and Jyotirlinga shrine."),
        ("How old is Gondeshwar Temple?", "Two sources place it in the 12th century under the Yadavas. Devalayam says no foundation inscription is known, so we give no exact year."),
        ("How far is Gondeshwar from Nashik?", "The district site says about 32 km from Nashik city. Devalayam says about 30 km. Sources also differ on the distance from Nashik Road, so check a maps app."),
        ("Can I use a drone or climb the platform for photos?", "Follow local monument rules. The Archaeological Survey of India protects the complex per Devalayam, so do not assume aerial filming or climbing is allowed."),
        ("What are the Gondeshwar temple timings?", "We found no confirmed timings. Devalayam says they change with seasons and festivals, so confirm before you travel."),
    ],
    "sources": [("Distance, state transport and the Hemadpanthi description", [DIST_POI]),
                ("The five shrines, Bhumija style, 12th-century dating and protection", [DEVALAYAM]),
                ("Platform, tower, stone and the Nandi pavilion (an independent heritage walk)", [HDHERITAGE])],
    "related": [("/blog/heritage-day-trips-near-nashik/", "Heritage day trips near Nashik"), ("/blog/gargoti-museum-sinnar-family-guide/", "Gargoti Museum in Sinnar"),
                ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple"), ("/blog/pandavleni-caves-history-nashik/", "Pandavleni Caves")],
}

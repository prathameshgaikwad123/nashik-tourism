"""/blog/sita-gufa-nashik-ramayana-visitor-guide/: a shrine guide. Read: the Nashik district places-of-interest page (Panchavati and Seeta Gumpha entries) and the Maharashtra Tourism Nashik district page. The Nashik Municipal Corporation page could not be opened, so it is not cited. Religious associations are attributed, never stated as fact. No hours, fee or photography rule was found, so none is given."""
from . import kit
from .b08 import CHECKED, REP, NV, DIS, DIST_POI, MT_NASHIK

PATH = "/blog/sita-gufa-nashik-ramayana-visitor-guide/"


def body(fig):
    t = kit.table("Sita Gufa: planning notes", ["Item", "What we know", "What to do"], [
        ["Opening hours", "No schedule found in a source we read", "Ask on site or at nearby Kalaram Mandir"],
        ["Entry fee", "None stated by the sources we read", "Ask at the entrance"],
        ["Photography", "Not stated", "Ask the shrine staff before taking photos"],
        ["Access", "Maharashtra Tourism describes a tight staircase leading into the caves", "Do not assume step-free access or room for a mobility aid"],
        ["Distance from the Central Bus Stand", "About 3 km (district site); our Ramkund guide reports about 2.7 km", "Treat both as rough guides and use a map on the day"],
    ])
    return """
    %(fig)s
    <h2 id="where">Where is Sita Gufa?</h2>
    <p>Sita Gufa is in Panchavati, on the left bank of the Godavari in old Nashik. The district site puts it about 3 km from the Central Bus Stand, and says the Panchavati area takes its name from five banyan trees, with some very old banyans still standing near Kalaram Temple %(rep)s. Our <a href="/blog/ramkund-ghat-nashik-guide/">Ramkund guide</a> reports about 2.7 km, so treat the distance as a rough guide, not a walking time. Spellings vary: the district pages write Sita Gumpha and Seeta Gumpha, so search by more than one spelling.</p>
    <p>It is not the same as the Buddhist rock-cut <a href="/blog/pandavleni-caves-history-nashik/">Pandavleni caves</a> on the edge of the city, which are a separate heritage site.</p>

    <h2 id="story">What is the Ramayana tradition?</h2>
    <p>In Hindu tradition, Rama, Sita and Lakshmana spent part of their exile around Panchavati. The district site says Sita is believed to have stayed in these caves for some days. It describes images of Rama, Sita and Lakshmana in the first main cave and a Shivling in a second, smaller one, placed because Sita is said to have worshipped Shiva before eating. It adds that Rama is said to have hidden Sita here when he left, and that Ravana, disguised as a mendicant, carried her off from here %(rep)s.</p>
    <p>Maharashtra Tourism says it is believed to be the place where Ravana abducted Sita %(rep)s. The two accounts are close but not identical: one stresses her stay and worship, the other the abduction. These are devotional associations. The sources we read cite no archaeological evidence for the exact spot, and you can value the story without treating the shrine as proof of where an epic event happened.</p>

    <h2 id="visit">What is the visit like?</h2>
    <p>Maharashtra Tourism describes a tight staircase leading into the caves %(rep)s, and the district site mentions a room opposite decorated with Ramayana scenes, including the killing of Marich and the abduction of Sita. This is a small devotional space, not a large cave complex. If you dislike enclosed spaces, have knee or balance problems, or the queue is long, it is fine to stay outside and worship from there. Ask the staff what is expected on the day.</p>
    %(t)s

    <h2 id="panchavati">Fit it into a Panchavati walk</h2>
    <p>Sita Gufa works well as one stop among several. Nearby are <a href="/blog/kalaram-temple-satyagraha-nashik-1930/">Kalaram Temple</a>, <a href="/blog/kapaleshwar-temple-nashik-nandi-tradition/">Kapaleshwar</a> and <a href="/blog/ramkund-ghat-nashik-guide/">Ramkund</a>, and our <a href="/discover-nashik/panchavati/">Panchavati guide</a> gives a walking order. Each place has its own customs, so dress modestly and follow footwear and offering rules. In festival weeks, check traffic and crowd notices before you set out. For why the city is called Nashik, see <a href="/blog/how-nashik-got-its-name-history/">how Nashik got its name</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Sita Gufa", "published": CHECKED,
    "title": "Sita Gufa Nashik: Ramayana Story and Visit Tips",
    "h1": "Sita Gufa in Nashik: The Ramayana Tradition and a Visit to the Cave Shrine",
    "lede": "Where Sita Gufa is, what the official pages say about its tradition, and what to ask before entering the tight staircase.",
    "desc": "Sita Gufa in Panchavati, Nashik: the Ramayana tradition, what district and state tourism pages say, and practical notes on its narrow staircase.",
    "quick": "Sita Gufa is a small cave shrine in Panchavati, Nashik, linked in Hindu tradition to Sita’s time in exile and to her abduction. These are religious associations, not archaeological findings. A tight staircase leads in, so ask about access, and confirm hours and rules on site.",
    "hero": ("/img/blog/sita-gufa-nashik-ramayana-visitor-guide-hero.webp",
             "AI-generated image of a small stone cave shrine entrance with a devotee approaching.",
             "Illustration: AI-generated image, not a photograph of the real entrance."),
    "body": body,
    "faq": [
        ("Where is Sita Gufa?", "In Panchavati, Nashik, about 3 km from the Central Bus Stand according to the district site. Treat that as approximate."),
        ("Is Sita Gufa the same as Pandavleni?", "No. Sita Gufa is a Hindu cave shrine in Panchavati. Pandavleni is a separate group of Buddhist rock-cut caves on the city edge."),
        ("Did Sita live in this cave?", "That is a matter of religious tradition. The sources we read give no archaeological proof of the exact place."),
        ("Is the cave hard to enter?", "Maharashtra Tourism describes a tight staircase. Ask staff about access, and skip entry if it is crowded or unsuitable for you."),
        ("Can older visitors go in?", "They can visit the shrine area, but should ask about the narrow entrance first and avoid it if it is unsuitable."),
        ("What are the opening hours?", "We found no schedule in the sources we read. Ask on site and confirm before you travel."),
    ],
    "sources": [("Location in Panchavati, distance from the bus stand, the stay, images, the Shivling, the abduction tradition, the Ramayana-scene room", [DIST_POI]),
                ("The abduction tradition, the tight staircase and the images inside", [MT_NASHIK])],
    "related": [("/discover-nashik/panchavati/", "Panchavati guide"), ("/blog/ramkund-ghat-nashik-guide/", "Ramkund guide"),
                ("/blog/kalaram-temple-satyagraha-nashik-1930/", "Kalaram Temple"), ("/blog/kapaleshwar-temple-nashik-nandi-tradition/", "Kapaleshwar Temple"),
                ("/blog/how-nashik-got-its-name-history/", "How Nashik got its name")],
}

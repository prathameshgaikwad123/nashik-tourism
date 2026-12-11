"""/blog/pandavleni-caves-history-nashik/: who built the caves, how old they are, and what the sources say about the main caves. The visitor guide stays at /discover-nashik/pandavleni-caves/."""
from . import kit
from .b01 import CHECKED, REP, NV, DIST_PANDAV, NTKMA_NEARBY, MTDC_NASHIK, DSOURCE

PATH = "/blog/pandavleni-caves-history-nashik/"
SAHAPEDIA = ("Sahapedia: My City, My Heritage, My Nashik", "https://www.sahapedia.org/my-city-my-heritage-my-nashik")


def body(fig):
    dating = kit.table("Three published ways of dating Pandavleni", ["Source", "What it says"], [
        ["Nashik district administration", "A group of old Buddhist caves dated from about 250 BCE to 600 CE"],
        ["Kumbh Authority portal", "24 excavations representing rock-cut architecture of the 2nd century BCE to the 3rd century CE"],
        ["D&rsquo;Source", "Records later additions: Cave 20 was started by an ascetic and completed in the 7th regnal year of a Satavahana king, then enlarged in the 6th&ndash;7th centuries CE, when images of the teaching Buddha and Bodhisattvas were added to its shrine"],
    ])
    caves = kit.table("The caves the sources single out", ["Cave", "What the sources say"], [
        ["Cave 3", "The largest vihara (monastery). The Authority&rsquo;s portal calls it Gautamiputra&rsquo;s Cave and says it carries the inscriptions of Gautami Balashri, mother of the most powerful Satavahana king. D&rsquo;Source says work began under Gautamiputra Satakarni and was completed in the 19th year of his son Vasishthiputra Pulumavi."],
        ["Cave 10", "A vihara D&rsquo;Source calls finer and older than Cave 3. It records a gift by Ushabhadata (also spelled Ushavadata) and his wife Dakshamitra, daughter of King Nahapana of the Kshaharata family, with 16 cells around a hall."],
        ["Cave 18", "The chaitya hall, a prayer hall rather than a residence, with a stupa. The Authority&rsquo;s portal calls it the earliest of the group; the rest are viharas."],
    ])
    return """
    %(fig)s
    <h2 id="who-built-pandavleni">Who built the Pandavleni Caves?</h2>
    <p>No single person. Pandavleni, also called the Trirashmi or Nashik Caves, is a group of 24 Buddhist excavations cut into one hillside over a long period %(rep)s. Inscriptions record different donors, from a royal mother and a king&rsquo;s daughter and son-in-law to the wife of a royal officer and the wife of an army commander, so the caves read as a record of changing patronage and religious architecture, not the work of one ruler. It would be misleading to credit the whole complex to one famous king.</p>

    <h2 id="were-the-caves-built-by-the-pandavas">Were the caves built by the Pandavas?</h2>
    <p>The popular name suggests a link with the Mahabharata, but the historical identification rests on the archaeology and inscriptions, not the name. The Authority&rsquo;s portal says the hill is the one its inscriptions call Trirashmi, and describes the caves as Buddhist, with inscriptions from the reigns of the Satavahanas and the Kshaharatas (also called Kshatrapas) %(rep)s. Maharashtra Tourism&rsquo;s district history likewise notes that the Satavahana ruler Krishna&rsquo;s inscription in a cave near Nashik reflects the dynasty&rsquo;s Buddhist patronage %(rep)s.</p>

    <h2 id="how-old-are-the-pandavleni-caves">How old are the Pandavleni Caves?</h2>
    <p>The published dates differ, because they describe different things: a long span of activity, the period of the main excavations, and later additions. We show them side by side and do not choose one %(rep)s.</p>
    %(dating)s
    <p>The practical reading is that the caves were not all made at once, and that, on the Authority&rsquo;s dating, the earliest were cut over two thousand years ago.</p>

    <h2 id="which-caves-matter-most">Which caves matter most?</h2>
    <p>The district administration highlights Caves 3, 10 and 18 for their workmanship %(rep)s. D&rsquo;Source adds Cave 20. Comparing them is the best way to see how the caves changed over time.</p>
    %(caves)s
    <p>Cave 3, Cave 10 and Cave 18 therefore show three kinds of patronage in one hillside. When you visit, compare pillar designs, entrance proportions and interiors instead of assuming every cave served the same purpose.</p>

    <h2 id="why-the-caves-survived">Why are the carvings so well preserved?</h2>
    <p>The district says the caves face north, which shelters them from the sun and the south-west rains, so much of the carving and many long inscriptions have survived 1,500 to 2,000 years %(rep)s. It also says the hill is about 3,004 feet above sea level.</p>

    <h2 id="water-tanks">Why do the water tanks matter?</h2>
    <p>The district notes an excellent arrangement for water, with skilfully chiselled tanks %(rep)s. D&rsquo;Source mentions water cisterns among the features of the monasteries and says an inscription in Cave 17 records a vihara excavated together with a shrine and cisterns %(rep)s. Religious life on a hillside needed reliable water as well as prayer halls, which is part of what makes the complex interesting: it shows how people adapted a natural setting for long-term use.</p>

    <h2 id="what-is-rock-cut-architecture">What is rock-cut architecture?</h2>
    <p>Instead of building rooms from blocks of stone, craftspeople removed rock from a hillside to leave an interior space, shaping pillars, doorways and facades out of the same mass. It needs careful planning, because removing too much stone can damage the structure permanently. The monastic chambers (viharas) and the prayer hall (chaitya) at Pandavleni are examples.</p>

    <h2 id="visiting-pandavleni">What should you know before you visit?</h2>
    <p>The caves are on a hill at the outskirts of Nashik, on the Nashik&ndash;Mumbai road (NH3), with a memorial to Dadasaheb Phalke at the foot of the hill; the district gives the nearest railway station as Nashik Road, about 10 km by road %(rep)s. This is a protected historic site, not a living temple: do not touch fragile carvings, and do not trace inscriptions with a pencil or chalk. D&rsquo;Source says the cave group is reached by steps from the base of the hill, and describes the path to the hilltop as dangerous, so stay on the cave path.</p>
    <p>We have no verified opening hours, entry fee or step count %(nv)s, and we hold no verified accessibility information; confirm those before you travel. Our <a href="/discover-nashik/pandavleni-caves/">Pandavleni visitor guide</a> covers how to reach the caves, the climb and nearby places, and our <a href="/blog/heritage-day-trips-near-nashik/">heritage day trips</a> show how to combine them with other stops.</p>
    """ % {"fig": fig, "dating": dating, "caves": caves, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "History", "published": CHECKED,
    "title": "Pandavleni Caves History: Who Built Them?",
    "h1": "Who Built Nashik’s Pandavleni Caves? The Story Hidden in the Rock",
    "lede": "The Buddhist history of the Pandavleni (Trirashmi) Caves: the donors named in the inscriptions, how old the caves are, and what to look for in Caves 3, 10 and 18.",
    "desc": "Pandavleni Caves history: no single builder, Satavahana and Kshaharata donors, how old the caves are, the key caves 3, 10 and 18, and the water tanks.",
    "quick": "Pandavleni, also called the Trirashmi or Nashik Caves, is a group of 24 Buddhist rock-cut caves, not the work of one builder. Inscriptions name Satavahana and Kshaharata-era donors, and the district dates the group from about 250 BCE to 600 CE. The Pandava name comes from popular tradition, not history.",
    "hero": ("/img/blog/pandavleni-caves-history-nashik-hero.webp",
             "Illustration of ancient basalt-cut cave facades with carved pillars and a stupa inside, on a hillside at sunset, with a tree in the foreground and steps leading up.",
             "Illustration: AI-generated artwork inspired by rock-cut Buddhist caves, not a photograph of the Pandavleni Caves."),
    "body": body,
    "faq": [
        ("Are Pandavleni and the Trirashmi Caves the same place?", "Yes. Trirashmi is the name of the hill, which the Authority's portal says its inscriptions use; Pandavleni (Pandav Leni) is the popular name of the cave group on it. Some sources also call them the Nashik Caves."),
        ("How old are the Pandavleni Caves?", "Published dates differ. The district gives about 250 BCE to 600 CE for the group; the Authority's portal gives the 2nd century BCE to the 3rd century CE for its 24 excavations. Individual caves belong to different phases."),
        ("Who built the Pandavleni Caves?", "No single builder. D'Source records Cave 3 as the gift of Gautami Balashri, mother of a Satavahana king, and Cave 10 as the gift of Ushabhadata and his wife Dakshamitra, daughter of King Nahapana of the Kshaharata family."),
        ("Did the Pandavas build the caves?", "The sources we read describe the caves as Buddhist works, not Pandava ones; the name comes from popular tradition. The Authority's portal says they carry inscriptions from the Satavahana and Kshaharata (Kshatrapa) periods."),
        ("How many caves are at Pandavleni?", "Twenty-four, according to the Authority's portal and D'Source. The portal says Cave 18 is the chaitya (prayer hall) and the rest are viharas (monasteries)."),
        ("Which caves should I look at first?", "The district administration highlights Caves 3, 10 and 18 for their workmanship. D'Source adds Cave 20. Compare their pillars, entrances and interiors to see how the style changed."),
    ],
    "sources": [
        ("Location on the Nashik-Mumbai road, nearest station, the 250 BCE to 600 CE dating, the north-facing preservation, Caves 3, 10 and 18, the water tanks", [DIST_PANDAV]),
        ("24 excavations, the Trirashmi hill name, the 2nd century BCE to 3rd century CE dating, Cave 18 as the earliest, Gautami Balashri in Cave 3", [NTKMA_NEARBY]),
        ("Donors and phases of Caves 3, 10, 17, 18 and 20; cisterns; the hilltop path", [DSOURCE]),
        ("Satavahana Buddhist patronage near Nashik", [MTDC_NASHIK]),
        ("Pandavleni and the wider Buddhist and ancient history of the city", [SAHAPEDIA]),
    ],
    "related": [("/discover-nashik/pandavleni-caves/", "Pandavleni visitor guide"), ("/blog/heritage-day-trips-near-nashik/", "Heritage day trips near Nashik"),
                ("/blog/nashik-2-day-itinerary/", "Nashik in two days"), ("/discover-nashik/panchavati/", "Panchavati and Ramkund")],
}

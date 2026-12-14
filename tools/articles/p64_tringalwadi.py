"""/blog/tringalwadi-fort-igatpuri-trek-history/: a fort guide. Read on 14 Dec 2026: Incredible India (1594 date, Nizam Shahi, Thal Ghat, caves, camping with permission), Maharashtra Tourism Igatpuri (altitude, moderate trek, lake, caves, Hanuman temple at the base), the Igatpuri Panchayat Samiti page, and the 2016 PIB list of centrally protected monuments (Jain Temple, Tringalwadi). The supplied draft's claim that the Jain site is at the fort's foothills is not stated by these sources, so it is not made. No trek time, fee or closure is stated."""
from . import kit
from .b09 import CHECKED, REP, NV, DIS, II_TRING, MT_IGATPURI, PIB_ASI

PATH = "/blog/tringalwadi-fort-igatpuri-trek-history/"


def body(fig):
    t = kit.table("Tringalwadi: planning notes", ["Item", "What we know", "What to do"], [
        ["Where", "Near Igatpuri in Nashik district; Maharashtra Tourism places it at around 3,000 feet", "Use a local guide for the approach"],
        ["Trek difficulty", "Maharashtra Tourism calls the trek relatively moderate; we have no measured time or grade", "Judge it on the day, and do not go in heavy rain"],
        ["Entry and guide fees", "None found", "Ask locally"],
        ["Camping", "Incredible India says open camping inside the fort needs permission", "Do not camp without written permission"],
        ["Jain temple", "A 2016 government list names a Jain Temple at Tringalwadi among centrally protected monuments", "Follow monument rules and signs"],
        ["Current access", "No closure or reopening notice found", "Check with the forest office and district advisories"],
    ])
    return """
    %(fig)s
    <h2 id="what">What is Tringalwadi Fort?</h2>
    <p>Tringalwadi is a hill fort near Igatpuri in the Western Ghats. Incredible India says it was built in 1594 during the Nizam Shahi rule of Ahmednagar, on a mountain spur to guard the old Thal Ghat trade route between the Igatpuri and Nashik regions %(rep)s. That is a tourism-source date, not an inscription we have seen, so treat it as attributed. Maharashtra Tourism describes a fort at around 3,000 feet with rock-cut caves, ruins, a lake nearby and a Hanuman temple at its base, and calls it a strategic watchtower %(rep)s.</p>
    %(t)s

    <h2 id="jain">The Jain temple</h2>
    <p>A 2016 Press Information Bureau release listing centrally protected monuments in Maharashtra includes a Jain Temple at Tringalwadi in Nashik district %(rep)s. The list does not say where it stands in relation to the fort, so we do not. The age of a nearby religious site cannot be used to date the fort, and the cave and the fort deserve separate attention. Because it is a protected monument, follow its signs, do not touch carvings, and do not enter unstable or restricted chambers.</p>

    <h2 id="plan">Planning an outing</h2>
    <p>If the route is open, go with an experienced local guide and agree a turnaround point beforehand. Carry water, sturdy footwear, a charged phone, basic first-aid items and rain cover, and do not go alone. Incredible India mentions caves and tunnels to explore with care; avoid unlit tunnels, damaged walls, cliff edges and old cisterns, and do not drink from them. There is no verified railing, rescue service or drinking water on site.</p>
    <p>Cooler, drier days are generally easier than peak monsoon, when green slopes hide slippery rock. Check forest and district advisories for your date. A closure at another fort does not mean this one is closed or open; for example, see how <a href="/blog/harihar-fort-nashik-trek-safety/">Harihar Fort</a> was closed in August 2026. For the wider area, see our <a href="/discover-nashik/igatpuri/">Igatpuri guide</a>, and for other forts the <a href="/blog/dhodap-fort-nashik-trek-hatti/">Dhodap</a> and <a href="/blog/ramshej-fort-nashik-trek-history/">Ramshej</a> guides.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Tringalwadi Fort", "published": CHECKED,
    "title": "Tringalwadi Fort Igatpuri: History and Trek Notes",
    "h1": "Tringalwadi Fort Near Igatpuri: Hill-Fort History, the Jain Temple and Trek Planning",
    "lede": "What tourism sources say about the fort, its Thal Ghat link and the protected Jain temple, and what to check before a trek.",
    "desc": "Tringalwadi Fort near Igatpuri: its attributed 1594 date, Thal Ghat trade route, the protected Jain temple and practical notes for a safe trek.",
    "quick": "Tringalwadi is a hill fort near Igatpuri. Incredible India attributes it to 1594 under the Nizam Shahi and links it to the Thal Ghat trade route, and a 2016 government list names a Jain Temple at Tringalwadi. We found no fees, trek times or access notices, so check locally.",
    "hero": ("/img/blog/tringalwadi-fort-igatpuri-trek-history-hero.webp",
             "AI-generated image of basalt hill-fort ruins in the Western Ghats.",
             "Illustration: AI-generated image, not a photograph of the fort or a route."),
    "body": body,
    "faq": [
        ("Is Tringalwadi a beginner trek?", "Maharashtra Tourism calls it relatively moderate, but conditions vary. Have a guide judge the terrain and your group first."),
        ("When was Tringalwadi built?", "Incredible India says 1594, under the Nizam Shahi. We have not seen a primary record, so treat it as attributed."),
        ("Is there Jain heritage there?", "A 2016 government list of centrally protected monuments names a Jain Temple at Tringalwadi. Respect site rules."),
        ("Can I camp overnight?", "Incredible India says camping needs permission. Do not assume it is allowed."),
        ("How long is the trek?", "We found no measured time. Allow a full daylight block and a safe turnaround."),
        ("Can I combine it with Igatpuri?", "Yes, if time and access allow. See our Igatpuri guide for the wider area."),
    ],
    "sources": [("The 1594 date, Nizam Shahi, the Thal Ghat route, caves and camping with permission", [II_TRING]),
                ("Altitude, the moderate trek, the lake, caves and the Hanuman temple at the base", [MT_IGATPURI]),
                ("A Jain Temple at Tringalwadi on the list of centrally protected monuments", [PIB_ASI])],
    "related": [("/discover-nashik/igatpuri/", "Igatpuri"), ("/blog/dhodap-fort-nashik-trek-hatti/", "Dhodap Fort"),
                ("/blog/ramshej-fort-nashik-trek-history/", "Ramshej Fort"), ("/blog/harihar-fort-nashik-trek-safety/", "Harihar Fort"),
                ("/blog/dhamma-giri-igatpuri-vipassana-guide/", "Dhamma Giri, Igatpuri")],
}

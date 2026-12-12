"""/blog/nashik-rang-panchami-rahad-festival/: a festival explainer. Based on three March 2026 news reports (Indian Express, Loksatta, Pudhari). They differ on count, size, age and discovery date, so a Sources differ table is shown. No 2027 date, programme or site list is stated; no historian, mandal member or photographer is named."""
from . import kit
from .b07 import CHECKED, REP, NV, DIS, INDIAN_EXPRESS, LOKSATTA_RAHAD, PUDHARI_RAHAD

PATH = "/blog/nashik-rang-panchami-rahad-festival/"


def body(fig):
    t = kit.table("2026 reports on the Rahads: where they differ", ["Item", "What the reports say"], [
        ["Rahads in use in 2026", "Eight (Indian Express and Loksatta); nine listed (Pudhari)"],
        ["Size of a Rahad", "About 15 by 15 ft and 8 to 9 ft deep (Indian Express); the newly found one about 25 by 25 ft and about 8 ft deep (Pudhari)"],
        ["Rajebahadur Lane Rahad", "Reported as dormant for more than 120 years (Indian Express) and as about 130 years old (Pudhari); found in January (Indian Express) or on Wednesday 4 March (Pudhari)"],
        ["Rahads in earlier times", "Once 17 according to a Nashik history book cited by Indian Express; three operating for decades"],
        ["Timing", "Festivities reported from 2 to 5 pm, five days after Holi (Indian Express)"],
    ])
    return """
    %(fig)s
    <h2 id="what">What is a Rahad?</h2>
    <p>A Rahad is a built pit at a crossroads in Old Nashik that is filled with coloured water for Rang Panchami. The Indian Express describes one as about 15 by 15 feet and 8 to 9 feet deep, and ties the tradition to the Peshwa era %(rep)s. It is a neighbourhood custom in the old city around <a href="/discover-nashik/panchavati/">Panchavati</a>, not a ticketed event, and visitors are guests at someone else&rsquo;s tradition.</p>

    <h2 id="2026">What the 2026 reports said</h2>
    <p>The Indian Express (9 March 2026) says eight Rahads were active in 2026, the highest in living memory, after one was reopened in 2024 and another found in Rajebahadur Lane. It also says natural colours were used, festivities ran from 2 to 5 pm, footwear was prohibited, and some Rahads were open to men only while others had separate slots for women. It adds that the celebration was not held in 2016, because of water scarcity, or during the COVID period %(rep)s. Loksatta (8 March) describes eight Rahads in Old Nashik and Panchavati, and Pudhari (5 March) lists nine and reports the Rajebahadur Lane find.</p>
    %(t)s
    <p>The reports differ on the count, the size and age of the newly found Rahad, and when it was found %(dis)s. We do not know which is right, so we give each. Some figures may also reflect different definitions, such as an active pit versus a listed one.</p>

    <h2 id="date">When is Rang Panchami in 2027?</h2>
    <p>The Indian Express places the 2026 festivities five days after Holi. We have not verified the 2027 date, programme or which Rahads will be used %(nv)s, and a past year&rsquo;s list does not set the next one. Check a Maharashtra festival calendar and local announcements, and do not reuse the 2026 date.</p>

    <h2 id="visit">Watching without taking risks</h2>
    <p>You can enjoy the atmosphere from the edge of the crowd. Do not climb in or jump into any pit: depth, footing and the crowd vary, and the Rahads are deep. Follow organisers&rsquo; instructions and local rules on entry, footwear and who may take part. Wear clothes you do not mind staining, protect your phone and eyes, ask before photographing people at close range, and leave if the crowd becomes dense. Do not assume that a colour called natural is safe for every skin type, and keep children close.</p>
    <p>Old-city lanes around the Rahads are narrow, so expect crowds and traffic changes, and check local notices on the day. If you are visiting Nashik for other festivals, see the <a href="/blog/bohada-mask-festival-surgana-nashik/">Bohada</a>, <a href="/blog/nashik-ram-rath-yatra-2027-guide/">Ram Rath Yatra</a> and <a href="/blog/nashik-dev-deepawali-tripurari-purnima/">Dev Deepawali</a> guides.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Rahad festival", "published": CHECKED,
    "title": "Nashik Rang Panchami 2027: Rahad Festival Guide",
    "h1": "Nashik Rang Panchami and the Rahad Festival: What the 2026 Reports Said",
    "lede": "What a Rahad is, how three March 2026 reports differ, and why a 2027 visit should wait for local announcements.",
    "desc": "Nashik Rahad festival explained: the Peshwa-era colour pits of Old Nashik, how 2026 reports differ and what to confirm before a 2027 Rang Panchami visit.",
    "quick": "Rahads are historic pits at crossroads in Old Nashik, filled with coloured water for Rang Panchami and linked in reports to the Peshwa era. March 2026 reports say eight were in use but differ on details. We have not verified the 2027 date, sites or programme, so check local announcements.",
    "hero": ("/img/blog/nashik-rang-panchami-rahad-festival-hero.webp",
             "AI-generated image of a Rang Panchami celebration around a historic stone colour pool in Old Nashik.",
             "Illustration: AI-generated image, not a photograph of a real Rahad or celebration."),
    "body": body,
    "faq": [
        ("What is a Rahad in Nashik?", "A built pit at a crossroads in Old Nashik that is filled with coloured water for Rang Panchami. Reports link the tradition to the Peshwa era."),
        ("How many Rahads were used in 2026?", "Reports say eight, though one lists nine. They differ on details, so check local reporting."),
        ("When is the Rahad festival in 2027?", "We have not verified a 2027 date. Reports place 2026 five days after Holi. Check a festival calendar and local announcements."),
        ("Can visitors join in?", "Rules differ by Rahad. The Indian Express reports that some are men only and others have women slots, so follow organisers and local rules."),
        ("Is it safe to enter the pits?", "No visitor should jump in. Reports describe them as 8 to 9 feet deep, and crowds, wet footing and colour make it risky."),
        ("Is the festival held every year?", "The Indian Express says it was not held in 2016 because of water scarcity or during the COVID period. Do not assume it will run in any year."),
    ],
    "sources": [("2026 celebration, size, count, history, customs, timings and years it was not held", [INDIAN_EXPRESS]),
                ("Eight Rahads in Old Nashik and Panchavati (Marathi)", [LOKSATTA_RAHAD]),
                ("Nine Rahads listed, Rajebahadur Lane find and its size (Marathi)", [PUDHARI_RAHAD])],
    "related": [("/discover-nashik/panchavati/", "Panchavati guide"), ("/blog/nashik-ram-rath-yatra-2027-guide/", "Ram Rath Yatra 2027"),
                ("/blog/nashik-dev-deepawali-tripurari-purnima/", "Dev Deepawali"), ("/blog/bohada-mask-festival-surgana-nashik/", "Bohada festival")],
}
